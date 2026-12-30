# cine-labs/cine-embed-e5-enrich-v2

## Resumen
`cine-embed-e5-enrich-v2` es un modelo de embeddings de frases derivado de `intfloat/multilingual-e5-large-instruct` (MIT) mediante fine-tuning supervisado por contraste, desarrollado por cine-labs y publicado el 29 de diciembre de 2026. Su propósito es la similitud semántica y la recuperación de fichas de catálogos de cine y televisión a partir de consultas en texto libre en inglés y hebreo.

Se trata de un encoder XLM-RoBERTa con 559.890.432 parámetros totales y vectores de 1024 dimensiones (frente a 768 en la v1). La relevancia del modelo radica en que adapta un encoder multilingüe genérico al dominio cinematográfico con un corpus pequeño y específico: 2.356 fichas bilingües de películas y series, 2.073 consultas ancla y un pool de 8.181 títulos. Es una versión preview, y los propio autores advierten de que las métricas publicadas proceden únicamente del conjunto de desarrollo.

Su publicación se acompaña de la etiqueta `text-embeddings-inference` y compatibilidad con endpoints, lo que indica que el artefacto se ha empaquetado para despliegues de inferencia con TEI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer XLM-RoBERTa (base: intfloat/multilingual-e5-large-instruct) |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; la longitud máxima entrenada es 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors a precision completa) |
| Idiomas soportados | he (hebreo), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca sentence-transformers) |
| Dimension de embedding | 1024 |
| Tamano del repositorio | 2,3 GB |
| Modelo base | intfloat/multilingual-e5-large-instruct |
| Checkpoint publicado | v9-w0.85 (interpolacion de pesos con alpha 0,85) |

## Arquitectura y entrenamiento
El modelo reutiliza el backbone XLM-RoBERTa de `multilingual-e5-large-instruct`, de aproximadamente 560 millones de parámetros, especializado en extracción de características. Sobre ese encoder se aplicó un ajuste fino supervisado por contraste con temperatura 0,03, manteniendo congelados los embeddings de palabras. El entrenamiento se realizó durante 400 pasos con tamaño de lote 128, tasa de aprendizaje 2e-5 y semilla 42, con una longitud máxima de secuencia de 384 tokens. Los detalles exactos de la función de pérdida están marcados como pendiente de confirmar por los autores.

El corpus de ajuste es reducido: 2.356 fichas bilingües de películas y series, 2.073 consultas ancla y un pool de recuperación de 8.181 títulos. Los pesos publicados corresponden al checkpoint denominado `v9-w0.85`, resultante de una interpolación de pesos con alpha 0,85; los vectores de catálogo de las cabezas coinciden con estos pesos (coseno igual o superior a 0,9999 en las fichas muestreadas). En el lado de consulta se utiliza la instrucción `Instruct: Given a viewer's free-text request in Hebrew or English, retrieve the movies and TV shows that match it`, seguida de `Query: `. Los autores dejan pendiente de confirmar la plantilla exacta del lado del catálogo, aunque la v1 empleaba líneas `Title:` y `Overview:`.

## Capacidades
- Extraccion de embeddings de frases de 1024 dimensiones para similitud semántica y recuperación de información.
- Recuperación cross-lingue entre consultas en hebreo o inglés y fichas de catálogo en inglés.
- Similitud semántica consulta-documento mediante `model.similarity` y el pipeline `sentence-similarity`.
- Soporte de instrucciones en el lado de consulta mediante `prompt_name="query"` (formato e5-instruct).
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints de Hugging Face.
- Procesamiento de entradas de hasta 384 tokens en la distribución de entrenamiento.
- No soporta generación de texto, razonamiento conversacional, tool calling ni agentes: es un modelo exclusivamente de representación.
- No dispone de vision ni audio.

## Casos de uso
- Buscador semántico de catálogo audiovisual: indexar las fichas de películas y series con el modelo (funcionando como encoder bi-encoder), y recuperar títulos relevantes a partir de consultas del usuario en inglés o hebreo. Es adecuado porque se ha ajustado específicamente con pares consulta-ficha de cine y televisión.
- Recomendador basado en coseno entre vectores de títulos: dado un título de referencia, calcular el vector de su ficha y recuperar los vecinos más cercanos del índice vectorial para construir listas de "títulos similares" sin depender de etiquetas de género.
- Recuperación cross-lingue hebreo-inglés: usuarios que escriben su petición en hebreo recuperan fichas descritas en inglés, aprovechando el entrenamiento bilingüe (he, en) del corpus de ajuste.
- Deduplicación y agrupación de fichas de catálogo: calcular las similitudes entre fichas para detectar entradas repetidas o casi idénticas (por ejemplo, reediciones o versiones con el mismo título y sinopsis). La métrica Hardneg AUC de 0,740 respalda cierta capacidad de discriminación entre documentos muy parecidos.
- Filtrado semántico en pipelines de contenido: clasificar o priorizar fichas nuevas frente a consultas predefinidas, usando el modelo como primera etapa de recuperación dentro de un sistema de búsqueda de más etapas.
- Punto de partida para prototipar un buscador de plataforma OTT o mediateca con TEI: el empaquetado TEI y la licencia MIT permiten desplegar en infraestructura propia y evaluar rápidamente el ajuste al catálogo real.
- Evaluación de la calidad del catálogo mediante consultas de prueba: usar las consultas ancla del estilo de la evaluación del modelo para medir cobertura y recuperabilidad de la colección.

