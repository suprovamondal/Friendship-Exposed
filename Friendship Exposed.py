
import streamlit as st
import random

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Friendship Exposed",
    page_icon="🤷‍♀️",
    layout="centered"
)

# --------------------------------
# SESSION STATE
# --------------------------------

if "step" not in st.session_state:
    st.session_state.step = 1

defaults = {
    "friend_name": "",
    "roast": "",
    "love_percentage": 50,
    "love_revealed": False,
    "miss_friend": "Sometimes 🥰",
    "missing_revealed": False,
    "secret_message": "",
    "secret_revealed": False,
    "gift": "🍫 Chocolate",
    "gift_sent": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------
# NAVIGATION FUNCTIONS
# --------------------------------

def next_page():
    st.session_state.step += 1


def previous_page():
    st.session_state.step -= 1


def restart_quiz():
    for key, value in defaults.items():
        st.session_state[key] = value

    st.session_state.step = 1
    st.session_state.name_input = ""


# --------------------------------
# CUSTOM DESIGN
# --------------------------------

st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: gray;
        font-size: 16px;
    }

    .spider {
        text-align: center;
        font-size: 17px;
        font-weight: bold;
        margin-top: 20px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: bold;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    '<div class="main-title">😂 Friendship Exposed</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">A little fun, a little roasting, '
    'and a lot of truth!</div>',
    unsafe_allow_html=True
)

st.divider()

# Progress bar
st.progress((st.session_state.step - 1) / 6)

st.caption(
    f"Page {st.session_state.step} of 7"
)


# ================================================
# PAGE 1: WELCOME
# ================================================

if st.session_state.step == 1:

    st.header("Welcome, Crime Partner! 🤷‍♀️")

    st.write(
        "Our Friendship is beautiful, but sometimes "
        "your friend needs a reality check."
    )

    st.write(
        "Let's discover how much you love, roast, "
        "miss and tolerate your friend!"
    )

    st.write("First things first...")

    friend_name = st.text_input(
        "Enter your friend's name:",
        key="name_input",
        placeholder="Enter name here..."
    )

    if st.button("Let's Start! 🚀", key="start"):

        if friend_name.strip():

            st.session_state.friend_name = friend_name.strip()
            st.session_state.step = 2
            st.rerun()

        else:
            st.warning("Please enter your friend's name first!")


# ================================================
# PAGE 2: ROAST YOUR FRIEND
# ================================================

elif st.session_state.step == 2:

    friend = st.session_state.friend_name

    st.header("🔥 Time to Roast Your Friend!")

    st.write(
        f"Let's expose {friend}'s real personality!"
    )

    personality = st.selectbox(
        "What type of person is your friend?",
        [
            "Lazy",
            "Overthinker",
            "Drama Queen",
            "Foodie",
            "Sleepyhead"
            "Moody"
        ]
    )
    
    roasts = {

        "Lazy": [
            f"{friend}, even a sleeping panda has more energy than you!",
            f"{friend}, your biggest achievement is postponing things.",
            f"{friend}, if laziness were an Olympic sport, you would win gold."
        ],

        "Overthinker": [
            f"{friend}, you overthink so much that even your thoughts need a vacation!",
            f"{friend}, you need 10 business days to reply to one simple question.",
            f"{friend}, your brain has 47 tabs open and all of them are buffering."
        ],

        "Drama Queen": [
            f"{friend}, even Netflix cannot compete with your daily drama!",
            f"{friend}, your life needs background music and a director.",
            f"{friend}, why solve a problem when you can create a whole episode?"
        ],

        "Foodie": [
            f"{friend}, your love language is food, not friendship!",
            f"{friend}, your stomach has more priorities than your brain.",
            f"{friend}, you don't need a relationship. You need a lifetime food subscription."
        ],

        "Sleepyhead": [
            f"{friend}, are you awake or just dreaming with your eyes open?",
            f"{friend}, even your alarm clock has stopped believing in you.",
            f"{friend}, sleeping is not a career option. Please wake up!"
        ],

        "Moody": [
           f"{friend}, your mood changes faster than the weather!",
           f"{friend}, even Google cannot predict your next mood.",
           f"{friend}, one minute you're happy, next minute the world is ending!",
           f"{friend}, talking to you requires checking the weather forecast first."]

    }


    if st.button("Roast My Friend 😂", key="roast_button"):

        st.session_state.roast = random.choice(
            roasts[personality]
        )

    if st.session_state.roast:
        st.error(st.session_state.roast)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "⬅ Back",
            on_click=previous_page,
            key="back_2"
        )

    with col2:
        st.button(
            "Next ➡",
            on_click=next_page,
            key="next_2"
        )


