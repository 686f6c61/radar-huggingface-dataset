# iaac-maai/2627-t1-aim1-g07-king-county-house-price-regressor

## Resumen

El modelo `2627-t1-aim1-g07-king-county-house-price-regressor` es un pipeline de scikit-learn para regresión tabular que estima el precio de venta en dólares de viviendas residenciales en el condado de King, Washington (área de Seattle). Lo desarrolla el grupo 7 del curso AI Methods I del máster IAAC MaAI (2026/27), con autoría de Ugochinyere Megwa, Sneha Sachin Shenoy y Álvaro Miñé, y se publica bajo licencia MIT.

El problema que resuelve es acotado pero práctico: dada una hoja de venta con 18 características de una vivienda (superficie habitable, tamaño de la parcela, habitaciones, plantas, calidad de construcción, estado, vistas, frente al agua, año de construcción, reforma, código postal, latitud y longitud, y tamaño de las casas vecinas), devuelve una estimación rápida del precio para que un agente inmobiliario o un pequeño inversor la compare con el precio de salida. Está pensado como apoyo a una decisión humana, no como tasación profesional.

Técnicamente no es un modelo de lenguaje ni una red neuronal: es un `HistGradientBoostingRegressor` envuelto en un `TransformedTargetRegressor` que entrena sobre log(precio) y revierte con la exponencial. Se ajustó sobre unas 17.000 ventas de mayo de 2014 a mayo de 2015 y se distribuye como un único fichero `model.joblib` de 1,1 MB que incluye el preprocesamiento completo. Su relevancia es la de un artefacto docente reproducible y de código abierto, no la de un sistema de producción a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `ColumnTransformer` de preprocesamiento + `HistGradientBoostingRegressor` dentro de `TransformedTargetRegressor` (log/exp) |
| Parametros totales | no disponible (modelo de árboles, sin recuento de parámetros en el sentido de redes neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 18 columnas) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas; el artefacto es un `joblib` de 1,1 MB) |
| Idiomas soportados | no disponible (la salida es un valor numérico; los códigos postales se tratan como texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline completo serializado con joblib) |

## Arquitectura y entrenamiento

El modelo es un gradiente boosting sobre histogramas (`HistGradientBoostingRegressor`) con `learning_rate=0.05`, `max_iter=800`, `max_leaf_nodes=31`, parada temprana automática (activa por encima de 10.000 filas) y `random_state=42`. El preprocesamiento se organiza en un `ColumnTransformer`: las variables numéricas pasan por imputación por mediana y `StandardScaler`; las ordinales (`grade`, `condition`, `view`) por imputación por moda, `OrdinalEncoder` con orden explícito y escalado; la nominal `zipcode` por imputación por moda y `OneHotEncoder(handle_unknown="ignore")`; y los indicadores binarios (`waterfront`, `renovated`) se pasan tal cual. El objetivo se transforma con logaritmo y se invierte con exponencial mediante `TransformedTargetRegressor`.

El entrenamiento se realizó sobre aproximadamente 17.000 ventas de viviendas del condado de King entre mayo de 2014 y mayo de 2015. Se eliminaron deliberadamente `id`, `date`, `sqft_above` (derivada exacta de `sqft_living − sqft_basement`), `yr_renovated` (sustituida por el binario `renovated`) y cualquier variable calculada a partir del precio para evitar fuga de información. Se añadieron dos variables de ingeniería: `size_vs_neighbours` (cociente entre superficie habitable propia y media de las 15 casas más cercanas) y `renovated`. No se documenta uso de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de regresión tabular.

## Capacidades

- Regresión tabular sobre 18 variables de una hoja de venta inmobiliaria, devolviendo un precio estimado en dólares de 2014-2015.
- Manejo de valores ausentes en todas las columnas de entrada mediante imputación (mediana o moda según el tipo).
- Codificación ordinal explícita de `grade` (1-13), `condition` (1-5) y `view` (0-4), respetando el orden semántico de las escalas del tasador del condado.
- Codificación one-hot de `zipcode` con tolerancia a códigos postales no vistos durante el entrenamiento (`handle_unknown="ignore"`).
- Predicción sobre lotes: `model.predict(X)` devuelve un valor por fila de un `pandas.DataFrame`.
- Reversión automática de la escala logarítmica a dólares mediante `TransformedTargetRegressor`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un regresor numérico puro.

## Casos de uso

