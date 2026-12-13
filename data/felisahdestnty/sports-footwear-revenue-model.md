# felisahdestnty/sports-footwear-revenue-model

## Resumen

El modelo `felisahdestnty/sports-footwear-revenue-model` es un regresor tabular basado en `RandomForestRegressor` de scikit-learn, publicado por el usuario felisahdestnty en Hugging Face. Su objetivo es predecir la columna `revenue_usd` (ingreso bruto en dolares) a partir de transacciones de venta de calzado deportivo, empleando un conjunto de datos sintetico o de curso denominado "Global Sports Footwear Sales (2018-2026)" con 30.000 filas y 24 caracteristicas de entrada que, tras aplicar One-Hot Encoding, se convierten en 27 columnas.

No se trata de un modelo de lenguaje ni de una red neuronal: es un artefacto de machine learning clasico empaquetado en formato `joblib`, con un `StandardScaler` ajustado y metadatos auxiliares. Su relevancia es limitada fuera del contexto academico en el que fue creado (asignatura MN1135 Business Data Science, Universidad Universal, semestre 2026/2027), y su utilidad practica esta condicionada por una fuga de informacion evidente en el diseno experimental.

La licencia MIT permite reutilizacion y modificacion, pero las metricas reportadas (R² = 1.0000) deben interpretarse con cautela: el propio autor reconoce que el modelo recibe como entrada `units_sold` y `final_price_usd`, variables que en un escenario real de prediccion de ingresos no estarian disponibles antes de la transaccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestRegressor (scikit-learn 1.6.1) |
| Parametros totales | no disponible (numero de arboles y profundidad no documentados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (no es un modelo neuronal; serializacion joblib) |
| Idiomas soportados | no disponible (no procesa texto; features categoricas en el dataset) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_churn.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de arboles de decision del tipo Random Forest, implementado con `RandomForestRegressor` de scikit-learn 1.6.1. No hay informacion publica sobre el numero de estimadores, la profundidad maxima, el criterio de division ni los hiperparametros empleados en el ajuste; la model card solo indica que se trata del "modelo resultante del tuning". El pipeline incluye un `StandardScaler` ajustado sobre las cuatro variables numericas (`discount_percent`, `final_price_usd`, `units_sold`, `customer_rating`) y un One-Hot Encoding aplicado a las seis variables categoricas (`brand`, `category`, `gender`, `payment_method`, `sales_channel`, `customer_income_level`), dando lugar a 27 columnas finales.

El conjunto de entrenamiento consta de 30.000 filas y la evaluacion se realizo sobre un 20% reservado (6.000 filas). No se documenta el proceso de particion (semilla, estratificacion), ni si hubo validacion cruzada, ni el origen exacto del dataset (no se enlaza a Kaggle ni a ninguna fuente). Tampoco se describe ningun tipo de regularizacion, calibracion ni analisis de importancia de caracteristicas. La unica innovacion tecnica mencionada es el uso de un `StandardScaler` persistido junto al modelo para garantizar coherencia en inferencia.

## Capacidades

- Prediccion de una unica variable continua: `revenue_usd` en dolares estadounidenses.
- Entrada tabular con 27 columnas tras encoding (4 numericas escaladas + 23 derivadas de One-Hot Encoding).
- Inferencia por lotes mediante `model.predict(X)` sobre un `DataFrame` o matriz NumPy.
- Serializacion portable via `joblib` y descarga desde Hugging Face Hub con `hf_hub_download`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision, audio ni modalidades distintas de la tabular.
- No soporta capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo "thinking" ni de ninguna variante de razonamiento explicito.
- No proporciona intervalos de confianza ni incertidumbre calibrada de forma nativa (aunque un Random Forest podria exponer la varianza entre arboles, no se documenta).

## Casos de uso

- Analisis retrospectivo de ventas: dado un registro historico de transacciones con `units_sold` y `final_price_usd` ya conocidos, el modelo reproduce el ingreso bruto asociado. Util para auditar calculos o para reconstruir ingresos en datasets incompletos.
- Docencia y prototipado de pipelines tabulares: sirve como ejemplo reproducible de un flujo scikit-learn completo (encoding, escalado, entrenamiento, serializacion y publicacion en Hugging Face Hub) para asignaturas de ciencia de datos.
- Pruebas de integracion de Hugging Face Hub en entornos de datos: el patron `hf_hub_download` + `joblib.load` es util para validar la infraestructura de descarga y cache de artefactos no neuronales.
- Simulacion de escenarios controlados: si se dispone de un simulador que genere `units_sold` y `final_price_usd` bajo supuestos de demanda y precio, el modelo puede traducir esos escenarios a ingresos brutos estimados, siempre que se asuma la fuga de informacion.
- Benchmark interno de modelos tabulares: como baseline trivial (R² casi perfecto por construccion), puede usarse para contrastar si un modelo alternativo sin fuga de informacion logra resultados comparables en condiciones realistas.
- Generacion de datos sinteticos de ingresos: combinando el modelo con muestreo de las features de entrada, se pueden producir distribuciones sinteticas de `revenue_usd` coherentes con el dataset original, utiles para pruebas de carga en sistemas de reporting.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Conjunto |
|---|---|---|
| R-squared (R²) | 1.0000 | Test (6.000 filas, 20%) |
| Mean Absolute Error (MAE) | 0,0180 USD | Test (6.000 filas, 20%) |
| Root Mean Squared Error (RMSE) | 0,0625 USD | Test (6.000 filas, 20%) |

No se han publicado comparaciones con otros modelos en la informacion disponible. Los valores de R² = 1.0000 y errores por debajo de un centavo de dolar son indicativos de fuga de informacion (las features de entrada incluyen las variables que determinan matematicamente el target), tal y como el propio autor reconoce en la seccion de limitaciones.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente.
- Memoria RAM: el repositorio ocupa 0,1 GB; la carga en memoria de un Random Forest de este tamano es del orden de decenas a cientos de MB, dependiendo del numero de arboles (no documentado).
- Cabe en cualquier portatil consumer y en entornos serverless de gama baja.
- Opciones de despliegue: script Python con `scikit-learn` 1.6.1 y `joblib`; servicio REST con FastAPI o Flask; integracion en pipelines de Airflow o Prefect; no aplica vLLM, llama.cpp, Ollama ni TGI (no es un modelo neuronal).
- Latencia y throughput: no documentados. Para un Random Forest de este tamano se espera inferencia en el orden de microsegundos a pocos milisegundos por fila en CPU, y throughput de miles de predicciones por segundo en lote, aunque estas cifras son estimaciones y no estan publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| felisahdestnty/sports-footwear-revenue-model | RandomForestRegressor | no disponible | no aplica | 1,0000 (con fuga) | MIT | Hugging Face |
| Modelos de regresion tabular genericos (p. ej. XGBoost, LightGBM) | Gradient boosting | no disponible | no aplica | no disponible | MIT / Apache 2.0 | Multiples repositorios |
| Regresion lineal multiple (baseline) | OLS | no disponible | no aplica | no disponible | no aplica | Implementacion propia |

No se dispone de informacion sobre modelos comparables especificos para prediccion de ingresos en calzado deportivo. La comparativa con alternativas genericas de regresion tabular es cualitativa: el modelo aqui descrito es un Random Forest empaquetado en joblib, mientras que alternativas como XGBoost o LightGBM ofrecen mayor control sobre regularizacion e interpretabilidad (importancia de features), y modelos lineales permiten cuantificar explicitamente la contribucion de cada variable.

## Limitaciones y advertencias

- Fuga de informacion critica: el target `revenue_usd` es funcion determinista de `units_sold` y `final_price_usd`, ambas presentes como features. El R² = 1.0000 no es extrapolable a ningun escenario real de prediccion.
- Predice ingreso bruto, no beneficio neto; no incorpora costes, devoluciones ni impuestos.
- No modela variables externas como tendencias virales en redes sociales, promociones de competidores o estacionalidad.
- El dataset de origen (30.000 filas, 2018-2026) no esta enlazado ni documentado; no es posible verificar su procedencia, representatividad ni sesgos.
- Riesgo de sobreajuste severo: con 27 features y 24.000 filas de entrenamiento, un Random Forest puede memorizar el dataset; no se reportan metricas de validacion cruzada.
- Dependencia estricta de la version de scikit-learn: cargar con una version distinta a 1.6.1 produce `InconsistentVersionWarning` y puede alterar predicciones.
- El orden exacto de las 27 columnas tras One-Hot Encoding debe respetarse; `feature_names.joblib` es imprescindible y no se documenta el mapeo categoria-a-columna.
- No se documenta el numero de arboles ni la profundidad, lo que impide estimar el tamano real en memoria ni el riesgo de sobreajuste a partir de la configuracion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el modelo se publica como proyecto academico.
- No apto para produccion sin reentrenamiento sobre un esquema sin fuga (por ejemplo, prediciendo `units_sold` o `revenue_usd` a partir de variables ex-ante como precio de catalogo, descuento, marca y canal).

## Enlaces

- Hugging Face: https://huggingface.co/felisahdestnty/sports-footwear-revenue-model
- Repositorio del autor en Hugging Face: https://huggingface.co/felisahdestnty
- Documentacion de scikit-learn sobre `RandomForestRegressor`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html
- Documentacion de `joblib`: https://joblib.readthedocs.io/
- Documentacion de `huggingface_hub` (`hf_hub_download`): https://huggingface.co/docs/huggingface_hub/guides/download
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
