# Leviana679/hr-employee-attrition-predictor

## Resumen

El modelo `hr-employee-attrition-predictor`, publicado por el usuario Leviana679 en Hugging Face, es un clasificador binario tabular orientado a la prediccion de riesgo de abandono laboral (attrition) de empleados. No es un modelo de lenguaje ni una red neuronal profunda: se distribuye como artefacto serializado con `joblib` y se entrena sobre el dataset publico IBM HR Analytics Employee Attrition & Performance, compuesto por 1.470 filas ficticias y 35 columnas originales. El repositorio ocupa 0,0 GB y no registra descargas ni interacciones en el momento de la consulta.

La relevancia del modelo es limitada y muy acotada a un caso de uso demostrativo de analitica de RR. HH. sobre datos tabulares. No emplea arquitectura transformer ni dispone de ventana de contexto, tokenizador o capacidades generativas: su funcion es recibir un vector de caracteristicas del empleado (edad, ingresos, satisfaccion, horas extra, departamento, etc.) y devolver una probabilidad de clase positiva. La model card declara licencia MIT y etiqueta el modelo con el idioma indonesio, aunque el dataset subyacente y las variables son de origen angloparlante (IBM).

El rendimiento declarado por el autor es muy desequilibrado: una exactitud del 82,99 % convive con una sensibilidad (recall) del 2,04 % y un F1 de 3,84 %. Esto indica que el clasificador practicamente predice siempre la clase mayoritaria (permanencia), lo que lo hace inutil para priorizacion real de retencion sin un reajuste de umbral o de pesos de clase. Cualquier evaluacion seria debe tratar estas cifras como referencia preliminar y no como validacion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | clasificador tabular clasico serializado con joblib (algoritmo concreto no disponible) |
| Parametros totales | no disponible (no es un modelo neuronal; depende del algoritmo subyacente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 30 caracteristicas) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se distribuyen pesos GGUF ni safetensors) |
| Idiomas soportados | indonesio (etiqueta declarada); variables de entrada en ingles |
| Licencia | MIT |
| Formato de pesos | `joblib` (junto con `scaler.joblib` y `feature_names.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario supervisado sobre datos tabulares. La model card no especifica el algoritmo exacto (regresion logistica, random forest, gradient boosting, etc.), pero si documenta el pipeline: estandarizacion de 23 variables numericas (`Age`, `MonthlyIncome`, `YearsAtCompany`, `JobSatisfaction`, `OverTime`, entre otras) y codificacion de 7 variables categoricas o binarias (`Gender`, `BusinessTravel`, `Department`, `EducationField`, `JobRole`, `MaritalStatus`, `OverTime`). El artefacto se entrega junto a un `scaler` y una lista de nombres de caracteristicas, lo que sugiere un flujo clasico de `scikit-learn` con `StandardScaler` y un estimador final.

El entrenamiento se realizo sobre el dataset publico IBM HR Analytics Employee Attrition & Performance de Kaggle: 1.470 registros sinteticos con 35 columnas originales. La model card menciona explicitamente un "ajuste de pesos de clase" para compensar el fuerte desbalanceo (la tasa de attrition en este dataset ronda el 16 %). No se documentan tecnicas de validacion cruzada, busqueda de hiperparametros, calibracion de probabilidades ni estrategias de sobremuestreo (SMOTE u otras). Tampoco se indica el tamano del conjunto de prueba ni la semilla utilizada, lo que impide reproducir las metricas declaradas.

## Capacidades

- Clasificacion binaria tabular: devuelve una prediccion de attrition (si/no) a partir de 30 caracteristicas del empleado.
- Puntuacion de riesgo: al ser un clasificador probabilistico, puede exponer una probabilidad asociada a la clase positiva (sujeta a calibracion no documentada).
- Procesamiento por lotes: al ser un artefacto `joblib`, admite inferencia vectorizada sobre `pandas.DataFrame` con multiples filas.
- Integracion con pipelines de `scikit-learn`: compatible con `Pipeline`, `ColumnTransformer` y herramientas de validacion del ecosistema.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling ni agentes multi-paso.
- No dispone de capacidades multilingues mas alla de la etiqueta declarada; las variables de entrada estan en ingles.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Priorizacion de planes de retencion en RR. HH.: el modelo puede puntuar a toda la plantilla de una organizacion y ordenar a los empleados por riesgo estimado, permitiendo que los equipos de People Analytics concentren entrevistas de retencion en el percentil superior. Es adecuado solo si se recalibra el umbral, dado el recall del 2,04 %.
- Segmentacion de cohortes para analisis descriptivo: usar las probabilidades como variable auxiliar en dashboards de BI (Power BI, Looker, Metabase) para cruzar riesgo con departamento, rol o nivel salarial.
- Prototipado rapido de un caso de negocio de attrition: sirve como linea base reproducible en un cuaderno de Jupyter para comparar contra modelos propios antes de invertir en infraestructura.
- Docencia y formacion en ciencia de datos aplicada a RR. HH.: el par `model.joblib` + `scaler.joblib` + `feature_names.joblib` ejemplifica un flujo completo de preprocesado y serializacion para cursos introductorios.
- Pruebas de integracion en APIs internas: al ser un artefacto pequeno (repo de 0,0 GB), se puede cargar en un microservicio FastAPI o Flask para validar el contrato de entrada/salida antes de sustituirlo por un modelo en produccion.
- Analisis de sensibilidad de variables: inspeccionando los coeficientes o importancias del estimador subyacente se pueden identificar factores asociados a la attrition (horas extra, distancia al trabajo, anos sin promocion) para orientar politicas internas, siempre con caracter asociativo y no causal.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| Exactitud (accuracy) | 82,99 % |
| Precision | 33,33 % |
| Sensibilidad (recall) | 2,04 % |
| F1-score | 3,84 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no incluyen intervalo de confianza, tamano de muestra de test ni matriz de confusion, por lo que no son directamente comparables con benchmarks estandar.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un artefacto `joblib` que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el artefacto cargado en memoria es del orden de kilobytes a pocos megabytes, dependiendo del algoritmo subyacente.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integracion en FastAPI, Flask, Streamlit o Gradio; empaquetado en contenedores Docker; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, un clasificador tabular de este tamano suele resolver inferencias en microsegundos a milisegundos por fila en CPU, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Leviana679/hr-employee-attrition-predictor` | Clasificador tabular (joblib) | no disponible | no aplica | Accuracy 82,99 %, recall 2,04 %, F1 3,84 % | MIT | Hugging Face |
| Modelos de attrition sobre IBM HR en Kaggle | Clasificadores tabulares (varios) | no disponible | no aplica | Habitualmente accuracy 85-88 % y recall 20-40 % con reequilibrio | variable | Kaggle |
| `scikit-learn` `RandomForestClassifier` como linea base | Clasificador tabular | no disponible | no aplica | Depende del ajuste | BSD-3 | PyPI |

No se dispone de comparativas publicadas con alternativas equivalentes en la informacion proporcionada; las filas de Kaggle y `scikit-learn` se incluyen como referencia de categoria, no como medicion directa.

## Limitaciones y advertencias

- Desempeno inutilizable para retencion real: con un recall del 2,04 %, el modelo deja escapar a aproximadamente 98 de cada 100 empleados que realmente abandonarian, segun las propias metricas del autor.
- Precision baja (33,33 %): dos de cada tres alertas de attrition serian falsos positivos, lo que puede erosionar la confianza de RR. HH. en la herramienta.
- Sesgo de dominio: entrenado exclusivamente sobre 1.470 registros ficticios de IBM; no representa la demografia, los roles ni las condiciones laborales de otras organizaciones.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de sobreinterpretacion causal: las correlaciones detectadas son asociativas, no causales, como advierte la propia model card.
- Limitacion idiomatica: la etiqueta declara indonesio, pero las variables de entrada y el dataset original estan en ingles; no hay soporte documentado para otros idiomas.
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero no exime del cumplimiento del RGPD y de la normativa laboral aplicable al tratar datos de empleados.
- Caveat de produccion: no se documentan semilla, particion train/test, calibracion de probabilidades ni version del estimador, lo que impide reproducibilidad y auditoria.
- Ausencia de mantenimiento: 0 descargas, 0 likes y actualizacion posterior a la creacion en el mismo dia; no hay evidencia de soporte o iteracion.

## Enlaces

- Hugging Face: https://huggingface.co/Leviana679/hr-employee-attrition-predictor
- Dataset IBM HR Analytics Employee Attrition & Performance (Kaggle): https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
