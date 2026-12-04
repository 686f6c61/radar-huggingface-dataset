# Linda21000001/hr-employee-attrition-risk

## Resumen

`hr-employee-attrition-risk` es un modelo de clasificación supervisada publicado por el usuario Linda21000001 en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline de scikit-learn basado en regresión logística multinomial que predice el nivel de riesgo de abandono (attrition) de un empleado a partir de 13 variables sociolaborales. El modelo clasifica cada registro en una de tres categorías: riesgo bajo, medio o alto.

El modelo se entrenó sobre un dataset sintético o de origen público denominado "HR Analytics: Employee Attrition and Risk Levels", con 15.000 filas y 15 columnas (13 de ellas usadas como features). El pipeline incluye imputación de valores nulos, codificación one-hot para las variables categóricas (`Gender`, `Job_Role`) y estandarización con StandardScaler para las numéricas. El artefacto se distribuye en formato joblib junto con el scaler, la lista de features y un fichero de metadatos.

Su relevancia es acotada: se trata de un modelo tabular de tipo "clásico", útil como referencia educativa o como línea base en problemas de people analytics, pero no compite en la categoría de modelos fundacionales. Las métricas reportadas (accuracy 99,60 %) resultan sospechosamente altas para un problema real de attrition, lo que sugiere un dataset con señal muy limpia o posible fuga de información, y debe interpretarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (scikit-learn), pipeline con imputacion + One-Hot Encoding + StandardScaler |
| Parametros totales | no disponible (depende del numero de coeficientes tras one-hot encoding; no se reporta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto joblib; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (las etiquetas de clase estan en ingles: Low/Medium/High Risk) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_uas.joblib`, `scaler_uas.joblib`, `feature_names_uas.joblib`, `metadata_uas.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de regresion logistica multinomial implementado en scikit-learn, encapsulado en un pipeline que aplica tres transformaciones antes de la prediccion: imputacion de nulos (mediana para numericas, moda para categoricas), codificacion one-hot con `drop_first=True` para `Gender` y `Job_Role`, y estandarizacion (`StandardScaler`) de las 11 variables numericas. El modelo fue seleccionado tras un proceso de hyperparameter tuning descrito en la model card, en el que la regresion logistica resulto el mejor estimador frente a alternativas no especificadas.

El entrenamiento se realizo sobre un unico dataset de 15.000 filas y 13 features de entrada, con la variable objetivo `Attrition_Risk_Level` en tres clases (0 = Low Risk, 1 = Medium Risk, 2 = High Risk). No se documenta el numero de tokens (no aplica), la composicion del dataset, ni si hubo validacion cruzada, particion train/test o balanceo de clases. Tampoco se detalla el rango de hiperparametros explorados ni la semilla aleatoria empleada, lo que limita la reproducibilidad. La model card no menciona tecnicas de regularizacion (L1/L2), calibracion de probabilidades ni umbrales de decision por clase.

## Capacidades

- Clasificacion multiclase tabular: predice una de tres categorias de riesgo de attrition a partir de 13 variables de entrada.
- Inferencia determinista y de baja latencia: al ser un modelo lineal, la prediccion es practicamente instantanea y no requiere GPU.
- Preprocesado integrado: el pipeline gestiona valores nulos y codificacion categorica de forma automatica si se usan los artefactos `scaler_uas.joblib` y `metadata_uas.joblib`.
- Reproducibilidad parcial: se distribuyen los metadatos con medianas, modas y lista de features, lo que permite reconstruir el preprocesado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No dispone de capacidades multilingues en sentido estricto; las etiquetas de salida estan en ingles.

## Casos de uso

- Priorizacion de entrevistas de retencion: el modelo permite ordenar a la plantilla por nivel de riesgo y focalizar las conversaciones de RR. HH. en los empleados clasificados como "High Risk", usando las 13 variables disponibles en el sistema de RR. HH.
- Analisis de cohortes en people analytics: aplicar el modelo a subconjuntos (por `Job_Role` o `Years_at_Company`) para identificar perfiles con mayor proporcion de riesgo alto y disenar planes de retencion segmentados.
- Simulacion de escenarios what-if: modificando variables como `Job_Satisfaction`, `Work_Life_Balance` o `Years_Since_Last_Promotion` en el input, se puede observar como cambia la clase predicha y orientar politicas de promocion o formacion.
- Linea base en proyectos de attrition: sirve como referencia minima contra la que comparar modelos mas complejos (gradient boosting, random forest) antes de invertir en infraestructura.
- Docencia y prototipado: adecuado para talleres de scikit-learn por su pipeline completo y su bajo coste computacional, sin necesidad de GPU.
- Integracion en dashboards internos: al ser un artefacto joblib ligero, puede servirse mediante una API FastAPI o Flask y alimentar paneles de RR. HH. con predicciones por empleado.
- Filtro previo en procesos de offboarding: clasificar a los empleados que inician un proceso de salida para detectar patrones y retroalimentar el analisis de causas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas sobre el conjunto de prueba del autor:

| Metrica | Valor reportado |
|---|---:|
| Accuracy | 99,60 % |
| Precision | 99,50 % |
| Recall | 99,41 % |
| Macro F1-Score | 99,46 % |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo. Tampoco se detalla el tamano del conjunto de prueba, la particion train/test ni la matriz de confusion por clase, por lo que no es posible verificar la solidez de estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo lineal en CPU; el artefacto joblib ocupa del orden de kilobytes a pocos megabytes).
- GPU recomendadas: ninguna; no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier consumer GPU y en cualquier portatil convencional, incluso en entornos sin aceleracion.
- Opciones de despliegue: script Python con scikit-learn y joblib, API REST con FastAPI o Flask, o integracion en pipelines de datos con pandas. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no reportados; por la naturaleza del modelo, la inferencia por registro es del orden de microsegundos a milisegundos en CPU, y el throughput depende del framework de servicio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hr-employee-attrition-risk (este) | Regresion logistica tabular | no disponible | no aplica | Accuracy 99,60 % (test propio) | MIT | Hugging Face |
| Alternativas tabulares (XGBoost, LightGBM) | Gradient boosting | no disponible | no aplica | No comparado en la model card | Segun implementacion | Amplia |
| Modelos de attrition en literatura (p. ej. IBM HR Analytics) | Arboles / regresion | no disponible | no aplica | No comparado | Variable | Publicaciones y notebooks |

