# iamtatsuki05/Sentence-Llama-Bi-EN-1B

## Resumen

Sentence-Llama-Bi-EN-1B es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05, parte de la familia MIREI. Se construye a partir del checkpoint iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT y se ajusta mediante aprendizaje contrastivo supervisado sobre los subconjuntos supervisados del dataset sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA). El resultado es un encoder bi-codificador que produce embeddings de 1.792 dimensiones mediante mean pooling.

El modelo emplea una arquitectura Llama con 1.224 millones de parámetros totales (1.040 millones sin contar las embeddings), tokenizador SentencePiece con vocabulario de 102.400 tokens y codificación posicional RoPE. Soporta secuencias de hasta 8.192 tokens, lo que permite procesar documentos y pasajes extensos en tareas de recuperación y similitud semántica. La licencia MIT facilita su integración en productos comerciales sin restricciones adicionales.

Su relevancia actual radica en el estudio comparativo que acompaña al modelo sobre arquitecturas encoder frente a decoder para embeddings de frases, publicado en el paper arXiv 2611.41554 y presentado en NLP2026. El modelo se distribuye con compatibilidad para text-embeddings-inference y endpoints de Hugging Face, lo que simplifica su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder adaptado a embeddings bi-codificador) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en un transformer de tipo Llama configurado como encoder bi-codificador: cada texto se procesa de forma independiente y se agrega en un único vector de 1.792 dimensiones mediante mean pooling. La tokenización usa SentencePiece con un vocabulario de 102.400 entradas y la codificación posicional es RoPE, lo que permite manejar secuencias de hasta 8.192 tokens. La similitud entre embeddings se calcula con distancia coseno y se recomienda normalizar los vectores antes de comparar.

El entrenamiento parte del checkpoint iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT y aplica aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data, que incluyen AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases adicionales de RLHF o DPO. El modelo requiere sentence-transformers 4.1.0 o superior, transformers 4.51.0 o superior, accelerate 1.6.0 o superior, sentencepiece 0.2.0 o superior y flash-attn 2.7.3 o superior, y se ejecuta con `trust_remote_code=True` y `attn_implementation="flash_attention_2"`.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés con 1.792 dimensiones y normalización opcional.
- Similitud semántica entre textos mediante distancia coseno.
- Recuperación de información (retrieval) con consultas y documentos codificados de forma independiente.
- Clasificación de textos a partir de sus representaciones vectoriales.
- Reranking de candidatos recuperados en pipelines de búsqueda.
- Clustering de documentos y agrupamiento semántico.
- Procesamiento de secuencias largas de hasta 8.192 tokens, adecuado para pasajes extensos.
- Integración con text-embeddings-inference y endpoints compatibles de Hugging Face.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo de extracción de características, no un modelo generativo conversacional.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos como embeddings de 1.792 dimensiones y recuperar pasajes relevantes para consultas en lenguaje natural, aprovechando la ventana de 8.192 tokens para fragmentos largos.
- Motor de preguntas y respuestas sobre base documental: codificar preguntas y fragmentos de conocimiento (por ejemplo, artículos de soporte) y seleccionar los pasajes con mayor similitud coseno antes de pasarlos a un modelo generativo.
- Deduplicación de contenido: comparar embeddings de artículos, tickets o publicaciones para detectar duplicados y near-duplicates en grandes corpus, usando la similitud coseno como umbral configurable.
- Reranking en pipelines de búsqueda híbrida: combinar un recuperador léxico (BM25) con este modelo para reordenar los candidatos según similitud semántica y mejorar la precisión del top-k.
- Clustering y taxonomía de catálogos: agrupar productos, noticias o tickets por temática a partir de sus embeddings, útil para etiquetado automático y organización de contenidos.
- Moderación y clasificación de textos: usar los embeddings como entrada de un clasificador ligero para detectar categorías (spam, toxicidad, temática) en flujos de alto volumen.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores y calcular afinidad semántica para sugerencias.

## Benchmarks y rendimiento

| Modelo | Arquitectura | Parametros | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-1B | ModernBERT | 1304M | 54,76 | 42,27 | 76,72 | 68,47 | 43,87 | 42,46 |
| Sentence-Llama-Bi-EN-1B (este modelo) | Llama | 1224M | 52,94 | 39,04 | 75,45 | 66,46 | 42,47 | 41,28 |
| Sentence-Sarashina-Bi-EN-1B | Llama | 1224M | 57,56 | 44,90 | 79,78 | 73,48 | 45,98 | 43,64 |

Las puntuaciones se miden sobre el subconjunto inglés de 37 tareas de MTEB (eng, v2), que cubre las cinco familias de tareas de JMTEB. Cada puntuación de familia promedia todos los datasets, splits y subconjuntos de la familia, y MTEB-Avg es la media macro sobre las cinco familias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en bfloat16 para los 1.224 millones de parámetros, más el espacio de activaciones según la longitud de secuencia; con secuencias de 8.192 tokens las activaciones pueden requerir varios GB adicionales.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090 y RTX 3090 son suficientes para inferencia en bfloat16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para secuencias cortas y lotes pequeños; se recomienda 16 GB o más para lotes mayores o secuencias largas.
- Opciones de despliegue: sentence-transformers, Hugging Face text-embeddings-inference (endpoints compatibles), transformers con accelerate; requiere flash-attn 2.7.3 o superior para la atención optimizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | MTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-EN-1B | Llama | 1224M | 8.192 | 52,94 | MIT | Hugging Face |
| Sentence-ModernBERT-EN-1B | ModernBERT | 1304M | no disponible | 54,76 | MIT (según colección MIREI) | Hugging Face |
| Sentence-Sarashina-Bi-EN-1B | Llama | 1224M | no disponible | 57,56 | MIT (según colección MIREI) | Hugging Face |

Dentro de la propia familia MIREI, Sentence-Sarashina-Bi-EN-1B obtiene las mejores puntuaciones en las cinco familias de MTEB, mientras que este modelo Llama queda por debajo de ModernBERT en promedio y en recuperación. La información disponible no incluye comparaciones con modelos de embeddings de otros autores.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su rendimiento en otros idiomas.
- Es un modelo de embeddings, no un generador de texto: no responde preguntas ni mantiene conversaciones por sí mismo.
- Riesgo de alucinación no aplica directamente al no generar texto, pero los embeddings pueden producir similitudes engañosas en dominios muy especializados o con vocabulario fuera de distribución.
- No se han publicado datos sobre sesgos demográficos o culturales en la información disponible.
- La ventana de 8.192 tokens limita el tamaño de los pasajes; textos más largos deben fragmentarse.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de desplegarlo en entornos sensibles.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los datasets de entrenamiento subyacentes si se redistribuye el modelo.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el rendimiento tras cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-1B-PT
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-1B
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-1B
- Licencia MIT: https://opensource.org/license/mit/