# ================================================
# PAGE 3: FRIENDSHIP LOVE TEST
# ================================================

elif st.session_state.step == 3:

    friend = st.session_state.friend_name

    st.header("❤️ Friendship Love Test")

    st.write(
        f"Be honest! How much do you like {friend}?"
    )

    st.session_state.love_percentage = st.slider(
        "Rate your friendship:",
        min_value=0,
        max_value=100,
        value=st.session_state.love_percentage,
        step=5,
        format="%d%%"
    )

    if st.button(
        "Reveal My Friendship Score 🙌",
        key="love_button"
    ):

        st.session_state.love_revealed = True

    if st.session_state.love_revealed:

        score = st.session_state.love_percentage

        st.subheader(
            f"Your Friendship Score: {score}%"
        )

        if score >= 90:
            st.success(
                "This friendship is priceless! "
                "Don't lose this person!"
            )

        elif score >= 70:
            st.success(
                "You're lucky to have this friend!"
            )

        elif score >= 40:
            st.info(
                "Not bad! But your friend deserves "
                "a little more attention."
            )

        else:
            st.warning(
                "Are you even friends? "
                "Please reconsider this relationship!"
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "⬅ Back",
            on_click=previous_page,
            key="back_3"
        )

    with col2:
        st.button(
            "Next ➡",
            on_click=next_page,
            key="next_3"
        )


# ================================================
# PAGE 4: MISSING YOUR FRIEND
# ================================================

elif st.session_state.step == 4:

    friend = st.session_state.friend_name

    st.header("🥺 Missing Your Friend?")

    st.write(
        f"Let's find out how often you miss {friend}!"
    )

    st.session_state.miss_friend = st.radio(
        "How often do you miss this person?",
        [
            "Every single day ❤️",
            "Sometimes 🥰",
            "Only when I need something 😂",
            "Who? I forgot! 🤣"
        ],
        index=[
            "Every single day ❤️",
            "Sometimes 🥰",
            "Only when I need something 😂",
            "Who? I forgot! 🤣"
        ].index(st.session_state.miss_friend)
    )

    if st.button(
        "Reveal My Missing Score 🥺",
        key="missing_button"
    ):

        st.session_state.missing_revealed = True

    if st.session_state.missing_revealed:

        if st.session_state.miss_friend == "Every single day ❤️":

            st.success(
                "Someone is living rent-free in your heart!"
            )

        elif st.session_state.miss_friend == "Sometimes 🥰":

            st.info(
                "At least you remember that this person exists!"
            )

        elif st.session_state.miss_friend == "Only when I need something 😂":

            st.warning(
                "Friendship or customer care service?"
            )

        else:

            st.error(
                "Friendship officially needs an emergency meeting!"
            )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "⬅ Back",
            on_click=previous_page,
            key="back_4"
        )

    with col2:
        st.button(
            "Next ➡",
            on_click=next_page,
            key="next_4"
        )


# ================================================
# PAGE 5: SECRET MESSAGE
# ================================================

