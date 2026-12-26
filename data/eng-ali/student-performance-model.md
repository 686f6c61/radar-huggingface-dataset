# Eng-Ali/student-performance-model

## Resumen

`Eng-Ali/student-performance-model` es un modelo de regresión tabular publicado por Eng-Ali (Ali Mothher) en Hugging Face. Se trata de una regresión lineal entrenada con scikit-learn sobre un conjunto de datos propio de 10.000 registros de estudiantes, cuyo objetivo es predecir el índice de rendimiento académico (escala de 10 a 100) a partir de hábitos de estudio. No es un modelo de lenguaje ni una red neuronal: es un estimador lineal serializado en `joblib` cuya relevancia es documental y educativa, útil como ejemplo reproducible de extremo a extremo (dataset propio, pipeline de preprocesado y model-index) en tareas de analítica educativa.

La entrada consta de cuatro variables: horas de estudio, puntuación previa, número de cuestionarios de práctica realizados y participación en actividades extracurriculares (Yes/No codificada como dos columnas indicadoras). Las tres variables numéricas se estandarizan obligatoriamente con media y desviación estándar fijas que el autor publica en la model card.

El autor reporta un R² de 0,987 y un MAE de 1,75 puntos en validación cruzada de 5 particiones, cifras muy cercanas a las obtenidas sobre el conjunto completo (R² 0,987, MAE 1,74), lo que sugiere ausencia de sobreajuste severo. El modelo se distribuye con licencia MIT y está disponible únicamente en inglés y en formato pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (scikit-learn, `sklearn.linear_model`) |
| Parametros totales | No disponible (4 caracteristicas de entrada mas las dos columnas indicadoras de actividad extracurricular; los coeficientes exactos no se publican) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | Ingles (etiqueta `en`); la model card esta redactada en arabe e ingles |
| Licencia | MIT |
| Formato de pesos | Pickle de joblib (`linear_regression_model.pkl`) |

## Arquitectura y entrenamiento

El modelo es una regresión lineal convencional de scikit-learn, sin capas ocultas ni componentes de atención. El preprocesado aplicado al entrenar consiste en dos pasos: estandarización de los tres campos numéricos mediante `(valor - media) / desviación estándar`, con medias y desviaciones fijas (horas de estudio: 4,9929 y 2,5892; puntuaciones previas: 69,4457 y 17,3423; cuestionarios practicados: 4,5833 y 2,8672), y codificación one-hot del campo de actividades extracurriculares en dos columnas, `No` y `Yes`. El orden de las características en la matriz de entrada es el descrito en el código de uso de la model card.

El entrenamiento se realizó sobre el dataset `Eng-Ali/student-performance`, de 10.000 registros. El autor evaluó el modelo con validación cruzada de 5 particiones y comparó los resultados con el ajuste sobre el conjunto completo, reportando valores prácticamente idénticos (R² 0,987 frente a 0,987; MAE 1,75 frente a 1,74). La model card señala además que los factores con mayor peso predictivo son, en ese orden, las puntuaciones previas y las horas de estudio. No se describe ningún tipo de regularización (Ridge, Lasso o similar), de ajuste de hiperparámetros ni de validación adicional.

## Capacidades

- Predicción de regresión escalar: estima un índice de rendimiento académico en el rango de 10 a 100 a partir de cuatro características del estudiante.
- Interpretabilidad directa: al ser un modelo lineal, los coeficientes permiten leer el signo y la magnitud del efecto de cada variable estandarizada.
- Evaluación ligera: inferencia en una sola pasada sobre filas tabulares, sin requisitos de GPU.
- Ejecución local: se carga con `joblib` tras descargar el artefacto con `huggingface_hub`, y requiere solo `scikit-learn`, `joblib` y `huggingface_hub`.
- Entrada codificada en one-hot para la variable categórica de actividades extracurriculares (columnas `No` y `Yes`).
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta modos de razonamiento explícito ni planificación multi-paso.
- Capacidades multilingües: no aplica; la salida y la interfaz son numéricas, pero la documentación y las etiquetas están en inglés (y árabe en la model card).

## Casos de uso

- Analítica académica descriptiva: predecir el índice de rendimiento esperado de un estudiante a partir de datos ya recogidos por el centro (horas de estudio, notas previas, cuestionarios de práctica y actividades extracurriculares), para detectar perfiles de bajo rendimiento antes de una evaluación.
- Sistemas de alerta temprana: integrar el `predict` en un script nocturno que puntúe cada fila de una tabla de expedientes y marque como riesgo los casos con predicción por debajo de un umbral (por ejemplo, 40), enviando avisos al tutor. Es adecuado porque el modelo requiere solo tres variables numéricas y un booleano, disponibles en la mayoría de sistemas de gestión académica.
- Análisis de sensibilidad de hábitos de estudio: fijar puntuaciones previas y actividades y variar las horas de estudio para calcular cuánto sube o baja el rendimiento esperado. El coeficiente lineal estandarizado se interpreta como puntos de índice por desviación estándar de la variable.
- Prototipado y docencia de pipelines de machine learning: el repositorio incluye el dataset propio, el método de preprocesado, las métricas y el código de carga. Es un ejemplo reproducible de extremo a extremo para enseñar el flujo datos -> preprocesado -> ajuste -> serialización -> carga en Hugging Face.
- Comparativa de modelos tabulares: se puede usar como línea base (baseline) lineal frente a árboles o modelos de boosting; un R² de 0,987 con una regresión lineal indica que la relación subyacente en este dataset es en gran medida lineal, de modo que cualquier modelo más complejo debe justificar su coste frente a una referencia tan alta.
- Estimación de impacto de intervenciones educativas bajo supuestos: evaluar cómo cambiaría la predicción si un estudiante pasara de `No` a `Yes` en actividades extracurriculares o hiciera más cuestionarios de práctica. Debe presentarse como correlación, no como relación causal.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, campo `verified: false` en el model-index):

