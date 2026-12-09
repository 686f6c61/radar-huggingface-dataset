# IMELDA04/prediksi-attrition-logistic-regression

## Resumen

Prediksi Attrition (Turnover) Karyawan es un modelo de clasificación tabular publicado en Hugging Face por el usuario IMELDA04, orientado a predecir el riesgo de rotación voluntaria de empleados (attrition) en el contexto de recursos humanos. El modelo se distribuye como un artefacto serializado con joblib y se integra en el ecosistema scikit-learn, por lo que no se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un clasificador clásico de machine learning entrenado sobre datos tabulares.

La model card indica que el artefacto principal se basa en un `RandomForestClassifier`, aunque el identificador del repositorio y el nombre del fichero de pesos (`model_saya.joblib`) sugieren un posible origen en una regresión logística. Esta discrepancia entre el nombre del repositorio y la descripción interna debe tenerse en cuenta al evaluar el modelo. El conjunto de datos de entrenamiento es el IBM HR Analytics Employee Attrition & Performance, con 1.470 filas y 7 variables de entrada de tipo categórico.

El modelo es relevante únicamente como ejemplo didáctico o como punto de partida para proyectos de analítica de RR. HH. a pequeña escala. Su utilidad en producción es limitada: el rendimiento reportado muestra un recall bajo (0,36) y un F1 de 0,47, lo que indica dificultades para identificar correctamente a los empleados que realmente abandonan la empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de scikit-learn (la model card indica `RandomForestClassifier`; el nombre del repositorio sugiere regresión logística) |
| Parametros totales | no disponible (modelo clásico, no neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 7 características) |
| Tipos de cuantizacion | no disponible (serialización joblib) |
| Idiomas soportados | id (indonesio) |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario supervisado de tipo tabular. Según la model card, se emplea un `RandomForestClassifier` de scikit-learn, aunque el nombre del repositorio (`prediksi-attrition-logistic-regression`) apunta a una regresión logística. El pipeline incluye un escalador (`scaler.joblib`) y una lista de nombres de características (`feature_names.joblib`), lo que sugiere un preprocesado previo con estandarización y codificación de variables categóricas.

El entrenamiento se realizó sobre el dataset público IBM HR Analytics Employee Attrition & Performance, disponible en Kaggle, con 1.470 registros y 7 variables de entrada: `BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus` y `OverTime`. La variable objetivo es `Attrition`, codificada como 1 (el empleado abandona) o 0 (permanece). No se documenta el uso de validación cruzada, búsqueda de hiperparámetros, técnicas de balanceo de clases ni ningún proceso de ajuste fino adicional. La evaluación se realizó con `scikit-learn==1.6.1`.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de que un empleado abandone la empresa a partir de 7 variables categóricas.
- Integración con scikit-learn: el artefacto joblib puede cargarse y utilizarse dentro de pipelines de Python.
- Preprocesado incluido: el repositorio incluye un escalador y la lista de nombres de características, lo que facilita la reproducibilidad del pipeline.
- Metadatos del modelo: el fichero `metadata.joblib` permite recuperar información adicional sobre el entrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- Capacidad multilingüe: no aplica; el modelo opera sobre variables categóricas y su documentación está en indonesio.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Análisis exploratorio de rotación en RR. HH.: el modelo permite obtener una primera estimación del riesgo de abandono por empleado y priorizar entrevistas de retención en equipos con mayor probabilidad estimada.
- Prototipado académico: sirve como ejemplo reproducible de pipeline de clasificación tabular con scikit-learn, útil en cursos de analítica de datos o de machine learning aplicado.
- Segmentación de plantilla para campañas internas: combinando la probabilidad estimada con variables como `OverTime` o `JobRole`, se pueden diseñar acciones de retención segmentadas.
- Monitorización de indicadores de clima laboral: integrado en un dashboard interno, el modelo puede alimentar alertas cuando la probabilidad estimada de attrition supera un umbral definido por el equipo de RR. HH.
- Validación de hipótesis sobre factores de rotación: el modelo permite comprobar qué variables categóricas tienen mayor peso en la predicción, orientando análisis causales posteriores.
- Base para modelos más complejos: puede utilizarse como baseline frente al que comparar modelos de gradient boosting o redes neuronales tabulares en el mismo dataset.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de prueba, con `scikit-learn==1.6.1`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,86 |
| Precision | 0,65 |
| Recall | 0,36 |
| F1-Score | 0,47 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa aproximadamente 0,5 GB y la inferencia es prácticamente instantánea en CPU.
- Opciones de despliegue: carga directa con `joblib` en Python, integración en pipelines de scikit-learn, exposición mediante FastAPI o Flask, o inclusión en un notebook de Jupyter.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (clasificador tabular con 7 características), la latencia por predicción es del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la información proporcionada. Como referencia conceptual, podría compararse con clasificadores tabulares estándar de scikit-learn (regresión logística, gradient boosting, XGBoost) entrenados sobre el mismo dataset IBM HR Analytics, pero no se han encontrado resultados publicados que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prediksi Attrition (este modelo) | no disponible | no aplica | Accuracy 0,86 / F1 0,47 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: el recall de 0,36 indica que el modelo pasa por alto a una parte importante de los empleados que realmente abandonan, lo que reduce su utilidad para acciones preventivas.
- Desbalanceo de clases no documentado: la clase positiva (attrition) suele ser minoritaria en este dataset; no se indica si se aplicaron técnicas de balanceo.
- Ambigüedad sobre la arquitectura: la model card menciona `RandomForestClassifier`, pero el nombre del repositorio apunta a una regresión logística; conviene inspeccionar el artefacto antes de usarlo en producción.
- Sesgos potenciales: al entrenarse sobre un dataset histórico de IBM, el modelo puede reproducir sesgos de género, departamento o rol presentes en los datos originales.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.
- Limitaciones de idioma y contexto: el modelo no procesa texto libre; solo acepta las 7 variables categóricas documentadas.
- Licencia no disponible: no se especifica licencia, por lo que no se recomienda su uso comercial sin contactar previamente con el autor.
- Dataset pequeño: 1.470 filas y 7 características limitan la capacidad de generalización a otras organizaciones.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto personal sin soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/IMELDA04/prediksi-attrition-logistic-regression
- Dataset original (Kaggle): https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Documentación de scikit-learn: https://scikit-learn.org/stable/
- Documentación de joblib: https://joblib.readthedocs.io/
