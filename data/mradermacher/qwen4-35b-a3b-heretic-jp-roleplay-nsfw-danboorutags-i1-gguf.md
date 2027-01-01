# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante cuantizacion con imatrix, del modelo sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags. Se trata de un modelo derivado de la familia Qwen4 en su variante MoE de 35.000 millones de parametros totales y 3.000 millones activos, afinado con LoRA mediante Unsloth para dos tareas concretas: generacion de etiquetas Danbooru para prompts de Stable Diffusion (interfaz a1111) y roleplay conversacional NSFW en japones.

El modelo combina dos ajustes superpuestos sobre la base Qwen4-35B-A3B: un proceso de abliteracion o "heretic" que elimina las capas de rechazo del modelo original, y un entrenamiento conjunto con los datasets dartags/danbooru-2408-blind-captions (etiquetas de Danbooru) y Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted (20.000 conversaciones sinteticas de roleplay NSFW en japones generadas con DeepSeek-V3-0324). El resultado es un modelo especializado en tres idiomas (japones, ingles y chino) orientado a un publico nicho: creadores de contenido para Stable Diffusion y usuarios de roleplay conversacional sin filtros.

Su relevancia radica en la disponibilidad de cuantizaciones GGUF con imatrix que permiten ejecutar un modelo de arquitectura MoE de 35B en hardware de consumo, con la ventaja de que solo se activan 3.000 millones de parametros por token, lo que reduce el coste de inferencia frente a modelos densos de tamano similar. El repositorio tiene un tamano total de 687,6 GB, que incluye todas las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia Qwen4 (qwen4_moe) |
| Parametros totales | 35.000 millones (indicado en el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3.000 millones (indicado en el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_1, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (segun lista en la model card) |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1 con imatrix); el modelo base esta en formato transformers/HF |

## Arquitectura y entrenamiento

La arquitectura subyacente es MoE (Mixture of Experts) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun los identificadores del nombre del modelo. El modelo original procede de la familia Qwen4 (etiqueta qwen4_moe) y el autor del ajuste declara un proceso de abliteracion ("heretic", "abliterated", "uncensored") que elimina las capas de rechazo del modelo base.

El afinamiento se realizo con LoRA mediante Unsloth sobre el modelo Qwen4-35B-A3B abliterado, entrenado con dos conjuntos de datos: dartags/danbooru-2408-blind-captions, para la generacion de etiquetas Danbooru, y Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted, un dataset sintetico de 20.000 conversaciones de roleplay NSFW en japones generadas con DeepSeek-V3-0324. La model card indica que el modelo base es multimodal (vision), y las instrucciones de mradermacher senalan que los ficheros mmproj pertinentes se encuentran en el repositorio de cuantizaciones estaticas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones, ingles y chino.
- Roleplay conversacional multiusuario y multi-turno en japones, orientado a contenido NSFW sin censura.
- Generacion de etiquetas Danbooru (danbooru_tags) a partir de descripciones, util para la construccion de prompts de Stable Diffusion y la interfaz automatica a1111.
- Capacidades de vision segun la model card, con soporte para ficheros mmproj en el repositorio estatico.
- Comportamiento "uncensored" y "abliterated": el modelo no aplica negativas por politicas de contenido, incluido contenido para adultos.
- Conversacion generalista en los tres idiomas indicados.
- No se indica soporte explicito de tool calling, function calling, capacidades de agente ni modo de razonamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Generacion de prompts para Stable Diffusion: el modelo produce cadenas de etiquetas Danbooru a partir de descripciones en lenguaje natural, que se pueden enviar directamente a la interfaz automatica a1111 como prompt positivo; su afinamiento especifico con el dataset danbooru-2408 lo hace adecuado para este flujo.
- Roleplay conversacional NSFW en japones: el afinamiento con 20.000 conversaciones sinteticas de roleplay permite mantener personajes y estilo conversacional sin rechazos por contenido, con una cuantizacion IQ4 o Q4_K_M que cabe en GPU de gama alta de consumo.
- Generacion de etiquetas para catalogacion de imagenes: dado que el modelo base es multimodal y dispone de mmproj, se puede usar para etiquetar imagenes existentes con etiquetas Danbooru para entrenamiento o curacion de datasets.
- Prototipado rapido de personajes y dialogos: los creadores pueden iterar sobre la personalidad y el estilo de un personaje con ciclos de generacion cortos en local, sin depender de APIs externas.
- Traduccion de descripciones entre japones, ingles y chino para prompts: el modelo es trilingue y puede reformular una idea en el idioma que requiera el generador de imagenes.
- Investigacion sobre abliteracion y seguridad de modelos: este modelo sirve como caso de estudio de los efectos de eliminar capas de rechazo sobre un modelo MoE de 35B, comparando con el Qwen4-35B-A3B original.
- Evaluacion de cuantizaciones de calidad variable: el repositorio ofrece 23 variantes GGUF desde IQ1_S (20,1 GB) hasta Q6_K, lo que permite medir la perdida de calidad en etiquetado y roleplay segun el nivel de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se infiere del recuento de parametros, pero se pueden dar orientativas segun los tamanos de fichero GGUF publicados (los tamanos exactos estan en la model card).
- Segun el tamano de los ficheros indicados en la model card, las cuantizaciones de 1 bit (IQ1_S, 20,1 GB; IQ1_M, 20,9 GB) y 2 bits (IQ2_XXS a IQ2_M, entre 22,2 y 24,4 GB) pueden caber en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con margen limitado para el contexto.
- Las cuantizaciones Q2_K_S (24,9 GB) y Q2_K (25,7 GB) ya superan los 24 GB de VRAM de una GPU consumer, lo que exige offload a memoria del sistema o GPU con mas VRAM.
- Las cuantizaciones de 3 bits (IQ3_XXS, 26,4 GB; Q3_K_L, 31,0 GB) y superiores (IQ4_XS, 31,6 GB; Q4_0, 32,7 GB) requieren GPU profesional como A100 (40/80 GB) o H100 (80 GB), o bien inferencia dividida entre VRAM y RAM.
- El total del repositorio es de 687,6 GB, por lo que conviene descargar solo la cuantizacion necesaria.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (por ejemplo, Ollama o LM Studio, con soporte de la arquitectura Qwen4 MoE); no se dispone de informacion sobre el soporte en vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF (este modelo) | 35B totales / 3B activos | no disponible | Sin benchmarks publicados | Apache 2.0 | GGUF con imatrix en Hugging Face; 12.408 descargas y 2 likes |
| sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags | 35B totales / 3B activos | no disponible | Sin benchmarks publicados | Apache 2.0 | Modelo base en formato transformers/HF |
| mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF | 35B totales / 3B activos | no disponible | Sin benchmarks publicados | Apache 2.0 | Cuantizaciones GGUF estaticas y ficheros mmproj para vision |
| Qwen4-35B-A3B (modelo original de la familia) | 35B totales / 3B activos | no disponible | Sin datos en la informacion disponible | no disponible en la informacion | Repositorio publico de la familia Qwen4, no verificado en esta busqueda |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como "not-for-all-audiences" y "uncensored"/"abliterated", por lo que puede generar contenido sexual explicito; no es adecuado para uso con menores ni para entornos de produccion sin moderacion intermedia.
- Sesgos: el afinamiento con el dataset danbooru-2408-blind-captions y con conversaciones de roleplay sinteticas puede heredar sesgos de esos datos; no se dispone de un analisis de sesgos del autor.
- Riesgo de alucinacion: no hay benchmarks publicados que midan la fidelidad factual tras la abliteracion, que suele degradar capacidades de razonamiento y seguridad del modelo original.
- Idoneidad limitada fuera de su nicho: el ajuste se centra en etiquetas Danbooru y roleplay NSFW en japones; el rendimiento en tareas generales de codigo, matematicas o agentes no esta documentado.
- Idiomas: la cobertura se limita a japones, ingles y chino; no se garantiza calidad en castellano.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el uso de contenido NSFW puede infringir politicas de plataformas y normativa; los ficheros mmproj de vision se distribuyen en el repositorio estatico, no en este.
- Calidad de cuantizacion: las cuantizaciones de 1 y 2 bits marcadas por el autor como "for the desperate", "mostly desperate" o "very low quality" pueden degradar notablemente el etiquetado y la coherencia del roleplay.
- Despliegue: el modelo existe en formato GGUF; el soporte en servidores de inferencia como vLLM o TGI no esta documentado; en el momento de la publicacion, la arquitectura Qwen4 MoE requiere una version de llama.cpp compatible.
- El recuento de parametros indicado en el nombre del modelo no esta verificado por el autor, segun la etiqueta de la informacion proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags
- Cuantizaciones GGUF estaticas (y mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF
- Vista general de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-i1-GGUF
- Dataset Danbooru: https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions
- Dataset de roleplay sintetico: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
