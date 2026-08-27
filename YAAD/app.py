import streamlit as st
import json
import random
from pathlib import Path
from datetime import date, datetime
from html import escape


DATA_FILE = Path("memories.json")
PROFILE_FILE = Path("profile.json")

PERSONALITIES = [
    "Friendly",
    "Professional",
    "Funny",
    "Calm"
]

CATEGORIES = [
    "Work",
    "Personal",
    "Family",
    "Promise",
    "Idea",
    "Travel",
    "Other"
]


# =================================
# DATA FUNCTIONS
# =================================
def load_json(file_path, default):
    if file_path.exists():
        try:
            return json.loads(
                file_path.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):
            return default

    return default


def save_json(file_path, data):
    file_path.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


def brain_message(personality, brain_name):
    messages = {
        "Friendly":
            f"{brain_name} is online and ready to remember with you.",

        "Professional":
            f"{brain_name} is online. Memory systems are ready.",

        "Funny":
            f"{brain_name} is awake—even if your memory isn't.",

        "Calm":
            f"Take your time. {brain_name} is listening."
    }

    return messages.get(
        personality,
        f"{brain_name} is online."
    )


def show_memory(memory):
    person = memory.get("person") or "Not mentioned"
    place = memory.get("place") or "Not mentioned"

    with st.container(border=True):
        st.caption(
            f"◉ {memory.get('date', '')}  •  "
            f"{memory.get('category', 'Other')}"
        )

        st.subheader(
            memory.get("title", "Untitled memory")
        )

        st.write(
            memory.get("details", "")
        )

        st.caption(
            f"👤 {person}   |   📍 {place}"
        )


# =================================
# PAGE CONFIGURATION
# =================================
st.set_page_config(
    page_title="YAAD — Your Second Brain",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)


