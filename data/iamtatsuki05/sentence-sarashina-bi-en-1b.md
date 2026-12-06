# iamtatsuki05/Sentence-Sarashina-Bi-EN-1B

## Resumen

Sentence-Sarashina-Bi-EN-1B es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05, parte de la familia MIREI. Se trata de un ajuste fino del checkpoint iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT mediante aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA). El resultado es un encoder de 1.224 millones de parámetros que produce vectores de 1.792 dimensiones mediante mean pooling.

El modelo resuelve el problema de generar representaciones densas de frases para tareas de recuperación, similitud semántica y clustering, empleando una arquitectura Llama (decoder-only adaptado a embeddings) en lugar de los encoders BERT clásicos. Su relevancia radica en que demuestra que los decoders basados en Llama pueden superar a alternativas encoder como ModernBERT en el benchmark MTEB, con un promedio de 57,56 frente a 54,76 del modelo ModernBERT de la misma familia.

Soporta secuencias de hasta 8.192 tokens, lo que lo hace adecuado para documentos largos en pipelines de recuperación aumentada (RAG). La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El modelo está pensado exclusivamente para inglés y se distribuye en formato safetensors con código personalizado (custom_code) para su integración con sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only, adaptado a embeddings) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Tamano del repo | 4,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama, un transformer decoder-only. A diferencia de los encoders bidireccionales tradicionales (BERT, ModernBERT), emplea atención causal y se adapta a la generación de embeddings de frases mediante mean pooling sobre las representaciones de salida. Cuenta con 1.224 millones de parámetros totales, de los cuales 1.040 millones corresponden al cuerpo del modelo sin contar la capa de embeddings (vocabulario de 102.400 tokens). Utiliza RoPE como codificación posicional y produce vectores de 1.792 dimensiones.

El entrenamiento parte del checkpoint iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT (preentrenamiento débilmente supervisado) y aplica aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data: AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La innovación principal consiste en demostrar que un decoder Llama, correctamente ajustado, supera a encoders como ModernBERT en tareas de embeddings, tal como se documenta en el paper asociado (arXiv:2611.41554).

## Capacidades

- Generación de embeddings de frases en inglés de 1.792 dimensiones para similitud semántica.
- Recuperación de información (retrieval) densa, adecuada para pipelines RAG.
- Clustering de textos y agrupación semántica.
- Clasificación de textos mediante representaciones vectoriales.
- Reranking de pares consulta-documento.
- Similitud semántica de pares de frases (STS).
- Procesamiento de secuencias largas de hasta 8.192 tokens.
- Soporte de normalización de embeddings para uso con similitud coseno.
- Integración con sentence-transformers, transformers, accelerate y flash-attn.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.

## Casos de uso

- Recuperación aumentada por generación (RAG): el modelo genera embeddings de documentos y consultas con hasta 8.192 tokens de contexto, lo que permite indexar fragmentos largos sin truncamiento agresivo y mejorar la precisión de recuperación en asistentes documentales.
- Búsqueda semántica en bases de conocimiento internas: se indexan artículos, manuales o tickets con embeddings normalizados y se consultan por similitud coseno, sustituyendo búsquedas por palabras clave por recuperación semántica.
- Deduplicación de contenidos: el clustering sobre embeddings permite detectar preguntas duplicadas (como en Quora) o artículos repetidos en catálogos y foros, usando el modelo entrenado específicamente con ese tipo de datos.
- Reranking en motores de búsqueda: tras una primera fase de recuperación léxica (BM25), el modelo puntúa pares consulta-documento por similitud semántica para reordenar los resultados antes de mostrarlos.
- Clasificación de textos por similitud: se generan embeddings de prototipos por categoría y se asigna la clase más cercana a cada documento, útil para triaje de correos o etiquetado de soporte.
- Sistemas de recomendación de contenido: se calcula la similitud entre el perfil del usuario (texto agregado) y descripciones de artículos o productos para sugerir elementos afines.
- Análisis de similitud en investigación: comparación de abstracts, patentes o publicaciones mediante distancias coseno para estudios bibliométricos y mapas temáticos.

## Benchmarks y rendimiento

Resultados en el subconjunto inglés de MTEB (eng, v2), 37 tareas que cubren las cinco familias de tareas de JMTEB. Cada puntuación de familia promedia todos los datasets, splits y subconjuntos de la familia; MTEB-Avg es la media macro sobre las cinco familias.

| Modelo | Arquitectura | Parametros | MTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-1B (este modelo) | Llama | 1224M | 57,56 | 44,90 | 79,78 | 73,48 | 45,98 | 43,64 |
| Sentence-ModernBERT-EN-1B | ModernBERT | 1304M | 54,76 | 42,27 | 76,72 | 68,47 | 43,87 | 42,46 |
| Sentence-Llama-Bi-EN-1B | Llama | 1224M | 52,94 | 39,04 | 75,45 | 66,46 | 42,47 | 41,28 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,5 GB solo para pesos; con activaciones y overhead de sentence-transformers, entre 4 y 6 GB para lotes pequeños.
- VRAM estimada en fp32: alrededor de 4,9 GB solo para pesos, más overhead.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM en bf16; en cuantización de 8 bits cabría en 6 GB.
- Opciones de despliegue: sentence-transformers (recomendado por el autor), transformers, text-embeddings-inference, vLLM (con soporte de embeddings) y endpoints de Hugging Face.
- Requiere flash-attn >= 2.7.3 y sentence-transformers >= 4.1.0 para el modo recomendado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-EN-1B | 1224M | 8.192 | 57,56 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-1B | 1304M | no disponible | 54,76 | no disponible | Hugging Face |
| Sentence-Llama-Bi-EN-1B | 1224M | no disponible | 52,94 | no disponible | Hugging Face |

Los tres modelos pertenecen a la misma familia MIREI del mismo autor y comparten metodología de entrenamiento. Sentence-Sarashina-Bi-EN-1B obtiene la mejor puntuación global y en cada una de las cinco familias de tareas evaluadas. La comparación con modelos externos de la misma categoría (por ejemplo, encoders de embeddings de 1B parámetros de otros desarrolladores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- Está diseñado exclusivamente para generar embeddings, no para generación de texto.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud semántica puede producir falsos positivos en recuperación cuando los textos comparten vocabulario pero difieren en significado.
- Los sesgos presentes en los datasets de entrenamiento (AllNLI, MS MARCO, Quora, NQ, SQuAD, TriviaQA) pueden reflejarse en los embeddings y afectar a la equidad en tareas de clasificación o recuperación.
- Requiere trust_remote_code=True y código personalizado, lo que implica revisar el código remoto antes de usarlo en producción.
- La longitud máxima de 8.192 tokens puede ser insuficiente para documentos muy largos, que requerirán fragmentación.
- No se han publicado datos sobre cuantización ni sobre latencia/throughput en la información disponible.
- El modelo tiene pocas descargas (82) y ningún like, lo que sugiere una validación comunitaria limitada.
- Aunque la licencia es MIT, el uso de código personalizado y dependencias como flash-attn debe verificarse en el entorno de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B-PT
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B
- Modelo hermano Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B
- Licencia MIT: https://opensource.org/license/mit/
