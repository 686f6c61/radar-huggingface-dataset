# iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B

## Resumen

Sentence-Qwen2.5-Scratch-Bi-EN-0.5B es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores) dentro del proyecto MIREI. Se trata de un encoder bi-direccional derivado de la arquitectura Qwen2.5, entrenado desde cero como modelo base y posteriormente afinado con aprendizaje contrastivo supervisado para producir representaciones vectoriales de 896 dimensiones. No es un modelo generativo: su función es convertir texto en vectores densos para tareas de similitud semántica, recuperación de información y clustering.

El modelo parte de un checkpoint preentrenado de forma débilmente supervisada (Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT) y se afina sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data, que incluyen AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA. Con 494 millones de parámetros totales (357 millones sin contar embeddings), ofrece una ventana de contexto de hasta 32.768 tokens, muy superior a la de los encoders BERT clásicos.

Su relevancia radica en que forma parte de un estudio comparativo sobre arquitecturas encoder frente a decoder para embeddings de frases, y demuestra que un decoder Qwen2.5 entrenado desde cero puede competir en la misma liga que alternativas basadas en ModernBERT, Llama o Mistral. Es una opción ligera, con licencia MIT, adecuada para despliegues de recuperación semántica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder adaptado a encoder bi-direccional para embeddings) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no especificada por el autor) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 896 (mean pooling) |
| Tokenizer | Qwen2.5 byte-level BPE, vocabulario 151.936 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 357M |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2.5, un transformer con atención multi-cabeza, RoPE para codificación posicional y tokenizer byte-level BPE de 151.936 entradas. A diferencia de un decoder generativo estándar, aquí se emplea como encoder bi-direccional para producir un único vector por frase mediante mean pooling sobre las representaciones de los tokens. La dimensión de salida es 896.

El entrenamiento se desarrolla en dos fases: primero un preentrenamiento débilmente supervisado que da lugar al checkpoint -PT, y después un ajuste fino con aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA). El autor no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas como DPO o decodificación especulativa, por lo que esos datos no están disponibles. El resultado es un encoder especializado en similitud semántica y recuperación, no en generación.

## Capacidades

- Generación de embeddings de frases en inglés de 896 dimensiones con normalización opcional para similitud coseno.
- Recuperación de información (retrieval) densa: emparejamiento consulta-documento en inglés.
- Similitud semántica entre pares de frases (STS).
- Clustering y agrupamiento semántico de textos.
- Clasificación de textos mediante representaciones vectoriales.
- Reranking de resultados de búsqueda usando la similitud coseno entre query y candidatos.
- Soporte de secuencias largas de hasta 32.768 tokens, útil para documentos extensos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y código en inglés y recuperar fragmentos relevantes mediante similitud coseno de embeddings de 896 dimensiones, aprovechando la ventana de 32.768 tokens para pasajes largos.
- Motor de preguntas y respuestas sobre bases de conocimiento: emparejar preguntas de usuarios con artículos de soporte usando el modelo como retriever denso en un pipeline RAG.
- Deduplicación de contenidos: detectar artículos, tickets o publicaciones duplicadas o casi duplicadas calculando similitud entre embeddings y aplicando un umbral.
- Clustering de feedback de clientes: agrupar reseñas o tickets en temas recurrentes mediante clustering sobre los vectores de 896 dimensiones.
- Reranking en motores de búsqueda: reordenar los resultados de un retriever léxico (BM25) usando la similitud semántica del modelo para mejorar la precisión.
- Clasificación de textos con pocas etiquetas: usar los embeddings como features de entrada para un clasificador ligero en tareas de moderación o enrutamiento de contenido.
- Sistemas de recomendación de contenido: calcular similitud entre descripciones de productos o artículos para sugerir elementos relacionados.

## Benchmarks y rendimiento

Resultados en el subconjunto inglés de MTEB (eng, v2), 37 tareas, según la model card:

| Modelo | Arquitectura | Parametros | MTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B (este) | Qwen2.5 | 494M | 51.73 | 36.70 | 73.86 | 65.20 | 42.00 | 40.90 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53.66 | 40.32 | 76.04 | 67.31 | 42.93 | 41.69 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 661M | 52.12 | 37.31 | 74.10 | 66.28 | 42.29 | 40.63 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 518M | 52.70 | 38.44 | 75.04 | 66.60 | 42.53 | 40.87 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 57.19 | 44.18 | 79.48 | 71.92 | 45.23 | 45.15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | 57.73 | 46.11 | 80.01 | 73.19 | 45.71 | 43.62 |

El modelo ocupa la última posición de la serie en MTEB-Avg (51.73), por debajo de las variantes basadas en Qwen2.5 preentrenado (57.19) y de InstructLM (57.73). La diferencia es especialmente marcada en retrieval (36.70 frente a 44.18 y 46.11).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (494M parámetros), más overhead de activaciones; cómodo en GPUs con 4 GB o más.
- Cabe en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en iGPU con suficiente memoria compartida.
- GPU recomendadas para producción: A10, L4, A100 o H100 para lotes grandes y alto throughput; RTX 4090 para desarrollo.
- Despliegue: sentence-transformers (versión >= 4.1.0), transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3 para atención optimizada. También compatible con text-embeddings-inference y endpoints de Hugging Face.
- Al ser un modelo pequeño, la latencia por frase es baja y el throughput alto en GPU; el autor no publica cifras concretas de latencia ni throughput, por lo que no están disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B | 494M | 32.768 | 51.73 | MIT | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | 32.768 | 57.19 | MIT | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | 518M | no disponible | 57.73 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | 677M | no disponible | 53.66 | MIT | Hugging Face |

Frente a sus alternativas de la misma serie, este modelo es el más ligero en parámetros (494M) pero también el de menor rendimiento medio en MTEB. La variante Sentence-Qwen2.5-Bi-EN-0.5B, con los mismos parámetros, supera claramente al modelo desde cero, lo que sugiere que el preentrenamiento desde cero penaliza la calidad de los embeddings en esta escala.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Rendimiento inferior a las alternativas de la misma serie, especialmente en retrieval (36.70 frente a 44.18 del modelo Qwen2.5 preentrenado).
- Riesgo de sesgos heredados de los datasets de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA), que pueden reflejar sesgos sociales o de dominio.
- Posible degradación en dominios muy alejados de los datos de entrenamiento (por ejemplo, texto jurídico o médico especializado).
- Aunque la ventana es de 32.768 tokens, la calidad de los embeddings en secuencias muy largas no está validada por el autor.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las licencias de los datasets de entrenamiento subyacentes si se redistribuye el modelo.
- Requiere trust_remote_code=True en sentence-transformers, lo que implica ejecutar código del repositorio; conviene auditar el código antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B
- Checkpoint base: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B-PT
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