# =================================
# FUTURISTIC NEON DESIGN
# =================================
st.html(
    """
    <style>
    :root {
        --neon-purple: #a855f7;
        --neon-blue: #22d3ee;
        --neon-pink: #f472b6;
        --neon-green: #34d399;
        --deep-black: #050816;
        --panel: rgba(15, 23, 42, 0.76);
        --border: rgba(168, 85, 247, 0.32);
        --text: #f8fafc;
        --muted: #a7b0c3;
    }

    .stApp {
        background:
            radial-gradient(
                circle at 15% 15%,
                rgba(168, 85, 247, 0.18),
                transparent 28%
            ),
            radial-gradient(
                circle at 85% 20%,
                rgba(34, 211, 238, 0.15),
                transparent 26%
            ),
            radial-gradient(
                circle at 50% 90%,
                rgba(244, 114, 182, 0.12),
                transparent 30%
            ),
            #050816;

        color: var(--text);
        overflow-x: hidden;
    }

    .stApp::before {
        content: "";
        position: fixed;
        inset: 0;
        pointer-events: none;

        background-image:
            linear-gradient(
                rgba(168, 85, 247, 0.035) 1px,
                transparent 1px
            ),
            linear-gradient(
                90deg,
                rgba(34, 211, 238, 0.035) 1px,
                transparent 1px
            );

        background-size: 45px 45px;
        animation: gridMove 18s linear infinite;
        z-index: 0;
    }

    .block-container {
        max-width: 880px;
        padding-top: 1.2rem;
        padding-bottom: 4rem;
        position: relative;
        z-index: 2;
    }

    h1, h2, h3, p, label {
        color: var(--text) !important;
    }

    [data-testid="stCaptionContainer"] p {
        color: var(--muted) !important;
    }

    [data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #080c1d,
                #10162c
            );
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: white !important;
    }

    .neural-background {
        position: fixed;
        inset: 0;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .particle {
        position: absolute;
        border-radius: 50%;
        filter: blur(1px);
        opacity: 0.55;
        animation: particleMove 12s ease-in-out infinite;
    }

    .particle-1 {
        width: 8px;
        height: 8px;
        background: #a855f7;
        left: 8%;
        top: 20%;
    }

    .particle-2 {
        width: 6px;
        height: 6px;
        background: #22d3ee;
        left: 86%;
        top: 28%;
        animation-delay: 2s;
    }

    .particle-3 {
        width: 10px;
        height: 10px;
        background: #f472b6;
        left: 18%;
        top: 72%;
        animation-delay: 4s;
    }

    .particle-4 {
        width: 7px;
        height: 7px;
        background: #34d399;
        left: 78%;
        top: 78%;
        animation-delay: 6s;
    }

    .particle-5 {
        width: 5px;
        height: 5px;
        background: #22d3ee;
        left: 48%;
        top: 12%;
        animation-delay: 1s;
    }

    .particle-6 {
        width: 9px;
        height: 9px;
        background: #a855f7;
        left: 55%;
        top: 88%;
        animation-delay: 5s;
    }

    .brain-hero {
        position: relative;
        text-align: center;
        padding: 28px 10px 22px;
        animation: heroArrival 1s ease-out;
    }

    .brain-core {
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 135px;
        height: 135px;
        margin-bottom: 8px;
    }

    .brain-ring {
        position: absolute;
        inset: 0;
        border-radius: 50%;
        border: 2px solid rgba(34, 211, 238, 0.52);
        box-shadow:
            0 0 20px rgba(34, 211, 238, 0.28),
            inset 0 0 18px rgba(168, 85, 247, 0.25);

        animation: ringSpin 8s linear infinite;
    }

    .brain-ring::before,
    .brain-ring::after {
        content: "";
        position: absolute;
        border-radius: 50%;
    }

    .brain-ring::before {
        width: 12px;
        height: 12px;
        top: 4px;
        left: 28px;
        background: #22d3ee;
        box-shadow: 0 0 16px #22d3ee;
    }

    .brain-ring::after {
        width: 9px;
        height: 9px;
        right: 10px;
        bottom: 26px;
        background: #f472b6;
        box-shadow: 0 0 15px #f472b6;
    }

    .brain-icon {
        display: inline-block;
        font-size: 74px;
        filter:
            drop-shadow(0 0 15px rgba(244, 114, 182, 0.72))
            drop-shadow(0 0 26px rgba(168, 85, 247, 0.45));

        animation:
            brainFloat 3s ease-in-out infinite,
            brainGlow 2.5s ease-in-out infinite;
    }

    .brain-title {
        margin: 0;
        font-size: 48px;
        font-weight: 900;
        letter-spacing: 3px;

        background:
            linear-gradient(
                90deg,
                #f8fafc,
                #22d3ee,
                #a855f7,
                #f472b6,
                #f8fafc
            );

        background-size: 250% auto;
        color: transparent !important;
        -webkit-background-clip: text;
        background-clip: text;
        animation: titleShine 5s linear infinite;
    }

    .brain-subtitle {
        margin-top: 7px;
        color: #b8c1d6 !important;
        font-size: 17px;
        letter-spacing: 0.4px;
        animation: subtitlePulse 3s ease-in-out infinite;
    }

    .status-line {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 9px;
        margin-top: 12px;
        color: #34d399;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
    }

    .status-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        background: #34d399;
        box-shadow: 0 0 12px #34d399;
        animation: statusPulse 1.5s ease-in-out infinite;
    }

    div[data-testid="stForm"] {
        background:
            linear-gradient(
                135deg,
                rgba(15, 23, 42, 0.88),
                rgba(30, 20, 55, 0.82)
            ) !important;

        border: 1px solid rgba(168, 85, 247, 0.35) !important;
        border-radius: 22px !important;
        padding: 24px !important;

        box-shadow:
            0 14px 40px rgba(0, 0, 0, 0.28),
            0 0 25px rgba(168, 85, 247, 0.08);

        backdrop-filter: blur(18px);
        animation: cardArrival 0.7s ease-out;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background:
            linear-gradient(
                135deg,
                rgba(15, 23, 42, 0.91),
                rgba(20, 27, 52, 0.86)
            ) !important;

        border: 1px solid rgba(34, 211, 238, 0.24) !important;
        border-radius: 20px !important;

        box-shadow:
            0 10px 32px rgba(0, 0, 0, 0.24),
            0 0 18px rgba(34, 211, 238, 0.06);

        backdrop-filter: blur(16px);
        transition:
            transform 0.3s ease,
            border-color 0.3s ease,
            box-shadow 0.3s ease;

        animation: memoryReveal 0.7s ease-out;
    }

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-5px);
        border-color: rgba(168, 85, 247, 0.65) !important;

        box-shadow:
            0 16px 38px rgba(0, 0, 0, 0.32),
            0 0 24px rgba(168, 85, 247, 0.20);
    }

    div[data-baseweb="input"] > div,
    div[data-baseweb="textarea"] > div,
    div[data-baseweb="select"] > div {
        background: rgba(7, 12, 29, 0.80) !important;
        border-color: rgba(148, 163, 184, 0.25) !important;
        color: white !important;
        border-radius: 12px !important;
        transition:
            border-color 0.25s ease,
            box-shadow 0.25s ease;
    }

    div[data-baseweb="input"] > div:focus-within,
    div[data-baseweb="textarea"] > div:focus-within {
        border-color: #22d3ee !important;

        box-shadow:
            0 0 0 1px #22d3ee,
            0 0 18px rgba(34, 211, 238, 0.22);
    }

    input, textarea {
        color: white !important;
        caret-color: #22d3ee !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: #77839a !important;
    }

    div[data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(7, 12, 29, 0.55);
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 15px;
        padding: 6px;
    }

    button[data-baseweb="tab"] {
        border-radius: 10px;
        color: #aeb8cb !important;
        transition:
            color 0.25s ease,
            background 0.25s ease,
            transform 0.25s ease;
    }

    button[data-baseweb="tab"]:hover {
        color: white !important;
        transform: translateY(-2px);
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: white !important;
        background:
            linear-gradient(
                90deg,
                rgba(34, 211, 238, 0.18),
                rgba(168, 85, 247, 0.22)
            ) !important;
    }

    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        position: relative;
        overflow: hidden;
        border: 1px solid rgba(34, 211, 238, 0.45);
        border-radius: 12px;

        background:
            linear-gradient(
                90deg,
                #0e7490,
                #7e22ce,
                #be185d
            ) !important;

        background-size: 200% auto !important;
        color: white !important;
        font-weight: 750 !important;

        box-shadow:
            0 8px 24px rgba(126, 34, 206, 0.22);

        animation: buttonGradient 4s linear infinite;
        transition:
            transform 0.25s ease,
            box-shadow 0.25s ease;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-3px) scale(1.01);

        box-shadow:
            0 12px 32px rgba(34, 211, 238, 0.24),
            0 0 24px rgba(168, 85, 247, 0.26);
    }

    div.stAlert {
        background: rgba(15, 23, 42, 0.80);
        border: 1px solid rgba(34, 211, 238, 0.24);
        color: white;
        border-radius: 15px;
        backdrop-filter: blur(14px);
        animation: alertArrival 0.5s ease-out;
    }

    hr {
        border-color: rgba(148, 163, 184, 0.15);
    }

    @keyframes gridMove {
        from {
            background-position: 0 0;
        }

        to {
            background-position: 45px 45px;
        }
    }

    @keyframes particleMove {
        0%, 100% {
            transform: translate(0, 0) scale(1);
            opacity: 0.35;
        }

        25% {
            transform: translate(35px, -45px) scale(1.5);
            opacity: 0.80;
        }

        50% {
            transform: translate(-20px, -80px) scale(0.8);
            opacity: 0.45;
        }

        75% {
            transform: translate(-40px, -30px) scale(1.2);
            opacity: 0.70;
        }
    }

    @keyframes brainFloat {
        0%, 100% {
            transform: translateY(0) rotate(-2deg);
        }

        50% {
            transform: translateY(-12px) rotate(2deg);
        }
    }

    @keyframes brainGlow {
        0%, 100% {
            filter:
                drop-shadow(0 0 12px rgba(244, 114, 182, 0.55))
                drop-shadow(0 0 22px rgba(168, 85, 247, 0.35));
        }

        50% {
            filter:
                drop-shadow(0 0 22px rgba(34, 211, 238, 0.80))
                drop-shadow(0 0 36px rgba(168, 85, 247, 0.60));
        }
    }

    @keyframes ringSpin {
        from {
            transform: rotate(0deg);
        }

        to {
            transform: rotate(360deg);
        }
    }

    @keyframes titleShine {
        from {
            background-position: 0% center;
        }

        to {
            background-position: 250% center;
        }
    }

    @keyframes subtitlePulse {
        0%, 100% {
            opacity: 0.68;
        }

        50% {
            opacity: 1;
        }
    }

    @keyframes statusPulse {
        0%, 100% {
            transform: scale(0.80);
            opacity: 0.55;
        }

        50% {
            transform: scale(1.25);
            opacity: 1;
        }
    }

    @keyframes heroArrival {
        from {
            opacity: 0;
            transform: translateY(-24px) scale(0.95);
        }

        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    @keyframes cardArrival {
        from {
            opacity: 0;
            transform: translateY(22px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes memoryReveal {
        from {
            opacity: 0;
            transform: translateX(-18px);
        }

        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    @keyframes alertArrival {
        from {
            opacity: 0;
            transform: scale(0.96);
        }

        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    @keyframes buttonGradient {
        from {
            background-position: 0% center;
        }

        to {
            background-position: 200% center;
        }
    }
    </style>

    <div class="neural-background">
        <span class="particle particle-1"></span>
        <span class="particle particle-2"></span>
        <span class="particle particle-3"></span>
        <span class="particle particle-4"></span>
        <span class="particle particle-5"></span>
        <span class="particle particle-6"></span>
    </div>
    """
)


