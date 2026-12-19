# ai-babai/giga-embeddings-0826-480m-onnx

## Resumen

Giga Embeddings 480M 0826 ONNX es una versión cuantizada y exportada a ONNX Runtime del modelo de embeddings ai-sage/Giga-Embeddings-instruct-480M-0826, publicada por el usuario ai-babai. Se trata de un encoder bidireccional de 480 millones de parámetros orientado a búsqueda semántica y recuperación de información en ruso e inglés, con vectores de 1.024 dimensiones y soporte de instrucciones en la consulta (formato instruct embedding). Su relevancia radica en ofrecer perfiles de inferencia que van de 1.936 MB en FP32 hasta 266 MB en la variante Lite con cuantización ternaria PTQ1_0, lo que permite desplegar recuperación semántica de calidad casi idéntica al modelo original en CPU y en GPU de gama baja.

El paquete incluye grafos ONNX con pesos externos, scripts de ejemplo, integración con FastEmbed mediante su API de modelos personalizados y perfiles optimizados para distintos presupuestos de memoria. En la evaluación publicada sobre RuBQ (160 consultas × 4.096 documentos), el perfil Q4 + INT8 de 355 MB obtiene un nDCG@10 de 0,83228 frente a 0,83960 del FP32, una pérdida inferior al 1 % con una reducción de tamaño de más del 80 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (qwen3_bidirec), exportado a ONNX |
| Parametros totales | 480M (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks truncan a 512 tokens |
| Tipos de cuantizacion | FP32, Q8, Q4, Q4 + INT8, Lite (Q4 + PTQ1_0 ternario con 14.707 filas en INT8) |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo + pesos externos .data), tokenizer.json, config.json |
| Dimension de embedding | 1.024 |
| Pooling | Mean pooling con normalización |
| Libreria | onnxruntime (también compatible con FastEmbed 0.9.1) |
| Tamano del repo | 3,8 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional de la familia qwen3_bidirec con 480 millones de parámetros, diseñado para generar representaciones densas de frases y pasajes. La versión publicada por ai-babai no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) y exporta los grafos a ONNX Runtime para ejecución en CPU y CUDA. Los perfiles disponibles son FP32 (referencia), Q8 (cuantización de 8 bits), Q4 (4 bits con tabla de tokens original en FP32), Q4 + INT8 (4 bits con tabla de tokens en INT8) y Lite (capas Q4 más una tabla de tokens ternaria PTQ1_0, con 14.707 filas preservadas en INT8).

El modelo sigue el paradigma de embeddings con instrucción: se antepone una instrucción de tarea a la consulta (`Instruct: {task}\nQuery: {question}`) mientras que los documentos se pasan sin modificar. El pooling es la media de los estados ocultos con normalización L2 posterior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings densos de 1.024 dimensiones para búsqueda semántica y recuperación de información.
- Soporte de instrucciones en la consulta para adaptar el comportamiento del encoder a la tarea de recuperación.
- Bilingüe ruso-inglés, con especial énfasis en recuperación en ruso (etiqueta russian-text-embeddings).
- Ejecución en CPU y CUDA mediante ONNX Runtime, con proveedores de ejecución intercambiables.
- Integración con FastEmbed mediante la API de modelos personalizados (`TextEmbedding.add_custom_model`).
- Cuantización ternaria (PTQ1_0) en la variante Lite, que requiere una build especial de ONNX Runtime.
- Compatible con pipelines RAG y motores de búsqueda vectorial que consuman vectores normalizados.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en ruso sobre bases documentales: el perfil Q4 + INT8 de 355 MB permite indexar y consultar corpus en CPU con un nDCG@10 de 0,83228 en RuBQ, adecuado para entornos sin GPU.
- RAG en producción con presupuesto de memoria reducido: la variante Lite de 266 MB cabe en contenedores pequeños y mantiene un nDCG@10 de 0,82062, útil cuando el almacenamiento vectorial y el encoder compiten por RAM.
- Recuperación bilingüe ruso-inglés: al soportar ambos idiomas en el mismo espacio de embeddings, permite consultas en inglés contra documentos en ruso y viceversa.
- Búsqueda de preguntas frecuentes y soporte al cliente: el formato de instrucción en la consulta permite especializar el encoder para recuperar respuestas de una base de conocimiento sin reentrenar.
- Deduplicación y clustering de documentos: los vectores normalizados de 1.024 dimensiones permiten calcular similitud coseno directamente para agrupar noticias o tickets duplicados.
- Filtrado de candidatos en pipelines de reranking: usar el encoder como primera etapa de recuperación y delegar el refinamiento a un reranker, aprovechando la latencia de 67 ms p50 en CPU para consultas de 41 tokens.
- Búsqueda en dispositivos sin GPU: el perfil Q8 (923 MB) o Q4 + INT8 (355 MB) se ejecuta con ONNX Runtime en CPU con 8 hilos, con latencias medidas de 67 ms p50 y 83 ms p95 en FP32 sobre Intel Xeon Gold 6342.

