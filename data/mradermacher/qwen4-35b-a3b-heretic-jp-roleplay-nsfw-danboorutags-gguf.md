# mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags`, un ajuste fino orientado a roleplay en japonés y a la generación de etiquetas Danbooru para prompts de Stable Diffusion y A1111. El modelo derivado, publicado por el cuantizador mradermacher, conserva la licencia Apache 2.0 del original y se distribuye en una veintena de formatos de cuantización GGUF, además de dos suplementos multimodales (mmproj), para su uso en entornos de inferencia local.

El modelo base, según los metadatos disponibles, es un Qwen4 de arquitectura MoE con 35 000 millones de parámetros totales y 3000 millones activos (la designación `35B-A3B` del nombre lo indica, aunque la información proporcionada no verifica el recuento). Ha sido sometido a un proceso de ablación ("heretic"/"abliterated") para eliminar filtros de contenido y ajustado con LoRA sobre datos de roleplay japonés NSFW y captioning de Danbooru. Su relevancia radica en cubrir un nicho muy específico: generación de prompts etiquetados para modelos de difusión y conversación de rol en japonés sin censura, tareas que los modelos generalistas suelen rechazar o degradar.

Esta ficha describe el repositorio GGUF de mradermacher, pero buena parte de las especificaciones del modelo subyacente (contexto, composición del entrenamiento, benchmarks) no están publicadas en la información disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (indicado por el nombre `qwen4_moe` y el sufijo `A3B`; no verificado en la informacion disponible) |
| Parametros totales | 35 000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3000 millones (segun el sufijo `A3B`; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | japones (ja), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo original esta en formato transformers/HF) |

## Arquitectura y entrenamiento

El modelo base es, según los tags y el nombre, un Qwen4 de arquitectura Mixture of Experts con 35B parámetros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. No se dispone de detalles sobre número de capas, dimensión de las expertas, mecanismo de atención ni longitud de contexto en la información proporcionada.

El ajuste se realizó mediante LoRA (etiqueta `unsloth` y `lora`) sobre el modelo `sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags`, que a su vez parte de una variante "heretic"/abliterada de Qwen4. Los datasets citados son `dartags/danbooru-2408-blind-captions` (captioning de Danbooru) y `Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted` (20 000 conversaciones sintéticas de roleplay NSFW en japonés generadas con DeepSeek-V3-0324). No se indica si hubo DPO, RLHF ni el número total de tokens de entrenamiento. La etiqueta `mmproj` y los suplementos multimodales sugieren que el modelo original es multimodal (posiblemente visión-lenguaje), pero la información no lo confirma.

## Capacidades

- Generación de conversación de rol multi-turno en japonés, con foco en contenido NSFW.
- Generación de etiquetas Danbooru y prompts para Stable Diffusion / A1111.
- Capacidad multilingüe limitada a japonés, inglés y chino.
- Posible soporte multimodal (los suplementos `mmproj` están presentes en el repositorio GGUF; no confirmado).
- Modelo "abliterated": los filtros de contenido se han reducido deliberadamente.
- No se mencionan tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Generación de prompts para Stable Diffusion: el modelo convierte descripciones en lenguaje natural en etiquetas Danbooru ordenadas por relevancia, aprovechando su ajuste sobre `dartags/danbooru-2408-blind-captions`. Adecuado porque las etiquetas Danbooru siguen una sintaxis y un vocabulario cerrados que el modelo ha aprendido.
- Roleplay de personajes en japonés: conversaciones multi-turno con personajes y contenido NSFW, gracias al ajuste sobre 20 000 conversaciones sintéticas en japonés.
- Automatización de flujos de trabajo A1111: integrable en scripts que generan prompts por lotes o variaciones de un tema, con salida directamente consumible por la API de A1111.
- Creación de asistentes de escritura creativa en japonés: continuación de ficción o guiones con registro conversacional, usando la ventana de contexto del modelo (no disponible en la información).
- Etiquetado de imágenes para datasets: inversión del uso de Danbooru para describir o clasificar ilustraciones con etiquetas normalizadas, siempre que el soporte multimodal esté activado.
- Experimentación en investigación sobre modelos sin censura: útil para estudiar el efecto de la ablación de filtros y su impacto en el rendimiento, comparándolo con el Qwen4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,5 GB, lo que corresponde únicamente a los suplementos mmproj publicados; los pesos cuantizados se enlazan aparte y su tamaño exacto no está en la información disponible.
- Con 35B parámetros totales y 3B activos, una cuantización Q4_K_M rondaría los 20–21 GB de VRAM en disco, y Q8_0 alrededor de 37–38 GB, como estimación orientativa no verificada en la información.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) con cuantizaciones Q4 o inferiores; en configuraciones de menor VRAM se requeriría offload parcial a CPU o cuantizaciones Q3/Q2.
- Para cuantizaciones Q8_0 o f16 se recomienda A100 40/80 GB, H100 o configuraciones multi-GPU.
- Despliegue con llama.cpp, Ollama, y servidores compatibles con GGUF; al ser MoE y estar en formato GGUF, vLLM y TGI requieren conversiones adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags (GGUF) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Apache 2.0 | pesos HF/transformers |
| Qwen4 base | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de rol o de captioning Danbooru.

## Limitaciones y advertencias

- Modelo explícitamente marcado como "not-for-all-audiences": genera contenido NSFW y ha sido sometido a ablación de filtros. No apto para entornos sin control de contenido.
- Riesgo de alucinación en etiquetas Danbooru y en hechos: los modelos abliterated suelen perder precisión y capacidad de rechazo ante peticiones dañinas.
- Ventana de contexto no publicada; el rendimiento en conversaciones muy largas es incierto.
- Cobertura lingüística limitada a japonés, inglés y chino; no se garantiza español.
- Aunque la licencia es Apache 2.0, el uso comercial de contenido NSFW puede estar restringido por legislación local y por las políticas de las plataformas de despliegue.
- Los cuantizados pesados (Q2_K, Q3) degradan sensiblemente la calidad; los cuantizados con imatrix no están disponibles según el autor.
- El soporte multimodal depende de cargar los archivos mmproj, que están publicados por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF
- Modelo base: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Heretic-JP-Roleplay-NSFW-DanbooruTags-GGUF
- Dataset Danbooru: https://huggingface.co/datasets/dartags/danbooru-2408-blind-captions
- Dataset de roleplay: https://huggingface.co/datasets/Aratako/Synthetic-Japanese-Roleplay-NSFW-DeepSeek-V3-0324-20k-formatted
- Guía de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
