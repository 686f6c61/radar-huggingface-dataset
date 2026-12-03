# karry-face/ICT336_Random_Forest_Regression

## Resumen

`karry-face/ICT336_Random_Forest_Regression` es un modelo de regresion supervisada basado en `RandomForestRegressor` de scikit-learn, publicado en Hugging Face por el usuario karry-face. No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto serializado con `joblib` que predice precios de vivienda a partir de caracteristicas tabulares, entrenado sobre el dataset publico "UK House Price Prediction Dataset (2015-2024)" alojado en Kaggle.

El modelo resuelve una tarea clasica de regresion tabular en el dominio inmobiliario: estimar el precio de una vivienda en el Reino Unido a partir de variables como ubicacion, tipo de propiedad, numero de habitaciones o fecha de transaccion. Su relevancia es fundamentalmente educativa (el prefijo `ICT336` sugiere un modulo universitario) y como referencia reproducible de un pipeline de machine learning clasico con scikit-learn.

Al no ser un modelo generativo, no dispone de contexto, tokenizador, cuantizacion ni capacidades multilingues. El repositorio ocupa 0,3 GB y no registra descargas en el momento de la consulta. La licencia es CC0-1.0, lo que permite reutilizacion sin restricciones, aunque los datos de origen estan sujetos a la Open Government Licence v3.0 del HM Land Registry.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (ensemble de arboles de decision, `RandomForestRegressor` de scikit-learn) |
| Parametros totales | no disponible (no aplica; modelo no neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica; no procesa texto libre) |
| Licencia | CC0-1.0 |
| Formato de pesos | serializacion `joblib` (libreria `sklearn`) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestRegressor` de scikit-learn, un ensemble de arboles de decision entrenados con bagging y seleccion aleatoria de subconjuntos de caracteristicas en cada division. La prediccion final es el promedio de las salidas de todos los arboles del bosque. No hay retropropagacion, atencion ni embeddings: el pipeline es el clasico de `fit`/`predict` sobre un `DataFrame` tabular.

El entrenamiento se realizo sobre el dataset "UK House Price Prediction Dataset (2015-2024)" de Kaggle, derivado de los datos Price Paid del HM Land Registry (© Crown copyright, Open Government Licence v3.0). La model card no especifica el numero de estimadores, la profundidad maxima, el criterio de division, el tamano del conjunto de entrenamiento ni si hubo ajuste de hiperparametros o validacion cruzada. Tampoco se documenta el preprocesado aplicado (codificacion de variables categoricas, imputacion, escalado) ni las metricas de evaluacion obtenidas.

## Capacidades

- Regresion tabular: predice un valor continuo (precio de vivienda) a partir de un vector de caracteristicas estructuradas.
- Inferencia por lotes: al ser un modelo de scikit-learn, puede aplicarse sobre `DataFrame` completos con `predict`.
- Serializacion portable: el artefacto `joblib` puede cargarse en cualquier entorno con scikit-learn y las dependencias compatibles.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades generativas, de razonamiento, codigo, matematicas simbolicas, vision ni audio.
- Sin capacidades multilingues (no procesa lenguaje natural).
- Sin modo "thinking" ni decodificacion especulativa.

## Casos de uso

- Tasacion automatizada de vivienda (AVM): dado un conjunto de caracteristicas de una propiedad (tipo, ubicacion, habitaciones, fecha), el modelo devuelve una estimacion de precio; adecuado como linea base en herramientas de valoracion inmobiliaria.
- Analisis exploratorio de mercado: aplicar el modelo sobre lotes de registros del HM Land Registry para detectar propiedades cuyo precio observado se desvia significativamente de la prediccion, como senal de anomalia o error de registro.
- Prototipado academico: servir de referencia reproducible en asignaturas de machine learning (el prefijo `ICT336` apunta a un contexto docente) para comparar contra regresion lineal, gradient boosting o redes neuronales tabulares.
- Benchmark de pipelines tabulares: usar el artefacto como baseline fijo contra el que medir mejoras de preprocesado, ingenieria de caracteristicas o modelos alternativos (XGBoost, LightGBM, CatBoost).
- Simulacion de escenarios de precio: variando caracteristicas de entrada (numero de habitaciones, region, fecha) puede estimarse el efecto marginal aproximado sobre el precio, siempre con cautela por la naturaleza no interpretable del bosque.
- Integracion en servicios internos de valoracion: desplegado detras de una API ligera (FastAPI + `joblib.load`) para dar estimaciones rapidas en entornos con CPU, sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como RMSE, MAE, R² ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no requiere GPU (A100, H100, RTX 4090 u otras no son necesarias).
- Cabe en cualquier maquina consumer: el repositorio ocupa 0,3 GB en disco y la inferencia de un bosque de este tamano es viable en CPU domestica.
- Opciones de despliegue: `joblib.load` en Python con scikit-learn; servicio HTTP con FastAPI, Flask o similar; integracion en pipelines de datos con pandas.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del numero de arboles y de la profundidad, que no se documentan.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karry-face/ICT336_Random_Forest_Regression | Random Forest (sklearn) | no disponible | no aplica | CC0-1.0 | Hugging Face |
| XGBoost / LightGBM (baselines tabulares) | Gradient boosting | no disponible | no aplica | Apache 2.0 / MIT | Librerias ampliamente disponibles |
| Regresion lineal (baseline) | Modelo lineal | no disponible | no aplica | segun implementacion | scikit-learn |

No se dispone de datos de rendimiento del modelo para establecer una comparacion cuantitativa con alternativas. La comparacion anterior es cualitativa y se limita a la categoria (regresion tabular).

## Limitaciones y advertencias

- Sesgo geografico y temporal: entrenado exclusivamente con datos del Reino Unido (2015-2024); no es extrapolable a otros mercados sin reentrenamiento.
- Riesgo de sobreajuste y de extrapolacion: los bosques aleatorios no extrapolan fuera del rango de los datos de entrenamiento; predicciones sobre valores atipicos pueden ser poco fiables.
- Falta de documentacion: la model card no detalla hiperparametros, metricas, preprocesado ni version de scikit-learn, lo que dificulta la reproducibilidad.
- Sin interpretabilidad directa: las predicciones no son facilmente explicables; requeriria analisis de importancia de variables o SHAP.
- Licencia del modelo permisiva (CC0-1.0), pero los datos de origen estan sujetos a la Open Government Licence v3.0 y a la atribucion al HM Land Registry; verificar el cumplimiento si se redistribuyen datos derivados.
- Sin garantias de calidad para produccion: cero descargas y ausencia de validacion publica sugieren que debe tratarse como artefacto experimental o academico.
- No apto para tareas de NLP, generacion de texto, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/karry-face/ICT336_Random_Forest_Regression
- Dataset original en Kaggle: https://www.kaggle.com/datasets/swarupsudulaganti/uk-house-price-prediction-dataset-2015-to-2024
- Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- HM Land Registry Price Paid Data: https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads#using-or-publishing-our-price-paid-data
- Documentacion de scikit-learn (RandomForestRegressor): https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html
