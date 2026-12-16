# aarondino-ml/employee-attrition-logistic-regression

## Resumen

`aarondino-ml/employee-attrition-logistic-regression` es un clasificador binario tabular basado en regresion logistica de scikit-learn, publicado por el usuario aarondino-ml. Su objetivo es predecir si un empleado abandonara la empresa (variable objetivo `LeaveOrNot`, con 0 = permanece y 1 = abandona) a partir de ocho variables de entrada de tipo numerico y categorico. El modelo se desarrollo como proyecto de la asignatura Business Data Science (MN1135) del Programa de Estudios de Gestion de la Universitas Universal, semestre 2026/2027.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline clasico de machine learning para datos tabulares, serializado en formato `joblib` junto con el escalador y la lista de nombres de caracteristicas. El repositorio ocupa 0.0 GB, cuenta con 0 descargas y 0 likes en el momento de la consulta, y se distribuye bajo licencia MIT.

Su relevancia es limitada fuera del ambito academico: sirve como ejemplo reproducible de un flujo completo de clasificacion tabular con desbalance de clases, pero no aporta capacidades de generacion, razonamiento ni procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn), pipeline tabular clasico |
| Parametros totales | no disponible (coeficientes de un modelo lineal sobre 10 columnas tras one-hot encoding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en joblib) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_churn.joblib`, `scaler.joblib`, `feature_names.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica entrenada con scikit-learn sobre el dataset "Employee Future Prediction" de Kaggle. Tras la limpieza de duplicados, el conjunto de entrenamiento contiene 2.764 filas con 8 caracteristicas de entrada originales: cuatro numericas (`JoiningYear`, `PaymentTier`, `Age`, `ExperienceInCurrentDomain`) y cuatro categoricas (`Education`, `City`, `Gender`, `EverBenched`). Tras aplicar one-hot encoding, el espacio de entrada queda en 10 columnas.

El pipeline incluye un escalador (`scaler.joblib`) aplicado a las cuatro variables numericas antes de la prediccion, y un fichero `feature_names.joblib` que fija el orden exacto de columnas esperado. La evaluacion se realizo sobre un 20 % de los datos reservados (553 filas) con estratificacion de clases. No se documenta el uso de tecnicas de regularizacion especificas, validacion cruzada, ajuste de hiperparametros ni recalibracion de probabilidades, mas alla de la mencion a un modelo "Tuned" en la tabla de resultados.

## Capacidades

- Clasificacion binaria tabular: predice la probabilidad de abandono (`predict` y `predict_proba`) a partir de 10 columnas numericas y codificadas.
- Gestion de desbalance de clases: la metrica principal reportada es el F1-score de la clase positiva (abandono), no la accuracy.
- Preprocesado integrado: incluye escalador para las variables numericas y lista ordenada de nombres de caracteristicas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No dispone de modo de razonamiento ni de capacidades multilingues.

## Casos de uso

- Priorizacion de entrevistas de retencion: el modelo asigna una probabilidad de abandono a cada empleado; el equipo de recursos humanos puede ordenar la plantilla por esa probabilidad y concentrar las conversaciones de retencion en el decil superior. Es adecuado porque el coste de un falso positivo es bajo frente al de perder a un empleado.
- Analisis exploratorio academico: sirve como referencia base (baseline) para comparar con modelos mas complejos (arboles, gradient boosting) en asignaturas de ciencia de datos, dado que su simplicidad permite interpretar los coeficientes.
- Cuadro de mando de rotacion: integrado en un pipeline por lotes que recalcula probabilidades mensualmente sobre la plantilla activa, permite seguir la evolucion agregada del riesgo de abandono por departamento o ciudad.
- Simulacion de escenarios de politica laboral: variando variables como `PaymentTier` o `ExperienceInCurrentDomain` en los registros, se pueden estimar cambios en la probabilidad media de abandono, siempre como analisis correlacional y no causal.
- Filtro previo en procesos de seleccion interna: para detectar perfiles con alta probabilidad de salida temprana antes de asignar planes de carrera o formacion costosa.
- Docencia y replicabilidad: el repositorio incluye el codigo de carga y transformacion, lo que facilita reproducir el flujo completo en un cuaderno de Jupyter como ejemplo de despliegue minimo con `huggingface_hub`.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 20 % de datos reservados (553 filas, estratificado):

| Metrica | Valor |
|---|---|
| F1-score | 0.6134 |
| Recall | 0.6514 |
| Precision | 0.5796 |
| ROC-AUC | 0.7119 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un clasificador lineal serializado en joblib y se ejecuta en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente; el tiempo de inferencia sobre cientos de filas es del orden de milisegundos.
- Cabe en cualquier equipo, incluidos portatiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones; por la naturaleza del modelo (regresion logistica sobre 10 columnas) se espera un coste despreciable frente al preprocesado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| employee-attrition-logistic-regression | Regresion logistica tabular | no disponible | no aplica | F1 0.6134, ROC-AUC 0.7119 | MIT | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables publicados en el mismo repositorio ni referencias a otros clasificadores de rotacion de empleados.

## Limitaciones y advertencias

- Validez restringida: el modelo solo es valido para poblaciones y periodos similares a los datos de entrenamiento; el comportamiento de los empleados cambia con las politicas de la empresa y el mercado laboral, por lo que requiere reentrenamiento periodico.
- Recall imperfecto: con un recall de 0.6514, aproximadamente un tercio de los empleados que abandonaran no son detectados.
- Correlacion, no causalidad: los coeficientes indican asociacion estadistica, no relaciones causales; no deben usarse para justificar decisiones disciplinarias o de despido.
- Variables omitidas: el dataset no incluye factores cualitativos como satisfaccion laboral o calidad de la relacion con el supervisor, que suelen ser determinantes en la rotacion.
- Sesgo demografico no evaluado: el autor declara que el modelo no ha sido probado frente a sesgos entre grupos demograficos, pese a incluir `Gender`, `City` y `Education` como variables de entrada.
- Uso comercial: la licencia MIT permite uso comercial, pero la ausencia de auditoria de sesgo y de validacion externa desaconseja su uso en decisiones de recursos humanos con efectos legales sobre personas.
- Tamano de muestra reducido (2.764 filas) y procedencia unica (Kaggle), lo que limita la generalizacion.

## Enlaces

- Hugging Face: https://huggingface.co/aarondino-ml/employee-attrition-logistic-regression
- Dataset de origen: https://www.kaggle.com/datasets/tejashvi14/employee-future-prediction
