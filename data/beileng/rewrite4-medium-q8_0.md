# beileng/rewrite4-medium-q8_0

## Resumen

`rewrite4-medium-q8_0` es un modelo de generacion de texto cuantizado en formato GGUF Q8_0 publicado por el usuario `beileng` (cuenta de Hugging Face), derivado del modelo base `Qwen/Qwen3.8-27B`. Se trata de un modelo denso de 27.320.697.856 parametros (~27,3B) especializado en la cuarta generacion de la familia "rewrite", orientada a la reescritura de texto en chino para eliminar el llamado "sabor a IA" en novelas, novelas web y textos de rol. No es un modelo de creacion libre ni de continuacion: su tarea declarada es la reescritura.

La relevancia practica del modelo reside en su especializacion: frente a un modelo generalista, el autor documenta mejoras en dominios marginales, consistencia de persona gramatical y de interlocutor, estabilidad logica y preservacion sin perdida de etiquetas HTML y barras de estado de frontend. La version publicada en este repositorio es el nivel de alta precision cuantizada, que conserva la cabeza de decodificacion especulativa MTP embebida (`blk.64.nextn.*`) y esta pensada para despliegues con 32 GiB o mas de VRAM o memoria principal.

El autor indica explicitamente que la generacion siguiente de la familia, `rewrite4-flash`, basada en un modelo MoE `Qwen/Qwen4-35B-A3B` con RL online, supera a esta version en velocidad, facilidad de despliegue y calidad, y recomienda a nuevos usuarios optar por ella. Este repositorio conserva por tanto un interes academico y de reproducibilidad para la linea densa de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B), con cabeza MTP de decodificacion especulativa embebida |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (este repositorio); la coleccion del autor incluye BF16, FP8, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | Chino (`zh`); el autor menciona "multilingual consistency" como rasgo reforzado |
| Licencia | Apache-2.0 (segun la model card, con los terminos de licencia que fije Qwen oficialmente) |
| Formato de pesos | GGUF (`rewrite4-medium-Q8_0.gguf`), ~27,1 GiB (29,0 GB) |

## Arquitectura y entrenamiento

La model card indica que `rewrite4-medium` se construye sobre el modelo `Qwen/Qwen3.8-27B` y se entrena con un dataset interno identificado como `v15`. El repositorio es un GGUF Q8_0 de 29,0 GB que conserva la cabeza MTP de prediccion de siguiente token multiple, muy relevante para la decodificacion especulativa en `llama.cpp`. El autor hace referencia a un informe tecnico (`TECHNICAL_REPORT.md`) donde remite los detalles de construccion del dataset, dos fases de entrenamiento con SVD de rango estratificado, ajuste de parametros de muestreo y detalles de destilacion de MTP y cuantizacion. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

Las mejoras declaradas para esta cuarta generacion son concretas: mejoras en areas de dominio marginal, mantencion sin perdida de barras de estado de frontend y etiquetas HTML, y consistencia multilingue. En la seccion de recomendaciones se advierte de un problema conocido de sintaxis y palabras omitidas atribuido al uso de MTP con vLLM, y se prescribe un esquema de muestreo muy especifico: `top_p=1.0`, `top_k=0`, `repeat_penalty=1.0`, sin `presence_penalty` ni `frequency_penalty`, y truncamiento unicamente con `min_p`.

## Capacidades

- Reescritura de prosa en chino (novela, novela web y texto de rol), con enfasis en eliminar patrones estilisticos de "IA".
- Preservacion de etiquetas HTML y barras de estado de frontend durante la reescritura.
- Mantenimiento de persona gramatical y consistencia de interlocutor.
- Consistencia multilingue (segun la model card).
- Generacion conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Integracion con `llama.cpp` y con el backend de reescritura del autor, que aporta localizacion de cuerpo de texto mediante `locate` y puntuacion a nivel de oracion con `JEVnovel`.
- Acceso desde web con reescritura en vivo, integracion con SillyTavern y servidor API de reescritura.
- Decodificacion especulativa mediante cabeza MTP embebida.

## Casos de uso

