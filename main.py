import akshare as ak
import pandas as pd
from datetime import datetime

print('A股分析系统启动...')
# 示例：获取数据
def fetch_data():
    df = ak.stock_zh_a_hist(symbol='000001', period='daily', start_date='20240101')
    print(df.head())

if __name__ == '__main__':
    fetch_data()
    print('分析完成！')