| Metrica | Conjunto | Valor |
|---|---|---|
| R2 | Student Performance, 5-fold cross-validation (split `train`) | 0,987 |
| MAE | Student Performance, 5-fold cross-validation (split `train`) | 1,75 |
| R2 | Conjunto completo (incluye filas de entrenamiento) | 0,987 |
| MAE | Conjunto completo (incluye filas de entrenamiento) | 1,74 |
| R2 | 5-fold cross-validation tras eliminar 588 filas duplicadas | 0,986 |

Ejemplos de predicción aportados por el autor en la model card:

| Horas de estudio | Puntuacion previa | Cuestionarios | Actividad extracurricular | Prediccion |
|---|---|---|---|---|
| 7 | 99 | 1 | Yes | 90,6 |
| 9 | 60 | 9 | No | 57,6 |
| 5 | 70 | 5 | Yes | 56,2 |
| 2 | 45 | 0 | No | 20,7 |

No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: 0. El artefacto es un pickle de un regresor lineal y el tamaño del repositorio es de 0,0 GB; la ejecución es completamente en CPU.
- GPU recomendadas: ninguna. No se requiere aceleración por hardware.
- Cabe en cualquier equipo, incluido un portátil sin GPU o incluso un entorno de microcontrolador con Python, dado el tamaño del modelo.
- Opciones de despliegue: carga directa con `joblib.load()` en Python 3 tras `pip install scikit-learn joblib huggingface_hub`; integración dentro de un servicio FastAPI/Flask o de un script por lotes; exportación a otro formato no documentada.
- Latencia y throughput: no publicados. En un regresor lineal de este tamaño, la inferencia se resuelve con una matriz de producto punto, por lo que el coste dominante es el propio framework de Python.

## Comparativa con modelos similares

No se han podido comparar resultados con alternativas porque el autor no publica referencia de otros modelos en la model card y solo reporta el dataset propio.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eng-Ali/student-performance-model | Regresion lineal (sklearn) | No disponible | No aplica | MIT | Hugging Face, `joblib` |
| Alternativas de misma categoria | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La estandarización es obligatoria: la model card advierte de que si las tres variables numéricas no se normalizan con las medias y desviaciones exactas publicadas, las predicciones son incorrectas. El orden de las características en la matriz de entrada (tres numéricas estandarizadas seguidas de las columnas `No` y `Yes`) también debe respetarse.
- Dependencia de cuatro variables únicamente: el modelo ignora cualquier factor no recogido (contexto socioeconómico, asistencia, estado emocional, profesorado, etc.), de modo que sus predicciones son una aproximación y no un diagnóstico.
- Teleología predictiva limitada: el R² de 0,987 se reporta sobre el propio dataset del autor (conjunto `train` en el model-index), sin evaluación independiente. El rendimiento sobre datos nuevos de otra institución o de otro país no está documentado.
- Filas duplicadas: la model card señala que el dataset contiene 588 filas duplicadas. Tras eliminarlas, el R² baja a 0,986, lo que indica que el efecto es pequeño pero que conviene depurar antes de reutilizar el dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo aquí es de extrapolación. La regresión lineal puede producir valores fuera del rango 10-100 si se introducen entradas atípicas (por ejemplo, horas de estudio muy elevadas o negativas).
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución del copyright. No hay restricciones adicionales documentadas en la model card.
- Para producción: conviene fijar por versión las medias y desviaciones usadas en la normalización, porque cualquier cambio en ellos cambia la predicción. También se recomienda añadir validación de rango en la entrada y un mecanismo de control de deriva (data drift).
- Idiomas: el model-index declara `en`. La model card está escrita en árabe e inglés, lo que puede dificultar la lectura a un público hispanohablante si no se consulta la traducción.
- No es un modelo de lenguaje: no se debe usar para tareas de NLP (generación, resumen, clasificación de texto) ni esperar de él garantías de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/student-performance-model
- Dataset asociado: https://huggingface.co/datasets/Eng-Ali/student-performance
- Perfil del autor: https://huggingface.co/Eng-Ali
- Codigo de uso y especificaciones: incluidos en la model card del enlace anterior