No se dispone de una comparativa directa publicada por el autor frente a otros modelos de attrition. La comparacion con gradient boosting o random forest seria la mas natural por categoria, pero no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Metricas sospechosamente altas (99,60 % de accuracy): en problemas reales de attrition el rendimiento tipico ronda el 75-90 %; un valor tan alto sugiere sobreajuste, fuga de informacion o un dataset sintetico con reglas deterministas. No debe asumirse que se replicara en datos reales.
- Dataset de origen externo (GitHub) sin documentacion sobre su generacion, balance de clases ni procedencia; no se puede verificar su representatividad.
- No se documenta el tamano del conjunto de prueba ni la particion train/test, lo que impide evaluar la validez de las metricas reportadas.
- Riesgo de sesgo: variables como `Gender`, `Age` o `Distance_From_Home_KM` pueden introducir discriminacion si el modelo se usa para decisiones laborales; no se reporta ningun analisis de equidad.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de calibracion: no se reportan probabilidades calibradas ni umbrales por clase.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del dataset subyacente no se especifica en la model card y podria imponer condiciones adicionales.
- El modelo no ha sido validado en produccion ni cuenta con versionado, tests ni documentacion de mantenimiento; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de uso comunitario.
- Las etiquetas de salida y la documentacion estan en indonesio e ingles; no hay soporte ni documentacion en castellano.
- No se especifica el tratamiento de valores fuera de rango ni de categorias no vistas en `Job_Role` o `Gender`, lo que puede provocar predicciones degeneradas con datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Linda21000001/hr-employee-attrition-risk
- Dataset de origen (GitHub): https://raw.githubusercontent.com/leeamik0-a11y/HR-Analytics-Employee-Attrition-Risk-Levels/refs/heads/main/hr_employee_attrition_data.csv
- Repositorio del dataset (GitHub): https://github.com/leeamik0-a11y/HR-Analytics-Employee-Attrition-Risk-Levels
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
