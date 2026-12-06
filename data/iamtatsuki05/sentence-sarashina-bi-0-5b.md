# iamtatsuki05/Sentence-Sarashina-Bi-0.5B

## Resumen

Sentence-Sarashina-Bi-0.5B es un modelo de embeddings de frases en japones construido sobre una arquitectura Llama y entrenado con la metodologia llm2vec. Lo desarrolla iamtatsuki05 (Tatsuki Okada) dentro de la familia MIREI, un proyecto de investigacion que compara el rendimiento de arquitecturas encoder y decoder para la generacion de embeddings de frases bajo condiciones controladas. El modelo parte del checkpoint preentrenado iamtatsuki05/Sentence-Sarashina-Bi-0.5B-PT y se afina de forma supervisada con el dataset cl-nagoya/ruri-v3-dataset-ft.

El modelo resuelve la tarea de generar representaciones vectoriales densas de 1.280 dimensiones para texto en japones, orientadas a recuperacion de informacion (retrieval), similitud semantica (STS), clasificacion, reranking y clustering. Su relevancia radica en que demuestra que un modelo decoder de tipo Llama de 0,5B parametros, adaptado a embeddings, puede superar a alternativas encoder como ModernBERT en el benchmark japones JMTEB v2, con una media macro de 62,81 frente a 62,07.

Con 661,9 millones de parametros totales (530M sin contar los embeddings), una ventana maxima de 8.192 tokens y una licencia MIT, el modelo es ligero, desplegable en hardware modesto y adecuado para pipelines de busqueda semantica en produccion para el idioma japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer adaptado a embeddings, llm2vec) |
| Parametros totales | 661.976.320 (661M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con bfloat16) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Otras especificaciones relevantes: dimension de embedding de 1.280 (mean pooling), tokenizador SentencePiece con vocabulario de 102.400, codificacion posicional RoPE, metrica de similitud coseno, tamano del repositorio de 2,7 GB y pipeline sentence-similarity. Requiere sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3.

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Llama de tipo decoder transformer, adaptada a la extraccion de embeddings de frases mediante la metodologia llm2vec. En lugar de usar el modelo como generador autoregresivo, se emplea para producir una representacion unica por secuencia aplicando mean pooling sobre las representaciones ocultas, con normalizacion L2 opcional en el codigo de ejemplo. La codificacion posicional es RoPE y el tokenizador es SentencePiece con un vocabulario de 102.400 entradas.

El entrenamiento consta de dos fases: primero un checkpoint preentrenado debilmente supervisado (Sentence-Sarashina-Bi-0.5B-PT, el modelo base declarado) y despues un afinamiento supervisado con ejemplos del dataset cl-nagoya/ruri-v3-dataset-ft. El modelo forma parte de una serie comparativa (MIREI) en la que se evaluan arquitecturas encoder (ModernBERT) y decoder (Llama) bajo condiciones equivalentes. La investigacion asociada se recoge en el paper arXiv 2611.41554 y en una comunicacion al congreso NLP2026. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de embeddings de frases en japones de 1.280 dimensiones con mean pooling.
- Recuperacion de informacion (retrieval) y busqueda semantica densa.
- Calculo de similitud semantica entre textos (STS) mediante coseno.
- Clasificacion de texto y clustering de documentos a partir de embeddings.
- Reranking de resultados de busqueda.
- Procesamiento de secuencias largas de hasta 8.192 tokens, util para documentos extensos.
- Extraccion de caracteristicas (feature-extraction) compatible con la libreria transformers.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings.
- Capacidad multilingue limitada al japones; no se declaran otros idiomas.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos con embeddings de 1.280 dimensiones y recuperar por similitud coseno; la ventana de 8.192 tokens permite indexar fragmentos largos sin truncar en exceso.
- Sistemas de preguntas y respuestas sobre documentacion (RAG): generar embeddings de fragmentos y de la consulta del usuario para recuperar el contexto relevante antes de pasarlo a un LLM generador.
- Deduplicacion y clustering de noticias o articulos: agrupar textos semanticamente similares en un corpus japones usando los embeddings normalizados y un algoritmo de clustering como k-means.
- Reranking en pipelines de busqueda: reordenar los resultados de un buscador lexico (BM25) recalculando la similitud entre consulta y candidatos con el modelo.
- Moderacion y clasificacion de contenido: entrenar un clasificador ligero sobre los embeddings para etiquetar tickets de soporte o comentarios en japones.
- Recomendacion de contenido: calcular similitud entre el perfil de un usuario y articulos o productos descritos en japones para generar recomendaciones.
- Deteccion de similitud en sistemas de atencion al cliente: emparejar la consulta de un usuario con respuestas de una base de conocimiento existente mediante similitud semantica.

