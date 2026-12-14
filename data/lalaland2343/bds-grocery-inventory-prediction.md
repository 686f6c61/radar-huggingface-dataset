# Lalaland2343/bds-grocery-inventory-prediction

## Resumen

`Lalaland2343/bds-grocery-inventory-prediction` es un clasificador binario tabular basado en Random Forest, publicado como artefacto de un proyecto academico de la asignatura Business Data Science (UAS) por Sheila Tay, del Programa de Estudios de Management A de la Universitas Universal. No es un modelo de lenguaje ni una red neuronal: se distribuye como serializacion `joblib` de scikit-learn 1.6.1 y resuelve una unica tarea: predecir si un SKU de producto de supermercado quedara fuera de stock (`Is_Out_of_Stock` = 1) o no (0).

El modelo se entrena sobre 40 caracteristicas tras one-hot encoding, derivadas de variables logisticas como `Stock_Age_Days`, `Quantity_On_Hand`, `Quantity_Reserved`, `Quantity_Committed`, `Avg_Daily_Sales`, `Days_of_Inventory` y `Total_Inventory_Value_USD`. La relevancia practica es limitada: el propio autor reporta F1-Score y Recall de 0,0000 en la clase positiva tanto antes como despues del tuning, con una exactitud de 1,0000 que refleja un colapso hacia la clase mayoritaria, no un rendimiento real.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0,0 GB (solo los ficheros `model_final.joblib`, `scaler.joblib` y `feature_names.joblib`) y fue creado el 18 de noviembre de 2026. Se trata, por tanto, de un entregable docente reproducible, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn 1.6.1), con Grid Search CV para hiperparametros |
| Parametros totales | no disponible (numero de arboles y profundidad no publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (serializacion joblib, sin cuantizacion) |
| Idiomas soportados | id (indonesio), segun la model card; los nombres de columna estan en ingles |
| Licencia | MIT |
| Formato de pesos | `joblib` (pickle de scikit-learn); incluye `model_final.joblib`, `scaler.joblib` y `feature_names.joblib` |
| Numero de features de entrada | 40 (tras one-hot encoding) |
| Variable objetivo | `Is_Out_of_Stock` (binaria: 1 = out of stock, 0 = resto) |
| Version de scikit-learn requerida | 1.6.1 |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn optimizado mediante `GridSearchCV`. No hay informacion publicada sobre el numero de estimadores, la profundidad maxima, el criterio de division ni la estrategia de validacion cruzada empleada en la busqueda. El preprocesado incluye un `StandardScaler` serializado aparte (`scaler.joblib`) y una lista de nombres de caracteristicas (`feature_names.joblib`), lo que sugiere un pipeline de escalado numerico seguido de one-hot encoding para las variables categoricas de producto y almacen.

El dataset de entrenamiento no se detalla en la model card: solo se indica que la clase positiva representa el 0,2% de las observaciones (99,8% / 0,2%), un desbalanceo extremo. No se menciona re-muestreo, ponderacion de clases, SMOTE ni tecnicas de calibracion. El conjunto de prueba empleado para las metricas reportadas contiene 200 muestras y, segun el autor, no incluye ningun positivo, lo que invalida la evaluacion de la clase minoritaria. No hay innovaciones tecnicas destacables: es un ensamblado clasico de arboles sin componentes de deep learning, atencion ni decodificacion.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de que un SKU quede fuera de stock a partir de 40 caracteristicas logisticas.
- Extraccion de probabilidades mediante `predict_proba`, recomendada por el autor para umbrales de riesgo personalizados (por ejemplo, disparar reposicion con probabilidad >= 5%).
- Importancia de caracteristicas: al ser un Random Forest, permite consultar `feature_importances_`; el autor senala `Days_of_Inventory` como la variable mas determinante.
- Inferencia por lotes sobre DataFrames de pandas con el mismo esquema de columnas que el entrenamiento.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues: solo procesa el esquema tabular en indonesio/ingles.
- No tiene modo thinking, vision, audio ni generacion de texto.

## Casos de uso

- Reposicion automatizada en tienda de proximidad: integrar `predict_proba` en el ERP para generar ordenes de compra cuando la probabilidad de rotura supere un umbral configurable, usando `Days_of_Inventory` y `Avg_Daily_Sales` como senales principales.
- Priorizacion de conteo fisico en almacen: ordenar los SKU por riesgo estimado para dirigir las auditorias de inventario a los productos con mayor probabilidad de discrepancia.
- Ajuste dinamico del punto de pedido: recalcular el reorder point por referencia combinando la probabilidad del modelo con el historico de ventas, tal como sugiere la seccion de recomendaciones de la model card.
- Deteccion de SKU con riesgo de caducidad: aunque la clase positiva es solo "out of stock", las variables `Stock_Age_Days` permiten usar el modelo como filtro complementario para productos proximos a caducar.
- Docencia y reproducibilidad: servir como ejemplo ejecutable de pipeline scikit-learn (descarga desde Hub, carga de `joblib`, escalado y prediccion) en asignaturas de ciencia de datos aplicada a negocio.
- Prototipado de cuadros de mando de operaciones: alimentar un dashboard interno con el score de riesgo por SKU antes de invertir en un modelo supervisado mas robusto.
- Validacion de esquemas de datos: usar `feature_names.joblib` como contrato de columnas para verificar la calidad de los extractores ETL de inventario.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos sobre un conjunto de prueba de 200 muestras sin positivos:

| Tahap | Accuracy | Precision (Out of Stock) | Recall (Out of Stock) | F1-Score (Out of Stock) |
|---|---|---|---|---|
| Antes del tuning | 1,0000 | 0,0000 | 0,0000 | 0,0000 |
| Despues del tuning | 1,0000 | 0,0000 | 0,0000 | 0,0000 |

No se han publicado resultados de benchmarks adicionales (AUC-ROC, PR-AUC, matriz de confusion, validacion cruzada) en la informacion disponible. Los valores de exactitud de 1,0000 con precision y recall nulos son consistentes con un clasificador que predice siempre la clase mayoritaria; no deben interpretarse como rendimiento predictivo.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. El modelo completo ocupa menos de 0,0 GB en el repositorio, por lo que cabe holgadamente en memoria RAM de cualquier portatil.
- GPU recomendadas: ninguna; scikit-learn no acelera Random Forest en GPU de forma nativa.
- Cabe en cualquier GPU consumer y en CPU de un solo nucleo para inferencia por lotes pequenos.
- Opciones de despliegue: script Python con `joblib` + `scikit-learn==1.6.1`, servicio FastAPI/Flask envolviendo `predict_proba`, o exportacion a ONNX mediante `skl2onnx` si se requiere portabilidad. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. Para un Random Forest tabular de 40 features se espera latencia de milisegundos por lote en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados por el mismo autor ni sobre alternativas tabulares equivalentes con metricas verificables en la informacion proporcionada. Como referencia cualitativa de categoria:

| Modelo | Tipo | Features | Clase minoritaria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bds-grocery-inventory-prediction | Random Forest (scikit-learn) | 40 | 0,2% | MIT | Hugging Face, 0 descargas |
| Alternativas tipo XGBoost/LightGBM para inventario | Gradient boosting | variable | variable | MIT/Apache-2.0 | multiples, no comparable directamente |
| Modelos de forecasting de demanda (p. ej. Prophet) | Serie temporal | variable | no aplica | MIT | amplia |

La comparacion cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Desbalanceo extremo: la clase positiva es el 0,2% del dataset; el modelo no aprende a detectarla y colapsa en la clase mayoritaria (F1 = 0,0000).
- Evaluacion invalida: el conjunto de prueba de 200 muestras no contiene positivos, por lo que las metricas de la clase `Is_Out_of_Stock` no son informativas.
- Ausencia de trazabilidad del dataset: no se publican fuentes, periodo temporal, numero de filas ni proceso de limpieza, lo que impide auditar sesgos de seleccion.
- Validez restringida: el autor limita el uso a almacenes con ciclos de producto groseramente similares al dataset de entrenamiento; no hay garantia de generalizacion a otros paises, categorias o cadenas de suministro.
- Riesgo de falsos negativos en produccion: al no detectar roturas, un despliegue directo podria dejar SKU criticos sin reposicion sin generar alerta.
- Dependencia de version: requiere scikit-learn 1.6.1; cargar el `joblib` con otra version puede producir warnings o errores de deserializacion.
- Idioma: la documentacion y el esquema estan en indonesio/ingles; no hay soporte para otras lenguas ni para texto libre.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia alguna; el autor no ofrece soporte ni mantenimiento (0 descargas, 0 likes, sin actividad posterior a noviembre de 2026).
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K ni compararse con LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lalaland2343/bds-grocery-inventory-prediction
- Repositorio alternativo citado en la model card: https://huggingface.co/sheilatay/bds-grocery-inventory-prediction
- Documentacion de scikit-learn (RandomForestClassifier): https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- Documentacion de scikit-learn (GridSearchCV): https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html
- Documentacion de huggingface_hub (`hf_hub_download`): https://huggingface.co/docs/huggingface_hub/guides/download
- Paper, blog o demo adicional: no disponible en la informacion proporcionada.
