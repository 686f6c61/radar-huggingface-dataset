# iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B

## Resumen

Sentence-Mistral-Bi-EN-0.5B es un modelo de embeddings de frases en ingles construido sobre una arquitectura Mistral de 518 millones de parametros. Lo desarrolla iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la familia MIREI, un proyecto de investigacion que compara el rendimiento de arquitecturas encoder y decoder en la generacion de embeddings de frases bajo condiciones controladas. El modelo parte del checkpoint preentrenado iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT y se afina con aprendizaje contrastivo supervisado para producir representaciones vectoriales de 1.536 dimensiones mediante mean pooling.

El modelo resuelve el problema de la recuperacion semantica: convierte frases y parrafos en vectores densos que permiten busqueda por similitud, deduplicacion, reranking y clasificacion semantica. Su interes radica en que demuestra que un decoder Mistral de solo 0,5B de parametros puede competir con encoders dedicados como ModernBERT en tareas de embeddings, con una ventana de contexto de 8.192 tokens que supera ampliamente la de muchos modelos de embeddings clasicos limitados a 512 tokens.

Es relevante ahora porque la familia MIREI publica una comparativa controlada de siete variantes (ModernBERT, Llama, Sarashina, Mistral, Qwen2.5 e InstructLM) bajo el mismo protocolo de evaluacion sobre el subconjunto ingles de MTEB v2, lo que permite aislar el efecto de la arquitectura y del modelo base en la calidad del embedding. La licencia MIT y la compatibilidad con text-embeddings-inference facilitan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (decoder transformer, bidireccional para embeddings) |
| Parametros totales | 518.702.592 (518M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.536 (mean pooling) |
| Tokenizer | Mistral, vocabulario de 32.000 tokens |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | 469M |
| Tamano del repositorio | 2,1 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mistral, un transformer decoder con codificacion posicional rotatoria (RoPE). Para la tarea de embeddings se emplea una configuracion bidireccional (Bi) con atencion completa, de modo que cada token atiende a todo el contexto en ambas direcciones, y la representacion de la frase se obtiene mediante mean pooling sobre las 1.536 dimensiones ocultas. El tokenizer es el de Mistral con un vocabulario de 32.000 entradas.

El entrenamiento parte del checkpoint iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT, que actua como modelo preentrenado de forma debilmente supervisada, y se afina con aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. Esta combinacion cubre inferencia textual (NLI), recuperacion de pasajes (MS MARCO, NQ), deteccion de duplicados (Quora) y respuesta a preguntas extractiva (SQuAD, TriviaQA). No se han publicado en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es metodologica: el trabajo MIREI evalua sistematicamente el efecto de la arquitectura encoder frente a decoder en embeddings de frases bajo condiciones identicas.

## Capacidades

- Generacion de embeddings de frases y parrafos en ingles con representacion densa de 1.536 dimensiones.
- Similitud semantica entre textos mediante distancia coseno.
- Recuperacion de informacion (retrieval) en configuracion bi-encoder: codificacion independiente de consultas y documentos.
- Clasificacion de texto por similitud con prototipos o etiquetas.
- Reranking de candidatos recuperados previamente.
- Clustering y deduplicacion semantica de documentos.
- Soporte de secuencias largas de hasta 8.192 tokens, adecuado para parrafos extensos o documentos completos.
- No soporta tool calling ni function calling: es un modelo de embeddings, no un modelo generativo conversacional.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en bases de conocimiento: indexar documentos con el modelo y codificar la consulta del usuario para recuperar los pasajes mas similares por coseno, aprovechando la ventana de 8.192 tokens para indexar fragmentos largos sin truncar.
- Deduplicacion de registros: codificar titulos o descripciones de productos y agrupar por similitud para eliminar entradas duplicadas en catalogos o bases de datos de clientes.
- Reranking en pipelines RAG: usar el modelo como segunda etapa de ordenacion sobre los candidatos recuperados por un retriever lexical (BM25) o un bi-encoder mas ligero, mejorando la precision del contexto enviado al LLM generador.
- Clasificacion de tickets de soporte: codificar el texto de cada ticket y compararlo con embeddings de prototipos por categoria para asignar automaticamente colas de atencion.
- Deteccion de similitud entre preguntas: identificar preguntas duplicadas o equivalentes en foros, FAQs o sistemas de atencion al cliente, tarea para la que el modelo se entreno con el dataset de Quora.
- Filtrado de contenido y moderacion: comparar mensajes entrantes con un conjunto de referencia de ejemplos etiquetados para detectar contenido proximo a categorias prohibidas.
- Agrupacion tematica de documentos: generar embeddings de un corpus y aplicar clustering para organizar articulos, resenas o informes por tematica sin etiquetas previas.

## Benchmarks y rendimiento

Resultados sobre el subconjunto ingles de 37 tareas de MTEB (eng, v2), comparados con las demas variantes de la familia MIREI:

| Modelo | Arquitectura | Parametros | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Mistral-Bi-EN-0.5B (este modelo) | Mistral | 518M | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 661M | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 661M | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B | Qwen2.5 | 494M | 51,73 | 36,70 | 73,86 | 65,20 | 42,00 | 40,90 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | 45,15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 518M | 57,73 | 46,11 | 80,01 | 73,19 | 45,71 | 43,62 |

Cada puntuacion de familia promedia todos los datasets, splits y subconjuntos de la familia, y MTEB-Avg es la media macro sobre las cinco familias. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 (518M parametros x 2 bytes), mas memoria para activaciones segun la longitud de secuencia.
- Cabe en cualquier GPU consumer con 4 GB o mas de VRAM, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores.
- GPU recomendadas para produccion: A100, H100 o L4 para alto throughput; RTX 4090 para despliegues de baja latencia en estaciones de trabajo.
- Al ser un bi-encoder, el throughput escala linealmente con el numero de GPU; soporta batch grande en una sola A100 de 40 GB.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference (compatible segun los tags del modelo), vLLM con soporte de embeddings, y despliegue via transformers con trust_remote_code.
- Requiere flash-attn 2.7.3 o superior y accelerate 1.6.0 o superior segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg (eng v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Mistral-Bi-EN-0.5B | 518M | 8.192 | 52,70 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | 677M | no disponible | 53,66 | MIT | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | no disponible | 57,19 | MIT | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | 518M | no disponible | 57,73 | MIT | Hugging Face |

Dentro de la misma familia, el modelo Mistral queda por debajo de las variantes Qwen2.5 e InstructLM en todas las familias de tareas, y ligeramente por debajo de ModernBERT. Su ventaja relativa es el menor numero de parametros totales (518M frente a 677M de ModernBERT) y la ventana de 8.192 tokens. No se dispone de comparacion con modelos de embeddings de terceros (E5, BGE, GTE) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni evaluado.
- Al ser un modelo de embeddings, no genera texto ni mantiene conversaciones; no debe usarse como sustituto de un LLM generativo.
- Riesgo de alucinacion no aplica en sentido estricto, pero la similitud coseno puede producir falsos positivos en textos con solapamiento lexical sin equivalencia semantica.
- Rendimiento inferior al de otras variantes de la misma familia (Qwen2.5, InstructLM) en todas las familias de MTEB evaluadas, por lo que no es la opcion por defecto recomendada dentro de MIREI.
- Requiere trust_remote_code=True y dependencias especificas (flash-attn, accelerate), lo que anade complejidad al despliegue.
- No se han publicado datos sobre sesgos demograficos, toxicidad o robustez adversarial.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El modelo se creo en julio de 2026 y la ultima actualizacion es de diciembre de 2026; verificar la version antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B
- Modelo base preentrenado: https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B-PT
- Coleccion MIREI en Hugging Face: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
- Variante ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B
- Variante Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B
- Variante Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B
- Variante Qwen2.5: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B
- Variante Qwen2.5 desde cero: https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B
- Variante InstructLM: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B
