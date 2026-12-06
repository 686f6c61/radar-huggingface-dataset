# iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT

## Resumen

Sentence-Llama-Bi-JP-0.5B-PT es un modelo de embeddings de frases en japones construido sobre una arquitectura Llama. Lo desarrolla iamtatsuki05 (Tatsuki Okada y colaboradores) dentro de la coleccion MIREI, cuyo objetivo es analizar como se comportan las arquitecturas encoder y decoder a la hora de producir representaciones vectoriales de frases. Parte del modelo base iamtatsuki05/Llama-Bi-JP-0.5B-PT-stage2 y aplica aprendizaje contrastivo debilmente supervisado sobre el dataset cl-nagoya/ruri-dataset-v2-pt.

El modelo genera embeddings de 1.280 dimensiones mediante mean pooling sobre las salidas del transformer, con una longitud maxima de secuencia de 8.192 tokens y un tokenizador SentencePiece con vocabulario de 102.400 entradas. Con 661 millones de parametros totales (530 millones sin contar embeddings), se situa en la gama de modelos de recuperacion ligeros que pueden ejecutarse en GPU de consumo.

Su relevancia actual reside en que demuestra que un decoder Llama adaptado con tecnicas tipo LLM2Vec puede competir con encoders dedicados (ModernBERT, Sarashina) en tareas de similitud semantica y retrieval en japones, con licencia MIT y compatibilidad con text-embeddings-inference, lo que facilita su despliegue en pipelines de busqueda vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer, adaptado a embeddings de frases) |
| Parametros totales | 661.976.320 (661M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.280 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | Coseno |
| Parametros sin embeddings | 530M |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Llama, un transformer decoder con codificacion posicional RoPE. Sobre el checkpoint base Llama-Bi-JP-0.5B-PT-stage2 se aplica aprendizaje contrastivo debilmente supervisado, siguiendo la linea de trabajo LLM2Vec, que convierte decoders en codificadores de frases eficaces. La representacion final se obtiene por mean pooling de las activaciones y se normaliza para comparar con similitud coseno.

El entrenamiento utiliza aproximadamente dos millones de pares debilmente supervisados por subconjunto del dataset cl-nagoya/ruri-dataset-v2-pt, segun indica la model card para la serie MIREI. No se detalla en la informacion disponible el numero total de tokens procesados, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no procede en un modelo de embeddings). La innovacion principal es el analisis comparativo entre arquitecturas encoder y decoder bajo condiciones controladas, documentado en el paper asociado (arXiv 2611.41554).

## Capacidades

- Generacion de embeddings de frases y documentos en japones con 1.280 dimensiones.
- Similitud semantica entre textos mediante distancia coseno.
- Recuperacion de informacion (retrieval) y busqueda semantica densa.
- Extraccion de caracteristicas (feature-extraction) para pipelines de NLP.
- Soporte de secuencias largas de hasta 8.192 tokens, util para documentos extensos.
- Integracion nativa con sentence-transformers, transformers y text-embeddings-inference.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, agentes, vision, audio ni modos de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en japones: indexar un corpus de documentos japoneses y recuperar los mas relevantes ante una consulta en lenguaje natural, aprovechando los 8.192 tokens de contexto para fragmentos largos.
- Sistemas RAG (generacion aumentada por recuperacion): generar embeddings de fragmentos de conocimiento y de la pregunta del usuario para alimentar un LLM generador con el contexto adecuado.
- Deduplicacion y agrupamiento de documentos: calcular similitud coseno entre embeddings para detectar textos casi duplicados o agrupar noticias por tematica.
- Clasificacion y filtrado de contenido: usar los embeddings como entrada a clasificadores ligeros para moderacion o categorizacion de textos japoneses.
- Recomendacion de contenido: representar articulos, productos o publicaciones y recomendar items similares por cercania vectorial.
- Motor de busqueda interno empresarial: desplegar el modelo con text-embeddings-inference o sentence-transformers para busqueda sobre documentacion interna en japones con baja latencia gracias a su tamano de 661M.
- Analisis de similitud en investigacion: comparar arquitecturas encoder frente a decoder en experimentos de representacion de frases, ya que forma parte de la serie MIREI disenada con ese proposito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,4-1,6 GB para los pesos (661M parametros), mas overhead de activaciones que depende de la longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB; en 4 bits, en torno a 0,5 GB (cuantizacion no documentada oficialmente por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para secuencias cortas; A100, H100 o L40S para alto throughput con secuencias largas.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, incluso con margen para batches moderados.
- Opciones de despliegue: sentence-transformers (recomendado por el autor), transformers, text-embeddings-inference, y potencialmente vLLM o TGI mediante adaptadores de embeddings (no confirmado en la informacion).
- Requisitos de software indicados: sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3 para usar flash attention 2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Parametros sin emb. | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-JP-0.5B-PT (este) | Llama | 661M | 530M | 8.192 | MIT | Japones |
| Sentence-ModernBERT-JP-0.5B-PT | ModernBERT | 679M | 548M | no disponible | MIT (misma serie) | Japones |
| Sentence-Sarashina-Bi-0.5B-PT | Llama | 661M | 530M | no disponible | MIT (misma serie) | Japones |

Los tres modelos pertenecen a la misma coleccion MIREI y se entrenaron con aproximadamente dos millones de pares debilmente supervisados por subconjunto del mismo dataset, lo que permite una comparacion controlada entre arquitecturas. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones; su rendimiento en otros idiomas no esta garantizado ni documentado.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales; no debe usarse para generacion, chat ni razonamiento.
- Riesgo de sesgos heredados del corpus de entrenamiento (cl-nagoya/ruri-dataset-v2-pt) y del modelo base Llama-Bi-JP-0.5B-PT-stage2, no evaluados en la informacion disponible.
- Los embeddings pueden reflejar sesgos sociales o culturales presentes en los datos; conviene auditar en aplicaciones sensibles.
- La calidad del retrieval depende de la normalizacion de embeddings y de la metrica coseno; usar otra metrica puede degradar resultados.
- Requiere trust_remote_code=True y codigo personalizado (custom_code), lo que implica revisar el codigo antes de desplegar en entornos de produccion.
- Dependencia de flash-attn >= 2.7.3 para el modo recomendado; sin el, el rendimiento puede variar.
- Licencia MIT permite uso comercial, pero no se ofrecen garantias de exactitud ni soporte por parte del autor.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que la evaluacion comparativa queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/Llama-Bi-JP-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-dataset-v2-pt
- Paper (arXiv 2611.41554): https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B-PT
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B-PT
- Licencia MIT: https://opensource.org/license/mit/
