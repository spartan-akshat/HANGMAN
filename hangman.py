import streamlit as st
import random

# Website ka Title aur Layout [cite: 1]
st.set_page_config(page_title="Hangman Game", layout="centered")
st.title("🪓 Hangman Game")

# Game state ko initialize karna taaki refresh pe data na khoye
if 'word' not in st.session_state:
    list_words = ["absence","abuse","account","accident","beneath","bend","benefit","biology","bitter","candidate","campaign","camera","capacity","capture","deaf","daughter","deal","decorate","dialogue","economy","finance","educate","efficient","supportive","elderly","flight","folk","flame","frustration","garbage","gather","gentle","global","hilarious","intelligence","jazz","knife","longevity","momument","nonsense","nobody","turmeric","utilize","sashimi","reconfigure","wheat","yellowish","zone"]
    st.session_state.word = random.choice(list_words)
    st.session_state.turns = 10
    st.session_state.guessmade = ''
    st.session_state.game_over = False

# User ka naam [cite: 1]
name = st.text_input("What is your name dude?:", placeholder="Type here...")

if name:
    st.write(f"### Welcome {name}!!!")
    st.write("You have 10 attempts to guess a word correctly, So let's begin!")

    # Game Logic
    main_word = ""
    for letter in st.session_state.word:
        if letter in st.session_state.guessmade:
            main_word += letter
        else:
            main_word += " _ " [cite: 2]

    # Display Current Word
    st.subheader(f"Word: {main_word}")

    # Check Win
    if main_word == st.session_state.word:
        st.success(f"Hurrah!! {name}, you won!!! 🏆") [cite: 3]
        if st.button("Play Again"):
            st.session_state.clear()
            st.rerun()
    
    # Input Guess
    elif st.session_state.turns > 0:
        guess = st.text_input("Guess a letter:", max_chars=1).lower()
        
        if st.button("Submit Guess"):
            if guess and guess.isalpha():
                if guess in st.session_state.guessmade:
                    st.warning("You already guessed that!")
                else:
                    st.session_state.guessmade += guess
                    if guess not in st.session_state.word:
                        st.session_state.turns -= 1 [cite: 4]
                st.rerun()
            else:
                st.error("Please enter a valid character.")

        # Hangman Visuals aur Turns [cite: 5, 10, 15]
        st.info(f"Turns left: {st.session_state.turns}")
        
        # Visual Hangman drawing based on turns
        visuals = {
            8: "O",
            7: "O\n|",
            6: "O\n|\n/",
            5: "O\n|\n/ \\",
            4: "O\n\\|\n/ \\",
            3: "O\n\\|/\n/ \\",
            2: "O\n\\|/\n/ \\",
            1: "|\nO\n\\|/\n/ \\"
        }
        
        if st.session_state.turns in visuals:
            st.text(visuals[st.session_state.turns])

    # Game Over 
    else:
        st.error(f"You lose! What did you do, {name}? You killed such a nice man!!")
        st.write(f"The word was: **{st.session_state.word}**")
        if st.button("Restart Game"):
            st.session_state.clear()
            st.rerun()