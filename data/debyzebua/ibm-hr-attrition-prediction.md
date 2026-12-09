# debyzebua/ibm-hr-attrition-prediction

## Resumen

`debyzebua/ibm-hr-attrition-prediction` es un modelo de clasificacion tabular binaria que predice la probabilidad de rotacion voluntaria de empleados (attrition) a partir de variables demograficas, laborales y de satisfaccion. Lo desarrolla el usuario de Hugging Face debyzebua como proyecto academico de la asignatura Business Data Science (UAS), y se publica bajo licencia MIT con un artefacto en formato joblib.

No es un modelo de lenguaje ni una red neuronal: se trata de una regresion logistica de scikit-learn entrenada sobre el dataset publico IBM HR Analytics Employee Attrition & Performance, que contiene 1.470 observaciones y 35 variables originales. El artefacto serializado incluye el estimador, la lista de columnas esperadas tras el one-hot encoding y, opcionalmente, un escalador, lo que permite reproducir el pipeline de preprocesamiento en inferencia.

Su relevancia es practica y acotada: sirve como ejemplo reproducible de un flujo completo de ciencia de datos tabular (carga, codificacion de categoricas, ajuste de hiperparametros, serializacion y despliegue con Gradio) y como punto de partida para prototipos de analitica de recursos humanos. No obstante, las metricas reportadas (1,0000 en accuracy, precision, recall y F1) son incompatibles con un problema de attrition real y apuntan a una fuga de informacion en el pipeline de evaluacion, por lo que no debe tomarse como referencia de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) sobre features tabulares con one-hot encoding |
| Parametros totales | no disponible (los coeficientes dependen del numero final de columnas tras el encoding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada de una fila por empleado) |
| Tipos de cuantizacion | no aplica; serializacion binaria joblib |
| Idiomas soportados | en, id (etiquetas de la model card; el modelo en si no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_attrition.joblib`), con diccionario de artefacto que incluye `model`, `feature_columns` y `needs_scaling` |

## Arquitectura y entrenamiento

El modelo es una regresion logistica binaria con regularizacion L2, cuyo hiperparametro optimo reportado es `C = 0.01` con `class_weight = 'balanced'`. La entrada consiste en 46 features derivadas de las 35 columnas originales del dataset de IBM: 23 numericas (edad, tarifas, ingresos mensuales, anos en la empresa, satisfaccion, etc.) y 23 indicadores binarios procedentes de `pd.get_dummies(drop_first=True)` sobre `BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus` y `OverTime`. La columna `AttritionBin` figura en la lista de features, lo que sugiere una posible duplicacion del target o una transformacion auxiliar que conviene auditar.

El entrenamiento se realiza sobre las 1.470 filas del dataset publico de Kaggle, sin aumentacion de datos ni validacion cruzada documentada en la model card. No hay RLHF, DPO ni ajuste fino adicional: es un ajuste clasico de scikit-learn con busqueda de hiperparametros. El artefacto serializado preserva el orden de columnas mediante `feature_columns`, lo que obliga a replicar exactamente el mismo encoding en produccion; cualquier columna nueva o ausente rompe la inferencia.

## Capacidades

- Clasificacion binaria de attrition (`No = 0`, `Yes = 1`) a partir de un registro de empleado en formato tabular.
- Salida de probabilidad asociada a la clase positiva, segun se describe en la aplicacion Gradio.
- Ingesta de CSV con datos crudos de empleados (sin columna target) y devolucion de predicciones por lote.
- Preprocesamiento integrado en el artefacto: lista de columnas esperadas y escalador opcional (`needs_scaling`).
- Interfaz de demostracion en Gradio (`app.py`) para carga de CSV y visualizacion de resultados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Prototipo academico de analitica de RR. HH.: reproducir el flujo completo desde el CSV de IBM hasta la prediccion, util como material docente o base para practicas de ciencia de datos tabular.
- Priorizacion de entrevistas de retencion: cargar un CSV con la plantilla actual y ordenar empleados por probabilidad estimada para que el equipo de RR. HH. revise primero los casos de mayor riesgo, siempre con supervision humana.
- Segmentacion exploratoria de cohortes: agrupar predicciones por departamento, rol o nivel de satisfaccion para detectar patrones agregados que orienten programas de retencion.
- Prueba de concepto de un pipeline MLOps tabular: el artefacto joblib con `feature_columns` y `needs_scaling` sirve para ensayar versionado de modelos, validacion de esquema y despliegue en un servicio HTTP ligero.
- Demo interactiva en talleres: la aplicacion Gradio permite que perfiles no tecnicos suban un CSV y vean probabilidades, sin escribir codigo.
- Baseline para comparaciones: al ser una regresion logistica con regularizacion fuerte, sirve como referencia minima frente a modelos mas complejos (gradient boosting, random forest) en el mismo dataset.
- Auditoria de fuga de datos: el resultado perfecto reportado lo convierte en un caso de estudio util para ensenar a detectar leakage en pipelines de evaluacion.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de evaluacion final sobre el conjunto de prueba, todas en 1,0000:

| Metrica (clase Yes) | Valor reportado |
|---|---|
| Accuracy | 1,0000 |
| Precision | 1,0000 |
| Recall | 1,0000 |
| F1-score | 1,0000 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no aplican por la naturaleza tabular del modelo. El valor perfecto en las cuatro metricas es estadisticamente implausible para un dataset de attrition con clases desbalanceadas y sugiere leakage (por ejemplo, la inclusion de `AttritionBin` entre las features o un solapamiento entre train y test). No debe citarse como rendimiento real.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo cabe holgadamente en CPU y en memoria RAM (el repositorio ocupa 0,0 GB y la regresion logistica tiene decenas de coeficientes).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente. GPU solo tendria sentido para preprocesar lotes muy grandes de CSV.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos serverless con poca memoria.
- Opciones de despliegue: script Python con `joblib` y `pandas`, aplicacion Gradio (`app.py`), API ligera con FastAPI o Flask, o tareas por lotes en Airflow/Prefect. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del estimador, la inferencia por fila es del orden de microsegundos a milisegundos en CPU, aunque no se ha medido oficialmente.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Como referencia cualitativa, cualquier clasificador tabular entrenado sobre el mismo dataset de IBM (regresion logistica, random forest, XGBoost, LightGBM) seria directamente comparable en tarea y datos, pero no se dispone de sus metricas en este contexto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibm-hr-attrition-prediction | no disponible | no aplica | 1,0000 en todas las metricas (sospechoso de leakage) | MIT | Hugging Face |
| Alternativas tabulares sobre el mismo dataset | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Metricas no creibles: accuracy, precision, recall y F1 de 1,0000 indican casi con certeza fuga de informacion; no usar como referencia de calidad ni en decisiones reales.
- La feature `AttritionBin` aparece en la lista de entradas del modelo, lo que podria estar filtrando la etiqueta objetivo.
- Dataset historico y de una unica organizacion (IBM): no representa necesariamente otras empresas, sectores ni periodos.
- Clases desbalanceadas: la model card recomienda leer precision, recall, F1 y matriz de confusion, no solo accuracy.
- Correlacion no implica causalidad: las predicciones reflejan patrones estadisticos, no relaciones causales de rotacion.
- Riesgo de sesgo: variables como `Gender`, `MaritalStatus`, `Age` o `Department` pueden inducir discriminacion si el modelo se usa para decisiones laborales.
- Uso etico restringido por el propio autor: no debe ser la unica base de decisiones de empleo; requiere revision humana y contexto.
- Dependencia estricta del esquema: cualquier cambio en columnas, orden o codificacion invalida la inferencia.
- Licencia MIT permite uso comercial, pero no exime de las obligaciones legales en materia de proteccion de datos y decision automatizada (RGPD, AI Act).
- Sin mantenimiento documentado: creado y actualizado el mismo dia, con 0 descargas; no hay garantia de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debyzebua/ibm-hr-attrition-prediction
- Dataset original en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
