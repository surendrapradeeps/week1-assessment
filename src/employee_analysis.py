#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis

# In[7]:


import pandas as pd

# Load employee dataset
df = pd.read_csv("../data/employees.csv")

print("Total employees:", len(df))


# ## Employee Analysis

# In[8]:


print("Average Salary:", df["salary"].mean())
print("Maximum Salary:", df["salary"].max())
print("Minimum Salary:", df["salary"].min())


# ## Execution Time

# In[9]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')

