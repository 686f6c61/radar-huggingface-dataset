# changh95/eo1-base-p150

## Resumen

eo1-base-p150 es un paquete de megakernel persistente para Tenstorrent Blackhole (`p150` / QuietBox 2 `p300c`, rejilla Tensix escalable de 11×10) que ejecuta el modelo EO-1 (`lerobot/eo1-base`), un VLA (vision-language-action) unificado de 3.8B parámetros basado en Qwen2.5-VL-3B con flow-matching para robótica. Lo publica changh95 en Hugging Face y toma sus pesos del checkpoint oficial de Lerobot, con el checkpoint de simulación cerrada de Bridge disponible en `IPEC-COMMUNITY/eo1-qwen25_vl-bridge`.

El paquete implementa tres etapas persistentes de `ttnn.generic_op` (`EO1_VISION`, `EO1_PREFIX` y `EO1_DENOISE_LOOP`) que comparten una única arena de backbone de 3,01 GB en formato `bfp8` de 8 bancos y 36 capas, con 1 a 16 pasos de Euler configurables en tiempo de ejecución sin recaptura (mediante `ctrl_buf` en DRAM). El objetivo es ejecutar inferencia VLA en silicio Tenstorrent con latencias de decenas a cientos de milisegundos, lejos de los 8.156 ms de una CPU FP32.

