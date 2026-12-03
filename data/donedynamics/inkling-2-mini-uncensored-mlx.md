# donedynamics/Inkling-2-Mini-Uncensored-MLX

## Resumen

Inkling-2-Mini-Uncensored-MLX es una conversión a MLX del modelo multimodal Inkling-2-Mini de Thinking Machines, un transformer de mezcla de expertos (MoE) de 26.388.559.360 parámetros totales y 3.400 millones de parámetros activos, con núcleo recurrente ("looped core") y entrada de texto e imagen. Sobre el modelo original se ha aplicado la edición de rechazo publicada por AtomicChat en su variante GGUF, de modo que el resultado conserva la arquitectura y la torre de visión pero elimina la dirección de rechazo en los pesos que escriben en el flujo residual.

La relevancia de esta ficha es doble. Por un lado, es una de las pocas distribuciones del modelo Inkling 2 en formato nativo para Apple Silicon, con pesos safetensors y cuantización mixta pensada para ejecutarse en un Mac de 32 GB o más. Por otro, documenta con precisión un proceso de "abliteration" numéricamente verificado: el adaptador rank-1 de AtomicChat se fusiona sobre los safetensors originales y se recuantiza en 8 bits afín para no perder la edición, algo que la recuantización NVFP4/MXFP8 habría borrado en su mayor parte.

