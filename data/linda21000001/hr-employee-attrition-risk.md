# Linda21000001/hr-employee-attrition-risk

## Resumen

`Linda21000001/hr-employee-attrition-risk` es un modelo de clasificación multikelas publicado en Hugging Face que predice el nivel de riesgo de rotación (attrition) de empleados a partir de 13 variables de recursos humanos. Lo desarrolla el usuario Linda21000001 y se distribuye como pipeline de scikit-learn serializado en formato joblib, no como un modelo de lenguaje ni una red neuronal profunda.

El modelo resuelve un problema concreto de analítica de RRHH: asignar a cada empleado una de tres categorías de riesgo (Low Risk, Medium Risk, High Risk) para apoyar procesos de evaluación y planificación de plantilla. Se entrenó sobre un dataset sintético o de terceros de 15.000 filas y 15 columnas (13 características de entrada) denominado "HR Analytics: Employee Attrition and Risk Levels".

Su relevancia es limitada en el ecosistema actual: se trata de un artefacto académico o de portafolio con 0 descargas y 0 likes, sin pipeline declarado en la ficha de Hugging Face, y con métricas de evaluación extremadamente altas (accuracy del 99,60 %) que sugieren un problema muy separable o posible fuga de datos. Es útil como ejemplo reproducible de un flujo completo de ML tabular (imputación, one-hot encoding, escalado y regresión logística), no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multikelas (scikit-learn), con pipeline de preprocesado |
| Parametros totales | no disponible (no se publica el número de coeficientes ni el detalle de hiperparámetros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; artefacto serializado en joblib |
| Idiomas soportados | no disponible (etiquetas de clase en inglés: Low Risk, Medium Risk, High Risk) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_uas.joblib`, `scaler_uas.joblib`, `feature_names_uas.joblib`, `metadata_uas.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresión logística multikelas implementada con scikit-learn y encapsulada en un `Pipeline` que integra las etapas de preprocesado. Las 13 características de entrada se dividen en 11 numéricas (Age, Monthly_Income, Job_Satisfaction, Work_Life_Balance, Distance_From_Home_KM, Num_Projects, Avg_Monthly_Hours, Years_at_Company, Years_Since_Last_Promotion, Training_Times_Last_Year, Education_Level) y 2 categóricas (Gender, Job_Role). El preprocesado aplica imputación de valores ausentes, One-Hot Encoding para las categóricas y `StandardScaler` para las numéricas, todo ajustado durante el entrenamiento y empaquetado en el pipeline.

El entrenamiento se realizó sobre el dataset "HR Analytics: Employee Attrition and Risk Levels" (15.000 filas, 15 columnas, 13 características de entrada y la variable objetivo `Attrition_Risk_Level` con tres clases codificadas como 0, 1 y 2). La model card indica que se llevó a cabo un proceso de hyperparameter tuning y que la regresión logística fue el mejor modelo resultante. No se documentan el número de épocas, la partición train/test, la semilla, la estrategia de validación ni los rangos de hiperparámetros explorados. Tampoco se menciona ningún tipo de regularización concreta ni el solver empleado.

## Capacidades

- Clasificación multikelas tabular en tres categorías: Low Risk (0), Medium Risk (1) y High Risk (2).
- Predicción por fila individual a partir de un diccionario o DataFrame con las 13 variables de entrada.
- Preprocesado integrado: imputación de nulos, One-Hot Encoding de `Gender` y `Job_Role`, y escalado estándar de las variables numéricas.
- Persistencia y carga mediante `joblib`, con artefactos separados para el modelo, el escalador, la lista de nombres de características y los metadatos de clases.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni generación de texto: es un clasificador tabular, no un modelo generativo.
- No tiene capacidades multilingües en el sentido de NLP; las etiquetas de salida están en inglés.

## Casos de uso

- Priorización de entrevistas de retención: el modelo asigna un nivel de riesgo a cada empleado y permite ordenar la plantilla para que RRHH concentre las conversaciones uno a uno en los casos marcados como High Risk, en lugar de revisar manualmente los 13 indicadores de cada persona.
- Cuadros de mando de rotación: integrado en un pipeline batch que puntúa semanalmente la plantilla y alimenta un dashboard con la distribución de niveles de riesgo por departamento o rol, usando `Job_Role` y `Years_at_Company` como dimensiones de análisis.
- Simulación de escenarios de compensación: modificando `Monthly_Income` o `Years_Since_Last_Promotion` en la entrada se puede observar cómo cambia la categoría de riesgo predicha, lo que sirve para explorar el impacto potencial de una subida salarial o de un ascenso antes de decidirla.
- Detección de colectivos de riesgo por rol: agrupando las predicciones por `Job_Role` y `Gender` se identifican roles con concentración anómala de High Risk, lo que orienta políticas de retención específicas por puesto.
- Prototipado docente o de portafolio: el repositorio incluye un ejemplo completo de carga del pipeline, construcción manual del vector de características y predicción, útil como plantilla para enseñar despliegue de modelos tabulares con scikit-learn y joblib.
- Filtro previo en procesos de selección interna: para vacantes internas o planes de sucesión, el modelo puede señalar candidatos con riesgo elevado de abandonar a corto plazo, aportando una señal adicional (no vinculante) a la decisión del comité.
- Auditoría de variables: al ser una regresión logística, los coeficientes del modelo son interpretables y permiten revisar qué factores pesan más en cada categoría de riesgo, algo útil para validar que el modelo no está apoyándose en variables problemáticas como `Gender`.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas de evaluación final sobre el conjunto de prueba:

| Metrica | Valor |
|---|---|
| Accuracy | 99,60 % |
| Precision | 99,50 % |
| Recall | 99,41 % |
| Macro F1-Score | 99,46 % |

No se proporcionan métricas por clase, matriz de confusión, partición train/test ni comparación con modelos alternativos. Unos valores tan altos en un problema de attrition, que en la literatura real suele ser difícil de predecir, apuntan a un dataset sintético o a una posible fuga de información; conviene tratarlos con cautela.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de regresión logística tabular que se ejecuta en CPU.
- GPU recomendadas: ninguna. No requiere aceleración por hardware.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y entornos serverless con muy poca memoria (del orden de megabytes para el artefacto joblib, dado que el repositorio ocupa 0,0 GB).
- Opciones de despliegue: carga directa con `joblib.load` en Python; exposición como API REST con FastAPI, Flask o similar; integración en scripts batch; empaquetado en contenedores Docker. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Por la naturaleza del modelo (regresión logística sobre 13 características), la inferencia por fila es del orden de microsegundos a milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, este artefacto se sitúa en la categoría de clasificadores tabulares de scikit-learn (regresión logística, random forest, gradient boosting) aplicados a RRHH, pero no se han publicado comparaciones con alternativas concretas ni métricas de terceros en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Linda21000001/hr-employee-attrition-risk | no disponible (regresión logística) | no aplica | Accuracy 99,60 % (según model card) | MIT | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo, pero el modelo usa `Gender` como característica de entrada, lo que puede introducir discriminación por género en las predicciones si el dataset original tiene correlaciones espurias. Su uso en decisiones laborales reales exige revisión legal y ética.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones sobreconfiadas; las métricas del 99 % no están respaldadas por una validación externa ni por métricas por clase.
- Limitaciones de contexto o idioma: es un modelo tabular sin ventana de contexto; las etiquetas de salida están en inglés y no hay soporte multilingüe declarado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, la licencia del dataset de entrenamiento no se declara explícitamente en la model card, lo que puede afectar a la redistribución del modelo derivado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no declara pipeline en Hugging Face y la model card está parcialmente duplicada (aparece dos veces la sección de descripción y la lista de artefactos está truncada, "metadata_uas.jobli"). Las métricas reportadas son sospechosamente altas para un problema de attrition. La propia model card advierte de que las predicciones son estimaciones basadas en patrones y no certezas, y que deben combinarse con evaluación humana.
- Dependencia del dataset: el modelo se entrenó con un único dataset de 15.000 filas de origen poco documentado (un CSV alojado en un repositorio de GitHub personal), por lo que su generalización a plantillas reales de otras empresas es dudosa.
- Sin información sobre hiperparámetros, partición de datos ni reproducibilidad: no se puede auditar el entrenamiento ni replicarlo con garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Linda21000001/hr-employee-attrition-risk
- Dataset de entrenamiento (CSV en GitHub): https://raw.githubusercontent.com/leeamik0-a11y/HR-Analytics-Employee-Attrition-Risk-Levels/refs/heads/main/hr_employee_attrition_data.csv
- Repositorio del dataset en GitHub: https://github.com/leeamik0-a11y/HR-Analytics-Employee-Attrition-Risk-Levels