Su relevancia hoy es doble: por un lado demuestra un patrón de megakernel persistente con memoria compartida entre etapas para modelos multimodales grandes sobre aceleradores no-GPU; por otro ofrece resultados medibles en robótica simulada (13/20, 65,0% en SimplerEnv Bridge WidowX, 4/4 tareas) y en el conjunto real BridgeDataV2 (MAE XYZ de 8,18 mm zero-shot).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA unificado basado en Qwen2.5-VL-3B con cabecera flow-matching (Euler); megakernel persistente de 3 etapas `ttnn.generic_op` sobre rejilla Tensix 11×10 |
| Parametros totales | 3.8B (backbone de 36 capas Qwen2.5-VL-3B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (buckets de prompt compilados de 256, 384 y 512 tokens) |
| Tipos de cuantizacion | `bfp8` en la arena de backbone (8 bancos, 3,01 GB); FP32 como referencia de paridad |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos referenciados desde `lerobot/eo1-base`; paquete OCI (`tt-model/eo1-base-p150:cb39782114f4`) y código Python `tt-lerobot` |

## Arquitectura y entrenamiento

EO-1 se publica como un modelo de robótica (`pipeline_tag: robotics`) con 3.8B parámetros que unifica visión, lenguaje y acción sobre un backbone Qwen2.5-VL-3B de 36 capas y una cabecera de flow-matching. El paquete `eo1-base-p150` compila tres etapas persistentes —visión (`EO1_VISION`), prefijo (`EO1_PREFIX`) y bucle de denoise (`EO1_DENOISE_LOOP`)— que comparten una única arena de 3,01 GB en `bfp8`. La arena se organiza en 8 bancos y alcanza 355,9 GB/s en la etapa de denoise, con un coste de 8,47 ms por paso. El kernel tiene digest `5dad4f853b31704d` y anillos ELF de 5 RISC de 98,3, 75,5 y 73,2 KiB, todos por debajo de 128 KiB.

Los parámetros compilados son la rejilla `worker_grid` (11×10, `tensix`) y los `prompt_buckets` (256, 384 y 512); `num_steps` (1 a 16 pasos de Euler, por defecto 10) se ajusta en tiempo de ejecución mediante `ctrl_buf` en DRAM sin recaptura del grafo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el modelo base es `lerobot/eo1-base` y el checkpoint de evaluación de simulación cerrada es `IPEC-COMMUNITY/eo1-qwen25_vl-bridge`.

## Capacidades

- Generación de acciones robóticas de 7 DoF (WidowX) a partir de observaciones visuales y de lenguaje, mediante flow-matching con 1 a 16 pasos de Euler.
- Comprensión visión-lenguaje heredada del backbone Qwen2.5-VL-3B (descripción de escenas, seguimiento de instrucciones).
- Ejecución en bucle cerrado en simulador (SimplerEnv, SAPIEN 2.2) y en bucle abierto sobre trayectorias reales de BridgeDataV2.
- Inferencia de bajos pasos con calidad reproducible: paridad PCC de 0,999964 frente a FP32 en SimplerEnv y 0,999988 en BridgeDataV2 (diferencia de 0,323 mm).
- Ejecución persistente en silicio Tenstorrent Blackhole con un único backbone compartido entre prefijo y denoise.
- Interfaz de servidor HTTP con endpoints `/health`, `/info` y `/predict`, y contenedor OCI listo para `tt-model serve`.
- No se documenta soporte de tool calling, agentes multi-paso, audio ni modos de razonamiento explícito.

## Casos de uso

- Evaluación de políticas VLA en simulación cerrada: cargar el checkpoint `IPEC-COMMUNITY/eo1-qwen25_vl-bridge` sobre SimplerEnv Bridge WidowX para medir tasas de éxito por tarea con la latencia real del dispositivo (118,90 ms).
- Replicación de experimentos en robot real: ejecutar las 148 trayectorias de BridgeDataV2 WidowX en Blackhole y comparar las coordenadas XYZ predichas con la referencia (MAE zero-shot de 8,18 mm) para validar transferencia.
- Servicio de inferencia robótica de baja latencia: desplegar el contenedor `tt-model/eo1-base-p150:cb39782114f4` con `tt-model serve` y exponer `/predict` por HTTP para un bucle de control con presupuesto de 120 ms por paso (128,78 ms de RTT HTTP).
- Investigación en megakernels persistentes: reutilizar el patrón de tres etapas compartiendo una arena `bfp8` de 3,01 GB y anillos ELF por debajo de 128 KiB como plantilla para otros modelos multimodales sobre Tenstorrent.
- Integración en entornos Lerobot: el paquete usa la librería `lerobot` y el modelo base `lerobot/eo1-base`, por lo que puede conectarse a pipelines existentes de recogida y evaluación de datos de robot.
- Ajuste de pasos de denoise en tiempo de ejecución: modificar `num_steps` entre 1 y 16 mediante `ctrl_buf` para explorar el compromiso entre latencia (Euler steps) y precisión sin recompilar el grafo.
- Benchmark de hardware Tenstorrent: comparar los presets `b256_n1` (42,50 ms), `b256_n5` (76,34 ms), `b256_n10` (118,61–118,75 ms), `b384_n1`/`b384_n10` (57,49/134,8 ms) y `b512_n10` (139,2 ms) con el ancho de banda efectivo de DRAM (hasta 284,8 GB/s, 355,9 GB/s en denoise).

## Benchmarks y rendimiento

| Benchmark | Modo | Checkpoint / dataset | Resultado | Latencia en dispositivo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| SimplerEnv Bridge WidowX (SAPIEN 2.2) | Bucle cerrado simulado | `IPEC-COMMUNITY/eo1-qwen25_vl-bridge` | 13/20 (65,0%), IC Wilson 95% [43,3%, 81,9%], 4/4 tareas | 118,90 ms (125,81 ms HTTP) | 0,999964 |
| BridgeDataV2 WidowX (4 tareas reales, 148 fotogramas) | Bucle abierto sobre dataset | `lerobot/eo1-base` en `bridge_orig_lerobot` | MAE XYZ zero-shot de 8,18 mm | 118,61 ms (68,8× vs CPU FP32 de 8.156 ms) | 0,999988 (0,323 mm de diferencia) |

Desglose por tarea en SimplerEnv: `spoon_on_towel` 3/5, `carrot_on_plate` 4/5, `stack_cube` 4/5, `put_eggplant_in_basket` 2/5.

Presets en una chip Blackhole (rejilla `11×10`):

| Preset | Mediana de replay | p10 | p90 | Ancho de banda efectivo de DRAM |
|---|---|---|---|---|
| `b256_n1` | 42,50 ms | 42,44 ms | 42,62 ms | 157,8 GB/s |
| `b256_n5` | 76,34 ms | 76,28 ms | 76,48 ms | 245,7 GB/s |
| `b256_n10` (por defecto) | 118,61–118,75 ms | 118,67 ms | 118,83 ms | 284,8 GB/s (355,9 GB/s en denoise) |
| `b384_n1` / `b384_n10` | 57,49 ms / 134,8 ms | no disponible | no disponible | no disponible |
| `b512_n10` | 139,2 ms | no disponible | no disponible | no disponible |

Prueba de humo en silicio Blackhole (contenedor OCI): arranque en frío y captura de traza de Metal en 40,45 s; 123,56 ms en dispositivo y 128,78 ms de RTT HTTP, con respuesta HTTP 200 y digest `5dad4f853b31704d`.

## Requisitos de hardware

- Hardware objetivo: una chip Tenstorrent Blackhole `p150` o QuietBox 2 `p300c`, con rejilla Tensix escalable de 11×10 (`worker_grid` compilado).
- VRAM estimada: no aplica GPU; la arena compartida de backbone ocupa 3,01 GB (`bfp8`, 8 bancos). El repositorio completo pesa 1,0 GB.
- GPU recomendadas: no disponible; el paquete está orientado a Tenstorrent Blackhole vía `ttnn`/`tt-metal`, no a NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no disponible; no está diseñado para GPUs consumer.
- Opciones de despliegue:
  - Contenedor OCI `tt-model/eo1-base-p150:cb39782114f4` con `docker run --device /dev/tenstorrent/0 --ipc host` y montaje de `hugepages-1G`, exponiendo el puerto 20000.
  - `tt-model serve changh95/eo1-base-p150` para descargar pesos y arrancar el servicio.
  - Servidor FastAPI directo con `uvicorn tt_lerobot.megakernel.eo1.server:app`.
- Latencia y rendimiento: 40,45 s de arranque en frío; medianas de 42,50 ms (`b256_n1`) a 139,2 ms (`b512_n10`); 118,61 ms por paso en el preset por defecto; 8,47 ms por paso de denoise; RTT HTTP de 125,81 a 128,78 ms.
- Variables de entorno relevantes: `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`, `PI05_DISPATCH=tensix` y `HF_MODEL=lerobot/eo1-base`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en robótica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eo1-base-p150` (este) | 3.8B, backbone Qwen2.5-VL-3B | Buckets de prompt de 256/384/512 | 65,0% en SimplerEnv Bridge WidowX; MAE 8,18 mm en BridgeDataV2 | MIT | Hugging Face, contenedor OCI y `tt-lerobot` |
| `lerobot/eo1-base` | 3.8B | No disponible | Peso de referencia; sin métricas propias publicadas en esta card | No disponible en la información proporcionada | Hugging Face (modelo base) |
| `IPEC-COMMUNITY/eo1-qwen25_vl-bridge` | No disponible | No disponible | Checkpoint para simulación cerrada de Bridge; no tiene latencias propias en esta card | No disponible en la información proporcionada | Hugging Face |

No se han proporcionado comparativas frente a otras familias VLA (por ejemplo, modelos de acción de otros backbones) en la información disponible.

## Limitaciones y advertencias

- La card no documenta sesgos demográficos ni de dominio; el modelo está especializado en manipulación WidowX de 7 DoF y puede degradarse en morfologías o tareas fuera de Bridge/SimplerEnv.
- Riesgo de alucinación en la salida de acciones: no hay métrica de calibración más allá del MAE XYZ (8,18 mm zero-shot) y las trayectorias abiertas no están verificadas en bucle cerrado real.
- La evaluación en bucle cerrado existe solo en simulación (SimplerEnv, SAPIEN 2.2) y con 20 episodios, con un IC Wilson del 95% de [43,3%, 81,9%] que deja amplia incertidumbre estadística; dos de las cuatro tareas rinden por debajo de 3/5.
- Dependencia estricta de hardware Tenstorrent Blackhole (`p150`/`p300c`), de `hugepages-1G` y de la rejilla compilada 11×10; no hay ruta de ejecución en GPU ni en CPU documentada para este paquete.
- Los `prompt_buckets` están compilados en 256, 384 y 512 tokens: las entradas por encima de 512 tokens requieren recompilación y no se documenta el procedimiento.
- Licencia MIT en el paquete; no se especifica en esta card la licencia del checkpoint base `lerobot/eo1-base` ni la del checkpoint de Bridge, por lo que conviene verificar los términos antes de un uso comercial.
- La model card enlaza a archivos y documentación adicionales (`SERVING.md`, `PERF_PRESETS.md`, `smoke_result.json`, `tt_kernel_manifest.json`) que no están incluidos en la información disponible; la descripción del contenido del paquete queda truncada en `code/tt_lerobot/megakernel/eo1/`.
- Período de madurez bajo: el repositorio tiene 0 descargas y 0 likes en la fecha de consulta, y el paquete se actualizó el 1 de enero de 2027, apenas una semana después de su creación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/eo1-base-p150
- Modelo base: https://huggingface.co/lerobot/eo1-base
- Checkpoint de simulación cerrada de Bridge: https://huggingface.co/IPEC-COMMUNITY/eo1-qwen25_vl-bridge
- Repositorio de código `tt-lerobot`: https://github.com/changh95/tt-lerobot
- Dataset BridgeDataV2 en Lerobot: https://huggingface.co/datasets/IPEC-COMMUNITY/bridge_orig_lerobot
- Vídeo de demo SimplerEnv: https://huggingface.co/changh95/eo1-base-p150/resolve/main/demo/simplerenv/eo1_simplerenv_bridge.mp4
- Póster de demo SimplerEnv: https://huggingface.co/changh95/eo1-base-p150/resolve/main/demo/simplerenv/eo1_simplerenv_bridge_poster.png
- Vídeo de benchmark BridgeDataV2: https://huggingface.co/changh95/eo1-base-p150/resolve/main/demo/eo1_bridge_benchmark.mp4
- Póster de benchmark BridgeDataV2: https://huggingface.co/changh95/eo1-base-p150/resolve/main/demo/eo1_bridge_benchmark_poster.png
