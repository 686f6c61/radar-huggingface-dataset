# iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT

## Resumen

Sentence-ModernBERT-EN-0.5B-PT es un modelo de embeddings de frases en ingles construido por iamtatsuki05 (Tatsuki Okada y colaboradores) envolviendo el encoder base ModernBERT-EN-0.5B-PT-stage2 con un entrenamiento contrastivo debilmente supervisado. El resultado es un encoder que produce vectores densos de 1.280 dimensiones mediante mean pooling, pensado para tareas de retrieval, similitud semantica y busqueda densa. Forma parte de la coleccion MIREI, una serie de encoders de 0,5B que compara arquitecturas encoder y decoder bajo condiciones de entrenamiento identicas.

El modelo resuelve el problema de obtener representaciones de frase de alta calidad sobre una arquitectura ModernBERT, que combina atencion lineal con atencion local/global para manejar secuencias largas de hasta 8.192 tokens. Frente a los encoders BERT clasicos limitados a 512 tokens, este modelo permite indexar documentos completos o pasajes extensos sin truncamiento, lo que es relevante para pipelines RAG y motores de busqueda semantica.

Con 677.538.560 parametros totales (546M sin contar embeddings) y un tokenizador SentencePiece de 102.400 entradas, el modelo se situa en la gama media de encoders. Su licencia MIT y su compatibilidad con text-embeddings-inference y endpoints lo hacen directamente desplegable en infraestructura de produccion, aunque su alcance se limita al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion lineal y RoPE) |
| Parametros totales | 677.538.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1.280 (mean pooling) |
| Tokenizador | SentencePiece, vocabulario de 102.400 |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 546M |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer que introduce atencion lineal (alternando capas de atencion local y global) y codificacion posicional rotatoria (RoPE), lo que le permite procesar secuencias de hasta 8.192 tokens con un coste computacional menor que un transformer de atencion completa equivalente. El modelo base es ModernBERT-EN-0.5B-PT-stage2, sobre el que se aplica un envoltorio de sentence-transformers con mean pooling para generar el embedding de frase de 1.280 dimensiones.

El entrenamiento contrastivo se realizo sobre los subconjuntos debilmente supervisados del dataset sentence-transformers/embedding-training-data, con aproximadamente 16,1 millones de pares de entrenamiento. La receta es identica a la del resto de la serie MIREI (Llama, Sarashina, Mistral, Qwen2.5), lo que permite comparar arquitecturas bajo condiciones controladas. El modelo forma parte del trabajo recogido en el paper arXiv 2611.41554, que analiza que hace fuertes a los embeddings de frase basados en decoder y replantea la comparacion entre arquitecturas encoder y decoder para esta tarea.

## Capacidades

- Generacion de embeddings de frase en ingles de 1.280 dimensiones con normalizacion opcional y similitud coseno.
- Retrieval denso y busqueda semantica sobre pasajes largos gracias a la ventana de 8.192 tokens.
- Similitud semantica entre pares de frases y deteccion de duplicados o near-duplicates.
- Clustering y agrupamiento de documentos por similitud de embedding.
- Feature extraction a nivel de token o de secuencia para pipelines downstream.
- Soporte de text-embeddings-inference y endpoints compatibles para despliegue como servicio de embeddings.
- No soporta tool calling, agentes, vision ni audio: es un encoder puro de representacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos de hasta 8.192 tokens por fragmento y recuperar los pasajes mas relevantes para una consulta en lenguaje natural mediante similitud coseno.
- Pipeline RAG (retrieval-augmented generation): usar el modelo como retriever denso que alimenta a un LLM generativo, aprovechando la ventana larga para reducir el numero de fragmentos y preservar contexto.
- Deduplicacion de catalogos y bases de conocimiento: calcular embeddings de registros y agrupar los que superan un umbral de similitud coseno para eliminar entradas redundantes.
- Clasificacion y enrutamiento de tickets de soporte: generar embeddings de las incidencias y asignarlas a colas o equipos segun la similitud con prototipos previamente etiquetados.
- Moderacion y agrupamiento de contenido: detectar textos semanticamente proximos a casos ya revisados para priorizar la revision manual.
- Motor de recomendacion de articulos o productos: indexar el catalogo con embeddings y recuperar los items mas proximos a la representacion del historial del usuario.
- Evaluacion de calidad de traducciones o parafrasis: medir la similitud semantica entre original y variante mediante el coseno de sus embeddings, sin depender de coincidencia lexica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MTEB, BEIR ni otras metricas de evaluacion para este modelo concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,4 GB para los pesos (677M parametros), mas overhead de activaciones que depende de la longitud de secuencia y del tamano de batch.
- En cuantizacion de 8 bits: alrededor de 0,7 GB de pesos; en 4 bits, alrededor de 0,35 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: A100, H100 o L40S para throughput alto con lotes grandes; RTX 4090, RTX 3090 o RTX A5000 son suficientes para inferencia en produccion moderada.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM, incluso con secuencias largas y batches moderados.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference, vLLM con soporte de embeddings, o exportacion a ONNX. La model card requiere sentence-transformers>=4.1.0, transformers>=4.51.0, accelerate>=1.6.0, sentencepiece>=0.2.0 y flash-attn>=2.7.3 para el modo flash attention.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de 0,5B, se espera un throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Embedding | Licencia |
|---|---|---|---|---|---|
| Sentence-ModernBERT-EN-0.5B-PT (este) | ModernBERT | 677M | 8.192 | 1.280 | MIT |
| Sentence-Llama-Bi-EN-0.5B-PT | Llama | 661M | no disponible | no disponible | MIT |
| Sentence-Mistral-Bi-EN-0.5B-PT | Mistral | 518M | no disponible | no disponible | MIT |
| Sentence-Qwen2.5-Bi-EN-0.5B-PT | Qwen2.5 | 494M | no disponible | no disponible | MIT |

Los tres modelos alternativos pertenecen a la misma serie MIREI del mismo autor y comparten la receta de entrenamiento contrastivo sobre los mismos 16,1 millones de pares, por lo que constituyen la comparacion natural. No se dispone de datos de rendimiento comparativo (MTEB u otras metricas) en la informacion proporcionada para establecer cual es superior en tareas concretas.

## Limitaciones y advertencias

- Solo soporta ingles: los embeddings de texto en otros idiomas, incluido el castellano, no son fiables.
- Es un encoder de representacion, no un modelo generativo: no produce texto ni responde preguntas directamente.
- Riesgo de sesgos heredados del dataset de entrenamiento (sentence-transformers/embedding-training-data), que puede infrarrepresentar dominios especializados o variedades linguisticas.
- La supervision es debilmente supervisada, lo que puede degradar la calidad en dominios muy tecnicos o con jerga especifica frente a modelos afinados con datos etiquetados de alta calidad.
- Aunque la ventana es de 8.192 tokens, el mean pooling sobre secuencias muy largas puede diluir la informacion relevante; conviene evaluar el truncamiento o la fragmentacion en el caso de uso concreto.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- El modelo tiene muy pocas descargas (73) y cero likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se han publicado benchmarks, lo que impide verificar afirmaciones de calidad frente a alternativas establecidas como los modelos de la familia sentence-transformers o E5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT
- Modelo base: https://huggingface.co/iamtatsuki05/ModernBERT-EN-0.5B-PT-stage2
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper arXiv 2611.41554: https://arxiv.org/abs/2611.41554
- README en japones: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B-PT/blob/main/README_JA.md
- Licencia MIT: https://opensource.org/license/mit/