# =================================
# LOAD SAVED INFORMATION
# =================================
profile = load_json(PROFILE_FILE, {})
memories = load_json(DATA_FILE, [])


# =================================
# FIRST-TIME BRAIN SETUP
# =================================
if not profile:
    st.html(
        """
        <div class="brain-hero">
            <div class="brain-core">
                <div class="brain-ring"></div>
                <div class="brain-icon">🧠</div>
            </div>

            <p class="brain-title">
                YAAD
            </p>

            <p class="brain-subtitle">
                Create and personalise your second brain.
            </p>

            <div class="status-line">
                <span class="status-dot"></span>
                Waiting for identity
            </div>
        </div>
        """
    )

    with st.form("profile_setup"):
        user_name = st.text_input(
            "What is your name?",
            placeholder="Example: Samiran"
        )

        brain_name = st.text_input(
            "What would you like to name your brain?",
            placeholder="Example: Nova, Mira, Friday or Buddy"
        )

        personality = st.selectbox(
            "Choose your brain's personality",
            PERSONALITIES
        )

        create_brain = st.form_submit_button(
            "Activate My Second Brain",
            use_container_width=True,
            type="primary"
        )

        if create_brain:
            if not user_name.strip():
                st.warning(
                    "Please enter your name."
                )

            elif not brain_name.strip():
                st.warning(
                    "Please give your brain a name."
                )

            else:
                profile = {
                    "user_name": user_name.strip(),
                    "brain_name": brain_name.strip(),
                    "personality": personality
                }

                save_json(
                    PROFILE_FILE,
                    profile
                )

                st.balloons()

                st.success(
                    f"{brain_name.strip()} is now online!"
                )

                st.rerun()

    st.stop()


