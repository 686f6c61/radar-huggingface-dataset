# iamtatsuki05/Sentence-ModernBERT-EN-1B

## Resumen

Sentence-ModernBERT-EN-1B es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la familia MIREI. Se trata de un fine-tuning del checkpoint preentrenado iamtatsuki05/Sentence-ModernBERT-EN-1B-PT mediante aprendizaje contrastivo supervisado sobre los subconjuntos supervisados del dataset sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA). El resultado son embeddings de 1.792 dimensiones obtenidos por mean pooling.

El modelo resuelve tareas de representacion densa de texto: similitud semantica, recuperacion de informacion, clasificacion, reranking y clustering. Su relevancia radica en aplicar la arquitectura ModernBERT (encoder con RoPE, atencion eficiente y contexto largo) a un tamano de 1.300 millones de parametros, lo que lo situa en una categoria poco habitual de encoders de gran tamano para embeddings.

La arquitectura es ModernBERT, con una longitud maxima de secuencia de 8.192 tokens, tokenizador SentencePiece con vocabulario de 102.400 entradas y metrica de similitud coseno. El modelo esta pensado exclusivamente para ingles y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Forma parte de una serie comparativa que incluye variantes basadas en Llama y Sarashina con el mismo presupuesto de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 1.301.108.480 (1.304M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Parametros sin embeddings | 1.120M |
| Longitud de contexto | 8.192 tokens |
| Dimension de embedding | 1.792 (mean pooling) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repo | 5,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer que incorpora codificacion posicional rotatoria (RoPE), atencion con implementacion eficiente (FlashAttention 2 en la configuracion recomendada) y soporte nativo de secuencias de hasta 8.192 tokens. La cabeza de embeddings se obtiene mediante mean pooling sobre las representaciones del encoder, produciendo vectores de 1.792 dimensiones normalizables para similitud coseno.

El entrenamiento parte del checkpoint preentrenado iamtatsuki05/Sentence-ModernBERT-EN-1B-PT y aplica aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se documenta en la model card el numero exacto de tokens de entrenamiento, la composicion detallada de pares positivos/negativos ni el uso de tecnicas adicionales como DPO. La model card cita dos trabajos asociados (NLP2026 y arXiv:2611.41554) que analizan el rendimiento de arquitecturas encoder frente a decoder en embeddings de frases bajo condiciones controladas.

## Capacidades

- Generacion de embeddings densos de frases en ingles con normalizacion opcional.
- Similitud semantica entre pares de textos (queries y documentos).
- Recuperacion de informacion (retrieval) sobre corpus en ingles.
- Clasificacion de texto mediante representaciones vectoriales.
- Reranking de candidatos recuperados.
- Clustering de documentos o frases por similitud.
- Extraccion de caracteristicas (feature-extraction) para pipelines de transformers.
- Soporte de contexto largo de hasta 8.192 tokens, util para documentos extensos.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 8.192 tokens con embeddings de 1.792 dimensiones y recuperar los mas relevantes para una consulta en lenguaje natural, aprovechando el contexto largo para no trocear en exceso.
- RAG (retrieval-augmented generation): usar el modelo como recuperador denso en un pipeline que alimente a un LLM generativo, normalizando embeddings y aplicando similitud coseno sobre una base vectorial.
- Deduplicacion de contenido: calcular similitud entre articulos, preguntas de foros o registros de soporte para detectar duplicados o near-duplicates con umbrales calibrados sobre similitud coseno.
- Clasificacion de tickets de soporte: entrenar un clasificador ligero sobre los embeddings de 1.792 dimensiones para enrutar incidencias por categoria, con la ventaja de no requerir fine-tuning del encoder completo.
- Reranking en motores de busqueda: reordenar los resultados de un recuperador lexico (BM25) usando la similitud coseno entre query y documento, mejorando la precision en la parte alta del ranking.
- Clustering de corpus para analisis exploratorio: agrupar noticias, resenas o papers por tematica a partir de los embeddings, con contexto suficiente para capturar el tema global de cada documento.
- Deteccion de plagio o similitud entre respuestas: comparar respuestas de examenes o formularios abiertos mediante similitud semantica, util en plataformas educativas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto ingles de 37 tareas de MTEB (eng, v2), con promedio macro sobre cinco familias de tareas:

| Modelo | Arquitectura | Parametros | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-1B (este modelo) | ModernBERT | 1304M | 54,76 | 42,27 | 76,72 | 68,47 | 43,87 | 42,46 |
| Sentence-Llama-Bi-EN-1B | Llama | 1224M | 52,94 | 39,04 | 75,45 | 66,46 | 42,47 | 41,28 |
| Sentence-Sarashina-Bi-EN-1B | Llama | 1224M | 57,56 | 44,90 | 79,78 | 73,48 | 45,98 | 43,64 |

El modelo supera a la variante Llama-Bi en todas las familias reportadas, pero queda por debajo de la variante Sarashina-Bi en todas ellas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,6 GB solo para pesos (1.304M parametros x 2 bytes), mas activaciones y cache de atencion; en la practica se recomienda reservar entre 4 y 6 GB para lotes pequenos.
- En cuantizacion de 8 bits: alrededor de 1,3 GB de pesos; en 4 bits, alrededor de 0,7 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y produccion moderada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas con 4-6 GB usando cuantizacion.
- Opciones de despliegue: sentence-transformers (libreria nativa), transformers con feature-extraction, Text Embeddings Inference (TEI) para servir embeddings, y endpoints compatibles segun los tags del repositorio. FlashAttention 2 es la implementacion de atencion recomendada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto de 8.192 tokens y el tamano de 1.300M parametros implican coste de atencion cuadratico con la longitud, por lo que conviene agrupar documentos por longitud en lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg (eng v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-1B | 1304M | 8.192 | 54,76 | MIT | Hugging Face |
| Sentence-Llama-Bi-EN-1B | 1224M | no disponible | 52,94 | no disponible | Hugging Face |
| Sentence-Sarashina-Bi-EN-1B | 1224M | no disponible | 57,56 | no disponible | Hugging Face |

Las tres variantes pertenecen a la misma serie MIREI del mismo autor y comparten metodologia de entrenamiento, lo que permite una comparacion controlada de arquitecturas. Sentence-Sarashina-Bi-EN-1B obtiene el mejor rendimiento global de la serie, mientras que este modelo es el unico con arquitectura ModernBERT y contexto documentado de 8.192 tokens. No se dispone de comparacion con modelos de terceros (por ejemplo, familia bge o e5) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Al ser un encoder de embeddings y no un modelo generativo, no puede usarse para generacion de texto, tool calling ni razonamiento multi-paso.
- Riesgo de sesgos heredados de los datos de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA), que pueden reflejar sesgos presentes en esas fuentes.
- No se documentan evaluaciones de robustez frente a entradas adversariales, dominios especializados (legal, medico) ni texto ruidoso.
- La dimension de 1.792 implica mayor coste de almacenamiento y memoria en indices vectoriales que modelos de 384 o 768 dimensiones; conviene evaluar reduccion de dimensionalidad si el corpus es muy grande.
- No se documentan resultados de benchmarks fuera de MTEB, ni pruebas de sesgo o toxicidad.
- Aunque la licencia MIT permite uso comercial, el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones que conviene revisar antes de desplegar en produccion.
- El contexto de 8.192 tokens incrementa el coste computacional de la atencion; para documentos largos puede ser mas eficiente trocear y agregar embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Variante Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B
- Variante Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
