# bale53/heart-failure-prediction

## Resumen

Heart Failure Mortality Risk es un modelo de clasificación tabular publicado por Bader Ale (usuario `bale53`) que estima el riesgo de fallecimiento durante el seguimiento de pacientes con insuficiencia cardíaca a partir de 11 variables clínicas basales. No es una red neuronal ni un modelo de lenguaje: se trata de un pipeline de scikit-learn compuesto por un `StandardScaler` seguido de una regresión logística, serializado con joblib y distribuido a través de Hugging Face Hub.

El modelo se entrena sobre el conjunto de datos Heart Failure Clinical Records de la UCI (299 pacientes, Faisalabad, Pakistán, 2015), con una tasa de mortalidad del 32 %. La decisión de diseño más destacable es la exclusión deliberada de la columna `time` (duración del seguimiento), que filtra la etiqueta y no está disponible en el momento de la predicción; el autor la elimina para evitar fuga de información.

Es relevante como ejemplo didáctico de buenas prácticas en machine learning clínico tabular: selección de modelo por validación cruzada estratificada, ponderación de clases para priorizar el recall en la detección de fallecimientos y advertencia explícita de que no es un dispositivo médico. Su utilidad práctica es formativa y de portafolio, no clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: `StandardScaler` + `LogisticRegression` |
| Parametros totales | 11 coeficientes + 1 término independiente (12 parámetros aprendidos); más medias y desviaciones del escalador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 11 características) |
| Tipos de cuantizacion | No disponible (modelo serializado en joblib; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (serialización joblib de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura es una regresión logística binaria con regularización L2, hiperparámetro `C=10` y `class_weight="balanced"`, precedida de un `StandardScaler` que estandariza las 11 características de entrada. La ponderación de clases equilibra el peso de fallecidos y supervivientes, lo que desplaza el umbral de decisión hacia la detección de muertes (mayor recall) a costa de la precisión, y tiene como consecuencia que la salida sea una puntuación de riesgo y no una probabilidad calibrada.

El entrenamiento se realizó sobre 239 pacientes (split estratificado 80/20, `random_state=42`), con 60 pacientes reservados para test. La selección del algoritmo se hizo mediante validación cruzada estratificada de 5 particiones comparando ROC-AUC frente a Random Forest y Gradient Boosting. No hay datos de preentrenamiento, ajuste fino, RLHF ni DPO, dado que no es un modelo generativo. Los coeficientes estandarizados más influyentes son creatinina sérica (+1,08), fracción de eyección (−0,78) y edad (+0,48).

## Capacidades

- Clasificación binaria tabular: predice riesgo de muerte durante el seguimiento a partir de 11 variables clínicas.
- Salida de puntuación de riesgo mediante `predict_proba`, sin calibración probabilística.
- Manejo de desequilibrio de clases gracias a `class_weight="balanced"`.
- Entrada estrictamente numérica y estructurada; no procesa texto, imágenes ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento.
- Integración directa en pipelines de Python con scikit-learn y pandas.

## Casos de uso

- Docencia y formación en machine learning clínico: sirve como ejemplo reproducible de pipeline completo (EDA, selección de modelo, validación cruzada, evaluación) para cursos de ciencia de datos aplicada a salud.
- Prototipado de aplicaciones de riesgo cardiovascular: permite construir demos interactivas en el navegador (el autor publica una en Hugging Face Spaces) para ilustrar cómo se consume un modelo tabular desde una interfaz web.
- Referencia de evaluación de fuga de datos: el caso de la columna `time` es un ejemplo concreto para enseñar a detectar variables que filtran la etiqueta en conjuntos de datos clínicos.
- Benchmark interno de pipelines tabulares: al incluir métricas de regresión logística, Random Forest y Gradient Boosting sobre el mismo split, sirve como línea base para comparar nuevos modelos sobre el dataset de la UCI.
- Integración en cuadernos de análisis exploratorio: el modelo se carga con `joblib.load` y `hf_hub_download` en pocas líneas, lo que facilita su uso en notebooks de investigación educativa.
- Pruebas de integración de extremo a extremo en MLOps: al ser un artefacto pequeño (repo de 0,0 GB) y con dependencia fija (`scikit-learn==1.9.1`), es útil para validar pipelines de empaquetado, versionado y despliegue de modelos tabulares.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (split 80/20, `random_state=42`, 60 pacientes en test):

| Modelo | CV ROC-AUC | Test ROC-AUC | Test accuracy | Test recall |
|---|---|---|---|---|
| Regresión logística (seleccionada) | 0,804 | 0,734 | 0,683 | 0,526 |
| Random Forest | 0,784 | 0,801 | 0,717 | 0,632 |
| Gradient Boosting | 0,746 | 0,779 | 0,717 | 0,316 |

El autor advierte que, con solo 60 pacientes en test, las métricas de test son ruidosas. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y ocupa unos pocos kilobytes en memoria.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo de consumo: funciona en CPU de portátil, Raspberry Pi y entornos serverless.
- Opciones de despliegue: Python con `scikit-learn==1.9.1` y `joblib`; también es posible servirlo con FastAPI, Flask, BentoML o como Space de Hugging Face.
- Latencia y throughput: no se publican cifras; para una regresión logística de 11 características la inferencia por muestra es del orden de microsegundos en CPU, aunque este dato no está documentado por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | ROC-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bale53/heart-failure-prediction | Regresión logística | 11 variables clínicas | 0,734 | MIT | Hugging Face Hub |
| Random Forest (mismo estudio) | Ensemble de árboles | 11 variables clínicas | 0,801 | No disponible como artefacto independiente | Solo métricas en la model card |
| Gradient Boosting (mismo estudio) | Boosting de árboles | 11 variables clínicas | 0,779 | No disponible como artefacto independiente | Solo métricas en la model card |

No se dispone de información sobre otros modelos públicos comparables sobre el mismo dataset en la documentación proporcionada.

## Limitaciones y advertencias

- Proyecto educativo y de portafolio: el propio autor indica que no es un dispositivo médico y no debe usarse para decisiones clínicas.
- Cohorte pequeña y de un único centro (299 pacientes, Faisalabad, 2015), sin validación externa.
- Las puntuaciones de riesgo no están calibradas; no deben interpretarse como probabilidades absolutas.
- Métricas de test calculadas sobre solo 60 pacientes, por lo que su variabilidad es alta.
- Sesgos potenciales derivados de la población de origen (una sola región geográfica, un solo hospital) que pueden no generalizar a otras poblaciones.
- Dependencia fija de `scikit-learn==1.9.1`; versiones distintas pueden romper la carga del artefacto joblib.
- Licencia MIT permite uso comercial del código, pero eso no elimina las advertencias clínicas ni las obligaciones regulatorias aplicables a software sanitario.
- No procesa texto ni datos no estructurados; requiere las 11 variables exactas en el formato esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bale53/heart-failure-prediction
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/bale53/heart-failure-risk
- Código en GitHub: https://github.com/baderale/Heart-Failure-Prediction
- Dataset UCI Heart Failure Clinical Records: https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records
- Paper de referencia (Chicco & Jurman, BMC Medical Informatics and Decision Making, 2020): no disponible como enlace directo en la información proporcionada
- Página del autor: https://baderale.github.io
