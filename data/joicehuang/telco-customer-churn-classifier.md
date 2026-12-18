# joicehuang/telco-customer-churn-classifier

## Resumen

`joicehuang/telco-customer-churn-classifier` es un clasificador binario de abandono de clientes (churn) para el sector de telecomunicaciones, publicado por el usuario joicehuang en Hugging Face bajo licencia MIT. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un pipeline de scikit-learn con un SVM de kernel RBF serializado en formato joblib, entrenado sobre el dataset público IBM Telco Customer Churn (7.043 filas y 21 columnas).

El modelo predice si un cliente causará baja (`Yes`) o no (`No`) a partir de 19 variables de entrada que cubren datos demográficos, servicios contratados, tipo de contrato y facturación. Su interés es fundamentalmente didáctico y de referencia: sirve como ejemplo reproducible de un flujo completo de clasificación tabular con validación cruzada estratificada y métricas de evaluación publicadas.

El repositorio tiene un tamaño de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline de Hugging Face ni idiomas. Es, por tanto, un artefacto de uso local mediante `joblib.load`, no un modelo servido por la infraestructura de inferencia de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM con kernel RBF (pipeline de scikit-learn) |
| Parametros totales | No disponible (kernel `gamma='scale'`, `C=1`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (serializacion joblib; no hay cuantizacion) |
| Idiomas soportados | No disponible (entradas tabulares, sin texto libre) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_artifact.joblib`, diccionario con clave `pipeline`) |

## Arquitectura y entrenamiento

El artefacto es un pipeline de scikit-learn 1.6.1 cuyo estimador final es una Support Vector Machine con kernel RBF. Los hiperparametros seleccionados fueron `kernel='rbf'`, `gamma='scale'` y `C=1`. La validacion se realizo con validacion cruzada estratificada de 5 pliegues, obteniendo un F1 medio de 0.6240.

El entrenamiento se hizo sobre el dataset IBM Telco Customer Churn, de 7.043 registros y 21 columnas, con la variable objetivo `Churn` (`Yes`/`No`). Las variables de entrada son: `gender`, `SeniorCitizen`, `Partner`, `Dependents`, `tenure`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, `PaymentMethod`, `MonthlyCharges` y `TotalCharges`. La model card no detalla el preprocesado (codificacion de categoricas, escalado, tratamiento de nulos en `TotalCharges`) ni si hubo ajuste de umbral de decision; esa informacion no esta disponible.

No se emplearon tecnicas de RLHF, DPO ni ajuste fino de modelos generativos: es un entrenamiento clasico de aprendizaje supervisado sobre datos tabulares.

## Capacidades

- Clasificacion binaria tabular de churn (`Yes`/`No`) a partir de 19 variables de cliente.
- Prediccion por lotes mediante `model.predict(sample)` sobre un `DataFrame` o matriz con el esquema de columnas esperado.
- Integracion directa en pipelines de Python con scikit-learn y joblib.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision, audio o modo de pensamiento.
- No expone probabilidades calibradas de forma documentada (aunque el pipeline SVM permite `decision_function` o `predict_proba` si se configuro `probability=True`, dato no disponible).

## Casos de uso

- Priorizacion de campañas de retencion: el modelo puntua cada cliente con riesgo de baja y permite ordenar la cartera para que el equipo comercial contacte primero a los perfiles con mayor probabilidad de churn, usando las variables de contrato y tenure como palancas.
- Analisis exploratorio de cohortes: al ser un pipeline reproducible, se puede reentrenar con subconjuntos por tipo de contrato o metodo de pago para comparar patrones de abandono entre segmentos.
- Material docente de clasificacion tabular: sirve como ejemplo completo de pipeline de scikit-learn con validacion cruzada estratificada, hiperparametros documentados y metricas de test publicadas.
- Prueba de concepto de scoring en un CRM: el artefacto joblib se puede cargar en un servicio Python interno que reciba los campos del cliente y devuelva una etiqueta de riesgo, antes de invertir en un sistema de produccion.
- Baseline para comparar modelos mas complejos: sus metricas (ROC-AUC 0.8211, F1 0.6155) permiten evaluar si un gradient boosting o una red tabular aportan mejora real sobre un SVM.
- Deteccion de sesgos en datos de ejemplo: al estar el dataset publico y documentado, el modelo se puede usar para ilustrar como variables como `SeniorCitizen` o `Contract` correlacionan con el churn y que riesgos de equidad implican.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| Accuracy | 0.7438 |
| Precision (Yes) | 0.5115 |
| Recall (Yes) | 0.7727 |
| F1-score (Yes) | 0.6155 |
| ROC-AUC | 0.8211 |
| F1 en validacion cruzada (5-Fold estratificado) | 0.6240 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: suficiente para el tamano del dataset (7.043 filas) y para el modelo SVM resultante; no requiere GPU.
- VRAM estimada: 0 GB; el artefacto se carga en memoria RAM con `joblib.load`.
- GPU recomendadas: no aplica. El pipeline de scikit-learn no aprovecha aceleracion GPU por defecto.
- Cabe en cualquier equipo consumer, incluido un portatil basico.
- Opciones de despliegue: script Python con joblib, API REST con FastAPI o Flask, o integracion en un notebook. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica seran del orden de milisegundos por lote en CPU para este volumen de datos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| joicehuang/telco-customer-churn-classifier | SVM RBF (scikit-learn) | No disponible | No aplica | ROC-AUC 0.8211, F1 0.6155 | MIT | Hugging Face (joblib) |
| Baseline de regresion logistica sobre IBM Telco | Modelo lineal | No disponible | No aplica | No disponible | No disponible | No disponible |
| Gradient boosting (XGBoost/LightGBM) sobre IBM Telco | Arboles potenciados | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de resultados de benchmarks de alternativas concretas en la informacion proporcionada; la comparativa se limita a familias de modelos habituales para la misma tarea.

## Limitaciones y advertencias

- El dataset IBM Telco Customer Churn es una muestra didactica, no datos operativos actuales de una compania; los patrones aprendidos pueden no reflejar el comportamiento real de los clientes.
- El modelo debe revalidarse con datos actuales de la empresa antes de usarse para decisiones de retencion, tal como advierte el propio autor.
- Precision (Yes) de 0.5115: aproximadamente la mitad de las alertas de churn son falsos positivos, lo que puede generar costes innecesarios en campanas de retencion.
- Recall (Yes) de 0.7727: se escapan alrededor de un 23% de los clientes que realmente abandonan.
- Riesgo de deriva de datos: cambios en tarifas, contratos o servicios invalidan el modelo sin reentrenamiento.
- No se documenta el preprocesado ni el umbral de decision, lo que dificulta reproducir exactamente las predicciones.
- Sesgos potenciales en variables como `SeniorCitizen`, `gender` o `Partner`; no hay analisis de equidad publicado.
- Licencia MIT: permite uso comercial, pero sin garantia alguna por parte del autor.
- Al ser un SVM, la interpretabilidad por coeficientes no es directa; se requeririan tecnicas como SHAP o permutation importance.
- No es un modelo de lenguaje: no admite prompts, texto libre ni conversacion.

## Enlaces

- Hugging Face: https://huggingface.co/joicehuang/telco-customer-churn-classifier
- Dataset IBM Telco Customer Churn (repositorio): https://github.com/IBM/telco-customer-churn-on-icp4d
- CSV del dataset: https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv
