# changh95/wall-oss-0.5-base-p150

## Resumen

wall-oss-0.5-base-p150 es un paquete de megakernel persistente para el modelo Wall-OSS-0.5 de X Square Robot, un modelo de vision-lenguaje-accion (VLA) de 4,1 mil millones de parametros con arquitectura Mixture-of-Transformers de 36 capas y enrutamiento duro entre dos expertos. Lo publica el usuario changh95 en Hugging Face y su proposito no es entrenar un modelo nuevo, sino portar la inferencia del checkpoint base `lerobot/wall-oss-0.5` a silicio Tenstorrent Blackhole (p150 y QuietBox 2 p300c) mediante tres etapas persistentes de `ttnn.generic_op`.

El problema que resuelve es el coste de ejecutar un VLA de robotica en tiempo real: la inferencia en CPU FP32 tarda 3.502,9 ms por fotograma, mientras que este port ejecuta el trazado completo en 55,01 ms, una aceleracion de 63,7 veces, con una correlacion PCC media de 0,999362 frente a la referencia PyTorch. El paquete incluye el megakernel, un servidor FastAPI con contrato HTTP `/predict` y una imagen OCI lista para desplegar.

Es relevante ahora porque demuestra que un modelo VLA multimodal de 4,1B con vision y experto de accion puede caber en un unico chip Blackhole con una rejilla Tensix de 11x10, reduciendo la latencia por debajo de los 60 ms necesarios para control de brazos duales de 26 grados de libertad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con enrutamiento duro, 36 capas; vision Qwen2.5-VL ViT, prefijo Qwen2.5-VL VLM y experto de accion con flow matching |
| Parametros totales | 4,1 mil millones (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el prefijo se procesa en buckets compilados de 704 y 768 tokens) |
| Tipos de cuantizacion | no disponible (el paquete es un port de inferencia; no se documentan pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repo incluye imagen OCI y codigo; los pesos se descargan de `lerobot/wall-oss-0.5` en el arranque) |

## Arquitectura y entrenamiento

Wall-OSS-0.5 es un modelo VLA de 4,1B y 36 capas con arquitectura Mixture-of-Transformers de dos expertos y enrutamiento duro (`hard-routed`). Se compone de tres bloques: un ViT de Qwen2.5-VL para vision, un VLM de prefijo Qwen2.5-VL de 36 capas y un experto de accion de 36 capas que genera trayectorias mediante flow matching con pasos de Euler. El checkpoint base es un modelo de X Square Robot para manipulacion dual de 26 grados de libertad, evaluado sobre el dataset real `x-square-robot/X2Real-Dataset`.

El port de changh95 reorganiza la inferencia en tres etapas persistentes de `ttnn.generic_op` sobre la rejilla Tensix 11x10 de Blackhole: `W05_VISION` (ViT Qwen2.5-VL con relleno cero de 64 tiles, 18,48 ms), `W05_PREFIX` (VLM de 36 capas, 24,66 ms con bucket 704) y `W05_EXPERT` (experto de accion, 13,86 ms con N=10). Los anillos ELF de 5 RISC ocupan 106,3, 88,7 y 67,0 KiB, por debajo del limite de 128 KiB por nucleo. El numero de pasos de Euler (1 a 16, por defecto 10) es un parametro de ejecucion en `ctrl_buf`, de modo que puede cambiarse sin recapturar el trazado. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de acciones para robotica manipulativa: salida de trayectorias de 26 grados de libertad para brazos duales mediante flow matching.
- Percepcion visual: codificador ViT basado en Qwen2.5-VL que procesa imagenes de camara como entrada.
- Comprension de instrucciones en lenguaje natural a traves del prefijo VLM de Qwen2.5-VL.
- Evaluacion en lazo abierto sobre el benchmark real `x2real-desktop-ee-lerobot-v2`, con cuatro tareas: `hammer`, `scale`, `flowers` y `buttons`.
- Inferencia por lotes de fotogramas: el parametro `num_steps` admite de 1 a 16 pasos de Euler en tiempo de ejecucion.
- Servicio HTTP: el paquete expone un servidor FastAPI con endpoints `/health`, `/info` y `/predict`.
- Soporte de contenedor OCI con `tt-model-manager`, permitiendo despliegue reproducible sobre QuietBox 2 o p150.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento explicito.

