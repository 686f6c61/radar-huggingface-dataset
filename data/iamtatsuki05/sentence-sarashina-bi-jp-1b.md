# iamtatsuki05/Sentence-Sarashina-Bi-JP-1B

## Resumen

Sentence-Sarashina-Bi-JP-1B es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05, construido sobre una arquitectura Llama con 1.224 millones de parametros totales. Se trata de un fine-tuning supervisado con aprendizaje contrastivo sobre el checkpoint preentrenado iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT, usando el dataset cl-nagoya/ruri-v3-dataset-ft. Genera embeddings de 1.792 dimensiones mediante mean pooling y admite secuencias de hasta 8.192 tokens.

El modelo forma parte de la familia MIREI, una linea de encoders de frases en japones que explora el rendimiento de arquitecturas encoder y decoder para embeddings de frases bajo condiciones controladas. Su relevancia radica en que demuestra que un modelo basado en decoder (Llama) puede superar a alternativas encoder en tareas de recuperacion y similitud semantica en japones, con un promedio JMTEB de 66,36 frente a 63,51 del modelo ModernBERT de la misma familia.

El modelo esta disenado exclusivamente para japones, se distribuye bajo licencia MIT y esta pensado para tareas de retrieval, sentence similarity, clasificacion y reranking. Su ventana de contexto de 8.192 tokens lo hace adecuado para documentos largos, aunque su naturaleza de encoder de frases implica que no genera texto: produce representaciones vectoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 1.040M |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint preentrenado de arquitectura Llama (decoder transformer) y se somete a un fine-tuning supervisado con aprendizaje contrastivo sobre el dataset cl-nagoya/ruri-v3-dataset-ft. La representacion de frase se obtiene mediante mean pooling sobre las activaciones del modelo, produciendo un vector de 1.792 dimensiones. Emplea RoPE como codificacion posicional y un tokenizador SentencePiece con un vocabulario de 102.400 entradas.

La familia MIREI, a la que pertenece, se enmarca en un trabajo de investigacion sobre como influyen las arquitecturas encoder y decoder en la calidad de los embeddings de frases en japones, presentado en NLP2026 y en el preprint arXiv 2611.41554. El modelo se distribuye con codigo personalizado (custom_code) y requiere sentence-transformers 4.1.0 o superior, transformers 4.51.0 o superior, accelerate 1.6.0 o superior, sentencepiece 0.2.0 o superior y flash-attn 2.7.3 o superior para su uso con atencion FlashAttention 2.

## Capacidades

- Generacion de embeddings de frases en japones de 1.792 dimensiones mediante mean pooling.
- Similitud semantica entre frases y documentos (sentence similarity) con metrica coseno.
- Recuperacion de informacion (retrieval) en japones, con soporte para consultas y documentos de hasta 8.192 tokens.
- Clasificacion de textos y clustering basados en representaciones vectoriales.
- Reranking de resultados de recuperacion.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus japoneses: indexar documentos con embeddings de 1.792 dimensiones y recuperar por similitud coseno; la ventana de 8.192 tokens permite indexar pasajes largos sin truncamiento agresivo.
- Sistemas de preguntas y respuestas sobre documentacion (RAG): usar el modelo como retriever en pipelines de generacion aumentada, aprovechando su alto rendimiento en JMTEB-Retrieval (65,03).
- Deduplicacion y clustering de articulos o tickets en japones: agrupar textos por similitud semantica en lugar de coincidencia lexica.
- Reranking de resultados de motores de busqueda: reordenar candidatos recuperados por un primer estadio usando las puntuaciones de similitud del modelo, con un JMTEB-Reranking de 71,37.
- Moderacion y clasificacion de contenido: entrenar clasificadores ligeros sobre los embeddings para categorizar textos japoneses.
- Sistemas de recomendacion de contenido textual: calcular similitud entre perfiles o historiales y articulos para sugerir contenido relacionado.
- Analisis de similitud en atencion al cliente: comparar consultas de usuarios con una base de respuestas frecuentes para enrutar tickets.

## Benchmarks y rendimiento

Resultados en JMTEB v2 publicados en la model card:

| Modelo | Arquitectura | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-1B | ModernBERT | 63,51 | 60,52 | 81,61 | 57,92 | 67,04 | 50,47 |
| Sentence-Llama-Bi-JP-1B | Llama | 61,50 | 56,38 | 79,14 | 55,63 | 64,66 | 51,70 |
| Sentence-Sarashina-Bi-JP-1B (este modelo) | Llama | 66,36 | 65,03 | 83,16 | 61,90 | 71,37 | 50,34 |

Las puntuaciones se miden en JMTEB v2; cada familia promedia todos los datasets, splits y subconjuntos, y JMTEB-Avg es la media macro sobre las cinco familias. El modelo lidera en cuatro de las cinco familias, cediendo solo en clustering frente a Sentence-Llama-Bi-JP-1B.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos (1.224M parametros), mas memoria para activaciones; con lotes grandes y secuencias de 8.192 tokens la demanda crece de forma notable.
- GPU recomendadas: A100, H100 o L40S para cargas de produccion con lotes grandes; RTX 4090 o RTX 3090 suficientes para inferencia por lotes moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para inferencia en bfloat16 o fp16 con lotes pequenos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, vLLM (soporte de embeddings), Hugging Face Inference Endpoints; llama.cpp u Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-JP-1B | 1.224M | 8.192 | 66,36 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-1B | 1.224M | no disponible | 61,50 | no disponible | Hugging Face |
| Sentence-ModernBERT-JP-1B | 1.304M | no disponible | 63,51 | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma familia MIREI del mismo autor y comparten el dataset de fine-tuning. El modelo Sarashina obtiene el mejor promedio global, mientras que el ModernBERT destaca en eficiencia de atencion y el Llama-Bi en clustering.

## Limitaciones y advertencias

- Soporte exclusivo de japones: su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- No es un modelo generativo: no puede producir texto, responder preguntas directamente ni ejecutar tool calling.
- Riesgo de sesgos: al entrenarse sobre un dataset japones especifico (cl-nagoya/ruri-v3-dataset-ft), puede heredar sesgos de dominio y de composicion del corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero la similitud semantica puede producir recuperaciones erroneas en dominios muy especializados.
- La ventana de 8.192 tokens es amplia, pero el mean pooling sobre secuencias muy largas puede diluir la informacion relevante.
- Requiere dependencias especificas (flash-attn 2.7.3 o superior, sentence-transformers 4.1.0 o superior) y trust_remote_code, lo que anade complejidad de despliegue.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento subyacente.
- El numero de descargas (98) y likes (0) es bajo, lo que limita la validacion comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B
- Modelo hermano Llama-Bi: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B
- Licencia MIT: https://opensource.org/license/mit/
