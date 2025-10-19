from dotenv import load_dotenv
load_dotenv()
import os
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def get_advice(user_input, selected_item):
    if not user_input:
        return "悩みを入力してください。"

    if selected_item == "睡眠に関する悩み相談":
        system_content = "あなたは睡眠の専門家です。ユーザーの睡眠に関する悩みに対して、的確で役立つアドバイスを提供してください。"
    else:
        system_content = "あなたは栄養士です。ユーザーの食生活に関する悩みに対して、的確で役立つアドバイスを提供してください。"

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5)

    messages = [
        SystemMessage(content=system_content),
        HumanMessage(content=user_input),
    ]

    response = llm(messages)
    return response.content


st.title("健康お悩み相談アプリ")

st.write("◆このアプリは、睡眠や食生活に関する悩み相談に対して、専門家の視点からアドバイスを提供します。")
st.write("◆使用方法：睡眠または食生活に関する悩み相談のどちらかを選択の上、抱えている悩みを入力してください。")
st.divider()

selected_item = st.radio(
    "◆相談したい項目を選択してください。",
    ["睡眠に関する悩み相談", "食生活に関する悩み相談"]
)

if selected_item == "睡眠に関する悩み相談":
    user_input = st.text_input("◆睡眠に関するお悩みを入力してください。")
else:
    user_input = st.text_input("◆食生活に関するお悩みを入力してください。")

if st.button("相談する"):
    st.divider()
    result = get_advice(user_input, selected_item)
    st.write("##### 回答:")
    st.write(result)