## Benchmarks y rendimiento

Resultados en JMTEB v2 (media macro sobre cinco familias de tareas):

| Modelo | Arquitectura | Parametros | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-0.5B (este modelo) | Llama | 661M | 62,81 | 55,47 | 83,44 | 58,50 | 66,82 | 49,80 |
| Sentence-ModernBERT-JP-0.5B | ModernBERT | 679M | 62,07 | 61,11 | 80,61 | 55,38 | 65,11 | 48,15 |
| Sentence-Llama-Bi-JP-0.5B | Llama | 661M | 57,13 | 50,17 | 77,67 | 52,96 | 56,99 | 47,85 |

El modelo lidera la media global, STS, clasificacion, reranking y clustering de la serie, mientras que la variante ModernBERT obtiene mejor resultado en retrieval (61,11 frente a 55,47). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en bfloat16 para los 661M parametros, mas overhead de activaciones segun la longitud de secuencia.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, etc.).
- GPU recomendadas para produccion: A100, H100, L4 o L40S para alto throughput; RTX 4090 para despliegues de un solo nodo.
- Se recomienda flash-attn >= 2.7.3 para acelerar la atencion en secuencias largas.
- Opciones de despliegue: sentence-transformers, transformers, text-embeddings-inference (TEI) y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-0.5B | Llama | 661M | 8.192 | 62,81 | MIT | Hugging Face |
| Sentence-ModernBERT-JP-0.5B | ModernBERT | 679M | no disponible | 62,07 | no disponible | Hugging Face |
| Sentence-Llama-Bi-JP-0.5B | Llama | 661M | no disponible | 57,13 | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma serie MIREI del mismo autor y comparten el dataset de afinamiento supervisado, por lo que la comparacion aisla el efecto de la arquitectura. Sentence-Sarashina-Bi-0.5B obtiene la mejor media global y el mejor resultado en cuatro de las cinco familias de tareas, mientras que ModernBERT gana en retrieval. Para alternativas fuera de la serie no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento en otros idiomas no esta garantizado ni documentado.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.
- Riesgo de sesgos heredados de los datos de preentrenamiento y del dataset ruri-v3-dataset-ft; no se documenta una evaluacion de sesgos.
- Los embeddings pueden no capturar matices en dominios muy especializados (juridico, medico, jerga) sin un afinamiento adicional.
- La ventana de 8.192 tokens es amplia, pero textos mas largos requieren truncado o fragmentacion.
- Aunque la licencia MIT permite uso comercial, conviene verificar las condiciones del dataset de entrenamiento y del modelo base si se redistribuye.
- El modelo tiene muy pocas descargas (89) y cero likes en el momento de la consulta, por lo que su validacion por parte de la comunidad es limitada.
- Requiere trust_remote_code=True y versiones concretas de sentence-transformers, transformers, accelerate, sentencepiece y flash-attn, lo que puede complicar el despliegue en entornos con dependencias fijas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B
- Modelo base (preentrenado): https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B
- Modelo hermano Llama-Bi: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B
- Licencia MIT: https://opensource.org/license/mit/