## Casos de uso

- Control de brazos roboticos duales en tiempo real: el modelo produce trays de accion de 26 grados de libertad en 44,05 ms con un paso de Euler (preset `b704_n1`), lo que permite cerrar el lazo de control a mas de 20 Hz sobre un unico chip Blackhole sin GPU adicional.
- Evaluacion offline de politicas sobre datasets reales: el port reproduce el checkpoint de X Square Robot fotograma a fotograma con PCC de 0,999362 y MAE de 0,00511, por lo que sirve para validar politicas antes de desplegarlas en hardware.
- Prototipado en robotica de investigacion con presupuesto reducido: un chip p150 o una QuietBox 2 sustituye a una GPU de datacenter para ejecutar un VLA de 4,1B, dado que el trazado completo cabe en 1,0 GB de repositorio mas los pesos del checkpoint base.
- Servicio de inferencia remoto para flotas de robots: el servidor FastAPI con `/predict` y la imagen OCI permiten desplegar el modelo como microservicio y consumirlo desde varios controladores mediante HTTP, con una RTT de 84,7 ms en la prueba de humo.
- Integracion en pipelines de evaluacion automatica de tareas: los cuatro escenarios del dataset `X2Real-Dataset` (martillo, báscula, flores y botones) permiten medir de forma reproducible el impacto de cambios en el modelo o en las camaras.
- Barrido de pasos de integracion en flow matching: al ser `num_steps` un parametro de ejecucion sin recaptura, se pueden comparar de 1 a 16 pasos de Euler para estudiar el compromiso entre precision de la trayectoria y latencia.
- Demostraciones en vivo para ferias o presentaciones tecnicas: el arranque en frio mas la captura del trazado en Metal completa en 40,48 s, lo que hace viable montar una demo en un QuietBox 2 con un solo comando de `tt-model serve`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia total (trazado unificado, bucket 704, N=10) | 55,01 ms |
| Latencia en vivo | 56,81 ms |
| Latencia CPU FP32 de referencia | 3.502,9 ms |
| Aceleracion frente a CPU FP32 | 63,7x |
| PCC medio frente a PyTorch FP32 | 0,999362 (rango 0,999055 a 0,999839) |
| MAE frente a PyTorch FP32 | 0,00511 |
| Frames evaluados | 730 fotogramas reales de Blackhole |

Presets de rendimiento sobre un chip Blackhole (rejilla 11x10):

| Preset | Mediana | p10 | p90 | Ancho de banda DRAM efectivo |
|---|---|---|---|---|
| `b704_n1` | 44,05 ms | 43,91 ms | 44,14 ms | 91,2 GB/s |
| `b704_n5` | 48,97 ms | 48,60 ms | 49,11 ms | 117,6 GB/s |
| `b704_n10` (por defecto) | 55,01-55,36 ms | 54,91 ms | 55,50 ms | 144,3 GB/s (314,7 GB/s en el experto) |
| `b768_n1` / `b768_n10` | 44,03 ms / 55,8 ms | no disponible | no disponible | no disponible |

Desglose por etapa (N=10): `W05_VISION` 18,48 ms, `W05_PREFIX` 24,66 ms y `W05_EXPERT` 13,86 ms con 314,7 GB/s de ancho de banda DRAM efectivo. Prueba de humo en silicio: 40,48 s de arranque en frio y captura, 57,16 ms en dispositivo y 84,7 ms de RTT HTTP.

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de robotica y no de un LLM de proposito general.

## Requisitos de hardware

