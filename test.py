import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('Superstore.csv',encoding='latin1')
print(df.head())
print(df.info())
print(df.columns)
print(df)

df['Order Date']=pd.to_datetime(df['Order Date'])
df['Ship Date']=pd.to_datetime(df['Ship Date'])
df['Year']=df['Order Date'].dt.year
df['Month']=df['Order Date'].dt.month
df['Day']=df['Order Date'].dt.day

df['Profit_Margin']=df['Profit']/df['Sales']
df['Order Date']=pd.to_datetime(df['Order Date'])
df['Year']=df['Order Date'].dt.year
sales_by_year=df.groupby('Year')['Sales'].sum().reset_index()
plt.figure(figsize=(8,5))
plt.plot(sales_by_year['Year'],sales_by_year['Sales'],marker='o')
plt.title('Total sales by year')
plt.xlabel('Year')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

a=df.groupby('Region')['Sales'].sum().reset_index()
print(a)
x=np.array(a['Region'])
y=np.array(a['Sales'])
plt.bar(x,y)
plt.title('Sales by region')
plt.xlabel('Sales')
plt.ylabel('Region')
plt.show()

product_profit=df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(10)
print(product_profit)
plt.figure(figsize=(10,6))
product_profit.plot(kind='bar')
plt.title('top 10 products by total profit')
plt.xlabel('Product Name')
plt.ylabel('Profit')
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.show()

df['Order Date']=pd.to_datetime(df['Order Date'])
monthly_sales=df.set_index('Order Date').resample('M')['Sales'].sum()
print(monthly_sales)
plt.figure(figsize=(10,6))
plt.plot(monthly_sales.index,monthly_sales.values)
plt.title('Monthly sales trend')
plt.xlabel('Order Month')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

numeric_cols=['Sales','Profit','Quantity','Discount']
corr=df[numeric_cols].corr()
print(corr,'corr')
plt.figure(figsize=(6,5))
plt.matshow(corr,fignum=1)
plt.xticks(range(len(numeric_cols)),numeric_cols,rotation=45)
plt.yticks(range(len(numeric_cols)),numeric_cols)
for (i,j), val in np.ndenumerate(corr):
    plt.text(j,i,f"{val:2f}",ha='center',va='center',color='white'if abs(val)>0.5 else 'black')
plt.title('correlation matrix',pad=10)
plt.show()
segment_profit=df.groupby('Segment')['Profit'].sum()
plt.figure(figsize=(6,4))
segment_profit.plot(kind='barh',color='pink')
plt.xticks(rotation=45)
plt.title('profit by customer segment')
plt.xlabel('segment')
plt.ylabel('profit')
plt.show()

df['Order Date']=pd.to_datetime(df['Order Date'])
monthly_sales=df.set_index('Order Date').resample('ME')['Sales'].sum()
print(monthly_sales)
monthly=monthly_sales.reset_index()
monthly['Date_ordinal']=monthly['Order Date'].map(pd.Timestamp.toordinal)
print(monthly)
x=monthly['Date_ordinal'].values
print(x)
y=monthly['Sales'].values
print(y)
m,c=np.polyfit(x,y,1)
print(m,c,'mc')
future_ord=np.array([pd.Timestamp.toordinal(monthly['Order Date'].max()+pd.DateOffset(months=i))for i in range(1,13)])
print(future_ord,'future ord')
future_sales=m*future_ord+c
print(future_sales,'future sales')

plt.figure(figsize=(10,6))
plt.plot(monthly['Order Date'],y,label='Historical sales')
plt.plot([pd.Timestamp.fromordinal(int(x))for x in future_ord],future_sales,label="Forecast (Next 12 months)",linestyle="--")
print([pd.Timestamp.fromordinal(int(x))for x in future_ord])
plt.legend()
plt.title('Sales Forecast(Linear)')
plt.xlabel('Date')
plt.ylabel('Sales')