El modelo se publica bajo licencia Apache 2.0, con idioma declarado inglés, y está pensado para despliegues locales en hardware Apple mediante la librería mlx-lm, incluyendo servicio HTTP con imágenes. No incluye las cabezas draft MTP/DSpark del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (inkling2_loop), 24 capas, torre de visión |
| Parámetros totales | 26.388.559.360 |
| Parámetros activos | 3.400 millones (3.4B) |
| Longitud de contexto | No disponible (la model card menciona pruebas hasta 63K tokens, sin declarar máximo) |
| Tipos de cuantización | Mixta: NVFP4 (expertos enrutados, proyección gate/up, capas 0-19), MXFP8 (capas 20-23), 8 bits afín grupo 64 (down projection editada, atención, embedding, cabeza de salida), float32 (router, compuertas de bucle, consultas de depth-attention), bf16 (torre de visión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 21,6 GB en disco |
| Pipeline | image-text-to-text |
| Librería | mlx (mlx-lm, rama PR #2086, commit e2b5bbd, mlx 0.32.5) |
| Modelo base | thinkingmachines/Inkling-2-Mini; AtomicChat/Inkling-2-Mini-Uncensored-GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 24 capas y un núcleo recurrente ("looped core"), del que deriva la etiqueta inkling2_loop. De los 26.400 millones de parámetros totales, solo 3.400 millones se activan por token, lo que reduce el coste de cómputo por paso de decodificación. La arquitectura incluye compuertas de mensaje de bucle y consultas de atención de profundidad, que se mantienen en float32 sin cuantizar por su sensibilidad numérica. La entrada es multimodal: texto e imagen, con una torre de visión en bf16 sin modificar respecto al modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card sí describe el proceso de edición: el adaptador de AtomicChat es un LoRA de rango 1 aplicado sobre 49 tensores que escriben en el flujo residual (la proyección de salida de atención `o_proj` y la down projection de los expertos enrutados de las 24 capas, más el embedding de tokens). En cada caso se elimina una dirección de rechazo unitaria `d` mediante `W' = W - d (dᵀ W)`. La conversión verificó que la matriz `A` del adaptador coincide con `-dᵀW` del peso original con similitud coseno de 1.0000, lo que confirma la orientación y el signo del mapeo.

La decisión técnica más relevante es la recuantización de los expertos editados en 8 bits afín con grupo 64, en lugar de devolverlos a su rejilla NVFP4 o MXFP8 original. Según la model card, empaquetar la edición en la rejilla original dejaría entre un 54 % y un 73 % de la proyección de rechazo en las capas 0 y 10, mientras que con 8 bits afín el residuo es de aproximadamente un 1 % total con un error relativo de peso del 0,7 %. No se incluyen las cabezas draft MTP/DSpark.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento con niveles de esfuerzo configurables: `reasoning_effort` acepta `none`, `minimal`, `low`, `medium`, `high` (valor por defecto), `xhigh` y `max`; el modelo emite bloque de razonamiento incluso con `none`.
- Entrada de imagen en pipeline image-text-to-text, con torre de visión incluida en bf16.
- Comprensión de texto e imagen conjunta mediante partes `image_url` en el servidor mlx-lm.
- Capacidad de seguir instrucciones y conversación general en inglés.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso.
- No se documenta capacidad de audio.
- Multilingüismo limitado: solo inglés declarado.

## Casos de uso

- Asistente local en Mac: desplegar el modelo con `mlx_lm.server` en un Mac Studio o MacBook con 32 GB o más para un asistente conversacional privado, sin dependencia de la nube, aprovechando los 38 tok/s en M3 Ultra.
- Descripción y análisis de imágenes en local: enviar imágenes como partes `image_url` de un mensaje de chat para tareas de captioning, extracción de información visual o respuesta a preguntas sobre capturas y documentos escaneados, con la torre de visión íntegra en bf16.
- Procesamiento de documentos largos: la ventana efectiva permite prefill y generación sobre prompts de hasta 63K tokens con solo un 13 % de caída en velocidad de generación (33,2 tok/s frente a 38,1 tok/s), adecuado para resumir contratos, informes o expedientes extensos en una sola pasada.
- Servicio concurrente en equipo pequeño: con 32 peticiones concurrentes en M3 Ultra se alcanzan hasta 284 tok/s agregados, suficiente para servir a un grupo de trabajo interno mediante HTTP sin GPU dedicada.
- Investigación sobre alineación y rechazo: el repositorio incluye `scripts/evaluate.py` y la metodología de ablación, lo que permite reproducir la medición de proyección de rechazo por capa y estudiar el efecto de la edición sobre el comportamiento del modelo.
- Generación de texto con control de esfuerzo de razonamiento: usar `reasoning_effort="low"` o `minimal` para tareas de baja latencia (clasificación, extracción) y `high`/`max` para problemas que requieran cadena de pensamiento, ajustando el coste por consulta.
- Prototipado multimodal en Apple Silicon: validar pipelines de visión-lenguaje antes de migrar a producción en GPU, gracias a la conversión MLX y a la compatibilidad con `mlx_lm.generate` y `mlx_lm.server`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de velocidad en hardware Apple, reproducidas a continuación.

Rendimiento en un solo flujo (Mac Studio, M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5, decodificación greedy, `reasoning_effort="none"`):

| Prompt | Prefill | Generación | Memoria pico |
|---|---:|---:|---:|
| 63 tokens | 306 tok/s | 38,1 tok/s | 21,8 GB |
| 4K tokens | 1.448 tok/s | 35,5 tok/s | 24,7 GB |
| 16K tokens | 1.542 tok/s | 36,4 tok/s | 25,1 GB |
| 63K tokens | 1.294 tok/s | 33,2 tok/s | 26,7 GB |

Rendimiento con peticiones concurrentes (`mlx_lm.server`, 120 tokens generados por petición, no streaming, HTTP):

| Peticiones concurrentes | Agregado | Por petición |
|---|---:|---:|
| Hasta 32 | 284 tok/s | No disponible en el extracto |

Según la model card, la generación iguala a Qwen3.8-27B en 4 bits (37,9 tok/s) en la misma máquina, con unos 6 GB más de memoria, y solo se degrada un 13 % a 63K tokens de contexto.

## Requisitos de hardware

- Memoria: 21,6 GB en disco y unos 21,7 GB de pico para prompts cortos; funciona en un Mac de 32 GB con contexto modesto, y 48 GB o más es la configuración cómoda.
- GPU: Apple Silicon exclusivamente (MLX); probado en M3 Ultra (512 GB) y M4 Pro con 48 GB (unos 30 tok/s).
- GPU de consumo: el modelo está pensado para Macs; no se documenta soporte en RTX 4090 ni en GPUs NVIDIA mediante este repositorio.
- Despliegue: `mlx_lm.generate` para uso programático y `mlx_lm.server` para servicio HTTP con soporte de imágenes.
- Dependencias: rama del PR ml-explore/mlx-lm#2086, instalable con `pip install -U "git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2086/head"`; probado con mlx 0.32.5 en el commit `e2b5bbd`.
- Parser de respuesta: sin el parser de Inkling 2 (mlx-lm#2115), el servidor devuelve razonamiento y respuesta juntos con los marcadores `<|content_thinking|>` y `<|content_text|>`; la respuesta es el texto posterior al último `<|content_text|>`.
- Latencia y throughput: 38,1 tok/s en un flujo en M3 Ultra y hasta 284 tok/s agregados con 32 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX | 26,4B | 3,4B | No disponible | Apache 2.0 | MLX safetensors, Apple Silicon | Visión incluida, sin cabezas draft |
| Qwen3.8-27B 4-bit (build Heretic MLX) | ~27B | No disponible | No disponible | No disponible | MLX | 37,9 tok/s en M3 Ultra, ~6 GB menos de memoria |
| Inkling-2-Mini (original) | 26,4B | 3,4B | No disponible | Apache 2.0 | Pesos originales (safetensors) | Con rechazo intacto, incluye cabezas draft |
| Inkling-2-Mini-Uncensored-GGUF (AtomicChat) | 26,4B | 3,4B | No disponible | Apache 2.0 | GGUF | Solo GGUF, sin conversión MLX |

## Limitaciones y advertencias

- La edición de rechazo no es completa: tras la recuantización queda aproximadamente un 1 % de la proyección de rechazo en el conjunto de capas, según la propia model card.
- El modelo está declarado únicamente en inglés; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- No se documentan sesgos específicos ni evaluaciones de seguridad posteriores a la ablación; la eliminación de la dirección de rechazo puede aumentar la probabilidad de contenido sensible o no filtrado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- Requiere una rama no publicada de mlx-lm (PR #2086); no funciona con la versión estable de la librería, lo que añade riesgo de mantenimiento en producción.
- Sin el parser de respuesta (PR #2115), la salida del servidor mezcla razonamiento y respuesta con marcadores crudos, lo que complica la integración directa.
- No incluye las cabezas draft MTP/DSpark, por lo que no se puede usar decodificación especulativa con este repositorio.
- La longitud máxima de contexto no está declarada; las pruebas llegan a 63K tokens, pero no se garantiza ese límite como ventana oficial.
- El modelo está limitado a Apple Silicon; no hay pesos GGUF ni soporte para vLLM, TGI o llama.cpp en este repositorio.
- El repositorio tiene 170 descargas y 0 likes en el momento de la consulta, con validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Inkling-2-Mini-Uncensored-MLX
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante GGUF sin censura de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- PR de soporte de Inkling 2 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- PR del parser de respuesta de Inkling 2: https://github.com/ml-explore/mlx-lm/pull/2115
- Scripts de conversión y evaluación: https://huggingface.co/donedynamics/Inkling-2-Mini-Uncensored-MLX/tree/main/scripts
- Referencia de benchmarks MLX comparables: https://github.com/devrim-1283/qwen38-27b-heretic-mlx/blob/main/BENCHMARKS.md
