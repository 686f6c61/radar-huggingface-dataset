# AnnGur/mic-creep-kpneumoniae

## Resumen
AnnGur/mic-creep-kpneumoniae es un repositorio de modelos XGBoost de regresion diseñados para predecir el log2 de la MIC (concentracion minima inhibitoria) de meropenem en aislados clinicos de las especies Klebsiella pneumoniae y Acinetobacter baumannii. Lo desarrollan Anna Gurina e Inna Kucherova, y se construyo para el Vivli AMR Surveillance Data Challenge 2026 con el objetivo de estudiar el fenomeno de MIC creep, el aumento gradual de los valores de MIC antes de que aparezca resistencia franca a los carbapenemicos.

El repositorio incluye modelos por especie, tanto un modelo principal de prediccion de log2 MIC como un modelo cuantil 0.90, entrenados con datos ATLAS de Pfizer (2008-2022, 66 paises) mas datos suplementarios de SIDERO-WT/Venatorx para K. pneumoniae. No es un modelo neuronal: son regresores de arboles con boosting, por lo que la longitud de contexto, los parametros y las capacidades linguisticas no aplican en el sentido habitual.

Su relevancia radica en que aborda un problema de salud publica con un enfoque tabular explicito (year, country, paciente, muestra y genes de carbapenemasa) y una validacion temporal estricta train 2008-2018 / test 2019-2022, lo que permite evaluar tendencias de resistencia en vez de solo clasificaciones puntuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (regresores de arboles con boosting), dos modelos por especie: principal y cuantil 0.90 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible (serializado en pickle mediante joblib) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pickle (.pkl) para modelos; JSON para el orden de columnas (`feature_names_<species>.json`) |

## Arquitectura y entrenamiento
Los modelos son regresores XGBoost que predicen log2 MIC de meropenem a partir de caracteristicas del aislado y del contexto epidemiologico: year, country, paciente, tipo de muestra y flags de genes de carbapenemasa. El repositorio tambien incluye versiones cuantil 0.90 para estimar un valor conservador (percentil alto) de la MIC. La ingenieria de caracteristicas (country lag rate, terminos gene-by-year, prevalencia proyectada de genes) se implementa en `src/api/main.py` del repositorio de GitHub.

El entrenamiento usa datos ATLAS (Pfizer) del Vivli AMR Register para meropenem, 2008-2022, 66 paises. Para K. pneumoniae se usan 84.016 aislados ATLAS mas 7.094 suplementarios de SIDERO-WT/Venatorx (2014-2018); para A. baumannii, 34.365 aislados exclusivamente ATLAS. La particion es temporal (train 2008-2018, test 2019-2022) sin mezcla aleatoria. Las MIC censuradas se imputan (`<=0.06` como 0.03 mg/L, `>32` como 32 mg/L) y se aplica transformacion log2. A los aislados resistentes (MIC >= 8 mg/L) se les asigna un peso 3x durante el entrenamiento, lo que prioriza la precision en el grupo clinicamente relevante a costa del error global.

## Capacidades
- Prediccion de log2 MIC de meropenem para aislados de K. pneumoniae y A. baumannii a partir de variables tabulares.
- Prediccion cuantil 0.90, util para estimar un escenario conservador de MIC.
- Modelado de tendencias temporales de resistencia (MIC creep) combinando ano, pais y genes de carbapenemasa.
- Integracion en pipelines tabulares mediante joblib y pandas, con orden de columnas controlado por JSON.
- No dispone de capacidad de generacion de texto, razonamiento simbolico, codigo, vision, tool calling ni agentes.
- Sin soporte multilingue: no es un modelo de lenguaje.

## Casos de uso
- Vigilancia epidemiologica de resistencia a meropenem: el modelo permite estimar la MIC esperada por pais y ano a partir de variables contextuales, util para comparar tendencias entre regiones en estudios de AMR.
- Estudios de MIC creep: al predecir log2 MIC con particiones temporales, se puede cuantificar el desplazamiento gradual de la MIC a lo largo del tiempo antes de que se detecte resistencia franca.
- Analisis de impacto de genes de carbapenemasa: los flags de genes, cruzados con variables de ano y pais, permiten explorar asociaciones entre mecanismos enzimaticos y niveles de MIC.
- Priorizacion de paneles de vigilancia: los modelos cuantil 0.90 ofrecen un escenario de percentil alto para identificar paises o anos donde conviene reforzar la monitorizacion.
- Educacion y reproducibilidad metodologica: el repositorio sirve como ejemplo de particion temporal estricta y ponderacion de clases en problemas tabulares de AMR.
- Investigacion en salud publica: analisis agregados por region y ano para informes que no requieren prediccion individual.

## Benchmarks y rendimiento

Resultados publicados en la model card (test 2019-2022, unidades log2):

| Especie | RMSE todos los aislados | RMSE aislados resistentes (MIC >= 8 mg/L) |
|---|---|---|
| K. pneumoniae | 2,22 | 2,17 |
| A. baumannii | 2,68 | 0,99 |

El RMSE global esta dominado por la gran proporcion de aislados en el suelo de censura (75-90%). La ponderacion 3x de aislados resistentes prioriza la precision en resistencia sobre la precision global.

## Requisitos de hardware
- No requiere GPU: modelos XGBoost tabulares, con inferencia sobre filas en CPU.
- Tamaño del repositorio: 0,0 GB, practicamente despreciable.
- Memoria RAM suficiente para cargar el regresor con joblib y un DataFrame tabular pequeno; no se han publicado requisitos especificos.
- Opciones de despliegue: Python con joblib y pandas; la model card advierte de cargar los pickles solo desde este repositorio y usar las versiones del `requirements.txt` del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han publicado en la informacion disponible modelos comparables de prediccion de MIC con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Herramienta de nivel poblacional: predice tendencias de MIC y prevalencia de resistencia, no la MIC de un aislado individual de un paciente concreto; no debe usarse para decisiones clinicas.
- Los valores de MIC estan capados al limite del panel (32 mg/L), por lo que la MIC90 verdadera posterior a 2018 esta subestimada.
- La caracteristica mas influyente es la tasa de resistencia del ano anterior en el pais, de modo que parte de la senal refleja persistencia local y no biologia del aislado.
- Las carbapenemasas NDM estan subrepresentadas en los anos de entrenamiento, por lo que el modelo puede ser menos sensible a resistencia mediada por NDM.
- En A. baumannii la MIC es bimodal: la prevalencia de resistencia es una salida mas fiable que la regresion de MIC.
- Los rankings SHAP no han sido validados aun por un experto de dominio.
- El muestreo de ATLAS no es uniforme entre paises y anos, por lo que los resultados pueden no generalizar a entornos pobremente representados.
- Los datos a nivel de aislado no se incluyen y no pueden redistribuirse bajo el acuerdo de uso de datos de Vivli.
- Los archivos pickle se cargan con joblib: solo deben cargarse desde este repositorio y con las versiones de librerias del `requirements.txt`.
- Los modelos cuantiles y principales son especificos de especie; asegurar el uso del archivo corresponde a la especie objetivo.

## Enlaces
- Hugging Face: https://huggingface.co/AnnGur/mic-creep-kpneumoniae
- Repositorio de codigo, metodologia y dashboard: https://github.com/AnnGur/mic-creep-predict
- Cita Zenodo (v1.0.0): https://doi.org/10.5281/zenodo.25633263
- Cita Zenodo (todas las versiones): https://doi.org/10.5281/zenodo.25633262
- Vivli AMR Surveillance Data Challenge 2026 (mencionado en la model card; sin URL en la informacion proporcionada)
