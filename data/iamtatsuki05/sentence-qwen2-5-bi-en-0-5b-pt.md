# iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT

## Resumen

Sentence-Qwen2.5-Bi-EN-0.5B-PT es un modelo de embeddings de frases en ingles construido sobre el modelo base iamtatsuki05/Qwen2.5-Bi-EN-0.5B, un transformer decoder de la familia Qwen2.5 con 494 millones de parametros totales. Lo desarrolla iamtatsuki05 dentro de la coleccion MIREI, cuyo objetivo es comparar el rendimiento de embeddings de frases entre arquitecturas encoder y decoder bajo condiciones de entrenamiento identicas. El modelo envuelve el backbone con un entrenamiento contrastivo debilmente supervisado y produce embeddings de 896 dimensiones mediante mean pooling.

El modelo resuelve tareas de similitud semantica, recuperacion de informacion y feature extraction. Su interes practico radica en dos factores: una ventana de contexto de 32.768 tokens, muy superior a la de los encoders clasicos de embeddings, y un tamano contenido que permite desplegarlo en hardware modesto. Emplea el tokenizador Qwen2.5 con vocabulario de 151.936 tokens y codificacion posicional RoPE, y esta pensado exclusivamente para texto en ingles.

La relevancia del modelo es fundamentalmente experimental y de investigacion: forma parte de una serie de siete encoders de 0,5B que comparten exactamente la misma receta de entrenamiento sobre unos 16,1 millones de pares, lo que permite aislar el efecto de la arquitectura en la calidad del embedding. La licencia MIT facilita su uso tanto academico como comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Parametros sin embeddings | 357M |
| Longitud de contexto | 32.768 tokens |
| Dimension del embedding | 896 (mean pooling) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en uso) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | Qwen2.5 byte-level BPE, vocabulario 151.936 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repositorio | 2,0 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen2.5 de tipo decoder con 494 millones de parametros totales (357 millones excluyendo la matriz de embeddings). Sobre ese backbone se aplica mean pooling para obtener un vector unico de 896 dimensiones por secuencia, y se entrena con un objetivo contrastivo debilmente supervisado sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, que suman aproximadamente 16,1 millones de pares de entrenamiento. La receta es identica a la del resto de modelos de la serie MIREI, lo que constituye el eje del estudio comparativo.

El trabajo asociado (arXiv 2611.41554 y ponencia en NLP2026) analiza que hace fuertes a los embeddings basados en decoder y repiensa la dicotomia encoder/decoder para esta tarea. No se documentan en la informacion disponible detalles sobre fases de RLHF o DPO, ni sobre composicion exacta del dataset mas alla de la referencia al conjunto de sentence-transformers. El modelo requiere flash-attn 2.7.3 o superior para la implementacion de atencion recomendada, y se distribuye con codigo personalizado (custom_code), por lo que es necesario trust_remote_code al cargarlo.

## Capacidades

- Generacion de embeddings de frases en ingles de 896 dimensiones mediante mean pooling, con normalizacion opcional para similitud coseno.
- Similitud semantica entre textos (pipeline sentence-similarity).
- Recuperacion de informacion y busqueda semantica sobre documentos largos gracias a la ventana de 32.768 tokens.
- Feature extraction a nivel de secuencia para pipelines de downstream.
- Soporte de contextos extensos, adecuado para documentos completos o conversaciones largas en una sola pasada.
- No soporta tool calling ni function calling: es un modelo de embeddings, no un modelo generativo conversacional.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales o articulos de hasta 32.768 tokens por fragmento sin trocear en exceso, generando embeddings normalizados y consultando por similitud coseno.
- Sistemas RAG (retrieval-augmented generation): actuar como recuperador denso en ingles, alimentando a un LLM generativo con los pasajes mas relevantes; su contexto largo reduce la perdida de coherencia por chunking agresivo.
- Deduplicacion y agrupacion de contenidos: calcular embeddings de articulos o tickets y agrupar por similitud para detectar duplicados o temas recurrentes.
- Moderacion y clasificacion por similitud: comparar mensajes de usuario contra un conjunto de ejemplos etiquetados y asignar la categoria del vecino mas cercano.
- Motor de recomendacion de contenidos: representar items y perfiles de usuario en el mismo espacio de 896 dimensiones y ordenar por similitud.
- Evaluacion de calidad de respuestas: medir la similitud semantica entre una respuesta generada y una referencia para puntuaciones automaticas en pipelines de evaluacion.
- Analisis de conversaciones de atencion al cliente: embeber transcripciones largas completas y recuperar casos similares para agentes humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MTEB, BEIR ni metricas de recuperacion para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1 GB para los pesos (494M parametros), mas overhead de activaciones segun la longitud de secuencia.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas.
- GPU de datacenter recomendadas para alto throughput: A100, H100 o L40S, especialmente con flash-attn 2 activado.
- Despliegue via sentence-transformers (libreria nativa), ademas de text-embeddings-inference segun los tags del repositorio.
- Requiere sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Sentence-Qwen2.5-Bi-EN-0.5B-PT (este) | Qwen2.5 | 494M | 32.768 | MIT | Embedding 896 dim |
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT | Qwen2.5 | 494M | no disponible | MIT | Misma receta, variante scratch |
| Sentence-ModernBERT-EN-0.5B-PT | ModernBERT | 677M | no disponible | MIT | Encoder, 546M sin embeddings |
| Sentence-Llama-Bi-EN-0.5B-PT | Llama | 661M | no disponible | MIT | 530M sin embeddings |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518M | no disponible | MIT | 469M sin embeddings |

Los cinco modelos comparten la misma receta de entrenamiento sobre los mismos pares, por lo que la comparativa de rendimiento real corresponde al paper asociado (arXiv 2611.41554), cuyos resultados no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma explicita ni soporta tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud semantica puede producir falsos positivos en retrieval con textos ambiguos o dominio muy especializado.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset debilmente supervisado de sentence-transformers, puede heredar sesgos presentes en esos pares.
- Requiere trust_remote_code y codigo personalizado, lo que anade superficie de auditoria en produccion.
- Dependencia de flash-attn 2.7.3 o superior para el rendimiento optimo; sin ella la implementacion de atencion puede degradar velocidad o requerir alternativas.
- Modelo con muy pocas descargas (70) y sin likes: ecosistema de validacion limitado, conviene evaluar en el dominio propio antes de adoptarlo.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantias implicitas de idoneidad.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/Qwen2.5-Bi-EN-0.5B
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper (arXiv): https://arxiv.org/abs/2611.41554
- Modelo hermano Scratch: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B-PT
- Modelo hermano Mistral: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B-PT
- Modelo hermano InstructLM: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B-PT
