# aiprojecom/aiproje-m2v-tr-512-bilge

## Resumen

aiproje-m2v-tr-512-bilge es un modelo de embeddings estáticos en turco desarrollado por el equipo AIPROJE, destilado a partir del modelo docente BILGEM-AI/Bilge-embedding-1B (1.300 millones de parámetros) mediante la técnica Model2Vec. El resultado es una tabla de vectores estática de 143.745 tokens × 512 dimensiones (73,6 millones de valores) que convierte cualquier texto en un vector L2-normalizado calculando la media de los embeddings de sus tokens, sin necesidad de ejecutar un transformer.

El objetivo principal del proyecto es contribuir al ecosistema de IA en turco con un embedder pequeño, rápido y ejecutable en CPU, pensado para búsqueda semántica, recuperación y flujos RAG. Además del turco general (Wikipedia, CulturaX, BellaTurca), el entrenamiento incorpora terminología de repuestos de automóvil y conjuntos de preguntas y respuestas del ámbito automotriz, un vocabulario poco representado en los corpus abiertos.

Su relevancia radica en el compromiso entre coste y rendimiento: al eliminar la inferencia de transformer, la latencia baja a milisegundos y el modelo cabe en 294 MB en F32, lo que permite desplegarlo en entornos sin GPU. El modelo se integra en el servidor MCP Tilek de AIPROJE junto a otros modelos turcos y multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec de embeddings estaticos (`StaticEmbedding` + `Normalize`) |
| Parametros totales | 73.597.440 (tabla de embeddings 143.745 × 512) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite practico (media de tokens, sin truncamiento) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en F32) |
| Idiomas soportados | Turco (principal), ingles (secundario) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (F32, 294 MB) |
| Dimension del embedding | 512 |
| Vocabulario | 143.745 tokens |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (finetune) |
| Libreria | model2vec / sentence-transformers |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Model2Vec: una tabla estática de embeddings de 143.745 × 512 valores que sustituye por completo al transformer del modelo docente. La inferencia consiste en tokenizar el texto y promediar los vectores de sus tokens, aplicando después normalización L2. No hay capas de atención ni cómputo por token más allá de la búsqueda en la tabla, por lo que la latencia es de milisegundos y el coste de memoria es fijo.

El proceso de destilación partió de las salidas del modelo docente sin instrucciones (prompts), de modo que consultas y documentos quedan representados de forma simétrica en el mismo espacio. Los pasos fueron: (1) generación de vectores objetivo reducidos a 512 dimensiones mediante PCA; (2) inicialización por regresión Ridge en forma cerrada; (3) ajuste fino de 6 épocas con `EmbeddingBag`; (4) función de pérdida combinada de distancia coseno más `0.1 · InfoNCE(T=0.05)`; y (5) mezcla de lotes con texto general (replay, proporción general ≈ 0,666) para evitar el olvido catastrófico.

El corpus de entrenamiento consta de 5.000.000 de textos en turco: aproximadamente 3.328.000 (66,6 %) de turco general procedente de Wikipedia TR, CulturaX-tr, BellaTurca, noticias, web, resúmenes científicos y conjuntos de preguntas y respuestas; y unos 1.672.000 (33,4 %) de dominio específico de AIPROJE, que incluyen cerca de 1.646.630 nombres únicos de repuestos de automóvil y conjuntos de preguntas y respuestas automotrices. No se aplicó truncamiento. La curva de entrenamiento muestra mejora monótona: la pérdida baja de 0,2204 en la época 1 a 0,1994 en la época 6, y el coseno de holdout de 0,1576 a 0,1520, sin signos de sobreajuste.

## Capacidades

- Generación de embeddings de texto de 512 dimensiones, normalizados L2, para similitud semántica y recuperación.
- Búsqueda semántica y recuperación de información (retrieval) en turco.
- Soporte para flujos RAG (generación aumentada por recuperación) como componente de indexación y consulta.
- Representación simétrica de consultas y documentos, adecuada para escenarios de búsqueda directa.
- Manejo de textos largos sin truncamiento, ya que la representación es una media de tokens.
- Cobertura de terminología automotriz en turco: códigos OEM, marcas, modelos y nombres de repuestos.
- Ejecución en CPU con inferencia por lotes.
- Integración con `sentence-transformers` y con el servidor MCP Tilek de AIPROJE.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.