## Benchmarks y rendimiento
La model card publica únicamente métricas sobre el conjunto de desarrollo (2.073 anclas evaluadas frente a un pool de 8.181 títulos), y los autores indican que no son comparables con las métricas de `cine-embed-e5-enrich-v1`, que reportaba genre-Jaccard@5 en un conjunto reservado.

| Metrica (dev) | Valor |
|---|---|
| NDCG@10 | 0,188 |
| Hit@1 | 0,101 |
| Recall@10 | 0,302 |
| Ask-recall@10 | 0,881 |
| Hardneg AUC | 0,740 |

No hay datos de MMLU, HumanEval, GSM8K ni de tareas de generación, ya que el modelo es un encoder de embeddings. Tampoco existe todavía una comparación con conjuntos reservados frente a v1 u otros encoders.

## Requisitos de hardware
- Estimación de VRAM en inferencia con pesos en fp16: alrededor de 1,2 GB para los 560 millones de parámetros (más el overhead de activaciones y el índice), viable en cualquier GPU con 4 GB o más de memoria; con cuantización int8 bajaría a unos 0,6-0,7 GB, aunque el repositorio no incluye artefactos cuantizados.
- GPU recomendadas: cualquier GPU NVIDIA moderna para lotes pequeños (T4, L4, RTX 3060/3090/4090); para indexar grandes catálogos en paralelo, A10G, L40S, A100 u H100 reducen el tiempo de codificación.
- Cabe sin problema en GPU de consumidor: RTX 3060, 4060, 4070, 4080 y 4090 por margen amplio.
- Opciones de despliegue: `sentence-transformers` en Python, Text Embeddings Inference (TEI) para servidor HTTP, endpoints de Hugging Face, y exportación a ONNX o a llama.cpp/Ollama si se requieren entornos ligeros (aunque estos últimos no son el camino natural para un encoder bi-encoder).
- Latencia y throughput estimados: no disponibles en la ficha. Con lotes pequeños, un encoder de ~560 millones de parámetros en GPU consumer suele procesar decenas a centenares de textos por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto max. entrenado | Dimension | Licencia | Metricas | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-e5-enrich-v2 | 559,9 M | 384 | 1024 | MIT | NDCG@10 0,188; Hit@1 0,101 (dev) | Hugging Face, TEI, endpoints |
| intfloat/multilingual-e5-large-instruct (base) | ~560 M | 512 | 1024 | MIT | no disponible en esta ficha | Hugging Face, TEI, endpoints |
| cine-embed-e5-enrich-v1 (predecesor) | no disponible | no disponible | 768 | no disponible en esta ficha | genre-Jaccard@5 (conjunto reservado) | Hugging Face |
| Otros encoders multilingues tipo multilingua-e5 | ~280 M a ~560 M | 512 | 768-1024 | MIT (en e5) | no disponible en esta ficha | Hugging Face |

La comparación directa con v1 y con otros encoders queda marcada por los propios autores como pendiente: no se ha medido una evaluación conjunta en un conjunto reservado.

## Limitaciones y advertencias
- Es una versión preview: las métricas proceden solo del conjunto de desarrollo y no hay resultados sobre conjuntos reservados ni intervalo de confianza.
- El rendimiento de recuperación en dev es bajo en términos absolutos (Hit@1 de 0,101, Recall@10 de 0,302, NDCG@10 de 0,188); Ask-recall@10 de 0,881 sugiere que el modelo responde más a consultas concretas que a la ordenación fina.
- La longitud máxima de entrenamiento es de 384 tokens; entradas más largas quedan fuera de la distribución de entrenamiento.
- El entrenamiento solo cubre hebreo e inglés, y el lado del catálogo se ha ajustado con fichas en inglés; consultas en otros idiomas no están cubiertas por el entrenamiento.
- Depende de plantillas de entrada específicas: la instrucción del lado de la consulta y la ausencia de prefijo en el lado del catálogo. La plantilla del catálogo está marcada como pendiente de confirmar, lo que introduce riesgo de inconsistencia en producción.
- El checkpoint publicado es una interpolación de pesos (alpha 0,85), lo que añade una capa de complejidad no documentada en detalle.
- No hay evaluación de genéro-Jaccard@5 ni de la prueba en hebreo, ambas pendientes.
- Riesgo de alucinación no aplica en sentido estricto, porque el modelo no genera texto; el riesgo real es la recuperación de vecinos irrelevantes en catálogos fuera del dominio entrenado.
- Licencia MIT: permite uso comercial, pero los pesos heredan la licencia del modelo base, también MIT.
- Los autores no documentan sesgos culturales o de idioma; no hay información sobre composición demográfica del corpus de pares.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Predecesor citado en la model card: https://huggingface.co/cine-labs/cine-embed-e5-enrich-v1
- Biblioteca sentence-transformers: https://www.sbert.net/ (URL no citada en la model card; referencia general)
- Resultados de búsqueda web: las URLs devueltas (allocine.fr, cinemastpaul.fr, cinepolesud.fr, cineville.fr) son sitios de cine aportados por la búsqueda y no guarden relacion tecnica con el modelo; no se incluyen como enlaces del modelo.
- Repositorio de codigo o paper del modelo: no disponible.
