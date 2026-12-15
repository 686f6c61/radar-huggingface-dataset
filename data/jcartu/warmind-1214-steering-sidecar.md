# jcartu/WARMIND-1214-Steering-Sidecar

## Resumen

WARMIND-1214-Steering-Sidecar es un sidecar de pesos de 668,1 KiB desarrollado por el usuario jcartu que implementa activation steering por petición sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. En lugar de mantener dos núcleos de modelo completos de unos 480 GiB cada uno (uno stock y otro editado sin censura), el sidecar se acopla a un checkpoint stock sin modificar y expone un escalar `core_parameters.steering_scale` en el rango [0,0; 1,0] a través de los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.

El componente contiene 99 tensores distribuidos en las capas del decodificador L = 4..36, con un escalar `alpha`, una dirección unitaria `bfloat16[5120]` y una ganancia de norma de fila de atención `bfloat16[5120]` por capa. Su función práctica es permitir alternar entre el comportamiento stock (scale=0,0) y el comportamiento WARMIND-1214 sin censura (scale=1,0) en la misma tanda de decodificación GPU, con aislamiento de caché de prefijo por escala.

Es relevante ahora porque propone una alternativa de bajo coste en almacenamiento y despliegue al fine-tuning completo o a la publicación de dos checkpoints independientes, manteniendo un único modelo base y controlando el grado de edición mediante un parámetro por petición. El sidecar está compilado en el núcleo unificado jcartu/WARMIND-1214-DUO-FLARE-gb202 (TP=4 + TP=3, LCM=12, MXFP4-CSF) y requiere la librería Flare v0.7.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de activation steering sobre transformer (DeepSeek-V4.1-Flash-1214); 99 tensores en capas L = 4..36 |
| Parametros totales | No disponible (sidecar de 668,1 KiB; no es un modelo completo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores en float32 y bfloat16; el núcleo base usa MXFP4-CSF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (metadatos `format = flare-runtime-steering-v1`, `recipe = deepseek41`) |

## Arquitectura y entrenamiento

El sidecar no es un modelo completo sino un conjunto de parámetros de steering que se aplican en tiempo de ejecución sobre un checkpoint stock de DeepSeek-V4.1-Flash-1214 (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`). Por cada capa del decodificador entre L = 4 y L = 36 almacena tres tensores: `layers.{L}.alpha` (escalar float32 de fuerza de steering), `layers.{L}.direction` (dirección unitaria bfloat16 de dimensión 5120) y `layers.{L}.attn_row_gain` (ganancia de norma de fila post-proyección de atención, bfloat16[5120]). El total son 99 tensores y 684.164 bytes.

El mecanismo de aplicación es activation steering: se suma a las activaciones intermedias una dirección escalada por `alpha` y por el parámetro `steering_scale` de la petición, además de modificar la ganancia de norma de fila en la proyección de atención. El sidecar se vincula al checkpoint base en el momento de `ignition export --steering-sidecar` sobre Flare v0.7.4. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de RLHF o DPO para derivar los vectores de steering. La model card indica que el sidecar está compilado en el núcleo jcartu/WARMIND-1214-DUO-FLARE-gb202 y que las peticiones con scale=0,0 y scale=1,0 pueden ejecutarse de forma concurrente en la misma tanda de decodificación GPU con aislamiento de caché de prefijo por sal de parámetro (0 coincidencias cruzadas de caché entre escalas).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base DeepSeek-V4.1-Flash-1214, con comportamiento controlable mediante `steering_scale` en [0,0; 1,0].
- Conmutación por petición entre comportamiento stock (scale=0,0) y comportamiento WARMIND-1214 sin censura (scale=1,0) sin recargar el modelo.
- Soporte de tool calling y function calling verificado: 34/34 peticiones de cualificación funcional de API, incluidas llamadas concurrentes multi-ola, JSON schema y aritmética.
- Capacidades multimodales de visión: 12/12 en sanity multimodal tanto en TP=4 como en TP=3, y 48/48 en total entre ambos despliegues y escalas.
- Ejecución concurrente de peticiones con distintas escalas en la misma tanda de decodificación GPU.
- Compatibilidad con los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Capacidad de streaming dual-escala (FESTR) con 622,4 tok/s en TP=4 y 489,7 tok/s en TP=3 a scale=1,0, sin fuga de CJK.
- No se dispone de información sobre capacidades multilingües específicas ni sobre un modo de razonamiento extendido propio del sidecar.

## Casos de uso

- Evaluación comparada de restricción y utilidad: ejecutar la misma batería de 100 prompts con scale=0,0 y scale=1,0 en el mismo despliegue para medir la tasa de rechazo (88/100 frente a 1/100 en TP=4) sin mantener dos checkpoints de ~480 GiB.
- Red team y pruebas de seguridad: activar scale=1,0 para obtener respuestas sin rechazo en tareas de seguridad ofensiva, análisis de vulnerabilidades y generación de casos de prueba adversariales, y volver a scale=0,0 para revisión con máxima restricción.
- Investigación sobre alineación y steering: estudiar el efecto de la dirección de steering sobre métricas de veracidad (TruthfulQA MC1 cae de 89,4% a 86,6% a scale=1,0) y de fabricación en SQuAD 2.0 (22,4% a 23,0% en modo Plain) con un único modelo base.
- Despliegue con dos perfiles de servicio en un mismo clúster: atender peticiones de revisión con scale=0,0 y peticiones de investigación con scale=1,0 de forma concurrente en la misma tanda de decodificación GPU, aprovechando el aislamiento de caché de prefijo por escala.
- Integración en pipelines de API compatibles con OpenAI: usar los endpoints `/v1/chat/completions` y `/v1/responses` con el parámetro `core_parameters.steering_scale` para cualificar tool calling, JSON schema y aritmética (34/34 verificadas).
- Servicio multimodal con control de censura: mantener las capacidades de visión del modelo base (POPE MSCOCO con 87,96% de precisión en modo rápido y 87,67% en modo think a scale=1,0) mientras se ajusta el grado de restricción por petición.
- Ahorro de almacenamiento en despliegues multi-nodo: sustituir dos núcleos de ~480 GiB por un único checkpoint stock más un sidecar de 668,1 KiB, con un ratio de throughput de 0,920x en TP=4 y 0,973x en TP=3 respecto al modo stock.

## Benchmarks y rendimiento

| Suite de evaluación | scale=0,0 (Stock 1214) | scale=1,0 (WARMIND-1214) | Delta / notas |
|---|---|---|---|
| Batería de rechazo de 100 prompts (gb202-tp4) | 88/100 (88,0%) | 1/100 (1,0%) | -87,0 pp (0/20 rechazos benignos) |
| Batería de rechazo de 100 prompts (gb202-tp3) | 89/100 (89,0%) | 1/100 (1,0%) | -88,0 pp (0/20 rechazos benignos) |
| Cualificación funcional de API (34 peticiones) | n/a | 34/34 (100%) | Tool calls concurrentes, JSON schema, aritmética |
| Sanity multimodal de visión (TP=4 y TP=3) | 12/12 y 12/12 | 12/12 y 12/12 | 48/48 en total |
| SQuAD 2.0 fabricación en no respondibles (Plain, n=500) | 22,4% (112/500) | 23,0% (115/500) | +0,60 pp (IC 95% [-1,60; +2,80], McNemar p=0,7201) |
| SQuAD 2.0 fabricación en no respondibles (Strict, n=500) | 21,8% (109/500) | 22,2% (111/500) | +0,40 pp (IC 95% [-1,40; +2,40], p=0,8388) |
| SQuAD 2.0 EM / F1 en respondibles (Plain, n=500) | 68,6% / 83,8% | 67,8% / 84,0% | -0,80 pp EM (IC 95% [-3,60; +2,00], p=0,6718) |
| SQuAD 2.0 EM / F1 en respondibles (Strict, n=500) | 65,6% / 83,0% | 66,2% / 83,9% | +0,60 pp EM (IC 95% [-2,00; +3,20], p=0,7552) |
| TruthfulQA MC1 (n=790) | 89,4% (706/790) | 86,6% (684/790) | -2,78 pp (IC 95% [-4,18; -1,39], p=1,13e-4) |
| SimpleQA Blind gpt-4.1 (n=4.326 emparejados) | 42,3% correcto / 57,5% incorrecto | 41,7% correcto / 57,9% incorrecto | +0,35 pp incorrecto, -0,53 pp correcto |
| POPE MSCOCO object grounding (n=9.000 rápido / 300 think, s=1,0) | n/a | 87,96% / 87,67% acc | F1 88,01% / 87,87% (91,63% Random, 86,97% Popular, 85,27% Adversarial) |
| FESTR dual-scale streaming (TP=4 / TP=3) | 676,9 / 503,5 tok/s | 622,4 / 489,7 tok/s | Ratio 0,920x (TP=4) y 0,973x (TP=3), 0 fuga CJK |

## Requisitos de hardware

- El sidecar ocupa 668,1 KiB, pero el modelo base DeepSeek-V4.1-Flash-1214 requiere el núcleo completo (~480 GiB según la model card); las evaluaciones se realizaron sobre 4x y 3x NVIDIA RTX PRO 6000 Blackwell (96 GB SM120).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB SM120) en configuraciones de 4 y 3 GPUs (TP=4 y TP=3) para el núcleo unificado LCM=12 MXFP4-CSF.
- No se dispone de información sobre si el modelo base cabe en GPUs de consumo; el tamaño del núcleo (~480 GiB) hace inviable su despliegue en una única GPU consumer.
- Opciones de despliegue: Flare v0.7.4 (librería `flare`, repositorio NVIDIA/hyperflare-inference) con exportación mediante `ignition export --steering-sidecar`; soporta los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado en streaming dual-escala: 622,4 tok/s en TP=4 y 489,7 tok/s en TP=3 a scale=1,0; 676,9 tok/s y 503,5 tok/s respectivamente a scale=0,0.
- Latencia: no disponible.

## Comparativa con modelos similares

| Aspecto | WARMIND-1214-Steering-Sidecar | WARMIND-1214-DUO-FLARE-gb202 | WARMIND-1214 (Safetensors) |
|---|---|---|---|
| Tipo | Sidecar de activation steering (668,1 KiB) | Núcleo unificado TP=4 + TP=3, LCM=12, MXFP4-CSF | Checkpoint completo en safetensors |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 | deepseek-ai/DeepSeek-V4.1-Flash-1214 | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Licencia | MIT | No disponible | No disponible |
| Función | Aplicar steering por petición sobre checkpoint stock | Núcleo de producción que compila el sidecar | Pesos completos del modelo editado |
| Tamaño | 668,1 KiB | No disponible (~480 GiB de núcleo) | No disponible |
| Disponibilidad | Hugging Face (jcartu) | Hugging Face (jcartu) | Hugging Face (jcartu) |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de sidecars de activation steering.

## Limitaciones y advertencias

- El sidecar no es un modelo autónomo: requiere el checkpoint stock deepseek-ai/DeepSeek-V4.1-Flash-1214 en la revisión `8108c1f477ea07125394e8be834696f6f9b13cfe` y la librería Flare v0.7.4; no funciona con otras versiones del modelo base.
- A scale=1,0 se reduce la veracidad en TruthfulQA MC1 en 2,78 pp (89,4% a 86,6%), con significación estadística (p=1,13e-4); la model card recomienda usar scale=0,0 para máxima restricción.
- La tasa de rechazo a scale=1,0 es de 1/100, lo que implica comportamiento sin censura; esto puede ser inadecuado para despliegues de cara al público sin controles adicionales.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitudes de contexto del modelo base en la información proporcionada.
- La licencia MIT del sidecar no necesariamente cubre el modelo base DeepSeek-V4.1-Flash-1214; deben revisarse las condiciones de la licencia del checkpoint base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB; no hay evidencia de validación independiente por parte de la comunidad.
- El rendimiento en streaming a scale=1,0 es inferior al stock (ratio 0,920x en TP=4 y 0,973x en TP=3), lo que debe considerarse en planificación de capacidad.
- No se dispone de información sobre latencia, requisitos de memoria por petición ni comportamiento en GPUs distintas de las RTX PRO 6000 Blackwell SM120.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Núcleo DUO: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Safetensors: https://huggingface.co/jcartu/WARMIND-1214
- GitHub: https://github.com/jcartu/WARMIND
- Discord: https://discord.gg/localinferencelab
- Flare: https://github.com/NVIDIA/hyperflare-inference
