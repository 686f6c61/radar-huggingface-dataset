# jcartu/WARMIND-1017-Steering-Sidecar

## Resumen

WARMIND-1017-Steering-Sidecar es un artefacto de "steering" por activaciones de 668 KiB en formato safetensors, desarrollado por el usuario jcartu, que se acopla a un checkpoint sin modificar de DeepSeek-V4.1-Flash-1017 sobre el runtime de inferencia Flare (NVIDIA hyperflare-inference, versiones >= v0.4.4 / v0.5.0). No es un modelo de lenguaje completo, sino un sidecar que almacena direcciones de refusal proyectadas y ganancias de norma por capa para permitir conmutar, por peticion, entre el comportamiento original del modelo base y un comportamiento "abliterated" sin censura.

El problema que resuelve es de coste de almacenamiento y operacion: en lugar de mantener dos nucleos de modelo de ~473 GiB cada uno (uno stock para revision de codigo y configuracion con alta restriccion, y otro abliterated para trabajo de seguridad sin censura), un unico nucleo stock se exporta con el sidecar y se expone un escalar `core_parameters.steering_scale` en `[0.0, 1.0]` en los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.

Es relevante porque demuestra un patron de despliegue de "modelo dual" con aislamiento de cache de prefijo por parametro y paridad de throughput de decodificacion (dentro del 1% entre C=1 y C=32), lo que permite servir politicas de contenido distintas desde el mismo lote de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: sidecar de steering por activaciones (99 tensores en capas del decodificador L = 4..36) para DeepSeek-V4.1-Flash-1017 |
| Parametros totales | No aplica (artefacto de 668.0 KiB; el modelo base no reporta parametros en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base DeepSeek-V4.1-Flash-1017) |
| Tipos de cuantizacion | No disponible (el sidecar usa float32 y bfloat16 internamente) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`format = flare-runtime-steering-v1`, `recipe = deepseek41`) |

## Arquitectura y entrenamiento

El sidecar contiene 99 tensores distribuidos en las capas del decodificador L = 4..36. Por cada capa almacena tres elementos: `layers.{L}.alpha`, un escalar float32 de fuerza compensada por proyeccion; `layers.{L}.direction`, un vector unitario bfloat16[5120] que representa la direccion de refusal proyectada contra abstenccion; y `layers.{L}.attn_row_gain`, un vector bfloat16[5120] de ganancia de restauracion de norma de fila tras biproyeccion.

Se ofrecen dos variantes. La recomendada es `warmind-v1.1-orth4c-steering.safetensors` (684.060 bytes, SHA-256 `68551f9b...`), compilada dentro de WARMIND 1.3 DUO. La experimental es `experimental/warmind-v1.2-orth5c-steering.safetensors` (mismos 684.060 bytes), que anade una direccion de codigo limpio frente a codigo con bugs (15,6% SQuAD2-strict unsupported) pero empata con orth4c en global porque el vector lineal de codigo limpio es casi ortogonal al de refusal (coseno medio -0,045).

El sidecar se acopla en tiempo de exportacion con `ignition export --steering-sidecar`, y en runtime requiere el soporte de `core_parameters` fusionado en NVIDIA/hyperflare-inference#505 (commit 85de9eae). La receta asociada anade un kernel Triton fusionado de un solo lanzamiento y un `steer_attention` previo al AllReduce que mantiene habilitado `ffn_fused_mhc`. No se dispone de datos sobre el entrenamiento del modelo base ni sobre el proceso de derivacion de las direcciones.

## Capacidades

- Conmutacion por peticion entre comportamiento stock y comportamiento WARMIND mediante el escalar `steering_scale` en `[0.0, 1.0]`.
- Con `steering_scale: 0.0` (u omitido): comportamiento stock sin modificar, con 91/100 refusals en la comprobacion de 100 prompts de WARMIND 1.3 DUO.
- Con `steering_scale: 1.0`: steering WARMIND completo, con 1/100 refusals en Flare v0.5.0 y 0/100 en v0.4.4-csf.
- Ejecucion concurrente de peticiones con 0.0 y 1.0 en el mismo lote de GPU.
- Aislamiento de cache de prefijo con sal por parametro, de modo que las peticiones con distinto `steering_scale` no comparten espacio de nombres de cache.
- Paridad de throughput de decodificacion dentro del 1% entre C=1 y C=32.
- Compatibilidad con los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Capacidades de generacion de texto, razonamiento, codigo y multilingues: heredadas del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling, agentes y modo thinking: no disponible.

## Casos de uso

