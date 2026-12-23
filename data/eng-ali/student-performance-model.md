# Eng-Ali/student-performance-model

## Resumen

`Eng-Ali/student-performance-model` es un modelo de regresión tabular publicado en Hugging Face por el usuario Eng-Ali el 20 de diciembre de 2026. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un estimador `LinearRegression` de scikit-learn (versión 1.6.1) serializado con joblib, entrenado para predecir un índice de rendimiento académico (Performance Index) en una escala de 10 a 100 a partir de hábitos de estudio.

El problema que resuelve es acotado y bien definido: dado un conjunto de cinco características numéricas y categóricas (horas de estudio, puntuaciones previas, cuestionarios de práctica resueltos y participación en actividades extracurriculares), devuelve una estimación continua del rendimiento del estudiante. El conjunto de entrenamiento declarado contiene 10.000 registros del dataset `Eng-Ali/student-performance`.

Su relevancia es limitada en el contexto de la IA open source actual: es un ejemplo didáctico de pipeline tabular completo (estandarización, codificación one-hot, entrenamiento, métricas y publicación), no una herramienta de propósito general. El repositorio ocupa 0,0 GB, tiene 0 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión lineal (scikit-learn 1.6.1, `LinearRegression`) |
| Parametros totales | 6 coeficientes más 1 término independiente (5 características de entrada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (no aplica; los coeficientes son de precisión completa en el `.pkl`) |
| Idiomas soportados | Inglés (documentación y nombres de campo; el modelo no procesa texto libre) |
| Licencia | MIT |
| Formato de pesos | Pickle de joblib (`linear_regression_model.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es una regresión lineal ordinaria de scikit-learn. El modelo recibe cinco valores en un orden fijo: `Hours Studied`, `Previous Scores` y `Sample Question Papers Practiced` estandarizados mediante `(x - mean) / std`, seguidos de dos indicadores one-hot para `Extracurricular Activities` en el orden `[No, Yes]`. Los estadísticos declarados para la estandarización son media 4,9929 y desviación estándar 2,5892 para horas de estudio; media 69,4457 y desviación estándar 17,3423 para puntuaciones previas; y media 4,5833 y desviación estándar 2,8672 para cuestionarios de práctica.

El entrenamiento se realizó sobre 10.000 registros del dataset `Eng-Ali/student-performance`. No se documenta partición de entrenamiento/validación, número de épocas (no aplica en un modelo cerrado), proceso de regularización ni búsqueda de hiperparámetros. Tampoco se menciona RLHF, DPO ni ninguna técnica de ajuste por preferencias, algo esperable en un estimador lineal.

La innovación técnica destacable es nula más allá del propio pipeline: la propia model card advierte de que la métrica R² de 0,987 y el error absoluto medio de 1,74 puntos se midieron sobre el conjunto completo de datos, incluidos los registros de entrenamiento, por lo que están sesgadas al alza y no constituyen una estimación válida de generalización. El autor identifica como factores de mayor peso las puntuaciones previas y, en segundo lugar, las horas de estudio.

## Capacidades

- Predicción numérica de una variable continua (índice de rendimiento de 10 a 100) a partir de 5 características tabulares.
- Requiere preprocesado manual por parte del usuario: estandarización z-score de tres variables y codificación one-hot de la variable categórica en el orden exacto `[No, Yes]`.
- No soporta generación de texto, razonamiento, código ni matemáticas simbólicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües reales: solo procesa valores numéricos e indicadores binarios; los únicos textos son nombres de campo en inglés y un fragmento de documentación en árabe.
- No dispone de modo de pensamiento, visión ni audio.
- Inferencia síncrona y de coste constante por llamada (evaluación de una combinación lineal).

## Casos de uso

- Prototipado educativo: estimar de forma rápida el rendimiento esperado de un estudiante nuevo a partir de sus horas de estudio y calificaciones previas, integrándolo en un cuaderno Jupyter mediante la carga del `.pkl` con `joblib.load`.
- Ejercicio docente de pipelines de machine learning: sirve como ejemplo reproducible de estandarización, codificación one-hot, entrenamiento con scikit-learn y publicación en Hugging Face, útil en cursos de introducción a la ciencia de datos.
- Cuadro de mando académico exploratorio: alimentar un panel interno que muestre predicciones agregadas por curso o asignatura, siempre que los datos cumplan el mismo esquema de cinco variables que el dataset de origen.
- Simulación de escenarios de estudio: variar las horas de estudio con el resto de variables fijas para ilustrar, de forma lineal, cómo cambia la predicción (por ejemplo, el ejemplo de la model card predice aproximadamente 91 para 7 horas de estudio y 99 de puntuación previa).
- Análisis de sensibilidad de características: inspeccionar los coeficientes del estimador para cuantificar cuánto aporta cada variable al índice, lo que en el modelo se traduce en mayor influencia de las puntuaciones previas.
- Pruebas de integración en un backend: validar un endpoint de inferencia tabular ligero (un pickle de pocos kilobytes) antes de sustituirlo por un modelo más complejo con el mismo esquema de entrada.
- Benchmark mínimo de referencia: usar la combinación lineal como línea base contra la que comparar modelos no lineales (gradient boosting, redes tabulares) sobre el mismo dataset.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| R² | 0,987 | Dataset completo (incluye datos de entrenamiento) |
| Error absoluto medio (MAE) | 1,74 puntos | Dataset completo (incluye datos de entrenamiento) |

La propia model card advierte que ambas métricas están calculadas sobre el conjunto completo, con las filas de entrenamiento incluidas, por lo que no reflejan el rendimiento en datos no vistos. No hay comparación con otras arquitecturas ni informe de generalización en datos retenidos.

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en términos significativos; el artefacto es un pickle de pocos kilobytes y la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; no se requiere GPU para un modelo de regresión lineal de scikit-learn.
- Cabida en GPU de consumo: irrelevante; funciona en cualquier CPU moderna, incluidos portátiles y máquinas sin acelerador.
- Opciones de despliegue: `joblib` sobre Python con scikit-learn 1.6.1 (versión documentada por el autor), u otros runtimes compatibles con el formato pickle. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles de forma explícita; por la naturaleza de una evaluación de producto escalar de 5 entradas, la latencia esperada es del orden de microsegundos a milisegundos por predicción en CPU. No se publican cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Eng-Ali/student-performance-model | Regresión lineal (scikit-learn) | 5 características tabulares | No aplica | R² 0,987 y MAE 1,74 en dataset completo | MIT | Hugging Face, 0 descargas |
| Modelos de regresión tabular con gradient boosting (por ejemplo XGBoost o LightGBM) sobre el mismo dataset | Árboles potenciados | Mismas características tabulares | No aplica | No evaluado aquí | Depende de la librería | No disponible como comparación directa en la información proporcionada |
| Modelos de base tabulares (por ejemplo arquitecturas tipo TabPFN) | Transformer tabular | Tabla completa en contexto | No disponible | No evaluado | Depende del autor | No disponible como comparación directa en la información proporcionada |

No se dispone de métricas comparables de alternativas sobre el mismo conjunto de datos en la información proporcionada; la comparativa anterior es de categoría, no de resultados.

## Limitaciones y advertencias

- Las métricas publicadas (R² 0,987, MAE 1,74) se midieron sobre el conjunto completo e incluyen las filas de entrenamiento, por lo que sobrestiman la capacidad real de generalización. No hay estimaciones sobre datos retenidos ni validación cruzada.
- El modelo es lineal: solo captura relaciones aditivas entre las cinco características y el índice de rendimiento. Ignora interacciones, umbrales y efectos no lineales evidentes en datos educativos.
- El orden y el formato de las entradas es rígido: estandarización previa con los parámetros de la model card y one-hot en orden `[No, Yes]`. Un error de orden o de escala produce predicciones erróneas sin aviso.
- El índice de rendimiento está acotado entre 10 y 100, pero una regresión lineal no garantiza que las predicciones queden dentro de ese rango para entradas extremas.
- Sesgos conocidos: modela el rendimiento únicamente a partir de tres variables numéricas y una binaria (actividades extracurriculares), omitiendo factores socioeconómicos, calidad docente o dificultad del currículum. Puede reproducir sesgos del dataset de origen, que no se describe en elemento alguno de la model card.
- El dataset de entrenamiento y el modelo comparten autor; no hay documentación sobre su procedencia, recogida o posible generación sintética.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de extrapolación silenciosa fuera del dominio de los datos (por ejemplo, horas de estudio de 20 o puntuaciones previas de 120).
- Limitaciones de idioma: la única entrada es numérica y binaria; los textos de la model card están en inglés y árabe.
- Restricciones de licencia: MIT, permisiva para uso comercial y modificación, con la obligación de conservar el aviso de copyright y la licencia.
- Caveats para producción: el formato `pickle`/joblib es un riesgo de seguridad al tratarse de un archivo deserializable; además, se debe fijar la versión de scikit-learn (1.6.1) para evitar problemas de compatibilidad al cargar el artefacto. El proyecto no está mantenido funcionalmente y no hay pruebas, versionado de datos ni documentación de reproducibilidad.

## Enlaces

- Hugging Face, modelo: https://huggingface.co/Eng-Ali/student-performance-model
- Hugging Face, dataset: https://huggingface.co/datasets/Eng-Ali/student-performance
- No se han encontrado otros enlaces (papers, blogs, repositorios ni demos) en la información disponible.