# =================================
# PROFILE DETAILS
# =================================
user_name = profile.get(
    "user_name",
    "User"
)

brain_name = profile.get(
    "brain_name",
    "YAAD"
)

personality = profile.get(
    "personality",
    "Friendly"
)

if personality not in PERSONALITIES:
    personality = "Friendly"

safe_user_name = escape(user_name)
safe_brain_name = escape(brain_name)


# =================================
# SIDEBAR SETTINGS
# =================================
with st.sidebar:
    st.header("⚙️ Brain Settings")

    st.caption(
        "Personalise your second brain."
    )

    with st.form("settings_form"):
        new_user_name = st.text_input(
            "Your name",
            value=user_name
        )

        new_brain_name = st.text_input(
            "Brain name",
            value=brain_name
        )

        new_personality = st.selectbox(
            "Personality",
            PERSONALITIES,
            index=PERSONALITIES.index(
                personality
            )
        )

        update_profile = st.form_submit_button(
            "Update Brain",
            use_container_width=True
        )

        if update_profile:
            if (
                new_user_name.strip()
                and new_brain_name.strip()
            ):
                updated_profile = {
                    "user_name":
                        new_user_name.strip(),

                    "brain_name":
                        new_brain_name.strip(),

                    "personality":
                        new_personality
                }

                save_json(
                    PROFILE_FILE,
                    updated_profile
                )

                st.success(
                    "Brain settings updated."
                )

                st.rerun()

            else:
                st.warning(
                    "Names cannot be empty."
                )

    st.divider()

    st.metric(
        "Memories stored",
        len(memories)
    )


