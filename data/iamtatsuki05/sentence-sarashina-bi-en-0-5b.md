# iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B

## Resumen

Sentence-Sarashina-Bi-EN-0.5B es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la familia MIREI. Convierte texto en vectores densos de 1.280 dimensiones mediante mean pooling, pensados para tareas de similitud semantica, retrieval y clasificacion. Parte de un checkpoint preentrenado propio (Sentence-Sarashina-Bi-EN-0.5B-PT) y se afina con aprendizaje contrastivo supervisado sobre subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA).

La arquitectura subyacente es Llama (decoder-only) transformada en encoder bi-direccional para producir embeddings, con 661.976.320 parametros totales (530M sin contar embeddings) y una longitud maxima de secuencia de 8.192 tokens. El tokenizador es SentencePiece con un vocabulario de 102.400 entradas y usa codificacion posicional RoPE.

Su relevancia radica en que forma parte de un estudio comparativo sistematico sobre arquitecturas encoder frente a decoder para embeddings de frases, y en sus resultados en el subconjunto ingles de MTEB (37 tareas, cinco familias), donde supera a variantes Llama, Mistral y Qwen2.5 del mismo orden de magnitud. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only adaptado a embeddings, bi-direccional) |
| Parametros totales | 661.976.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.280 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | 530M |
| Tamano del repositorio | 2,7 GB |
| Libreria | sentence-transformers (>=4.1.0) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone Llama de aproximadamente 0,5B parametros. A diferencia de un decoder causal estandar, se emplea como encoder bi-direccional para generar representaciones de frase: la salida de la ultima capa se agrega mediante mean pooling y se normaliza para obtener un vector de 1.280 dimensiones. El contexto maximo es de 8.192 tokens, lo que permite codificar documentos de longitud media sin truncamiento agresivo. La codificacion posicional es RoPE y el tokenizador SentencePiece cubre un vocabulario de 102.400 tokens.

El entrenamiento parte del checkpoint preentrenado Sentence-Sarashina-Bi-EN-0.5B-PT y aplica aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data, que incluyen AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO (no aplicables a un modelo de embeddings). La innovacion principal es el propio estudio comparativo MIREI sobre arquitecturas encoder frente a decoder bajo condiciones controladas, publicado en NLP2026 y en arXiv (2611.41554).

## Capacidades

- Generacion de embeddings de frases en ingles de 1.280 dimensiones con similitud coseno.
- Similitud semantica entre pares de textos (sentence-similarity).
- Recuperacion de informacion (retrieval) sobre corpus documentales.
- Clasificacion de textos mediante embeddings como features.
- Reranking de candidatos recuperados previamente.
- Clustering de documentos o frases por proximidad semantica.
- Codificacion de secuencias de hasta 8.192 tokens.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingue limitada al ingles; no se documenta soporte para otros idiomas.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales o articulos como embeddings de 1.280 dimensiones y recuperar por similitud coseno; el contexto de 8.192 tokens permite indexar fragmentos largos sin trocear en exceso.
- Sistemas de preguntas y respuestas sobre base documental (RAG): codificar las consultas del usuario y los pasajes candidatos para seleccionar el contexto mas relevante antes de pasarlo a un LLM generativo.
- Deduplicacion de contenido: detectar articulos, tickets o registros casi duplicados comparando embeddings con umbral de similitud coseno.
- Clasificacion de tickets de soporte: usar los embeddings como entrada a un clasificador ligero (regresion logistica o MLP) para enrutar incidencias por categoria.
- Reranking en pipelines de busqueda: reordenar los resultados de un retriever de primera fase (por ejemplo BM25) segun la similitud semantica con la consulta.
- Agrupacion de feedback de usuarios: aplicar clustering sobre los embeddings de comentarios o resenas para descubrir temas recurrentes sin etiquetas previas.
- Moderacion y filtrado de contenido: comparar mensajes contra un conjunto de referencia de ejemplos problematicos mediante similitud semantica.

## Benchmarks y rendimiento

Resultados en el subconjunto ingles de MTEB (eng, v2) de 37 tareas, segun la model card:

| Modelo | Arquitectura | Parametros | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-0.5B (este modelo) | Llama | 661M | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 661M | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 518M | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | 45,15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | 57,73 | 46,11 | 80,01 | 73,19 | 45,71 | 43,62 |

Cada puntuacion de familia promedia todos los datasets, splits y subconjuntos de la familia; MTEB-Avg es la media macro sobre las cinco familias.

## Requisitos de hardware

- Inferencia en bfloat16 con los 661M parametros: aproximadamente 1,3-1,5 GB de VRAM solo para pesos, mas memoria para activaciones segun el tamano de lote y la longitud de secuencia.
- Cabe en cualquier GPU de consumo moderna: RTX 3060 (12 GB), RTX 4060, RTX 4070, RTX 4090, e incluso en GPUs con 4-6 GB si se reduce el tamano de lote.
- En CPU es viable para cargas moderadas, aunque con menor throughput.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L40S; tambien funciona en T4 para despliegues economicos.
- Opciones de despliegue: sentence-transformers (recomendado, requiere trust_remote_code), Text Embeddings Inference (tag text-embeddings-inference), transformers con accelerate. El uso de flash-attn (>=2.7.3) acelera la atencion en GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-0.5B | 661M | 8.192 | 56,54 | MIT | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | 518M | no disponible | 57,73 | no disponible | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | no disponible | 57,19 | no disponible | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | 677M | no disponible | 53,66 | no disponible | Hugging Face |

Frente a las alternativas de la propia familia MIREI, este modelo queda por encima de las variantes Llama, Mistral y ModernBERT, y por debajo de las variantes InstructLM y Qwen2.5 en la media global de MTEB, aunque con ventaja en clasificacion sobre Qwen2.5 y en clustering sobre InstructLM.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Es un modelo de embeddings, no generativo: no produce texto, no razona ni ejecuta tool calling.
- Riesgo de alucinacion no aplicable en sentido estricto, pero si de recuperaciones espurias cuando la similitud coseno es alta entre textos superficialmente parecidos pero semanticamente distintos.
- Sesgos heredados de los datos de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA): posible sesgo de dominio hacia textos de tipo QA y noticias, con menor cobertura de dominios especializados (legal, medico, codigo).
- La longitud efectiva de contexto de 8.192 tokens puede degradar la calidad del embedding en secuencias muy largas; conviene trocear documentos extensos.
- Requiere trust_remote_code=True y versiones minimas de sentence-transformers (>=4.1.0), transformers (>=4.51.0) y accelerate (>=1.6.0); flash-attn solo es necesario para aceleracion en GPU.
- Licencia MIT: permite uso comercial sin restricciones de atribucion mas alla de la propia licencia, pero conviene verificar la procedencia de los datos de entrenamiento para usos regulados.
- Modelo con pocas descargas (70) y sin likes en el momento de la consulta: ecosistema pequeno, menor validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B
- Modelo base preentrenado: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelos comparables de la familia: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B, https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B, https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B, https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B, https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B
- Licencia MIT: https://opensource.org/license/mit/
