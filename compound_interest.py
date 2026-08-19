# import streamlit library
import streamlit as st
# import pandas library
import pandas as pd

st.title("Compound Interest Calculator") # The title

# User inputs
principal = st.number_input("Principal Amount ($)", min_value=0.0, value=1000.0)
annual_interest_rate = st.number_input("Annual Interest Rate (%)", min_value=0.0, value=12.0)
time = st.number_input("Time Period (Years)", min_value=0.0, max_value=100.0, value=10.0)
compounding_frequency = st.selectbox("Compounding Frequency", ["Annually (1)","Semi-Annually (2)","Quarterly (4)","Monthly (12)","Daily (365)", "Other"])

air = annual_interest_rate / 100  # Converting interest rate to decimal

# Selecting the compounding frequency by user selection
if compounding_frequency == "Annually (1)":
                                n = 1
elif compounding_frequency == "Semi-Annually (2)":
                                n = 2
elif compounding_frequency == "Quarterly (4)":
                                n = 4
elif compounding_frequency == "Monthly (12)":   
                                n = 12                           
elif compounding_frequency == "Daily (365)":
                                n = 365         
else:
                            n = st.number_input("Custom Frequency (Times per year)",value=1.0)  
                            if n <= 0:  # To prevent division by zero error
                                    st.error("Compounding Frequency must be greater than zero")
                                    st.stop()

final_amount = round(principal*((1+(air/n))**(n*time)), 2)   # Calculate the final amount                                 
if st.button("Calculate"):        #  Calculate button                                       
                st.metric(label = "Final Value", value = final_amount) # Display the calculated amount
                total_interest = round((final_amount - principal), 2) # Calculating total interest

                # Summary table
                st.subheader("Summary") # Title for the table
                col1, col2, col3 = st.columns(3) 
                col1.metric("Principal Amount", principal)
                col2.metric("Total Interest", total_interest)
                col3.metric("Total Final Value", final_amount)
if st.button("View the Graph"):   # The button to display the graph        
                months_list = list(range(int(time*12)+1))
                data = []
                for m in months_list:
                        y = round(m/12.0,2)
                        amount = principal * ((1+(air/n)) ** (n * y))
                        data.append({"Year" : y, "Total Amount" : round(amount, 2)})
                df=pd.DataFrame(data)  # Convert data list to a pandas DataFrame
                st.subheader("Growth over Time")   # Title for the graph
                st.area_chart(df.set_index("Year"), x_label="Time (Years)", y_label="Total Amount ($)")  # The area chart  
