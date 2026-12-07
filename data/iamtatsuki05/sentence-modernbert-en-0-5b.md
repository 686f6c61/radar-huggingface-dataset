# iamtatsuki05/Sentence-ModernBERT-EN-0.5B

## Resumen

Sentence-ModernBERT-EN-0.5B es un modelo de embeddings de frases en ingles desarrollado por iamtatsuki05 dentro del proyecto MIREI. Se trata de un encoder ModernBERT afinado mediante aprendizaje contrastivo supervisado sobre los subconjuntos supervisados del dataset sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA). Produce representaciones densas de 1.280 dimensiones mediante mean pooling y esta pensado para tareas de similitud semantica, recuperacion de informacion y clustering.

El modelo parte del checkpoint preentrenado iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT y constituye la variante encoder de una familia comparativa de encoders/decoders de ~0,5B parametros. Su interes radica en que permite medir, bajo condiciones controladas, como rinde una arquitectura encoder pura (ModernBERT) frente a decoders adaptados a embeddings (Llama, Mistral, Qwen2.5), un analisis publicado en el paper arXiv:2611.41554.

Con 677,5 millones de parametros totales, ventana de 8.192 tokens, vocabulario de 102.400 tokens y licencia MIT, es un modelo compacto orientado a despliegue en produccion para pipelines de busqueda semantica y RAG en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 677.538.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar, pero no se documentan variantes oficiales) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.280 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT con codificacion posicional RoPE y soporte de FlashAttention 2. Sobre el checkpoint preentrenado (PT) se aplica un ajuste fino con aprendizaje contrastivo supervisado, generando embeddings de frase de 1.280 dimensiones mediante mean pooling. La longitud maxima de secuencia es de 8.192 tokens, lo que lo situa por encima de la mayoria de encoders de embeddings tradicionales limitados a 512 tokens.

El entrenamiento utiliza los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo de embeddings). La innovacion principal es metodologica: forma parte de un estudio comparativo que aísla el efecto de la arquitectura (encoder frente a decoder) manteniendo constantes los datos y el regimen de entrenamiento.

## Capacidades

- Generacion de embeddings de frases en ingles de 1.280 dimensiones para similitud semantica.
- Recuperacion de informacion (retrieval) densa query-documento.
- Similitud semantica entre pares de frases (STS).
- Clasificacion de textos mediante embeddings.
- Reranking de candidatos recuperados.
- Clustering de documentos o frases por similitud coseno.
- Procesamiento de secuencias largas de hasta 8.192 tokens.
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 8.192 tokens y recuperar por similitud coseno con la consulta del usuario, aprovechando el contexto largo para no trocear en exceso.
- Pipeline RAG en ingles: generar embeddings de chunks de conocimiento y de la pregunta para alimentar un LLM generador, con coste de inferencia bajo al ser un encoder de 677M.
- Deduplicacion de registros: comparar embeddings de entradas de bases de datos (p. ej. preguntas de Quora o tickets) y marcar pares con similitud alta como duplicados.
- Clustering de feedback de usuarios: agrupar reseñas o tickets por tematica usando los embeddings y un algoritmo de clustering sobre la metrica coseno.
- Reranking en motores de busqueda: recuperar candidatos con un sistema lexico y reordenarlos con la similitud del modelo.
- Deteccion de parafrasis: identificar preguntas equivalentes en un FAQ o foro, dado el ajuste sobre Quora duplicate questions.
- Clasificacion de textos por similitud con prototipos: asignar categorias comparando el embedding del texto con embeddings de referencia de cada clase.

## Benchmarks y rendimiento

Resultados en el subconjunto ingles de 37 tareas de MTEB (eng, v2), comparados con otras variantes de la misma familia MIREI:

| Modelo | Arquitectura | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-0.5B (este) | ModernBERT | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B | Qwen2.5 | 51,73 | 36,70 | 73,86 | 65,20 | 42,00 | 40,90 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | 45,15 |
| Sentence-InstructLM-Bi-EN-0.5B | Mistral | 57,73 | 46,11 | 80,01 | 73,19 | 45,71 | 43,62 |

Los resultados se miden sobre el subconjunto ingles de 37 tareas de MTEB (eng, v2); cada familia promedia todos los datasets, splits y subconjuntos, y MTEB-Avg es la media macro de las cinco familias.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 los pesos ocupan aproximadamente 1,35 GB; con overhead de activaciones y batches pequenos, cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU moderna con soporte de FlashAttention 2 (A100, H100, L40S, RTX 4090, RTX 3090). Tambien funciona en GPU consumer de gama media.
- Cabe en GPU consumer: si, incluidas RTX 3060 (12 GB), RTX 4060 Ti y superiores; en cuantizacion podria ejecutarse incluso en GPUs de 2 GB.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), vLLM (soporte de embeddings), y exportacion a ONNX o GGUF mediante herramientas de la comunidad.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg (eng v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-0.5B | 677M | 8.192 | 53,66 | MIT | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | no disponible | 57,19 | MIT | Hugging Face |
| Sentence-InstructLM-Bi-EN-0.5B | 518M | no disponible | 57,73 | MIT | Hugging Face |
| Sentence-Sarashina-Bi-EN-0.5B | 661M | no disponible | 56,54 | MIT | Hugging Face |

Dentro de la propia familia MIREI, este modelo es el de menor MTEB-Avg, aunque destaca por su contexto de 8.192 tokens, superior al de las alternativas comparadas segun la informacion disponible. No se dispone de comparacion con modelos de embeddings externos a la familia.

## Limitaciones y advertencias

- Modelo exclusivamente en ingles: no soporta otros idiomas.
- No es un modelo generativo: no puede usarse para chat, razonamiento ni generacion de codigo.
- Riesgo de alucinacion no aplicable en sentido estricto, pero los embeddings pueden producir similitudes altas entre textos no relacionados en dominios fuera de distribucion.
- Rendimiento por debajo de otras variantes de la misma familia en MTEB-Avg, Retrieval y Clustering.
- Los sesgos heredados de los datasets de entrenamiento (MS MARCO, NQ, SQuAD, etc.) pueden reflejarse en los embeddings.
- Licencia MIT permite uso comercial sin restricciones documentadas, pero se recomienda verificar el cumplimiento de las licencias de los datasets de entrenamiento subyacentes.
- Requiere sentence-transformers >= 4.1.0, transformers >= 4.51.0 y, para FlashAttention 2, flash-attn >= 2.7.3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B
- Checkpoint base preentrenado: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
