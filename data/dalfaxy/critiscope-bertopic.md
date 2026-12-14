# Dalfaxy/critiscope-bertopic

## Resumen

CritiScope BERTopic es un conjunto de artefactos de modelado de temas (topic modeling) entrenado sobre críticas cinematográficas en francés del dataset `tblard/allocine`. No se trata de un modelo de lenguaje generativo, sino de un pipeline BERTopic serializado que incluye el modelo de temas, las tablas de temas y sentimiento, las críticas originales y sus embeddings. Lo desarrolla el usuario Dalfaxy como parte de la aplicación CritiScope, publicada en GitHub.

El sistema agrupa 19.112 críticas del split de entrenamiento en 29 temas, usando embeddings generados con `intfloat/multilingual-e5-large-instruct` y una instrucción de codificación orientada al género y al sujeto de la crítica. Las etiquetas de los temas fueron generadas con `gemini-3.1-flash-lite` y validadas por aprobación humana. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors para la serialización del modelo BERTopic.

Su relevancia es acotada: es un artefacto de análisis reproducible para un dominio y un idioma concretos (francés, críticas de cine), útil para quien quiera replicar el análisis temático y la asociación tema-sentimiento de CritiScope, no como componente general de NLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERTopic (clustering sobre embeddings + reducción de dimensionalidad; detalles internos no disponibles) |
| Parámetros totales | no disponible (el modelo de embeddings subyacente es `intfloat/multilingual-e5-large-instruct`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (serialización BERTopic) |

## Arquitectura y entrenamiento

El artefacto es un modelo BERTopic serializado. BERTopic combina un modelo de embeddings de frases con reducción de dimensionalidad y clustering para descubrir temas latentes en un corpus; la model card no detalla los hiperparámetros concretos de UMAP/HDBSCAN ni el algoritmo de clustering empleado, por lo que ese nivel de detalle queda como no disponible. Los embeddings se generan con `intfloat/multilingual-e5-large-instruct` aplicando un prefijo o instrucción orientada al género y al sujeto de la crítica, definido en el fichero `embedding.json` del repositorio.

El corpus de entrenamiento son 19.112 críticas del split de train de `tblard/allocine`, tomadas como muestra aleatoria. El resultado son 29 temas, con un 37 % de críticas fuera de clúster antes de la reasignación mediante `reduce_outliers`. Se calculó además la asociación entre tema y sentimiento: V de Cramér = 0,51, con 5 temas significativamente más negativos y 16 más positivos. Las etiquetas de los temas las generó `gemini-3.1-flash-lite` y fueron validadas por aprobación. No se documenta entrenamiento con RLHF ni DPO, algo que no aplica a este tipo de artefacto.

## Capacidades

- Asignación de temas: transforma un texto de crítica en uno de los 29 temas aprendidos, siempre que se codifique con el mismo modelo de embeddings y el mismo prefijo que en el entrenamiento.
- Análisis de sentimiento asociado a tema: el repositorio incluye tablas de temas y de sentimiento que permiten cruzar ambos ejes.
- Recuperación de corpus y embeddings: incluye las críticas y sus embeddings precalculados, lo que facilita reproducir el análisis sin reencodificar.
- Ámbito lingüístico restringido al francés; no se declara soporte multilingüe aunque el modelo de embeddings subyacente sea multilingüe.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni modo thinking; no es un modelo de lenguaje.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Análisis de opinión cinematográfica: agrupar un lote de críticas en francés en los 29 temas del modelo para identificar de qué se habla (interpretación, guion, fotografía, etc.) y cruzar con el sentimiento predominante.
- Replicación de la aplicación CritiScope: cargar el modelo con `BERTopic.load("bertopic")` y usar `transform` sobre nuevas críticas para extender el análisis publicado en el repositorio GitHub del proyecto.
- Investigación académica sobre reseñas: usar el corpus de 19.112 críticas y sus embeddings como base reproducible para estudios de topic modeling en francés.
- Monitorización de recepción de estrenos: procesar críticas nuevas de un título concreto y comparar su distribución temática y de sentimiento con los patrones del corpus de entrenamiento.
- Etiquetado temático para sistemas de recomendación o búsqueda: enriquecer críticas con etiquetas de tema para filtrar o agrupar contenidos por aspectos mencionados.
- Docencia y demostración de BERTopic: ejemplo completo de pipeline con serialización safetensors, instrucciones de embedding y validación de etiquetas, útil para enseñar el flujo completo de topic modeling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas del análisis: 29 temas, 37 % de outliers antes de reasignación y V de Cramér = 0,51 entre tema y sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el coste dominante es el modelo de embeddings `intfloat/multilingual-e5-large-instruct`, que requiere una GPU con memoria suficiente para un modelo de esa familia (no se detalla el tamaño exacto en la información disponible).
- GPU recomendadas: no disponible; para el tamaño de embeddings de la familia e5-large, una GPU consumer de gama media-alta sería suficiente en la práctica, aunque no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí para la fase de embeddings, sin confirmación en la documentación.
- Opciones de despliegue: carga mediante la librería `bertopic` (`BERTopic.load`) y codificación con la librería de embeddings correspondiente; no se documentan servidores de inferencia tipo vLLM, TGI u Ollama, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Temas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CritiScope BERTopic | Artefacto BERTopic sobre Allociné | fr | 29 | no disponible | Hugging Face (Dalfaxy/critiscope-bertopic) |
| BERTopic base (sin entrenar) | Librería de topic modeling | multilingüe (según embeddings) | configurable | MIT (librería) | PyPI / GitHub |
| Otros modelos BERTopic sobre reseñas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas concretas comparables con métricas publicadas; la comparación se limita a la librería BERTopic genérica.

## Limitaciones y advertencias

- Dominio y idioma restringidos: entrenado solo con críticas de cine en francés; su aplicación a otros dominios o idiomas no está validada.
- Dependencia estricta del prefijo de embedding: para predecir un tema hay que usar el mismo modelo y el mismo prefijo definidos en `embedding.json`; cualquier desviación invalida la asignación.
- Un 37 % de críticas quedaron fuera de clúster antes de la reasignación, lo que indica que una parte del corpus no encaja bien en los 29 temas.
- Etiquetas de temas generadas por un modelo (`gemini-3.1-flash-lite`) y validadas por aprobación: pueden contener imprecisiones o sesgos heredados del generador.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asignaciones temáticas erróneas en textos atípicos o muy cortos.
- Sin benchmarks públicos ni métricas de calidad de clustering más allá de las internas citadas; la evaluación externa es limitada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dalfaxy/critiscope-bertopic
- Repositorio GitHub de la aplicación CritiScope: https://github.com/Afdal-B/critiscope-allocine
- Dataset utilizado: https://huggingface.co/datasets/tblard/allocine
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-large-instruct