- Reescribir novelas web chinas antes de publicacion para reducir marcas reconocibles de escritura automatica, usando el modelo en modo "rewrite" con el prompt de sistema especifico de la familia.
- Limpieza de texto editorial en lotes desde un servicio API propio: el backend de `bei-leng/rewrite` expone un puerto HTTP, lo que permite enviar capitulos y recortar los patrones de estilo repetitivo.
- Reescritura en vivo en un editor web: el backend del autor ofrece la interfaz web con localizacion de cuerpo de texto y puntuacion a nivel de oracion.
- Integracion con SillyTavern: el modelo puede reescribir respuestas de rol preservando los campos de estado y las etiquetas HTML de la ficha del personaje.
- Mantenimiento editorial asistido de colecciones largas en chino, aprovechando la preservacion de HTML para no romper marcas o incrustaciones.
- Reescritura de dialogo con nombres y voces de personaje para mantener consistencia cuando varios personajes comparten escena.
- Evaluacion comparativa de tecnicas de cuantizacion (Q8_0 frente a Q4_K_M, IQ4_XS e IQ3_XS) con un benchmark interno de estilo de reescritura, ya que el autor publica la coleccion completa de variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la variante Q8_0: aproximadamente 27,1 GiB de pesos; el autor la recomienda para 32 GiB o mas de VRAM o memoria principal.
- El autor documenta una tabla de variantes con requisitos orientativos: BF16 50,9 GiB; FP8 28,3 GiB (48G y mas); NVFP4 18,3 GiB (solo Blackwell con vLLM); GGUF Q8_0 27,1 GiB; IQ4_XS 13,4 GiB (16G); Q4_K_M 15,8 GiB (24G); Q3_K_M 12,8 GiB (16G con margen); IQ3_XS 11,4 GiB (12G); DFlash2 Draft 3,6 GiB.
- Cabe en GPU de consumo solo si se dispone de 24-32 GiB; en tarjetas de 16 GiB o menos conviene usar Q4_K_M, IQ4_XS o inferiores.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), backend de reescritura del autor, SillyTavern a traves del backend; la model card menciona tambien vLLM, con la advertencia de configuracion de MTP que se indico arriba.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| rewrite4-medium-q8_0 | ~27,3B denso | No disponible | Apache-2.0 | GGUF Q8_0, 29,0 GB |
| rewrite4-medium-bf16 | ~27,3B denso | No disponible | Apache-2.0 | BF16, 50,9 GiB |
| rewrite4-medium-fp8 | ~27,3B denso | No disponible | Apache-2.0 | FP8, 28,3 GiB |
| rewrite4-flash (BRPO) | MoE 35B, 3B activos (base `Qwen/Qwen4-35B-A3B`) | No disponible | No disponible | Recomendado por el autor |
| Qwen/Qwen3.8-27B (base) | ~27B denso | No disponible | No disponible | Modelo base de este ajuste |

La model card indica que `rewrite4-flash` supera a `rewrite4-medium` en calidad de "des-AI-ificacion", consistencia de persona e interlocutor, estabilidad logica, rendimiento en dominios marginales, facilidad de despliegue y velocidad. No se dispone de resultados numericos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en reescritura en chino: no esta pensado para creacion libre ni continuacion.
- Limitado al idioma chino segun la model card (etiqueta `zh`), aunque el autor cita consistencia multilingual como rasgo entrenado.
- Uso previsto de investigacion: el autor pide no usarlo para generacion ilegal o contraria a regulaciones.
- Licencia Apache-2.0, pero con la advertencia de que los terminos concretos se remiten a la licencia oficial de Qwen.
- La configuracion de muestreo es sensible: hay que desactivar `top_p`, `top_k`, penalizaciones y fijar `min_p` como unico truncamiento; el autor atribuye problemas de sintaxis y omisiones a una configuracion incorrecta con MTP y vLLM.
- La cabeza MTP embebida esta recomendada en este repositorio, pero su efecto en la calidad no es uniforme y requiere el ajuste anterior.
- El propio autor recomienda `rewrite4-flash`, que declara superior, por lo que este modelo se encuentra en una suerte de linea de mantenimiento.
- No se dispone de datos verificables sobre sesgo, alucinacion ni evaluacion independiente; riesgo de alucinacion no evaluado disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-q8_0/blob/main/TECHNICAL_REPORT.md
- Backend de reescritura: https://github.com/bei-leng/rewrite
- Coleccion rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variantes: [BF16](https://huggingface.co/beileng/rewrite4-medium-bf16), [FP8](https://huggingface.co/beileng/rewrite4-medium-fp8), [NVFP4](https://huggingface.co/beileng/rewrite4-medium-nvfp4), [IQ4_XS](https://huggingface.co/beileng/rewrite4-medium-iq4xs), [Q4_K_M](https://huggingface.co/beileng/rewrite4-medium-q4km), [Q3_K_M](https://huggingface.co/beileng/rewrite4-medium-q3km), [IQ3_XS](https://huggingface.co/beileng/rewrite4-medium-iq3xs), [DFlash2 Draft](https://huggingface.co/beileng/rewrite4-medium-dflash2)
- Variantes rewrite4-flash: [NVFP4](https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4), [GGUF Q4_K_M](https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km), [GGUF Q3_K_M](https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km)
