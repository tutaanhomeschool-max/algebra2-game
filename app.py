import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Algebra 2 Game", layout="centered")

st.title("🎮 Algebra 2 – Function Worlds")

st.header("World 1: Transformations of Functions")

a = st.slider("Stretch / Flip (a)", -3.0, 3.0, 1.0)
h = st.slider("Horizontal Shift (h)", -5.0, 5.0, 0.0)
k = st.slider("Vertical Shift (k)", -5.0, 5.0, 0.0)

x = np.linspace(-10, 10, 400)
y = a * (x - h)**2 + k

fig, ax = plt.subplots()
ax.plot(x, y)
ax.axhline(0)
ax.axvline(0)
ax.set_title("y = a(x − h)² + k")

st.pyplot(fig)

st.subheader("🎯 Challenge")
if abs(h - 2) < 0.3 and abs(k + 3) < 0.3:
    st.success("✅ Level Complete!")
else:
    st.info("Move the sliders to hit the target.")
