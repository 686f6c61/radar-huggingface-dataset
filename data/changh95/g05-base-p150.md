# changh95/g05-base-p150

## Resumen

`changh95/g05-base-p150` es un paquete de megakernel persistente para Tenstorrent Blackhole que ejecuta el modelo de robotica OpenGalaxea G0.5 (un modelo vision-language-action, VLA) sobre una malla escalable de nucleos Tensix de 11×10. Lo publica el usuario changh95 como port del checkpoint base `lerobot/g05_base`, y su proposito es llevar la inferencia completa de un VLA de tres etapas (vision, prefijo multimodal y experto de accion) a un unico chip Blackhole sin salir del dispositivo.

El modelo subyacente combina un tower de vision Qwen3.5 de 24 capas, un VLM hibrido Qwen3.5 con 18 capas de atencion lineal GatedDeltaNet y 6 capas de atencion completa, y un experto de accion de flujo (flow matching) de 24 capas con AdaRMS en FP32. El paquete organiza la ejecucion en tres etapas persistentes de `ttnn.generic_op` reproducidas desde trazas de Metal selladas, con caches KV persistentes y un bucle de Euler configurable en tiempo de ejecucion entre 1 y 16 pasos.

Su relevancia actual es que demuestra inferencia VLA de bimanipulacion en bucle cerrado a latencias de decenas de milisegundos sobre hardware de inferencia dedicado (Blackhole p150 y QuietBox 2 p300c), con resultados publicados en RoboTwin 2.0 (75,0 %) y LIBERO-Spatial (95,0 %). El repositorio de Hugging Face ocupa 0,0 GB porque solo contiene el empaquetado del kernel: los pesos se referencian desde `lerobot/g05_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA de tres etapas: tower de vision Qwen3.5 de 24 capas + VLM hibrido Qwen3.5 (18 capas GatedDeltaNet de atencion lineal + 6 capas de atencion completa) + experto de accion de flujo de 24 capas con AdaRMS en FP32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (buckets de prompt compilados de 64, 96 y 128) |
| Tipos de cuantizacion | no disponible (el paquete usa trazas de Metal selladas y precision FP32 en el experto de accion) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (los pesos se referencian desde `lerobot/g05_base`; el repo del paquete ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es un VLA (vision-language-action) con arquitectura modular de tres etapas persistentes. La etapa `G05_VISION` ejecuta un tower de vision Qwen3.5 de 24 capas con fusion espacial 2×2 y un MLP merger (4,49 ms). La etapa `G05_PREFIX` ejecuta en dispositivo un MLP de propiocepcion y un VLM hibrido Qwen3.5 de 24 capas que mezcla 18 capas de atencion lineal GatedDeltaNet (implementadas con `triangle_solve_tile<Float32>` sobre la SFPU de Blackhole) con 6 capas de atencion completa, generando 6 caches KV persistentes. La etapa `G05_EXPERT` ejecuta un experto de accion de flujo de 24 capas con AdaRMS exacto en FP32 y un numero de pasos de Euler configurable en tiempo de ejecucion entre 1 y 16, con un ancho de banda sostenido de 362,3 GB/s.

Las tres etapas se reproducen desde trazas de Metal selladas mediante `ttnn.generic_op`, lo que elimina la recaptura del grafo al cambiar el numero de pasos de Euler. El paquete es un port del checkpoint base `lerobot/g05_base` mediante el proyecto `changh95/tt-lerobot`, y la investigacion asociada se documenta en arXiv:2509.00576. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Inferencia VLA en bucle cerrado para manipulacion robotica bimanual, con dos o tres camaras de entrada (`num_cameras` compilado entre 1 y 3).
- Percepcion visual mediante tower de vision Qwen3.5 de 24 capas con fusion espacial 2×2.
- Fusion multimodal de instrucciones en lenguaje natural con observaciones visuales y propiocepcion en dispositivo.
- Generacion de acciones mediante flow matching con experto de 24 capas y bucle de Euler de 1 a 16 pasos configurable en tiempo de ejecucion.
- Atencion lineal eficiente mediante GatedDeltaNet (18 capas) combinada con atencion completa (6 capas).
- Ejecucion persistente en un unico chip Tenstorrent Blackhole con malla Tensix escalable de 11×10 (o 12×10 con `eth`).
- Servido mediante API HTTP FastAPI con endpoints `/health`, `/info` y `/predict`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto general: el modelo esta especializado en robotica.

## Casos de uso

- Manipulacion bimanual en simulacion RoboTwin 2.0: el modelo ejecuta 8 tareas dual-arm con AgileX en bucle cerrado sobre SAPIEN 3, alcanzando 12/16 (75,0 %) con 29,61 ms de latencia de dispositivo y 33,24 ms extremo a extremo, lo que lo hace adecuado para evaluacion de politicas VLA a velocidad cercana a tiempo real.
- Benchmarking de politicas en LIBERO-Spatial: con 19/20 (95,0 %) en 10 tareas y 2 episodios, sirve como referencia reproducible para comparar politicas de manipulacion sobre MuJoCo EGL.
- Control de robot en tiempo real: con latencias medianas de 14,02 ms a 28,03 ms segun preset (camaras, longitud de prompt y pasos de Euler), permite bucles de control a frecuencias de decenas de hercios sobre un unico chip Blackhole.
- Despliegue en hardware de borde dedicado: el empaquetado como megakernel persistente con trazas selladas elimina la recaptura de grafo al variar `num_steps`, lo que simplifica el despliegue en QuietBox 2 (p300c) y en p150.
- Integracion en pipelines de robotica con LeRobot: al ser un port de `lerobot/g05_base` y usar la libreria `lerobot`, se integra en flujos existentes de entrenamiento y evaluacion de politicas.
- Servicio de inferencia remoto: el servidor FastAPI con contrato HTTP `/predict` permite exponer el VLA como microservicio para orquestadores de robotica o bancos de pruebas distribuidos.
- Aceleracion de evaluacion comparativa frente a CPU: la mejora declarada de 128,9× respecto a CPU en RoboTwin 2.0 permite reducir el tiempo de barrido de configuraciones de politica.

## Benchmarks y rendimiento

| Benchmark | Simulador | Checkpoint | Tasa de exito | Latencia dispositivo / E2E | Paridad PCC (vs FP32) |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas dual-arm) | SAPIEN 3 | `lerobot/g05_robotwin20` | 12/16 (75,0 %) | 29,61 ms / 33,24 ms (128,9× vs CPU) | 0,999982 |
| LIBERO-Spatial (10 tareas × 2 episodios) | MuJoCo EGL | `lerobot/g05_libero` | 19/20 (95,0 %), IC Wilson 95 % [76,4 %, 99,1 %] | 26,71 ms / 28,45 ms | 0,9999+ |

Rendimiento por preset (1 chip Blackhole, malla 11×10, 2 camaras, `tensix`):

| Preset | Mediana | p10 | p90 |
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

## Requisitos de hardware

- Hardware objetivo: 1 chip Tenstorrent Blackhole, en configuracion p150 o QuietBox 2 p300c, con malla Tensix escalable de 11×10 (o 12×10 en modo `eth`).
- VRAM estimada: no disponible. El paquete no usa GPU convencional; ejecuta sobre Tensix mediante `ttnn` y `tt-metal`.
- GPU recomendadas: no aplica; el modelo esta compilado especificamente para Tenstorrent Blackhole y no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el despliegue documentado es sobre Blackhole.
- Opciones de despliegue: servidor FastAPI incluido (`code/server/app.py`) con endpoints `/health`, `/info` y `/predict`; entorno via `scripts/tt_env.sh 1chip 0`; pesos descargados desde Hugging Face Hub al cache local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 14,02 ms a 28,03 ms por preset; 29,61 ms en RoboTwin 2.0 (33,24 ms E2E) y 26,71 ms en LIBERO-Spatial (28,45 ms E2E); ancho de banda sostenido de 362,3 GB/s en la etapa de experto; etapa de vision en 4,49 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `changh95/g05-base-p150` | VLA (Qwen3.5 + flow matching) sobre Blackhole | no disponible | no disponible (buckets 64/96/128) | RoboTwin 2.0 75,0 %; LIBERO-Spatial 95,0 % | other | Hugging Face (repo 0,0 GB) + GitHub `tt-lerobot` |
| `lerobot/g05_base` | VLA base (checkpoint de referencia) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| `lerobot/g05_robotwin20` | VLA ajustado a RoboTwin 2.0 | no disponible | no disponible | 12/16 (75,0 %) en RoboTwin 2.0 | no disponible | Hugging Face |
| `lerobot/g05_libero` | VLA ajustado a LIBERO-Spatial | no disponible | no disponible | 19/20 (95,0 %) en LIBERO-Spatial | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, otros VLA como OpenVLA o pi0) en la informacion proporcionada, por lo que la comparativa se limita a los checkpoints de la propia familia G0.5.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los terminos concretos, por lo que el uso comercial requiere revisar la licencia del paquete y la del checkpoint base `lerobot/g05_base` antes de desplegar.
- El repositorio ocupa 0,0 GB: no contiene pesos, solo el empaquetado del kernel; la inferencia depende de descargar `lerobot/g05_base` desde Hugging Face Hub.
- Dependencia fuerte de hardware Tenstorrent Blackhole (p150 o p300c) y de las librerias `ttnn` y `tt-metal`; no se documenta portabilidad a GPU convencional.
- El paquete esta compilado para una malla Tensix concreta (11×10 o 12×10), un rango de camaras (1 a 3) y buckets de prompt fijos (64, 96, 128); cambiar estos parametros exige recompilacion.
- Solo se documentan tareas de robotica (bimanipulacion en RoboTwin 2.0 y LIBERO-Spatial); no hay evidencia de capacidades de generacion de texto general, codigo, matematicas ni multilingues.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento.
- Los resultados de exito se obtienen en simuladores (SAPIEN 3 y MuJoCo EGL); no se documenta validacion en robot fisico.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica un paquete reciente y sin validacion independiente de la comunidad.
- La paridad PCC frente a FP32 es alta (0,9999+), pero no se documenta el impacto de reducir `num_steps` de Euler por debajo de 10 en la tasa de exito.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/g05-base-p150
- Checkpoint base: https://huggingface.co/lerobot/g05_base
- Checkpoint RoboTwin 2.0: https://huggingface.co/lerobot/g05_robotwin20
- Checkpoint LIBERO: https://huggingface.co/lerobot/g05_libero
- Paper: https://arxiv.org/abs/2509.00576
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo RoboTwin 2.0: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/robotwin2/g05_robotwin2_showcase.mp4
- Demo LIBERO-Spatial: https://huggingface.co/changh95/g05-base-p150/resolve/main/demo/g05_libero_spatial.mp4
- Documentacion de serving: SERVING.md (en el repositorio `tt-lerobot`)
- Presets de rendimiento: PERF_PRESETS.md (en el repositorio `tt-lerobot`)
