import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import statistics
from collections import Counter

st.title("📊 Análisis Estadístico")
st.markdown("**Samuel Izquierdo Cuervo**")

uploaded_file = st.file_uploader("Sube Excel", type=['xlsx'])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    
    if 'x' in df.columns and 'Frecuencia' in df.columns:
        datos = []
        for _, row in df.iterrows():
            try:
                datos.extend([float(row['x'])] * int(row['Frecuencia']))
            except:
                continue
        
        if datos:
            col1, col2, col3 = st.columns(3)
            col1.metric("Total", len(datos))
            col2.metric("Media", f"{statistics.mean(datos):.2f}")
            col3.metric("Mediana", f"{statistics.median(datos):.2f}")
            
            contador = Counter(datos)
            fig, ax = plt.subplots()
            ax.bar(contador.keys(), contador.values(), color='steelblue')
            st.pyplot(fig)
    else:
        st.error("Necesita columnas 'x' y 'Frecuencia'")
else:
    st.info("Sube un archivo Excel")
