import streamlit as st
import google.generativeai as genai

st.title("📚 BookMind AI")
st.write("Yapay zeka destekli kitap öneri asistanı.")

api_key = st.text_input("Gemini API Anahtarınızı girin:", type="password")

if api_key:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-1.5-flash')
        user_input = st.text_input("Nasıl bir kitap arıyorsun?")
        
        if st.button("Öneri Al"):
            with st.spinner("Öneriler hazırlanıyor..."):
                prompt = f"Sen profesyonel bir kitap asistanısın. Şu isteğe göre 3 kitap öner ve gerekçelerini yaz: {user_input}"
                response = model.generate_content(prompt)
                st.write(response.text)
    except Exception as e:
        st.error(f"Bir hata oluştu: {e}")
