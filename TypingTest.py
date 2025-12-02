import time
import random
import streamlit as st

TEXTS = ["Hund Katze Fenster Haus Türe", "Vogel Schalter Bildschrim Flasche "]


def get_test_text():
    return random.choice(TEXTS)


def calculate_results(original_text, user_input, time_taken):
    total_chars = len(user_input)
    time_in_minutes = time_taken / 60.0

    if time_in_minutes < 0.01:
        wpm = 0
    else:
        wpm = (total_chars / 5) / time_in_minutes

    errors = 0
    for i in range(min(len(original_text), len(user_input))):
        if original_text[i] != user_input[i]:
            errors += 1

    errors += abs(len(original_text) - len(user_input))
    total_possible = len(original_text)
    accuracy = ((total_possible - errors) / total_possible) * 100

    if accuracy < 0:
        accuracy = 0

    return wpm, accuracy




def show_start_page():
    st.title("Tipp-Test")
    st.subheader("Dein Text zum Tippen:")
    st.info(st.session_state.text_to_type)

    if st.button("Klicke hier, um zu beginnen"):
        st.session_state.start_time = time.time()
        st.session_state.stage = "testing"
        st.rerun()


def show_testing_page():
    st.info(st.session_state.text_to_type)

    user_input = st.text_area("LOS! Tippe hier und drücke 'Fertig':", key="user_input")

    if st.button("Fertig"):
        end_time = time.time()
        time_elapsed = end_time - st.session_state.start_time

        wpm, accuracy = calculate_results(
            st.session_state.text_to_type, user_input, time_elapsed
        )

        st.session_state.wpm = wpm
        st.session_state.accuracy = accuracy
        st.session_state.time_elapsed = time_elapsed
        st.session_state.stage = "results"
        st.rerun()


def show_results_page():
    st.subheader("Deine Ergebnisse")
    st.write(f"Zeit benötigt: {st.session_state.time_elapsed:.2f} Sekunden")
    st.write(f"WPM Wörter pro Minute: {st.session_state.wpm:.0f}")
    st.write(f"Genauigkeit: {st.session_state.accuracy:.0f}%")

    if st.button("Nochmal versuchen"):
        st.session_state.stage = "start"
        st.session_state.text_to_type = get_test_text()
        st.rerun()

if "stage" not in st.session_state:
    st.session_state.stage = "start"
    st.session_state.text_to_type = get_test_text()

if st.session_state.stage == "start":
    show_start_page()
elif st.session_state.stage == "testing":
    show_testing_page()
elif st.session_state.stage == "results":
    show_results_page()
