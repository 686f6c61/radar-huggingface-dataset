# iamtatsuki05/Sentence-ModernBERT-JP-1B

## Resumen

Sentence-ModernBERT-JP-1B es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05, investigador independiente, dentro de la familia MIREI. Se trata de un encoder ModernBERT de 1.304 millones de parametros afinado con aprendizaje contrastivo supervisado sobre el dataset cl-nagoya/ruri-v3-dataset-ft, y produce representaciones densas de 1.792 dimensiones mediante mean pooling. Su proposito es servir como pieza central en sistemas de recuperacion de informacion, similitud semantica y reranking en japones.

El modelo parte del checkpoint preentrenado iamtatsuki05/Sentence-ModernBERT-JP-1B-PT y cubre una ventana de contexto de 8.192 tokens, muy superior a la de los encoders clasicos tipo BERT, lo que permite indexar documentos largos sin truncamiento agresivo. Emplea tokenizador SentencePiece con un vocabulario de 102.400 entradas y codificacion posicional RoPE, y se distribuye bajo licencia MIT, lo que facilita su adopcion comercial.

Su relevancia actual radica en que forma parte de un estudio comparativo entre arquitecturas encoder y decoder para embeddings de frases en japones (paper arXiv 2611.41554), publicado en NLP2026. Con 70 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a la investigacion y a pipelines de retrieval en japones, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 1.304 M (1.301.108.480) |
| Parametros activos | no aplica (no es MoE) |
| Parametros sin embeddings | 1.120 M |
| Longitud de contexto | 8.192 tokens |
| Dimension de embedding | 1.792 (mean pooling) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF/AWQ/GPTQ en la model card) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repositorio | 5,2 GB |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT, la variante modernizada de BERT que incorpora RoPE, atencion con FlashAttention-2 y alternancia entre atencion global y local para manejar contextos largos de forma eficiente. Sobre esta base, el autor aplica un ajuste fino con aprendizaje contrastivo supervisado (supervised contrastive learning) usando el dataset cl-nagoya/ruri-v3-dataset-ft, un corpus japones de pares consulta-documento y pares de similitud. El resultado es un modelo que genera embeddings normalizados de 1.792 dimensiones mediante mean pooling sobre la secuencia.

No se detalla en la model card el numero exacto de tokens de entrenamiento, la composicion interna del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables a un encoder de embeddings). La innovacion principal es el propio estudio comparativo: el autor contrasta bajo condiciones controladas el rendimiento de arquitecturas encoder (ModernBERT) frente a decoder (Llama) para embeddings de frases en japones, y publica los resultados en JMTEB v2. El modelo requiere sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3 para su uso recomendado con bfloat16 y FlashAttention 2.

## Capacidades

- Generacion de embeddings de frases y documentos en japones, con normalizacion L2 opcional.
- Similitud semantica entre textos (sentence-similarity) mediante distancia coseno.
- Recuperacion de informacion (retrieval) consulta-documento en corpus japoneses.
- Reranking de candidatos recuperados en pipelines de busqueda.
- Clasificacion de textos por similitud con etiquetas o prototipos.
- Clustering de documentos a partir de sus representaciones densas.
- Procesamiento de secuencias largas de hasta 8.192 tokens, adecuado para articulos, contratos o documentacion tecnica.
- Extraccion de caracteristicas (feature-extraction) para uso como backbone en tareas downstream.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.
- Capacidad multilingue limitada al japones; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos con embeddings de 1.792 dimensiones y recuperar por similitud coseno; la ventana de 8.192 tokens permite indexar documentos completos sin trocear en exceso.
- Reranking en pipelines RAG: usar el modelo para reordenar los candidatos devueltos por un retriever inicial, aprovechando su puntuacion JMTEB-Reranking de 67,04.
- Deduplicacion y near-duplicate detection: comparar embeddings de articulos o tickets para detectar contenido repetido en bases de conocimiento japonesas.
- Clustering de documentacion tecnica: agrupar manuales, incidencias o correos por tematica usando las representaciones densas y algoritmos como k-means o HDBSCAN.
- Clasificacion zero-shot por prototipos: calcular embeddings de descripciones de categoria y asignar etiquetas al texto mas cercano, util en moderacion o triaje de soporte.
- Motor de recomendacion de contenido: representar articulos y preferencias del usuario en el mismo espacio vectorial para sugerir lecturas afines.
- Construccion de indices para Text Embeddings Inference (TEI): el tag endpoints_compatible indica que puede desplegarse en infraestructura de inferencia de embeddings estandar.

## Benchmarks y rendimiento

Resultados publicados por el autor en JMTEB v2 (media macro sobre cinco familias de tareas):

| Modelo | Arquitectura | Parametros | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-1B (este modelo) | ModernBERT | 1304 M | 63,51 | 60,52 | 81,61 | 57,92 | 67,04 | 50,47 |
| Sentence-Llama-Bi-JP-1B | Llama | 1224 M | 61,50 | 56,38 | 79,14 | 55,63 | 64,66 | 51,70 |
| Sentence-Sarashina-Bi-JP-1B | Llama | 1224 M | 66,36 | 65,03 | 83,16 | 61,90 | 71,37 | 50,34 |

El modelo supera a la variante Llama-Bi en la media global y en cuatro de las cinco familias, pero queda por detras de Sentence-Sarashina-Bi-JP-1B en todas las familias salvo en clustering. No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,6 GB solo para pesos; con overhead de activaciones y FlashAttention, entre 4 y 6 GB para lotes pequenos.
- En float32, los pesos ocupan unos 5,2 GB, por lo que se recomienda bfloat16 o float16.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en estacion de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI) por el tag endpoints_compatible, y potencialmente ONNX Runtime si se exporta; no se documentan variantes GGUF ni soporte nativo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-1B | ModernBERT | 1304 M | 8.192 | 63,51 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-1B | Llama | 1224 M | no disponible | 61,50 | no disponible | Hugging Face |
| Sentence-Sarashina-Bi-JP-1B | Llama | 1224 M | no disponible | 66,36 | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma familia MIREI del mismo autor y comparten el dataset de ajuste fino, por lo que la comparacion es directa en condiciones controladas. La ventaja del modelo ModernBERT es su contexto de 8.192 tokens y su licencia MIT explicita; su desventaja es que la variante Sarashina-Bi obtiene mejores puntuaciones globales en JMTEB v2.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- No es un modelo generativo: no puede responder preguntas, razonar ni ejecutar herramientas; solo produce embeddings.
- Riesgo de sesgos presente en los datos de entrenamiento (cl-nagoya/ruri-v3-dataset-ft), no auditado en la model card.
- Posible degradacion en dominios muy tecnicos o jerga no representada en el corpus de ajuste.
- La longitud de contexto de 8.192 tokens es amplia, pero el mean pooling sobre secuencias muy largas puede diluir la informacion relevante; conviene evaluar el troceado en retrieval.
- Licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantia ni soporte del autor.
- Requiere flash-attn para el rendimiento recomendado; sin el, la inferencia en CPU es posible pero lenta y no se documentan tiempos.
- Modelo con muy poca adopcion (70 descargas, 0 likes): no hay validacion independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B
- Checkpoint base preentrenado: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de ajuste fino: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano Llama-Bi: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B
- Modelo hermano Sarashina-Bi: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B
- Licencia MIT: https://opensource.org/license/mit/
