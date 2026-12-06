# iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT

## Resumen

Sentence-Sarashina-Bi-JP-1B-PT es un modelo de embeddings de frases en japones desarrollado por iamtatsuki05, construido a partir del modelo base Sarashina 2.2 Bi 1B y entrenado con aprendizaje contrastivo debilmente supervisado sobre el dataset cl-nagoya/ruri-dataset-v2-pt. Su funcion es convertir texto japones en vectores densos de 1.792 dimensiones (pooling de media) aptos para busqueda semantica, recuperacion de informacion y similitud entre frases.

El modelo emplea una arquitectura Llama (decoder-only) adaptada a tareas de embedding mediante la receta llm2vec, con una longitud maxima de secuencia de 8.192 tokens y un tokenizador SentencePiece con vocabulario de 102.400 entradas. Forma parte de la coleccion MIREI, que compara variantes basadas en ModernBERT y Llama bajo el mismo protocolo de entrenamiento.

Es relevante para quienes necesitan un encoder japones de tamano medio (1.224 millones de parametros, 1.040 millones sin embeddings) con licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de RAG y recuperacion semantica sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder-only, adaptado a embeddings) |
| Parametros totales | 1.224.038.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16 recomendado) |
| Idiomas soportados | japones |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.792 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 1.040M |

## Arquitectura y entrenamiento

El modelo se basa en Sarashina 2.2 Bi 1B, un transformer decoder-only de tipo Llama con codificacion posicional RoPE y tokenizador SentencePiece de gran vocabulario (102.400). Sobre esa base se aplica un envoltorio de sentence-transformers con pooling de media para obtener un vector de 1.792 dimensiones por texto, siguiendo la aproximacion llm2vec de adaptar decoders a tareas de representacion.

El entrenamiento consiste en aprendizaje contrastivo debilmente supervisado sobre cl-nagoya/ruri-dataset-v2-pt, usando hasta dos millones de pares por subconjunto del dataset. La receta es compartida con las variantes ModernBERT y Llama de la serie MIREI, lo que permite comparar arquitecturas bajo condiciones identicas. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases en japones con normalizacion L2 opcional.
- Busqueda semantica y recuperacion de informacion (retrieval) sobre corpus japoneses.
- Calculo de similitud entre frases mediante distancia coseno.
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y deduplicacion de textos.
- Soporte de secuencias de hasta 8.192 tokens, adecuado para documentos largos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de representacion, no generativo.

## Casos de uso

- Busqueda semantica en documentacion interna japonesa: indexar manuales y recuperar fragmentos relevantes mediante similitud coseno sobre embeddings de 1.792 dimensiones.
- RAG (generacion aumentada por recuperacion) en japones: usar el modelo como retriever para alimentar un LLM generativo con pasajes relevantes de hasta 8.192 tokens.
- Deduplicacion de registros: agrupar entradas de bases de datos o tickets de soporte con textos casi identicos mediante clustering de embeddings.
- Clasificacion de textos: entrenar un clasificador ligero sobre los embeddings congelados para categorizar consultas o resenas.
- Moderacion y filtrado de contenido: comparar mensajes entrantes contra una lista de patrones conocidos por similitud semantica.
- Sistemas de preguntas frecuentes: emparejar la pregunta del usuario con la entrada mas cercana del FAQ sin necesidad de coincidencia exacta de palabras.
- Recomendacion de contenido: calcular similitud entre articulos o productos descritos en japones para sugerir elementos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,5 GB solo para pesos; con activaciones y overhead de sentence-transformers, entre 3 y 5 GB segun el tamano de lote y la longitud de secuencia.
- VRAM estimada en fp32: aproximadamente 4,9 GB solo para pesos.
- GPU recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en produccion moderada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante) usando bf16 o fp16.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, Hugging Face Inference Endpoints; requiere trust_remote_code y, opcionalmente, flash-attn 2.7.3 o superior.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-Sarashina-Bi-JP-1B-PT | Llama | 1.224M | 8.192 | MIT | Hugging Face |
| Sentence-Llama-Bi-JP-1B-PT | Llama | 1.224M | no disponible | MIT | Hugging Face |
| Sentence-ModernBERT-JP-1B-PT | ModernBERT | 1.304M | no disponible | MIT | Hugging Face |

Las tres variantes comparten la misma receta de entrenamiento debilmente supervisado sobre cl-nagoya/ruri-dataset-v2-pt y forman parte de la coleccion MIREI. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; su rendimiento en otros idiomas no esta validado.
- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente.
- Riesgo de sesgos heredados del corpus de entrenamiento (ruri-dataset-v2-pt); no se documentan evaluaciones de sesgo.
- La supervision es debilmente contrastiva, lo que puede limitar la precision en dominios muy especializados.
- Requiere trust_remote_code y versiones concretas de sentence-transformers (>=4.1.0), transformers (>=4.51.0) y accelerate (>=1.6.0).
- La licencia MIT permite uso comercial sin restricciones, pero conviene verificar las condiciones del dataset de entrenamiento subyacente.
- No se han publicado resultados de benchmarks que permitan estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-JP-1B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/sarashina2.2-Bi-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-dataset-v2-pt
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Variante ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-1B-PT
- Variante Llama: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-1B-PT
- Licencia MIT: https://opensource.org/license/mit/
