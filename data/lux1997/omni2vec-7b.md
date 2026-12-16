# Lux1997/Omni2Vec-7B

## Resumen

Omni2Vec-7B es un modelo de embeddings multimodales desarrollado por Lux1997, derivado mediante ajuste fino del backbone Qwen2.5-Omni-7B Thinker. Su funcion principal es proyectar consultas y candidatos de texto, imagen, video y audio a un espacio vectorial comun de 3.584 dimensiones, permitiendo busqueda y recuperacion cross-modal mediante similitud coseno. El modelo no genera texto: es un encoder de proposito especifico para tareas de retrieval.

La relevancia de Omni2Vec-7B radica en que unifica las cuatro modalidades en un unico espacio de embeddings, algo poco habitual en modelos de codigo abierto de este tamano. Con 8.931.813.888 parametros y licencia Apache 2.0, se posiciona como una alternativa abierta a sistemas propietarios de busqueda multimodal. Segun la model card, alcanza una media de 54,69 en el promedio de 190 tareas de MMEB-V3, frente a los 52,56 de su variante Omni2Vec-3B.

El modelo esta publicado en Hugging Face bajo el pipeline `feature-extraction`, con pesos en formato safetensors y un tamano de repositorio de 17,9 GB. El adaptador de ajuste fino esta fusionado en los pesos, por lo que no requiere cargar adaptadores adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2.5-Omni-7B Thinker (encoder de embeddings) |
| Parametros totales | 8.931.813.888 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 posiciones para entradas multimodales; 2.048 tokens para texto solo (truncado en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Omni2Vec-7B se construye sobre el Thinker de Qwen2.5-Omni-7B, un transformer multimodal que procesa texto, imagen, video y audio. El modelo produce embeddings de 3.584 dimensiones mediante un pooling de la ultima capa de estados ocultos: se promedian los estados sobre las posiciones no rellenas (excluyendo padding) y se aplica normalizacion L2, de modo que el producto escalar entre vectores equivale a la similitud coseno. La model card indica que el adaptador de ajuste fino esta fusionado en los pesos finales.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card referencia el paper arXiv:2612.09747 y el repositorio de codigo EIT-NLP/Omni2Vec, donde presumiblemente se detallan estos aspectos, pero su contenido no esta incluido en la informacion disponible. Como innovacion tecnica destacable, el modelo unifica cuatro modalidades en un unico espacio de embeddings, lo que permite recuperacion cross-modal (por ejemplo, buscar un fragmento de audio a partir de una descripcion textual o recuperar paginas escaneadas mediante una pregunta).

## Capacidades

- Generacion de embeddings multimodales de 3.584 dimensiones para texto, imagen, video y audio en un espacio comun.
- Recuperacion cross-modal: busqueda de imagenes o paginas de documento mediante consultas textuales, y viceversa.
- Busqueda de audio a partir de descripciones textuales y recuperacion de clips de video por su contenido visual.
- Ranking de candidatos mediante similitud coseno sobre vectores normalizados L2.
- Procesamiento de entradas multimodales combinadas (texto + imagen, texto + video, texto + audio) dentro de un limite de 4.096 posiciones.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su salida es exclusivamente el vector de embedding.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (thinking mode) en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda documental sobre paginas escaneadas: el modelo permite indexar imagenes de documentos y recuperar las paginas mas relevantes para una pregunta en lenguaje natural, usando la modalidad de imagen del encoder y comparando con el embedding de la consulta textual. Es adecuado porque unifica la representacion de texto e imagen en el mismo espacio vectorial.
- Recuperacion de audio por descripcion: se pueden indexar grabaciones (cargadas como waveform mono a 16 kHz) y localizar un sonido concreto a partir de una descripcion textual, util en archivos sonoros, catalogos de efectos o supervision de contenido.
- Busqueda de clips de video por contenido: el encoder procesa video y permite recuperar fragmentos segun lo que ocurre en pantalla, aplicable a archivos audiovisuales, mediatecas o sistemas de moderacion.
- Sistemas RAG multimodales: integrar Omni2Vec-7B como retriever en pipelines de generacion aumentada por recuperacion que necesiten manejar documentos con imagenes, audio o video ademas de texto, alimentando a un LLM generador con los candidatos mejor rankeados.
- Recomendacion y descubrimiento de contenido: indexar un catalogo heterogeneo (imagenes, videos, audios, textos) y recomendar elementos similares a una consulta o a un item de referencia mediante similitud coseno.
- Moderacion y clasificacion por similitud: comparar contenido multimedia entrante contra un conjunto de referencia de contenido problematico previamente indexado, usando la distancia coseno como senal de proximidad.
- Busqueda empresarial unificada: construir un indice unico sobre repositorios internos que mezclan documentos, presentaciones, grabaciones y videos, con una sola consulta textual que recupera resultados de cualquier modalidad.

## Benchmarks y rendimiento

La model card proporciona resultados en el promedio de 190 tareas de MMEB-V3:

| Modelo | Backbone | Dimensiones | MMEB-V3 mean |
|---|---|---|---|
| Omni2Vec-3B | Qwen2.5-Omni-3B Thinker | 2.048 | 52,56 |
| Omni2Vec-7B | Qwen2.5-Omni-7B Thinker | 3.584 | 54,69 |

No se han publicado en la informacion disponible resultados desglosados por tarea ni comparaciones con modelos de otras familias (como CLIP, SigLIP o embeddings de texto como E5 o BGE).

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.931.813.888 parametros, en bfloat16 los pesos ocupan aproximadamente 17,9 GB, por lo que se necesitan al menos 18-20 GB de VRAM para cargar el modelo completo sin cuantizar. En float32 serian unos 35,7 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16. En GPUs con menos de 24 GB seria necesario recurrir a cuantizacion, aunque la model card no documenta formatos cuantizados.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB o menos no cabe sin cuantizacion no documentada.
- Opciones de despliegue: la model card usa `transformers` (version 4.52.3) con `Qwen2_5OmniThinkerForConditionalGeneration` y `attn_implementation="sdpa"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y al ser un modelo de embeddings con pooling personalizado, el soporte en servidores de inferencia generica no esta garantizado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | MMEB-V3 mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Omni2Vec-7B | 8,93 B | 3.584 | 4.096 posiciones (multimodal) | 54,69 | Apache 2.0 | Hugging Face (Lux1997/Omni2Vec-7B) |
| Omni2Vec-3B | no disponible | 2.048 | no disponible | 52,56 | no disponible | Hugging Face (Lux1997/Omni2Vec-3B) |
| Qwen2.5-Omni-7B (base) | ~7 B (Thinker) | no aplica (modelo generativo) | no disponible | no disponible | no disponible | Hugging Face (Qwen/Qwen2.5-Omni-7B) |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de embeddings multimodales de codigo abierto (por ejemplo, CLIP, SigLIP, ImageBind o embeddings de texto como E5 o BGE), por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-Omni-7B, hereda los sesgos del modelo base, que no se documentan en la model card.
- Riesgo de alucinacion: no aplica en el sentido generativo, ya que el modelo no produce texto; sin embargo, los rankings por similitud coseno pueden devolver candidatos irrelevantes si el espacio de embeddings no separa bien ciertos dominios.
- Limitaciones de contexto: las entradas multimodales deben caber en 4.096 posiciones (texto y medios combinados); el ejemplo de la model card lanza un error si se supera ese limite. Para texto solo, el ejemplo trunca a 2.048 tokens. Los videos se procesan con `max_pixels` reducido a 1/8 y `use_audio_in_video=False`, por lo que no se extrae el audio del video.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar las condiciones del modelo base Qwen2.5-Omni-7B, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: la model card exige usar el mismo checkpoint para consultas y candidatos; mezclar Omni2Vec-7B con Omni2Vec-3B u otros encoders invalida la comparacion por similitud coseno. El modelo requiere `transformers==4.52.3` y `torch==2.9.1` segun el ejemplo, versiones que pueden no estar disponibles en todos los entornos. El pooling se realiza sobre la ultima capa de estados ocultos con mascara de atencion, por lo que un preprocesado incorrecto del padding degrada los embeddings. El numero de descargas (78) y likes (2) indica un modelo reciente y poco validado por la comunidad.
- Idiomas: no se documenta que idiomas soporta; no se debe asumir cobertura multilingue sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lux1997/Omni2Vec-7B
- Variante 3B: https://huggingface.co/Lux1997/Omni2Vec-3B
- Pagina del proyecto: https://lux-1997.github.io/omni2vec/
- Paper: https://arxiv.org/abs/2612.09747
- Codigo: https://github.com/EIT-NLP/Omni2Vec
- Resultados por tarea (MMEB-V3): https://github.com/EIT-NLP/Omni2Vec/tree/main/scores
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
