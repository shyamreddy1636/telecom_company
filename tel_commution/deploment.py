import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load trained model (make sure you saved model.pkl earlier)
model = pickle.load(open("tele_comm_model.pkl", "rb"))

st.title("📊 Customer Churn Prediction App")

st.write("Fill in customer details to predict if they will churn (Yes/No).")

# Collect user input
gender = st.selectbox("Gender", [0, 1])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", [1, 0])
dependents = st.selectbox("Dependents", [1, 0])
tenure = st.number_input("Tenure (months)", min_value=0, max_value=100)
phone = st.selectbox("Phone Service", [1, 0])
multiple = st.selectbox("Multiple Lines", [1, 0, 2])    #yes=1, no=0, no service=2
internet = st.selectbox("Internet Service", [0, 1, 2])
online_sec = st.selectbox("Online Security", [1, 0, 2])
online_bkp = st.selectbox("Online Backup", [1, 0, 2])
device_prot = st.selectbox("Device Protection", [1, 0, 2])
tech_sup = st.selectbox("Tech Support", [1, 0, 2])
stream_tv = st.selectbox("Streaming TV", [1, 0, 2])
stream_movie = st.selectbox("Streaming Movies", [1, 0, 2])
contract = st.selectbox("Contract", [0, 1, 2])      #month to month=0 , one year=1, two years=2
paperless = st.selectbox("Paperless Billing", [1,0])
payment = st.selectbox("Payment Method", [ 0, 1, 2, 3])
#to payment method---- Electronic check=0,Mailed check=1,Bank transfer (automatic)=2,Credit card (automatic)"=3
monthly = st.number_input("Monthly Charges", min_value=0.0, max_value=500.0)
total = st.number_input("Total Charges", min_value=0.0, max_value=10000.0)

# Convert inputs into DataFrame
input_data = pd.DataFrame({
    "gender": [gender],
    "SeniorCitizen": [senior],
    "Partner": [partner],
    "Dependents": [dependents],
    "tenure": [tenure],
    "PhoneService": [phone],
    "MultipleLines": [multiple],
    "InternetService": [internet],
    "OnlineSecurity": [online_sec],
    "OnlineBackup": [online_bkp],
    "DeviceProtection": [device_prot],
    "TechSupport": [tech_sup],
    "StreamingTV": [stream_tv],
    "StreamingMovies": [stream_movie],
    "Contract": [contract],
    "PaperlessBilling": [paperless],
    "PaymentMethod": [payment],
    "MonthlyCharges": [monthly],
    "TotalCharges": [total]
})

# Predict churn
if st.button("Predict Churn"):
    prediction = model.predict(input_data)[0]
    if prediction == 1:
        st.error("⚠️ Customer is likely to Churn.")
    else:
        st.success("✅ Customer is NOT likely to Churn.")