elif st.session_state.step == 5:

    friend = st.session_state.friend_name

    st.header("💌 A Secret Message!")

    st.write(
        f"Do you have something you've always "
        f"wanted to tell {friend}?"
    )

    secret_choice = st.radio(
        "Do you have a secret message?",
        [
            "Yes, I have something to say! 🤫",
            "No, nothing to say! 😇"
        ],
        key="secret_choice"
    )

    if secret_choice == "Yes, I have something to say! 🤫":

        st.session_state.secret_message = st.text_area(
            "Come on! Don't be shy. Write your secret here:",
            value=st.session_state.secret_message,
            placeholder="I've always wanted to tell you...",
            key="secret_text"
        )

        if st.button(
            "Reveal My Secret 💌",
            key="secret_button"
        ):

            if st.session_state.secret_message.strip():

                st.session_state.secret_revealed = True

            else:

                st.warning(
                    "You cannot reveal an empty secret!"
                )

        if st.session_state.secret_revealed:

            st.success("Your secret message!")

            st.info(
                st.session_state.secret_message
            )

            st.caption(
                "Psst... this message is displayed here, "
                "not actually sent to your friend."
            )

    else:

        st.info(
            "Really? Nobody believes you! 😂"
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "⬅ Back",
            on_click=previous_page,
            key="back_5"
        )

    with col2:
        st.button(
            "Next ➡",
            on_click=next_page,
            key="next_5"
        )


# ================================================
# PAGE 6: GIFT SELECTION
# ================================================

elif st.session_state.step == 6:

    friend = st.session_state.friend_name

    st.header("🎁 A Little Gift For You!")

    st.write(
        f"Hey {friend}, choose your favourite gift!"
    )

    gifts = [
        "🍫 Chocolate",
        "🍰 Cake",
        "🍬 Candy",
        "🍓 Strawberry",
        "🧸 Teddy Bear",
        "🌹 Rose",
        "❤️ A Big Hug",
        "💋 A Sweet Kiss"
    ]

    st.session_state.gift = st.selectbox(
        "What would you like to receive?",
        gifts,
        index=gifts.index(st.session_state.gift),
        key="gift_select"
    )

    if st.button(
        "Send My Gift 🎁",
        key="gift_button"
    ):

        st.session_state.gift_sent = True
        st.balloons()

    if st.session_state.gift_sent:

        st.success(
            f"Yay! {friend}, you received "
            f"{st.session_state.gift}!"
        )

        st.write(
            "A little happiness has been delivered!"
        )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.button(
            "⬅ Back",
            on_click=previous_page,
            key="back_6"
        )

    with col2:
        st.button(
            "Final Surprise ➡",
            on_click=next_page,
            key="next_6"
        )


# ================================================
# PAGE 7: FINAL RESULT
# ================================================

elif st.session_state.step == 7:

    friend = st.session_state.friend_name

    st.header("🎉 Friendship Exposed: Final Report!")

    st.write(
        f"Congratulations! You have successfully "
        f"completed the friendship test for {friend}."
    )

    st.divider()

    st.subheader("Your Friendship Report")

    st.write(
        f"🔥 **Roast:** "
        f"{st.session_state.roast if st.session_state.roast else 'You were too kind to roast!'}"
    )

    st.write(
        f"❤️ **Friendship Score:** "
        f"{st.session_state.love_percentage}%"
    )

    st.write(
        f"🥺 **Missing Your Friend:** "
        f"{st.session_state.miss_friend}"
    )

    st.write(
        f"🎁 **Gift Selected:** "
        f"{st.session_state.gift}"
    )

    st.divider()

    st.subheader("📢 One Last Thing!")

    st.markdown("""
    Life is too short to be serious all the time.

    Keep laughing, keep annoying each other,
    and never let your friendship become boring.

    And remember...
    """)

    st.markdown(
        '<div class="spider">'
        'Your Friendly Neighbourhood Spider-Man! 🕷️'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("😂 Final Message")

    st.success(
        f"{friend}, congratulations! You have officially "
        "been selected as a lifetime headache! "
        "There is no refund, no replacement, and "
        "unfortunately, no unsubscribe button. 🤣"
    )

    st.markdown(
        "### Stay awesome, you annoying legend!"
    )

    st.caption(
        "Friendship Exposed | Powered by laughter "
        "and questionable friendship decisions."
    )

    st.balloons()

    if st.button(
        "🔄 Play Again",
        key="restart"
    ):

        restart_quiz()
        st.rerun()
