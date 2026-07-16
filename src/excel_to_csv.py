import os
import pandas as pd

class ExcelToCsvConvert():
    
    def __init__(self, source_path, source_filename, target_path, target_filename):
        
        self.full_source_path = os.path.join(source_path,source_filename)
        self.full_target_path = os.path.join(target_path,target_filename)
        self.combined_df = None
        
    def extract_and_combine(self):
        
        print(f"Reading and Combining excel sheets")
        excel_file_obj=pd.ExcelFile(self.full_source_path)
        all_dataframe=[]
        print(f"The Excel has {len(excel_file_obj.sheet_names)} sheets ")
        for sheetname in excel_file_obj.sheet_names:
            df = pd.read_excel(self.full_source_path, sheet_name=sheetname)
            print(f"{sheetname} has {len(df)} rows")
            all_dataframe.append(df)
        
        self.combined_df = pd.concat(all_dataframe, ignore_index = True)
        print(f"Total No of Rows in the Excel File: {len(self.combined_df)}")        
            
    def load_csv(self):
        if self.combined_df is not None:
            self.combined_df.to_csv(self.full_target_path, index = False)
            print(f"The Excel file {self.full_source_path} is successfuly convert to .csv file")
        else:
            print(f"combined_df is NULL!!")
        
    def convert(self):
        
        if os.path.exists(self.full_source_path):
            print(f"Found the excel file at: {self.full_source_path}")
            self.extract_and_combine()
            self.load_csv()
            
        else:  
            print(f"{self.full_source_path} - File Not Found")


if __name__ == "__main__":
    # Now you pass the directory paths AND the filenames cleanly
    pipeline_step = ExcelToCsvConvert(
        source_path=r'.\datasets\raw',
        source_filename="online_retail_II.xlsx",
        target_path=r'.\datasets\landing',
        target_filename="online_retail_II.csv"
    )
    
    pipeline_step.convert()