- Comparación rápida con el precio de salida: un agente introduce los datos de la hoja de venta y contrasta la estimación con el precio anunciado para detectar desviaciones antes de preparar una visita.
- Valoración relativa entre dos opciones: comparar una vivienda tal cual con la misma vivienda tras una reforma simulada (cambiando `renovated`, `condition` o `grade`) para estimar el retorno de la mejora.
- Priorización de cartera para pequeños inversores: puntuar un lote de inmuebles candidatos y ordenarlos por precio estimado para decidir cuáles merecen un análisis presencial más profundo.
- Material docente en cursos de machine learning: sirve como ejemplo completo y reproducible de pipeline con `ColumnTransformer`, codificación ordinal, transformación logarítmica del objetivo y parada temprana.
- Prototipado de APIs de tasación: al ser un `joblib` de 1,1 MB y cargarse con scikit-learn, se puede envolver en un servicio FastAPI o Flask con latencia de milisegundos para demos internas.
- Análisis exploratorio de sensibilidad: variar `sqft_living`, `grade` o `size_vs_neighbours` manteniendo el resto fijo para entender qué factores mueven más la estimación en el mercado de King County.
- Verificación de coherencia en bases de datos inmobiliarias: detectar registros cuyo precio declarado se aleja mucho de la predicción y que podrían contener errores de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara métricas objetivo (MAE, RMSE, R2, MAPE) en las etiquetas, pero no incluye valores numéricos de rendimiento en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente para un `HistGradientBoostingRegressor` de 800 iteraciones y 31 hojas.
- Cabe en cualquier equipo de consumo: el artefacto `model.joblib` ocupa 1,1 MB y el conjunto de árboles es de tamaño reducido.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3.11 con scikit-learn 1.9.1, pandas 3.0.5, numpy 2.5.3 y joblib 1.6.0; envoltorio en FastAPI, Flask o un script de línea de comandos. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por la naturaleza del algoritmo se espera latencia de milisegundos por fila en CPU, pero no se ha publicado una medición.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| King County house price regressor (este modelo) | HistGradientBoosting + pipeline sklearn | 18 variables tabulares | MIT | Hugging Face, repo GitHub |
| Regresión lineal o Ridge sobre el mismo dataset | Modelo lineal | Variables tabulares equivalentes | no disponible | Implementable con scikit-learn |
| XGBoost o LightGBM sobre el mismo dataset | Gradient boosting alternativo | Variables tabulares equivalentes | no disponible | Implementable con sus librerías |
| Random Forest sobre el mismo dataset | Ensemble de árboles | Variables tabulares equivalentes | no disponible | Implementable con scikit-learn |

No se dispone de comparativas publicadas con métricas frente a estos modelos alternativos en la información proporcionada. La comparación relevante es metodológica: frente a una regresión lineal, el boosting sobre histogramas captura no linealidades e interacciones; frente a XGBoost o LightGBM, la elección de `HistGradientBoostingRegressor` evita dependencias externas y simplifica el pipeline serializado.

## Limitaciones y advertencias

- Ámbito geográfico restringido al condado de King (EE. UU.): precios, códigos postales y la escala `grade` no son transferibles a otras regiones o países.
- Desfase temporal: los datos cubren mayo de 2014 a mayo de 2015, por lo que las predicciones no reflejan precios actuales; deben usarse para comparaciones relativas, no como valor de mercado vigente.
- Tipos de inmueble no cubiertos: apartamentos, locales comerciales y suelo vacío no están en los datos y quedan fuera de alcance.
- Viviendas de lujo y frente al agua: hay pocos ejemplos en el conjunto de entrenamiento y las predicciones por encima de aproximadamente 1 millón de dólares o para inmuebles waterfront son sistemáticamente bajas; deben tratarse como cota inferior.
- Riesgo de reproducir sesgos históricos: el modelo aprende los precios pasados del mercado, incluidas las diferencias históricas entre barrios, por lo que no debe usarse para decisiones que afecten a personas (concesión de préstamos, seguros, evaluación fiscal).
- No sustituye una tasación profesional: la model card lo declara explícitamente como apoyo a una decisión humana.
- Dependencia estricta de nombres y orden de columnas: la entrada debe ser un `pandas.DataFrame` con las 18 columnas exactas; un cambio de nombre o de tipo provoca errores o predicciones incorrectas.
- Dependencia de versiones: el `joblib` se guardó con scikit-learn 1.9.1, pandas 3.0.5, numpy 2.5.3 y joblib 1.6.0; cargarlo con versiones incompatibles puede fallar o alterar resultados.
- Sin datos publicados de rendimiento: no hay métricas numéricas en la model card, lo que impide cuantificar el error esperado antes de desplegarlo.
- Sin información sobre sesgos demográficos más allá de la advertencia sobre diferencias históricas entre vecindarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g07-king-county-house-price-regressor
- Repositorio GitHub del pipeline completo: https://github.com/iaac-maai/group7_day2_assignment
