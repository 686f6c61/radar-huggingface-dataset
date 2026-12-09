# debyzebua/ibm-hr-employee-attrition

## Resumen

El modelo `debyzebua/ibm-hr-employee-attrition` es un clasificador tabular binario entrenado con scikit-learn para predecir la rotacion de empleados (attrition) a partir de caracteristicas laborales y demograficas. Lo publica el usuario de Hugging Face debyzebua como proyecto de evaluacion final (UAS) de la asignatura Business Data Science, y no se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de una regresion logistica serializada con joblib sobre el dataset publico IBM HR Analytics Employee Attrition & Performance.

El modelo resuelve un problema acotado de clasificacion supervisada: dado un conjunto de 45 caracteristicas codificadas (edad, ingresos mensuales, satisfaccion laboral, horas extra, anos en la empresa, etc.), estima la probabilidad de que un empleado abandone la organizacion. Su interes practico es limitado fuera del ambito academico, pero resulta ilustrativo como ejemplo de pipeline tabular completo con preprocesado, escalado y serializacion de artefactos.

La relevancia actual del artefacto es escasa: cuenta con cero descargas y cero likes, un tamano de repositorio practicamente nulo (0.0 GB) y una unica version publicada. No emplea arquitectura transformer ni dispone de contexto, tokenizador ni pesos en safetensors o GGUF. Es, en la practica, un modelo de juguete para demostracion educativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn 1.6.1) |
| Parametros totales | no disponible (coeficientes de regresion logistica sobre 45 caracteristicas; el numero exacto no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | no disponible (joblib no soporta cuantizacion; requiere el escalador y el codificador asociados) |
| Idiomas soportados | id (indonesio) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica con regularizacion L2, configurada con los hiperparametros `{'C': 0.01, 'class_weight': None, 'solver': 'liblinear'}`. El pipeline incluye codificacion de variables categoricas (BusinessTravel, Department, EducationField, Gender, JobRole, MaritalStatus, OverTime) y escalado de variables numericas, resultando en 45 caracteristicas de entrada tras el encoding. El modelo se serializa junto con el escalador y la lista de nombres de caracteristicas para garantizar la coherencia en inferencia.

El entrenamiento se realiza sobre el dataset IBM HR Analytics Employee Attrition & Performance, con 1470 observaciones y la variable objetivo `Attrition` binarizada (0 = No, 1 = Yes). No se documenta el numero de tokens (no aplica), la composicion del dataset mas alla de su origen en Kaggle, ni si se aplicaron tecnicas de reequilibrado, validacion cruzada estratificada o ajuste de umbral. El autor menciona una busqueda de hiperparametros con cross-validation, cuyo mejor score reportado es 1.0000.

## Capacidades

- Clasificacion binaria tabular: predice si un empleado presenta patron de riesgo de attrition (0/1).
- Entrada estructurada: requiere las 45 caracteristicas codificadas en el orden y formato esperados por el escalador y el codificador.
- Analisis de riesgo a nivel individual: permite priorizar empleados con mayor probabilidad estimada de abandono.
- Integracion en Python: se carga con `joblib.load` y se usa como cualquier estimador de scikit-learn (`predict`, `predict_proba`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multimodales (vision, audio) ni de modo thinking.
- Capacidad multilingue: no aplica; las etiquetas y el contexto del dataset estan en indonesio/ingles.

## Casos de uso

- Analisis exploratorio de rotacion en RRHH: cargar el modelo y el escalador para puntuar una plantilla historica y contrastar la probabilidad estimada con las bajas reales, como ejercicio de validacion del pipeline.
- Docencia y formacion en ciencia de datos: usar el repositorio como ejemplo reproducible de pipeline tabular completo (encoding, escalado, regresion logistica, serializacion con joblib) en un curso de Business Data Science.
- Prototipado de un panel de riesgo: integrar `predict_proba` en un notebook o script para generar una lista ordenada de empleados con mayor probabilidad de attrition y revisarla manualmente con RRHH.
- Pruebas de integracion de artefactos joblib: verificar en un entorno de CI que el modelo, el escalador y la lista de caracteristicas se cargan y producen predicciones coherentes con la version de scikit-learn fijada (1.6.1).
- Comparacion de algoritmos en un trabajo academico: emplear la regresion logistica como linea base frente a otros clasificadores (random forest, gradient boosting) sobre el mismo dataset IBM HR.
- Simulacion de escenarios contrafactuales: modificar variables como `OverTime` o `MonthlyIncome` en un registro y observar como cambia la probabilidad estimada, siempre con caracter ilustrativo y sin valor causal.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas sobre el conjunto de test, sin detallar el tamano de la particion ni si hubo fuga de datos:

| Metrica | Valor reportado |
|---|---:|
| Accuracy | 1.0000 |
| Precision | 1.0000 |
| Recall | 1.0000 |
| F1-score | 1.0000 |
| Mejor score de cross-validation | 1.0000 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores perfectos en todas las metricas son altamente sospechosos y sugieren fuga de informacion (por ejemplo, inclusion de `AttritionBin` como caracteristica de entrada, que aparece listada entre las features numericas) o una particion de evaluacion inadecuada. No deben interpretarse como rendimiento real en produccion.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo es una regresion logistica serializada en joblib y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: basta con CPU, unos pocos MB de RAM y Python con scikit-learn 1.6.1 y joblib instalados.
- Opciones de despliegue: script Python, notebook Jupyter, API ligera con FastAPI o Flask, o integracion en un pipeline de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica seran del orden de microsegundos a milisegundos por prediccion en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debyzebua/ibm-hr-employee-attrition | Regresion logistica tabular | no disponible | no aplica | MIT | Hugging Face (0 descargas) |
| Alternativas de clasificacion tabular sobre el mismo dataset (random forest, XGBoost, LightGBM) | Ensemble de arboles | no disponible | no aplica | variable | Requieren entrenamiento propio |
| Modelos de lenguaje de proposito general (p. ej. Llama, Mistral) | Transformer | miles de millones | miles de tokens | variable | Hugging Face |

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada. Cualquier comparacion cuantitativa con otros clasificadores tabulares exigiria reentrenar y evaluar sobre el mismo split, algo que el autor no documenta.

## Limitaciones y advertencias

- Metricas perfectas (1.0000 en accuracy, precision, recall y F1) que indican probable fuga de datos; la feature `AttritionBin` aparece listada como entrada y es una derivacion directa del target.
- El modelo no generaliza: entrenado sobre 1470 filas de una unica empresa simulada (IBM HR), no es representativo de plantillas reales.
- Riesgo de sesgos: el dataset incluye variables sensibles como `Gender`, `Age` y `MaritalStatus`; su uso en decisiones laborales puede constituir discriminacion y vulnerar normativa de proteccion de datos y no discriminacion.
- No debe usarse para decisiones reales de despido, promocion o contratacion; su unico proposito documentado es academico.
- Dependencia estricta de la version de scikit-learn (1.6.1) y de los artefactos `scaler.joblib` y `feature_names.joblib`; cargarlo sin ellos o con otra version puede romper la inferencia.
- Idioma: el contexto y la documentacion estan en indonesio; no hay soporte multilingue ni localizacion de etiquetas.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debyzebua/ibm-hr-employee-attrition
- Dataset original en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Documentacion de scikit-learn: https://scikit-learn.org/stable/
- Documentacion de joblib: https://joblib.readthedocs.io/
