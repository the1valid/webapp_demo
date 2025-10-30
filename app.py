import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CSV 数据可视化工具")

uploaded_file = st.file_uploader("请选择一个CSV文件", type=['csv'])
if uploaded_file is not None:
    # 读取数据
    df = pd.read_csv(uploaded_file)
    st.write("### 数据预览", df.head())
    
    # 基本统计
    st.write("### 描述性统计")
    st.write(df.describe())
    
    # 字段选择
    numeric_columns = df.select_dtypes(include=['float64', 'int64']).columns
    if len(numeric_columns) > 0:
        st.write("### 绘制图表")
        col = st.selectbox("请选择要绘图的数值列", numeric_columns)
        chart_type = st.selectbox("请选择图表类型", ["直方图", "折线图"])
        
        fig, ax = plt.subplots()
        if chart_type == "直方图":
            df[col].hist(ax=ax, bins=20)
            ax.set_ylabel("计数")
        else:
            df[col].plot(ax=ax)
            ax.set_ylabel(col)
        ax.set_xlabel(col)
        st.pyplot(fig)
    else:
        st.warning("该CSV文件没有可用的数值型数据列。")