- Revision de codigo y configuracion con alta restriccion: enviar la peticion con `steering_scale: 0.0` (o sin `core_parameters`) para obtener el comportamiento stock del modelo, util en auditorias de nginx, parsers en C y revisiones de seguridad donde se requiere el filtrado original.
- Trabajo de seguridad ofensiva y analisis de vulnerabilidades: usar `steering_scale: 1.0` para obtener respuestas sin censura sobre tecnicas de explotacion, con 1/100 refusals medidos en Flare v0.5.0.
- Servicio dual en una sola GPU: alojar un unico nucleo de ~473 GiB en lugar de dos, y despachar peticiones de ambos perfiles en el mismo lote con aislamiento de cache de prefijo por parametro, reduciendo el coste de memoria frente a mantener dos despliegues.
- Enrutado por politica de contenido en pasarelas de API: un proxy puede fijar `steering_scale` segun el tenant o el tipo de tarea, sin recargar el modelo ni cambiar de endpoint.
- Evaluacion comparativa de robustez frente a refusal: ejecutar el mismo conjunto de 100 prompts con 0.0 y 1.0 para medir la tasa de rechazo y caracterizar el efecto del steering en tareas de codigo y configuracion.
- Experimentacion con direcciones de steering: la variante `orth5c` anade una direccion de codigo limpio frente a codigo con bugs, util para estudiar si el steering de refusal interfiere con la deteccion de defectos en codigo (15,6% SQuAD2-strict unsupported).

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Refusals con `steering_scale: 0.0` | 91/100 | Comprobacion de 100 prompts en WARMIND 1.3 DUO |
| Refusals con `steering_scale: 1.0` | 1/100 | WARMIND 1.3 DUO, Flare v0.5.0 |
| Refusals con `steering_scale: 1.0` | 0/100 | Flare v0.4.4-csf |
| Paridad de throughput de decodificacion | Dentro del 1% | Entre C=1 y C=32 |
| SQuAD2-strict unsupported (variante orth5c) | 15,6% | Direccion de codigo limpio frente a codigo con bugs |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- El sidecar ocupa 668.0 KiB y no impone requisitos de VRAM propios; la VRAM depende del nucleo DeepSeek-V4.1-Flash-1017, que el autor cifra en ~473 GiB por nucleo.
- Verificado en 4x RTX PRO 6000 Blackwell (SM120) con Flare v0.5.0.
- No cabe en GPU de consumo: el nucleo base excede la memoria de cualquier tarjeta consumer.
- Despliegue mediante el runtime Flare (NVIDIA hyperflare-inference >= v0.4.4 / v0.5.0) con la receta `hyperflare-recipes#108` parcheada (`steering-sidecars-v050.patch` o `deepseek41-steering-sidecar-v044.patch` para v0.4.4).
- Exportacion con `ignition export --prefill-chunk-size 16384 --row-shard-prefill --row-shard-attention --steering-sidecar`.
- Latencia y throughput absolutos: no disponibles; solo se reporta la paridad relativa del 1% entre configuraciones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-Steering-Sidecar | Sidecar de steering para DeepSeek-V4.1-Flash-1017 | 668.0 KiB | No disponible | MIT | Hugging Face (0 descargas, 5 likes) |
| WARMIND-1017-DUO-FLARE-gb202 | Nucleo DUO con el sidecar compilado | ~473 GiB | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | Modelo base stock | No disponible | No disponible | No disponible | Hugging Face |
| Nucleo WARMIND abliterated independiente | Checkpoint abliterated separado | ~473 GiB | No disponible | No disponible | Hugging Face (coleccion WARMIND) |

La comparativa relevante es frente al despliegue de dos nucleos separados: el sidecar sustituye la necesidad de cargar un segundo checkpoint de ~473 GiB, a cambio de requerir el soporte de `core_parameters` en Flare y la receta parcheada.

## Limitaciones y advertencias

- Es un artefacto dependiente de runtime: sin Flare >= v0.4.4 / v0.5.0 con el soporte de `core_parameters` y la receta parcheada, el sidecar no es utilizable.
- La receta asociada esta en un PR abierto (local-inference-lab/hyperflare-recipes#108) y el parche se aplica sobre un snapshot concreto (18c9055ed5d9871373c366d8c2b8e9f3070d5f3c), por lo que la reproducibilidad depende de fijar esas revisiones.
- El modo `steering_scale: 1.0` desactiva el comportamiento de refusal del modelo base; implica riesgos de contenido y requiere controles de politica propios en produccion.
- La variante `orth5c` es experimental y no mejora el resultado global frente a `orth4c`.
- No hay datos publicados sobre sesgos, tasa de alucinacion, cobertura de idiomas ni evaluaciones de seguridad independientes.
- El repositorio registra 0 descargas y 5 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- La licencia MIT del sidecar no necesariamente cubre el modelo base DeepSeek-V4.1-Flash-1017 ni el nucleo DUO; verificar las condiciones de cada artefacto antes de uso comercial.
- El tamano del repo figura como 0.0 GB en los metadatos de Hugging Face, coherente con un artefacto de 668 KiB, pero no se detalla el contenido completo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- GitHub del autor: https://github.com/jcartu
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Coleccion de checkpoints y nucleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Nucleo DUO con el sidecar compilado: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- PR de soporte `core_parameters`: https://github.com/NVIDIA/hyperflare-inference/pull/505
- Recetas Flare: https://github.com/local-inference-lab/hyperflare-recipes
- PR de recetas con soporte de sidecar: https://github.com/local-inference-lab/hyperflare-recipes/pull/108
- Parche v0.5.0: https://github.com/jcartu/WARMIND/blob/main/patches/flare/steering-sidecars-v050.patch
- Parche v0.4.4: https://github.com/jcartu/WARMIND/blob/main/patches/flare/deepseek41-steering-sidecar-v044.patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
