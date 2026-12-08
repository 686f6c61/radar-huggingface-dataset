# iamtatsuki05/Llama-Bi-JP-1B-PT-stage2

## Resumen

Llama-Bi-JP-1B-PT-stage2 es un modelo de representaciones de frases (sentence embeddings) para japones, desarrollado por iamtatsuki05 dentro del proyecto MIREI. Convierte el modelo causal iamtatsuki05/Llama-JP-1B-PT-stage2 en un codificador bidireccional estilo LLM2Vec, de modo que las representaciones generadas son adecuadas para similitud semantica, recuperacion de informacion y busqueda densa. El modelo cuenta con aproximadamente 1.224 millones de parametros totales y una dimension de embedding de 1792.

La relevancia de este modelo reside en su enfoque: aplica la receta LLM2Vec a un modelo de lenguaje de tipo Llama preentrenado en japones, obteniendo un encoder bidireccional que conserva el conocimiento linguistico del modelo base. Frente a los encoders clasicos tipo BERT, esta aproximacion busca aprovechar el preentrenamiento a mayor escala del decoder subyacente. El modelo esta publicado bajo licencia MIT, lo que facilita su uso comercial, y se distribuye en formato safetensors con codigo personalizado para transformers.

El modelo esta especializado exclusivamente en japones y se ofrece como pieza de infraestructura para pipelines de RAG, motores de busqueda semantica y sistemas de recomendacion basados en texto. Su ventana maxima de secuencia es de 8192 tokens y su tokenizador SentencePiece emplea un vocabulario de 102.400 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama bidireccional estilo LLM2Vec (encoder) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1792 |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | iamtatsuki05/Llama-JP-1B-PT-stage2 |
| Tamano del repositorio | 4,9 GB |

## Arquitectura y entrenamiento

El modelo parte de un transformer de tipo Llama preentrenado en japones y lo transforma en un encoder bidireccional siguiendo el paradigma LLM2Vec. La atencion causal del modelo original se sustituye por atencion bidireccional, de forma que cada token puede atender a todo el contexto, lo que resulta adecuado para producir representaciones de frase que agreguen informacion de toda la secuencia. La model card indica que el modelo tiene aproximadamente 1000 millones de parametros no de embedding y que emplea RoPE como codificacion posicional.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo expone metodos dedicados `encode_query` y `encode_document`, lo que sugiere un entrenamiento asimetrico orientado a recuperacion, con instrucciones o prefijos distintos para consultas y documentos. La model card cita dos trabajos de referencia del proyecto MIREI: un articulo en NLP2026 sobre analisis comparativo de arquitecturas encoder y decoder para embeddings de frase, y el preprint arXiv 2611.41554 sobre que hace fuertes a los embeddings basados en decoder.

## Capacidades

- Generacion de representaciones de frases (embeddings) para japones, con dimension de salida de 1792.
- Codificacion separada de consultas y documentos mediante `encode_query` y `encode_document`.
- Similitud semantica entre textos mediante distancia coseno.
- Recuperacion de informacion y busqueda densa (dense retrieval) sobre corpus en japones.
- Soporte de secuencias de hasta 8192 tokens, adecuado para documentos largos.
- Extraccion de caracteristicas (feature-extraction) integrable en transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos con `encode_document` y codificar las consultas de los usuarios con `encode_query` para recuperar los fragmentos mas relevantes por similitud coseno.
- RAG (generacion aumentada por recuperacion): usar el modelo como recuperador en un pipeline que alimente a un LLM generativo con pasajes relevantes de documentacion interna en japones.
- Deduplicacion y agrupamiento de textos: calcular embeddings de articulos, tickets o resenas y agrupar por similitud para detectar contenido duplicado o casi duplicado.
- Sistemas de recomendacion de contenido: representar items y perfiles de usuario en el mismo espacio vectorial para sugerir articulos o productos afines.
- Clasificacion de texto por vecinos mas cercanos: usar los embeddings como caracteristicas de entrada para clasificadores ligeros en tareas como enrutamiento de tickets o moderacion.
- Evaluacion de similitud entre respuestas: comparar respuestas de un sistema con respuestas de referencia en japones para metricas automaticas de calidad.
- Busqueda en bases de conocimiento internas: desplegar el modelo detras de un servicio de embeddings con text-embeddings-inference para consultas de baja latencia sobre documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,5 GB solo para pesos, mas memoria para activaciones y cache; en la practica se recomienda al menos 6-8 GB.
- En cuantizacion de 8 bits, los pesos ocuparian alrededor de 1,2 GB; en 4 bits, alrededor de 0,6 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code=True`, text-embeddings-inference y endpoints compatibles; requiere `flash-attn>=2.7.3`, `transformers>=4.51.0` y `accelerate>=1.6.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Llama-Bi-JP-1B-PT-stage2 | 1.224 M | 8.192 | japones | MIT | LLM2Vec sobre Llama japones |
| Multilingual E5 (base/large) | 278 M / 560 M | 512 | multilingue | MIT | Encoder tipo XLM-R |
| Ruri (varios tamanos) | 70 M - 1.300 M | 512 - 8.192 | japones | Apache 2.0 | Encoder japones especializado |
| BGE-M3 | 568 M | 8.192 | multilingue | MIT | Encoder multilingue multi-funcion |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de resultados de benchmarks de este modelo que permitan contrastar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- El modelo solo soporta japones; su uso con otros idiomas no esta validado y probablemente degrade la calidad de las representaciones.
- Al ser un encoder de representaciones, no genera texto ni responde preguntas; no debe usarse como sustituto de un LLM generativo.
- No se han publicado evaluaciones de sesgos ni de robustez; pueden existir sesgos heredados del corpus de preentrenamiento del modelo base.
- No hay datos publicados sobre rendimiento en benchmarks, por lo que la calidad relativa frente a alternativas establecidas no esta cuantificada.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de desplegarlo en produccion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El uso de `flash-attn` limita el despliegue a GPUs NVIDIA compatibles; en otros hardware sera necesario un camino alternativo de atencion.
- La model card no documenta cuantizaciones oficiales ni resultados de latencia, por lo que el rendimiento en produccion debe medirse en el entorno concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Llama-Bi-JP-1B-PT-stage2
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-JP-1B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Preprint arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
