# changh95/g05-base-p150

## Resumen

`g05-base-p150` es un paquete de despliegue en formato megakernel persistente para Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`) del modelo de robotica OpenGalaxea G0.5, derivado de `lerobot/g05_base`. No contiene pesos propios: actua como contenedor de trazas Metal selladas y un servidor OCI/FastAPI que ejecuta el pipeline completo de un modelo vision-language-action (VLA) sobre una rejilla Tensix escalable de 11×10 en un unico chip Blackhole.

El modelo subyacente es un VLM hibrido Qwen3.5 con 24 capas de atencion lineal GatedDeltaNet y 6 capas de atencion completa (tambien 24 capas), mas una torre de vision Qwen3.5 de 24 capas con fusion espacial 2×2 y un modulo experto de acciones de flujo (flow matching) con AdaRMS en FP32. Todo el grafo se reparte en tres etapas persistentes (`G05_VISION`, `G05_PREFIX`, `G05_EXPERT`) que se reproducen desde trazas compiladas sin recaptura salvo cambios de configuracion en tiempo de compilacion.

Su relevancia actual es que lleva un controlador VLA bimanual a latencias de 14-30 ms por paso de inferencia en un chip de inferencia dedicado, con una aceleracion reportada de 128,9× frente a CPU en RoboTwin 2.0 y una tasa de exito de 12/16 (75,0%) en RoboTwin 2.0 y 19/20 (95,0%) en LIBERO-Spatial, lo que lo hace viable para control en bucle cerrado a frecuencia de robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM hibrido Qwen3.5 (24 capas GatedDeltaNet de atencion lineal + 6 capas de atencion completa) + torre de vision Qwen3.5 de 24 capas + experto de flujo de acciones con AdaRMS FP32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (buckets de prompt compilados de 64, 96 y 128 tokens) |
| Tipos de cuantizacion | no disponible (ejecucion en FP32 para AdaRMS y `triangle_solve_tile<Float32>` en los niveles GatedDeltaNet) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | paquete de imagenes OCI (`tt-model/g05-base-p150:2d3d89978359`) con trazas Metal selladas y puntero de pesos a `lerobot/g05_base`; no se distribuyen pesos en este repo |

## Arquitectura y entrenamiento

La ejecucion en dispositivo se organiza en tres etapas persistentes (`ttnn.generic_op`) reproducidas desde trazas Metal selladas con digest `ee9ba9416e86cc9e`:

- **Stage 1 (`G05_VISION`)**: torre de vision Qwen3.5 de 24 capas en batching, con fusion espacial 2×2 y MLP merger; 4,49 ms por paso.
- **Stage 2 (`G05_PREFIX`)**: MLP de propiocepcion en dispositivo seguido del VLM hibrido Qwen3.5 de 24 capas, con 18 capas GatedDeltaNet resueltas mediante `triangle_solve_tile<Float32>` en la SFPU de Blackhole y 6 capas de atencion completa, que alimentan 6 caches KV persistentes.
- **Stage 3 (`G05_EXPERT`)**: experto de acciones Qwen3.5 de 24 capas con flow matching, AdaRMS en FP32 exacto y un numero de pasos Euler en tiempo de ejecucion entre 1 y 16, con un ancho de banda sostenido de 362,3 GB/s.

Los parametros de compilacion son la rejilla de workers (11×10 en modo `tensix` o 12×10 en `eth`), el numero de camaras (1-3, por defecto 2) y los buckets de prompt (64, 96, 128). El numero de pasos de Euler se ajusta en tiempo de ejecucion via `ctrl_buf` sin recapturar trazas. No se dispone de informacion sobre el volumen de tokens, la composicion del conjunto de datos ni si el entrenamiento incluyo RLHF o DPO.

## Capacidades

- Generacion de acciones motrices continuas para manipulacion robotica bimanual mediante flow matching con 1 a 16 pasos Euler de precision configurable.
- Percepcion visual multimodal: torre de vision de 24 capas con hasta 3 camaras simultaneas y fusion espacial 2×2.
- Fusion de propiocepcion en dispositivo mediante MLP ejecutado dentro de la etapa de prefijo.
- Razonamiento multimodal por prefijo con caches KV persistentes, lo que evita recomputar el prefijo visual en cada paso de control.
- Control en bucle cerrado en simuladores SAPIEN 3 (RoboTwin 2.0) y MuJoCo EGL (LIBERO-Spatial).
- Compatibilidad con checkpoints especializados del mismo linaje: `lerobot/g05_robotwin20` y `lerobot/g05_libero`, seleccionables mediante la variable de entorno `HF_MODEL`.
- Servicio HTTP con contratos `/health`, `/info` y `/predict` sobre FastAPI (`tt-lerobot`) o dentro de la imagen OCI.
- No se documentan capacidades de tool calling, agentes de texto general, matematica, codigo ni multilingue.

## Casos de uso

- Manipulacion bimanual en simulacion para evaluacion de politicas: el checkpoint `lerobot/g05_robotwin20` alcanza 12/16 en ocho tareas AgileX, lo que permite iterar sobre politicas de control con tiempos de ciclo por debajo de 30 ms sin cuellos de botella de inferencia.
- Benchmarking de tareas espaciales en LIBERO: `lerobot/g05_libero` consigue 19/20 en LIBERO-Spatial con 26,71 ms medianos en dispositivo, adecuado para validacion rapida de generalizacion con 10 tareas y 2 episodios cada una.
- Control en bucle cerrado hardware-in-the-loop: con latencias de 14,02 ms (64 tokens, 1 paso) a 28,03 ms (128 tokens, 10 pasos), el modelo soporta frecuencias de control de robot en tiempo real que una ejecucion en CPU no permite.
- Investigacion sobre atencion lineal en acceleradores: la implementacion de 18 capas GatedDeltaNet con `triangle_solve_tile<Float32>` en SFPU permite medir el coste real de alternativas a atencion cuadratica en un acelerador Tensix, replicando los resultados de simúlacion con paridad PCC de 0,999982 frente a FP32.
- Evaluacion de cuantizacion y precision de acciones: la eleccion de 1 a 16 pasos Euler en tiempo de ejecucion sin recaptura permite trazar curvas de calidad frente a latencia para cada checkpoint.
- Servicio local de politicas VLA en un despliegue de borde: un unico chip Blackhole p150 sirve peticiones HTTP `/predict` con `HF_MODEL` seleccionable, util para laboratorios que comparten banco de pruebas robotico entre tareas sin recompilar.
- Validacion de integracion de megakernels: el digest de kernel y el manifiesto (`tt_kernel_manifest.json`) permiten verificar en pipelines de CI que la imagen OCI y las trazas Metal desplegadas coinciden con las esperadas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un chip Blackhole (rejilla 11×10) en bucle cerrado:

| Benchmark | Simulador | Checkpoint | Tasa de exito | Latencia dispositivo / E2E | Paridad PCC frente a FP32 |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas bimanuales) | SAPIEN 3 | `lerobot/g05_robotwin20` | 12/16 (75,0%) | 29,61 ms / 33,24 ms | 0,999982 |
| LIBERO-Spatial (10 tareas × 2 episodios) | MuJoCo EGL | `lerobot/g05_libero` | 19/20 (95,0%, IC Wilson 95%: 76,4%-99,1%) | 26,71 ms / 28,45 ms | 0,9999+ |

Presets de rendimiento en 1 chip con 2 camaras y dispatcher `tensix`:

| Preset | Mediana replay | p10 | p90 |
|---|---|---|---|
| `c2_l64_s32_n1` | 14,02 ms | 14,00 ms | 14,08 ms |
| `c2_l96_s32_n1` | 14,84 ms | 14,78 ms | 14,88 ms |
| `c2_l128_s32_n1` | 15,25 ms | 15,22 ms | 15,30 ms |
| `c2_l64_s32_n5` | 19,58 ms | 19,54 ms | 19,67 ms |
| `c2_l96_s32_n5` | 20,42 ms | 20,36 ms | 20,48 ms |
| `c2_l128_s32_n5` | 20,94 ms | 20,87 ms | 21,02 ms |
| `c2_l64_s32_n10` | 26,55 ms | 26,51 ms | 26,62 ms |
| `c2_l96_s32_n10` | 27,40 ms | 27,35 ms | 27,46 ms |
| `c2_l128_s32_n10` | 28,03 ms | 27,98 ms | 28,08 ms |

En arranque frio, la captura de trazas Metal y el smoke test sobre silicio Blackhole tardan 63,3 s; la latencia de dispositivo en el smoke test es de 26,74 ms con 34,93 ms de RTT HTTP (respuesta HTTP 200).

## Requisitos de hardware

- Ejecucion exclusiva sobre Tenstorrent Blackhole: p150 y QuietBox 2 p300c con rejilla Tensix escalable de 11×10 (modo `tensix`) o 12×10 (modo `eth`).
- No existe soporte documentado para GPU NVIDIA, AMD, Apple Silicon ni CPU en este paquete; la comparativa de 128,9× se refiere al baseline de CPU del propio benchmark, no a un modo de ejecucion soportado.
- Memoria: se montan `/dev/hugepages-1G` en el contenedor y la cache de pesos de Hugging Face; el tamano del repo es de 1,0 GB, pero los pesos efectivos se descargan en el arranque.
- Contenedor: imagen OCI `tt-model/g05-base-p150:2d3d89978359` (sha256 `2d3d899783598b37cd79795b3dc77463396446184d06651215e57ed2f1a77408`), lanzada con `--device /dev/tenstorrent/0` y `--ipc host`, montando ademas `$HOME/.cache/tt-metal` y fijando `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0` y `PI05_DISPATCH=tensix`.
- Alternativa sin contenedor: servidor FastAPI `tt_lerobot.megakernel.g05.server` con Uvicorn, tras ejecutar `scripts/tt_env.sh 1chip 0`.
- Lanzamiento gestionado: `tt-model serve changh95/g05-base-p150` via `tt-model-manager`, que descarga los pesos del Hub a la cache local.
- Latencia y throughput: medianas de 14,02 ms con 1 paso Euler y 26,55-28,03 ms con 10 pasos según longitud de prompt; anchos de banda sostenidos de 362,3 GB/s en la etapa de experto.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `g05-base-p150` (este paquete) | Despliegue megakernel del VLA OpenGalaxea G0.5 en Blackhole | no disponible | no disponible (buckets 64/96/128) | 75,0% RoboTwin 2.0; 95,0% LIBERO-Spatial; 26,71-29,61 ms | other | Hugging Face (`changh95/g05-base-p150`) + imagen OCI |
| `lerobot/g05_base` | Pesos base del VLA OpenGalaxea G0.5 en LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `lerobot/g05_robotwin20` | Checkpoint especializado en tareas bimanuales RoboTwin 2.0 | no disponible | no disponible | 12/16 en RoboTwin 2.0 segun este paquete | no disponible | Hugging Face |
| `lerobot/g05_libero` | Checkpoint especializado en LIBERO-Spatial | no disponible | no disponible | 19/20 en LIBERO-Spatial segun este paquete | no disponible | Hugging Face |

Los tres checkpoints alternativos pertenecen al mismo linaje y se ejecutan dentro de este mismo paquete seleccionandolos con `HF_MODEL`; no se dispone de datos de modelos de otros fabricantes para comparar en las mismas condiciones.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole: el paquete no es portable a GPU o CPU y los artefactos son trazas Metal selladas para la rejilla 11×10 o 12×10.
- La licencia figura como `other` sin texto de licencia en la informacion disponible; antes de uso comercial es obligatorio revisar las condiciones de `lerobot/g05_base` y del resto del linaje.
- Los parametros totales y activos no estan publicados en esta ficha; no se pueden estimar requisitos de memoria ni comparar en igualdad de condiciones con otros VLA.
- La ventana de contexto efectiva esta limitada a buckets compilados de 64, 96 y 128 tokens; prompts fuera de esos buckets requieren recompilacion.
- Los resultados de exito se han medido en simulacion (SAPIEN 3 y MuJoCo); no hay validacion publicada en hardware fisico.
- Cambios en `worker_grid`, `num_cameras` o `prompt_buckets` exigen recaptura de trazas; solo `num_steps` se puede variar en caliente.
- Riesgo de alucinacion y sesgos: no se ha publicado ninguna evaluacion de sesgo ni de robustez ante entradas fuera de distribucion visual.
- El arranque frio con captura de trazas consume 63,3 s y requiere memoria de paginas gigantes, lo que afecta a despliegues con reinicios frecuentes.
- La ejecucion del contenedor necesita `--ipc host` y acceso directo a `/dev/tenstorrent/0`; no es adecuada para entornos multitenant sin aislamiento adicional.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/g05-base-p150
- Modelo base: https://huggingface.co/lerobot/g05_base
- Paper: https://arxiv.org/abs/2509.00576
- Repositorio de port: https://github.com/changh95/tt-lerobot
- Demo RoboTwin 2.0: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/robotwin2/g05_robotwin2_showcase.mp4
- Poster RoboTwin 2.0: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/robotwin2/g05_robotwin2_poster.png
- Demo LIBERO-Spatial: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial.mp4
- Poster LIBERO-Spatial: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial_poster.png
- Informe de smoke test: https://huggingface.co/changh95/g05-base-p150/resolve/main/smoke_result.json
- Manifiesto de kernel: https://huggingface.co/changh95/g05-base-p150/resolve/main/tt_kernel_manifest.json
- Contrato de servicio: https://huggingface.co/changh95/g05-base-p150/resolve/main/SERVING.md
- Presets de rendimiento: https://huggingface.co/changh95/g05-base-p150/resolve/main/PERF_PRESETS.md