- VRAM o memoria de dispositivo: el paquete esta disenado especificamente para Tenstorrent Blackhole con rejilla Tensix escalable de 11x10. No se documenta el consumo de memoria del dispositivo.
- GPU recomendadas: ninguna GPU; el destino es un chip Blackhole p150 o una QuietBox 2 p300c. No hay soporte documentado para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no aplica; no se describe ejecucion en GPU de consumo.
- Opciones de despliegue: imagen OCI `tt-model/wall-oss-0.5-base-p150:4d16f8052015` lanzada con `tt-model serve` o `docker run` con `/dev/tenstorrent/0` y hugepages de 1G, o servidor FastAPI directo via `uvicorn` sobre `tt_lerobot.megakernel.wall_oss_05.server:app`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos del contenedor: acceso al dispositivo `/dev/tenstorrent/0`, `--ipc host`, montaje de `/dev/hugepages-1G`, cache de Hugging Face y de tt-metal, y las variables `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0` y `PI05_DISPATCH=tensix`.
- Latencia y throughput estimados: entre 44,03 ms y 55,8 ms por inferencia segun preset y bucket, con 730 fotogramas procesados en la evaluacion; no se publica throughput agregado en inferencias por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wall-oss-0.5-base-p150 (este paquete) | 4,1B (modelo base) | no disponible | 55,01 ms, PCC 0,999362 frente a PyTorch FP32 | Apache-2.0 | Hugging Face y contenedor OCI |
| lerobot/wall-oss-0.5 (modelo base) | 4,1B | no disponible | 3.502,9 ms en CPU FP32 como referencia | no disponible en la informacion | Hugging Face |
| Alternativas VLA de robotica (p. ej. familias OpenVLA o pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al checkpoint base `lerobot/wall-oss-0.5` ejecutado en CPU FP32, con la aceleracion de 63,7x ya citada. No hay en la informacion disponible datos de otros modelos VLA comparables.

## Limitaciones y advertencias

- La evaluacion es en lazo abierto sobre un dataset real (`X2Real-Dataset`) y no en simulacion en lazo cerrado, por lo que el rendimiento en control real con retroalimentacion no esta demostrado en la informacion disponible.
- El port esta acoplado a hardware Tenstorrent Blackhole (p150 y p300c); no se documenta ejecucion en GPU NVIDIA, AMD ni CPU mas alla de la referencia PyTorch.
- Los buckets de prefijo estan compilados en 704 y 768 tokens; entradas fuera de esos rangos no estan cubiertas por los presets publicados.
- La rejilla Tensix y los buckets de prompt requieren recompilacion al cambiarse; solo `num_steps` se modifica en tiempo de ejecucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (creado el 2026-12-26), lo que indica ausencia de validacion externa de la comunidad.
- No se documentan sesgos conocidos, riesgo de alucinacion en lenguaje ni cobertura de idiomas; el modelo es de robotica y no un asistente conversacional.
- La licencia Apache-2.0 se declara para este paquete, pero no se especifica en la informacion la licencia de los pesos del checkpoint base `lerobot/wall-oss-0.5`, aspecto que debe verificarse antes de un uso comercial.
- El kernel lleva un digest fijo (`4cfe351d481005d5`) y el contenedor se distribuye con un `sha256` concreto; cambios de version de tt-metal o de firmware pueden invalidar el trazado capturado.

## Enlaces

- [Hugging Face: changh95/wall-oss-0.5-base-p150](https://huggingface.co/changh95/wall-oss-0.5-base-p150)
- [Modelo base: lerobot/wall-oss-0.5](https://huggingface.co/lerobot/wall-oss-0.5)
- [Dataset: x-square-robot/X2Real-Dataset](https://huggingface.co/datasets/x-square-robot/X2Real-Dataset)
- [Repositorio del port: changh95/tt-lerobot](https://github.com/changh95/tt-lerobot)
- [README de demos](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/demo/README.md)
- [Manifiesto de demos](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/demo/manifest.json)
- [Contrato HTTP de servicio (SERVING.md)](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/SERVING.md)
- [Presets de rendimiento (PERF_PRESETS.md)](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/PERF_PRESETS.md)
- [Manifiesto del kernel](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/tt_kernel_manifest.json)
- [Resultado de la prueba de humo](https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/smoke_result.json)
