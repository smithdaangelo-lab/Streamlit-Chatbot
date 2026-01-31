import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="GPT Chatbot", layout="wide")

# ---------- Sidebar ----------
st.sidebar.title("🔐 OpenAI Settings")

api_key = st.sidebar.text_input(
    "Enter your OpenAI API Key",
    type="password",
    help="Your key is used only for this session"
)

model_name = st.sidebar.selectbox(
    "Model",
    [
        "gpt-4o",
        "gpt-4.1-mini"
    ],
    help="Select an available OpenAI chat model"
)

st.sidebar.markdown("---")
st.sidebar.caption("Built with Streamlit + OpenAI")

# ---------- Main ----------
st.title("💬 Streamlit Chatbot")

if not api_key:
    st.warning("Enter your OpenAI API key in the sidebar to begin.")
    st.stop()

client = OpenAI(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, concise assistant."}
    ]

# Display chat history
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
prompt = st.chat_input("Ask something...")

if prompt:
    # Add user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant response
    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model=model_name,
                messages=st.session_state.messages,
                temperature=0.7
            )

            reply = response.choices[0].message.content
            st.markdown(reply)

            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )

        except Exception as e:
            st.error(f"API Error: {e}")