# =================================
# ANIMATED BRAIN HEADER
# =================================
st.html(
    f"""
    <div class="brain-hero">
        <div class="brain-core">
            <div class="brain-ring"></div>
            <div class="brain-icon">🧠</div>
        </div>

        <p class="brain-title">
            {safe_brain_name}
        </p>

        <p class="brain-subtitle">
            Hello {safe_user_name}. Your life is searchable.
        </p>

        <div class="status-line">
            <span class="status-dot"></span>
            Neural memory online
        </div>
    </div>
    """
)

st.info(
    brain_message(
        personality,
        brain_name
    )
)


# =================================
# MAIN MODES
# =================================
save_tab, search_tab, surprise_tab = st.tabs(
    [
        "➕ Save Memory",
        f"🔍 Ask {brain_name}",
        "✨ Neural Recall"
    ]
)


# =================================
# SAVE MEMORY MODE
# =================================
with save_tab:
    st.subheader(
        f"What should {brain_name} remember?"
    )

    with st.form(
        "memory_form",
        clear_on_submit=True
    ):
        title = st.text_input(
            "Memory title",
            placeholder="Example: Meeting with Sam"
        )

        details = st.text_area(
            "What happened?",
            placeholder=(
                "Example: Sam asked me to complete "
                "the proposal by Friday."
            )
        )

        col1, col2 = st.columns(2)

        with col1:
            person = st.text_input(
                "Person",
                placeholder="Example: Sam"
            )

            memory_date = st.date_input(
                "Date",
                value=date.today()
            )

        with col2:
            place = st.text_input(
                "Place",
                placeholder="Example: Office"
            )

            category = st.selectbox(
                "Memory category",
                CATEGORIES
            )

        saved = st.form_submit_button(
            f"Transfer Memory to {brain_name}",
            use_container_width=True,
            type="primary"
        )

        if saved:
            if not title.strip():
                st.warning(
                    "Please enter a memory title."
                )

            elif not details.strip():
                st.warning(
                    "Please enter what happened."
                )

            else:
                new_memory = {
                    "id": datetime.now().strftime(
                        "%Y%m%d%H%M%S%f"
                    ),
                    "title": title.strip(),
                    "details": details.strip(),
                    "person": person.strip(),
                    "place": place.strip(),
                    "date": str(memory_date),
                    "category": category
                }

                memories.append(
                    new_memory
                )

                save_json(
                    DATA_FILE,
                    memories
                )

                st.balloons()

                st.success(
                    f"Memory successfully transferred "
                    f"to {brain_name}."
                )

                st.toast(
                    "Neural memory created 🧠"
                )


# =================================
# SEARCH MODE
# =================================
with search_tab:
    search = st.text_input(
        f"Ask {brain_name}",
        placeholder=(
            "Search a person, place, promise, "
            "date or keyword..."
        )
    )

    if search.strip():
        keyword = search.strip().lower()

        results = [
            memory
            for memory in reversed(memories)
            if keyword in " ".join(
                str(value).lower()
                for value in memory.values()
            )
        ]

        if results:
            st.success(
                f"Neural scan complete: "
                f"{len(results)} memories found."
            )

            for memory in results:
                show_memory(memory)

        else:
            st.warning(
                f"{brain_name} scanned all memories "
                "but found no match."
            )

    else:
        st.info(
            f"Enter a keyword to activate "
            f"{brain_name}'s neural search."
        )

        if memories:
            st.caption(
                f"{brain_name} currently holds "
                f"{len(memories)} memories."
            )


# =================================
# NEURAL RECALL MODE
# =================================
with surprise_tab:
    st.subheader(
        "Neural Recall"
    )

    st.write(
        f"Let {brain_name} bring back a random "
        "memory from your personal timeline."
    )

    if not memories:
        st.info(
            "Save at least one memory first."
        )

    elif st.button(
        "⚡ Activate Neural Recall",
        use_container_width=True,
        type="primary"
    ):
        recalled_memory = random.choice(
            memories
        )

        show_memory(
            recalled_memory
        )

        st.success(
            f"{brain_name} recovered this memory "
            "from your timeline."
        )

        st.toast(
            "Memory recovered ✨"
        )