## Benchmarks y rendimiento

Recuperación en ruso sobre RuBQ (160 consultas × 4.096 documentos, CUDA):

| Perfil | nDCG@10 | Recall@10 | Tamano (MB) | ΔVRAM (MiB) |
|---|---:|---:|---:|---:|
| FP32 | 0,83960 | 0,94323 | 1.936,1 | 2.406 |
| Q8 | 0,83957 | 0,94323 | 923,4 | 1.382 |
| Q4 | 0,83255 | 0,93750 | 747,2 | 1.382 |
| Q4 + INT8 | 0,83228 | 0,93750 | 355,3 | 868 |
| Lite · Q4 + PTQ1_0 | 0,82062 | 0,93698 | 266,2 | 870 |

Recuperación con FastEmbed (subconjuntos congelados, 64 consultas y 512 documentos por dataset, truncado a 512 tokens):

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | CPU p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 (encoder original) | 0,9763 | 0,8708 | — |
| FP32 | 0,9763 | 0,8733 | 67 / 83 |
| Q8 | 0,9763 | 0,8740 | 229 / 253 |

La latencia corresponde a una consulta de 41 tokens en Intel Xeon Gold 6342 con ocho hilos de CPU, cuatro calentamientos y 20 mediciones.

## Requisitos de hardware

- VRAM estimada: 2.406 MiB para FP32, 1.382 MiB para Q8 y Q4, 868 MiB para Q4 + INT8 y 870 MiB para Lite (mediciones de ΔVRAM en CUDA).
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para FP32; para los perfiles cuantizados basta con GPUs de gama media o baja. No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, los perfiles Q8, Q4, Q4 + INT8 y Lite caben en GPUs de consumo con 4 GB o más de VRAM; el FP32 requiere alrededor de 2,5 GB adicionales sobre el uso base del runtime.
- Despliegue: ONNX Runtime (CPU y CUDA), FastEmbed 0.9.1 o superior, y cualquier servidor que consuma grafos ONNX. La variante Lite con PTQ1_0 requiere una build especial de ONNX Runtime.
- Latencia: 67 ms p50 y 83 ms p95 en CPU para FP32 con consultas de 41 tokens; 229 ms p50 y 253 ms p95 para Q8. No se publican cifras de throughput ni latencias en CUDA.
- Al cambiar de perfil es necesario reconstruir el índice, ya que los embeddings no son intercambiables entre cuantizaciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio paquete incluye el encoder original en BF16 (ai-sage/Giga-Embeddings-instruct-480M-0826) como línea base: en RuBQ con FastEmbed obtiene 0,9763 de nDCG@10, idéntico al perfil FP32 exportado, mientras que los perfiles cuantizados sacrifican entre un 0,8 % y un 2,3 % de nDCG@10 en la evaluación sobre 160 consultas a cambio de reducciones de tamaño de hasta el 86 %.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Giga Embeddings 480M 0826 ONNX (este) | 480M | No disponible (truncado a 512 tokens en benchmarks) | MIT | ONNX |
| Giga-Embeddings-instruct-480M-0826 (base) | 480M | No disponible | MIT | Safetensors (Transformers) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está orientado a ruso e inglés; su rendimiento en otros idiomas no está documentado.
- Los benchmarks publicados se limitan a RuBQ y SciFact; no hay evaluación en tareas fuera de recuperación (clasificación, clustering, STS).
- La cuantización Q4 y Lite introduce pérdida de calidad medible: nDCG@10 baja de 0,83960 a 0,83228 (Q4 + INT8) y a 0,82062 (Lite).
- La variante Lite con PTQ1_0 requiere una build especial de ONNX Runtime, lo que complica el despliegue estándar.
- Los embeddings generados con perfiles distintos no son compatibles entre sí; mezclar perfiles al indexar y consultar produce resultados inválidos.
- El grafo y los pesos externos deben mantenerse juntos; mover solo el archivo .onnx rompe la carga.
- La instrucción debe aplicarse solo a las consultas, nunca a los documentos; aplicarla a ambos degrada la recuperación.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica a un encoder) ni comportamiento con textos muy largos más allá del truncado a 512 tokens usado en las evaluaciones.
- La licencia MIT permite uso comercial, pero el repositorio incluye un archivo THIRD_PARTY_NOTICES.md que conviene revisar por dependencias de terceros.
- El modelo tiene 86 descargas y 0 likes en el momento de la consulta; es una publicación reciente con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Modelo base: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826
- Guía CPU/CUDA del perfil Q4 + INT8: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/variants/q4-int8-emb/README.md
- Guía del perfil Lite Q4 + PTQ1_0: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/variants/q4-ptq1_0-emb/README.md
- Colección Russian RAG on ONNX: https://huggingface.co/collections/ai-babai/russian-rag-on-onnx-giga-embeddings-and-yuanbao-reranker-6b1d555f7c5d0864f8d27dc2
- Dataset RuBQ retrieval: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
- Paper referenciado (arxiv:2608.23806): https://arxiv.org/abs/2608.23806
