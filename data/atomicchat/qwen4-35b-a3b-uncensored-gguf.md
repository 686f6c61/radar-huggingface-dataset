# AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF es un repositorio de cuantizaciones GGUF derivadas del modelo multimodal Qwen/Qwen4-35B-A3B, un mixture-of-experts de Qwen. El objetivo declarado del autor es publicar versiones "uncensored" del modelo base mediante una edicion de la direccion de rechazo (abliteration) y posterior cuantizacion con imatrix para su uso con llama.cpp. El pipeline declarado es image-text-to-text, por lo que el modelo base es multimodal (texto e imagen).

En el momento de esta ficha (repositorio creado y actualizado el 4 de diciembre de 2026), el repositorio no contiene pesos ni resultados medidos: la model card indica explicitamente "Build in progress" y que "no model weights or measured results are available here yet". Por tanto, no es posible evaluar el modelo, sus cuantizaciones ni su comportamiento real. Esta ficha documenta lo que el autor declara y marca como "no disponible" todo lo que no se ha publicado.

La relevancia potencial reside en que, si se completa, seria una de las primeras cuantizaciones GGUF de un Qwen4-35B-A3B con edicion de rechazo, orientada a ejecucion local y offline en la app Atomic Chat. No obstante, a fecha de la informacion disponible, se trata de un anuncio de build, no de un artefacto utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts multimodal (image-text-to-text); detalles no disponibles |
| Parametros totales | 35B (segun denominacion del modelo base); no verificado en esta ficha |
| Parametros activos | A3B sugiere 3B activos; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card indica que las variantes dependen de la evaluacion; aun no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (planificado); no hay ficheros publicados aun |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es, segun la model card, un modelo multimodal de mezcla de expertos (MoE). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (atencion, decodificacion especulativa, etc.) en la informacion proporcionada.

El proceso de este repositorio consiste en una edicion de la direccion de rechazo ("projected refusal-direction edit", segun el autor), seguida de cuantizacion con imatrix y evaluacion. La model card fija el checkpoint fuente en la revision `849378c8db0d4537b7c6731738147378729d8920` y la herramienta de cuantizacion en llama.cpp revision `72a780e6`. No se detalla la metodologia de la ablacion ni los datos usados para calcular la direccion de rechazo.

## Capacidades

- Generacion de texto y, segun el pipeline declarado, entrada de imagen y texto (image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado para este build; heredado del modelo base, no verificado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "uncensored": el autor declara una reduccion de rechazos mediante edicion de la direccion de rechazo, pero no publica mediciones de rechazo ni de falsos rechazos.

## Casos de uso

- Ejecucion local offline en la app Atomic Chat: el formato GGUF y la integracion con llama.cpp permiten desplegar el modelo en escritorio sin conexion, una vez se publiquen los pesos.
- Procesamiento de imagenes y texto en local: el pipeline image-text-to-text permitiria describir imagenes o responder preguntas sobre ellas, si el build final conserva esa capacidad.
- Investigacion sobre abliteration: util para estudiar el efecto de la edicion de la direccion de rechazo sobre la tasa de rechazos y la calidad general, comparando con el modelo base.
- Prototipado de asistentes sin filtros editoriales: para entornos controlados donde se requiera minimizar rechazos en tareas creativas o de redaccion.
- Evaluacion comparativa de cuantizaciones: cuando se publiquen las variantes, permitira medir el compromiso entre tamano, latencia y calidad en hardware de consumo.
- Despliegue en pipelines de llama.cpp: integrable en herramientas que consumen GGUF (llama.cpp, servidores compatibles) para inferencia local con control de privacidad.

Advertencia: ninguno de estos casos es verificable hoy, ya que no hay pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion esta en curso y que se reportaran resultados de rechazo, falsos rechazos y cambios en capacidad general, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible, al no existir cuantizaciones publicadas. Como referencia orientativa para un modelo de 35B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-25 GB, pero este dato no procede de la informacion proporcionada y debe tratarse como estimacion generica, no como especificacion del repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: llama.cpp (revision `72a780e6` citada por el autor); otros runners no confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (MoE, A3B) | no disponible | Apache 2.0 | Build en curso, sin pesos |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE, A3B) | no disponible | Apache 2.0 | Modelo fuente |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni cuantizaciones: no es utilizable para inferencia a fecha de la informacion disponible.
- La edicion de la direccion de rechazo (abliteration) puede degradar capacidades generales; el autor no ha publicado mediciones al respecto.
- Riesgo de alucinacion y sesgos: no evaluados en este build; se heredan del modelo base, cuyas caracteristicas no se detallan.
- Idiomas soportados no documentados.
- Aunque la licencia es Apache 2.0, el uso comercial de una version "uncensored" puede conllevar riesgos legales y de cumplimiento en funcion de la jurisdiccion y del contenido generado; se recomienda revision propia.
- La model card no especifica el metodo exacto de ablacion ni los datos de calibracion de imatrix.
- Fecha de build futura (4 de diciembre de 2026) y estado "in progress": la informacion puede cambiar sin aviso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- App Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Revision de llama.cpp citada: https://github.com/ggml-org/llama.cpp/commit/72a780e6a6b5e64aee96379f67765760003d7948
- Licencia: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/LICENSE
