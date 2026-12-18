# IMELDA04/prediksi-attrition-logistic-regression

## Resumen

`prediksi-attrition-logistic-regression` es un clasificador binario tabular publicado por el usuario IMELDA04 en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de scikit-learn basado en `LogisticRegression` que predice el riesgo de attrition (baja voluntaria) de empleados a partir de 30 variables de recursos humanos. El artefacto se distribuye en formato `joblib` (no safetensors ni GGUF) e incluye el modelo entrenado, un escalador, la lista de nombres de features y metadatos.

El modelo se entrenó sobre el dataset público IBM HR Analytics: Employee Attrition & Performance (1.470 filas, 30 features), disponible en Kaggle. Su propósito declarado es ayudar a equipos de RR. HH. a detectar empleados con riesgo de salida y priorizar estrategias de retención. La model card reporta métricas en test de accuracy 0,86, precision 0,65, recall 0,36 y F1 0,47, lo que indica un clasificador con buena especificidad pero capacidad limitada para recuperar los casos positivos.

Su relevancia es acotada: no compite con modelos fundacionales, sino que sirve como ejemplo reproducible de pipeline tabular clásico para analítica de RR. HH. en idioma indonesio. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn `LogisticRegression`) sobre features tabulares estandarizadas |
| Parametros totales | no disponible (no aplica en el sentido de redes neuronales; coeficientes por feature mas intercepto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo secuencial; entrada = vector de 30 features) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`; no hay cuantizacion) |
| Idiomas soportados | indonesio (`id`) segun la model card |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de regresion logistica entrenado con `scikit-learn==1.6.1`. El pipeline incluye un `StandardScaler` (u otro escalador guardado en `scaler.joblib`) aplicado sobre 23 features numericas (`Age`, `DailyRate`, `DistanceFromHome`, `Education`, `EnvironmentSatisfaction`, `HourlyRate`, `JobInvolvement`, `JobLevel`, `JobSatisfaction`, `MonthlyIncome`, `MonthlyRate`, `NumCompaniesWorked`, `PercentSalaryHike`, `PerformanceRating`, `RelationshipSatisfaction`, `StockOptionLevel`, `TotalWorkingYears`, `TrainingTimesLastYear`, `WorkLifeBalance`, `YearsAtCompany`, `YearsInCurrentRole`, `YearsSinceLastPromotion`, `YearsWithCurrManager`) y 7 features categoricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime`), presumiblemente codificadas antes de la regresion.

El dataset de entrenamiento es el IBM HR Analytics: Employee Attrition & Performance, con 1.470 registros y 30 features de entrada. La variable objetivo `Attrition` es binaria: `1`/`Yes` indica que el empleado abandono la empresa y `0`/`No` que permanecio. No se documenta en la model card el esquema de particion train/test, ni el numero de epocas (no aplica), ni tecnicas de regularizacion (L1/L2/C), ni si hubo balanceo de clases pese al fuerte desbalance tipico de este dataset (aproximadamente 16 % de positivos). Tampoco se documenta ninguna innovacion tecnica: es un baseline clasico.

## Capacidades

- Clasificacion binaria tabular: predice probabilidad o etiqueta de attrition a partir de 30 features de RR. HH.
- Integracion con el ecosistema Python via `joblib` y `huggingface_hub.hf_hub_download`.
- Preprocesado empaquetado: el escalador y la lista ordenada de features se distribuyen junto al modelo, lo que facilita la reproducibilidad del pipeline.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al idioma indonesio declarado en la model card; los nombres de features del dataset original estan en ingles.
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Priorizacion de retencion en RR. HH.: dado un lote de empleados con sus 30 features, el modelo devuelve una probabilidad de attrition que permite ordenar la plantilla y dirigir entrevistas de retencion hacia los casos con mayor riesgo estimado.
- Analisis exploratorio de factores de riesgo: al ser un modelo lineal, los coeficientes de la regresion logistica son interpretables y permiten identificar que variables (por ejemplo `OverTime` o `YearsSinceLastPromotion`) empujan al alza el riesgo de salida.
- Prototipado rapido de un pipeline de analitica de RR. HH.: el repositorio incluye modelo, escalador, nombres de features y metadatos, por lo que sirve como plantilla reproducible para probar el flujo completo de carga e inferencia con `joblib`.
- Segmentacion de plantilla para campanas internas: combinando la probabilidad estimada con variables como `Department` o `JobRole`, se pueden disenar acciones de retencion diferenciadas por colectivo.
- Baseline en estudios comparativos: al ser una regresion logistica, es un punto de referencia natural frente a modelos mas complejos (random forest, gradient boosting) entrenados sobre el mismo dataset IBM HR Analytics.
- Educacion y formacion: el modelo ilustra de forma compacta el ciclo completo de un proyecto tabular (carga de datos, preprocesado, entrenamiento, serializacion con `joblib` y publicacion en Hugging Face).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test con `scikit-learn==1.6.1`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,86 |
| Precision | 0,65 |
| Recall | 0,36 |
| F1-Score | 0,47 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es una regresion logistica sobre 30 features; la inferencia es practicamente instantanea y no requiere GPU.
- VRAM estimada: no aplica (0 GB de VRAM necesarios).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos sin GPU.
- Opciones de despliegue: Python con `scikit-learn` y `joblib`, o bien exportacion a ONNX o a un servicio REST propio; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera latencia de microsegundos a milisegundos por peticion en CPU.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables publicados en Hugging Face para la misma tarea (prediccion de attrition con el dataset IBM HR Analytics). Como referencia conceptual de la misma categoria (clasificacion tabular binaria sobre features de RR. HH.) podrian considerarse alternativas como random forest o gradient boosting entrenados sobre el mismo dataset, pero no se dispone de datos verificados de sus metricas ni de sus repositorios.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IMELDA04/prediksi-attrition-logistic-regression` | no disponible (regresion logistica) | no aplica | Accuracy 0,86; F1 0,47 (test) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Desbalance de clases: el recall de 0,36 indica que el modelo pasa por alto aproximadamente dos tercios de los empleados que realmente causan baja; no es adecuado para decisiones individuales de alto impacto sin revision humana.
- Dataset pequeno y sintetico: el IBM HR Analytics contiene 1.470 filas y es un dataset de demostracion ampliamente usado en Kaggle; los resultados no garantizan generalizacion a plantillas reales de otras empresas.
- Sesgos potenciales: las features incluyen `Gender`, `MaritalStatus`, `Age` y `Department`, por lo que el modelo puede reproducir sesgos demograficos presentes en los datos; su uso en decisiones laborales debe someterse a evaluacion de equidad.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido.
- Idioma: la model card esta en indonesio y el modelo se declara para `id`; no hay documentacion en castellano ni en ingles.
- Formato propietario de facto: el artefacto es `joblib`, ligado a versiones concretas de `scikit-learn` (`1.6.1`); cargarlo con otras versiones puede provocar incompatibilidades.
- Sin trazabilidad de entrenamiento: no se documentan particion train/test, hiperparametros, semilla ni tecnica de codificacion de variables categoricas, lo que dificulta la reproducibilidad exacta.
- Advertencia de uso: el modelo no debe utilizarse como unico criterio para despidos, promociones o decisiones disciplinarias; debe tratarse como una senal orientativa dentro de un proceso con supervision humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IMELDA04/prediksi-attrition-logistic-regression
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de huggingface_hub: https://huggingface.co/docs/huggingface_hub
