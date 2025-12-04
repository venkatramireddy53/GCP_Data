#!/usr/bin/env python
# coding: utf-8

# In[1]:


from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("UpperCaseTransform").getOrCreate()
input_path = "gs://on-p_data_bucket/v555/dbo.ods_customer.csv"
df = spark.read.option("header", "true").csv(input_path)
df.show()


# In[2]:


from pyspark.sql import SparkSession
from pyspark.sql.functions import upper, col

# Create Spark session
spark = SparkSession.builder.appName("UpperCaseTransform").getOrCreate()

# Paths including folder v33
input_path = "gs://on-p_data_bucket/v555/dbo.ods_customer.csv"
output_path = "gs://on-p_data_bucket/v555/dbo.ods_customer_uppercase.csv"

# Read CSV into DataFrame
df = spark.read.option("header", "true").csv(input_path)

# Convert all string columns to uppercase
for column, dtype in df.dtypes:
    if dtype == "string":
        df = df.withColumn(column, upper(col(column)))

# Show transformed data
df.show()
# Write back to GCS as CSV with header
df.write.mode("overwrite").option("header", "true").csv(output_path)
print(f"Transformed data saved to: {output_path}")


# In[3]:


df.write.mode("overwrite").option("header", "true").csv(output_path)
print(f"Transformed data saved to: {output_path}")


# In[4]:


import os
os.getcwd()


# In[5]:


# Step A: Create the local Git repo folder if it doesn't exist
mkdir -p ~/notebooks
cd ~/notebooks

# Step B: Initialize Git if not already initialized
if [ ! -d ".git" ]; then
    git init
    git remote add origin https://github.com/venkatramireddy53/GCP_Data.git
else
    git remote set-url origin https://github.com/venkatramireddy53/GCP_Data.git
fi

# Step C: Copy all notebooks from your GCS bucket to this folder
# Replace "your-folder-in-bucket" with the path in your bucket if needed, else leave it as "."
gsutil -m cp gs://on-p_data_bucket/*.ipynb .

# Step D: Add, commit, and push all notebooks to GitHub
git add *.ipynb
git commit -m "Add all PySpark notebooks from GCS"
git push -u origin master


# In[ ]:




