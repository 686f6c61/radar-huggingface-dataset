# Jacelin-MNc/amazon-sale-report-regression

## Resumen

`Jacelin-MNc/amazon-sale-report-regression` es un modelo de regresion tabular publicado en Hugging Face que predice el importe de transaccion (`Amount`) de pedidos del dataset publico Amazon Sale Report. No es un modelo de lenguaje: es un artefacto de scikit-learn serializado con joblib que implementa una regresion lineal con `fit_intercept=False` sobre 40 caracteristicas tras un preprocesado con One-Hot Encoding. Lo desarrolla Jacelin (matricula 2025121091) como proyecto de la asignatura MN1135 Business Data Science, del programa de Sistemas de Informacion de la Universitas Universal, en el semestre 2026/2027.

El modelo resuelve un problema acotado de regresion supervisada: estimar el valor monetario de un pedido a partir de variables operativas como cantidad, codigo postal de envio, fecha (ano, mes, dia), estado del pedido, nivel de servicio, categoria de producto, talla, estado del courier e indicador B2B. Su relevancia es limitada y de caracter academico: cuenta con 0 descargas y 0 likes en el momento de la consulta, y su rendimiento es modesto (R2 de 0,4622 en test), lo que lo situa como una linea base mas que como un componente listo para produccion.

Al tratarse de un modelo tabular clasico, no dispone de arquitectura transformer, ventana de contexto, capacidades multilingues ni pesos en formato safetensors o GGUF. Toda la informacion disponible proviene de su model card y del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (scikit-learn) con `fit_intercept=False` |
| Parametros totales | no disponible (40 coeficientes de entrada mas termino independiente; el numero exacto no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no procede; artefacto joblib de precision nativa) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_regresi.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion lineal multiple implementada con scikit-learn, serializada mediante joblib. La entrada consta de 40 caracteristicas: 6 numericas (`index`, `Qty`, `ship-postal-code`, `Year`, `Month`, `Day`) y 34 binarias derivadas de One-Hot Encoding sobre variables categoricas (estado del pedido, `Fulfilment`, `ship-service-level`, `Category`, `Size`, `Courier Status`, `B2B` y `fulfilled-by`). El target es la columna `Amount` del dataset Amazon Sale Report, publicado en Kaggle por The Devastator.

No se documenta el numero de filas de entrenamiento, la particion train/test, el proceso de seleccion de hiperparametros ni si hubo regularizacion, validacion cruzada o busqueda sistematica. La model card indica unicamente que la regresion lineal con `fit_intercept=False` fue el mejor modelo entre los evaluados, sin detallar los candidatos comparados. No hay innovaciones tecnicas destacables: se trata de un ajuste por minimos cuadrados ordinarios sobre caracteristicas codificadas de forma one-hot.

## Capacidades

- Prediccion de regresion escalar: estima el importe (`Amount`) de un pedido a partir de 40 caracteristicas tabulares preprocesadas.
- Integracion con pipelines de scikit-learn y pandas: el artefacto se carga con `joblib.load` y se aplica con `model.predict`.
- Alineacion de esquema: el repositorio incluye `feature_names.joblib`, que permite reindexar datos nuevos con `reindex(columns=features, fill_value=0)` para garantizar consistencia de columnas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo thinking ni capacidades especiales de inferencia.

## Casos de uso

- Estimacion de importe en pedidos historicos: dado un registro con cantidad, categoria, talla y estado del pedido, el modelo devuelve una prediccion de `Amount` util para reconstruir valores faltantes en el dataset Amazon Sale Report.
- Analisis exploratorio academico: sirve como linea base de regresion en practicas docentes para comparar con modelos mas complejos (arboles, gradient boosting) sobre el mismo conjunto de caracteristicas.
- Deteccion de anomalias en facturacion: comparando el importe real con el predicho, se pueden marcar pedidos cuyo residuo supere varios multiples del RMSE (206,18), como senal para revision manual.
- Simulacion de escenarios de precios: variando `Qty`, `Category` o `Size` en un registro sintetico, se puede observar la sensibilidad del importe estimado, util en ejercicios de analisis de sensibilidad.
- Prototipado rapido de un endpoint de scoring: al ser un artefacto joblib ligero, se puede envolver en una funcion de AWS Lambda o un servicio FastAPI para demos internas de prediccion tabular.
- Benchmarking de preprocesado: sirve para evaluar el impacto del One-Hot Encoding y de la seleccion de caracteristicas frente a codificaciones alternativas (target encoding, embeddings categoricos) en un problema de regresion con 40 dimensiones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---:|
| MAE | 147,1808 |
| MSE | 42.510,6067 |
| RMSE | 206,181 |
| R2 | 0,4622 |

No se han publicado resultados comparativos con otros modelos (Random Forest, XGBoost, LightGBM) en la informacion disponible, por lo que no es posible contextualizar estos valores frente a alternativas.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es un artefacto joblib de pocos kilobytes (el repositorio ocupa 0,0 GB) y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos serverless con memoria minima.
- Opciones de despliegue: scripts de Python con scikit-learn y joblib, notebooks de Jupyter, servicios FastAPI o Flask, funciones serverless (AWS Lambda, Google Cloud Functions) y contenedores Docker ligeros.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (una multiplicacion matricial de 40 dimensiones por registro) se espera una latencia de microsegundos a milisegundos por prediccion en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R2 en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jacelin-MNc/amazon-sale-report-regression | Regresion lineal (scikit-learn) | 40 caracteristicas | no aplica | 0,4622 | MIT | Hugging Face |
| Alternativas de gradient boosting (XGBoost, LightGBM) sobre el mismo dataset | Ensemble de arboles | no disponible | no aplica | no disponible | segun implementacion | no disponible en este repositorio |
| Random Forest Regressor sobre el mismo dataset | Ensemble de arboles | no disponible | no aplica | no disponible | segun implementacion | no disponible en este repositorio |

No se dispone de resultados publicados de modelos comparables sobre el mismo dataset en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo se entreno exclusivamente con el dataset Amazon Sale Report, por lo que sus predicciones no son extrapolables a otros dominios ni a condiciones de negocio distintas.
- El R2 de 0,4622 indica que solo explica el 46,22 % de la varianza del importe en test; el 53,78 % restante queda sin capturar.
- El RMSE de 206,181 implica un error tipico elevado en terminos absolutos, lo que limita su uso en decisiones economicas sensibles.
- La regresion lineal no captura relaciones no lineales ni interacciones entre caracteristicas (por ejemplo, efectos combinados de categoria y talla).
- No se ha validado sobre datos de transacciones recientes; la model card recomienda reevaluar periodicamente.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento (extrapolacion lineal).
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset de comercio electronico indio, podria reflejar sesgos de ese mercado (categorias, tallas y estados de envio especificos).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantia; no obstante, el caracter academico del proyecto desaconseja su uso en produccion sin validacion adicional.
- No se documenta el esquema exacto de preprocesado mas alla de la lista de 40 columnas, por lo que replicar el pipeline requiere reconstruir el One-Hot Encoding a partir de la model card.
- El ejemplo de la model card usa `USERNAME/NAMA-REPOSITORY` como `repo_id`, un marcador de plantilla que debe sustituirse por `Jacelin-MNc/amazon-sale-report-regression`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacelin-MNc/amazon-sale-report-regression
- Dataset Amazon Sale Report en Kaggle: https://www.kaggle.com/datasets/thedevastator/unlock-profits-with-e-commerce-sales-data
- Documentacion de scikit-learn (LinearRegression): https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de huggingface_hub (`hf_hub_download`): https://huggingface.co/docs/huggingface_hub/guides/download