## Casos de uso

- Búsqueda semántica en catálogos de repuestos de automóvil: el modelo indexa nombres de producto y códigos OEM y recupera piezas relevantes a partir de consultas en lenguaje natural, aprovechando el vocabulario automotriz incluido en el entrenamiento.
- RAG sobre documentación técnica en turco: se usa como embedder para indexar manuales, fichas y artículos y recuperar fragmentos relevantes antes de pasarlos a un modelo generativo.
- Atención al cliente automatizada: permite emparejar preguntas de usuarios con respuestas de una base de conocimiento turca en milisegundos, sin GPU, lo que reduce costes de infraestructura.
- Clasificación y agrupamiento de textos turcos: los vectores L2-normalizados sirven para clustering, deduplicación y etiquetado por similitud en grandes volúmenes de documentos.
- Sistemas de recomendación de contenido: se calcula la similitud entre descripciones de productos o artículos para sugerir elementos relacionados.
- Detección de duplicados y moderación de contenido: la comparación coseno entre embeddings permite identificar textos casi idénticos o agrupar mensajes similares.
- Búsqueda en bases de conocimiento internas: al ejecutarse en CPU, puede desplegarse en servidores modestos o en el borde para búsqueda local en turco.

## Benchmarks y rendimiento

La model card menciona evaluación sobre TR-MTEB, Mizan y STSb-TR, así como una comparación con las puntuaciones TR-TEB (47 conjuntos de datos) publicadas por el modelo docente, pero la información proporcionada se corta antes de mostrar la tabla completa de resultados. No se han publicado resultados numéricos completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en F32 la tabla ocupa 294 MB y puede residir en memoria RAM.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU puede usarse, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: librería `model2vec`, `sentence-transformers`, integración en servidores MCP (Tilek) y pipelines personalizados en Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica inferencia en milisegundos por texto y soporte de procesamiento por lotes en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aiproje-m2v-tr-512-bilge | 73,6 M (estatico) | Sin limite practico | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B (docente) | 1.300 M | No disponible | No disponible | Hugging Face |
| Otros embedders turcos (p. ej. de sentence-transformers) | No disponible | No disponible | No disponible | Hugging Face |

La comparación cuantitativa con alternativas turcas no está disponible en la información proporcionada. Frente al modelo docente, la diferencia clave es el orden de magnitud en parámetros (73,6 M frente a 1.300 M) y la eliminación del cómputo de transformer, a cambio de una representación estática de menor expresividad.

## Limitaciones y advertencias

- Es un modelo de embeddings estáticos: no captura interacciones contextuales entre tokens más allá de la media, por lo que su expresividad es inferior a la de un transformer.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí puede producir recuperaciones erróneas por similitud superficial.
- El sesgo del modelo depende de los corpus de entrenamiento (Wikipedia, CulturaX, BellaTurca y datos de AIPROJE); puede infrarrepresentar dominios distintos del general y del automotriz.
- La licencia bilge-community-1.0 es "other" y remite a https://bilge.gov.tr/license; deben revisarse las condiciones antes de uso comercial.
- El modelo no está aprobado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM; es un trabajo independiente de AIPROJE derivado del modelo docente.
- Los pesos del modelo docente no se distribuyen en el repositorio; solo se incluye la tabla estática y el tokenizer.
- El idioma principal es el turco; el rendimiento en otros idiomas, incluido el español, no está garantizado.
- La evaluación publicada está incompleta en la información disponible y no permite comparar de forma directa con el modelo docente en el mismo conjunto de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/aiprojecom/aiproje-m2v-tr-512-bilge
- Licencia Bilge: https://bilge.gov.tr/license
- Servidor MCP Tilek: https://tilek.aiproje.com
- Modelo docente: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
