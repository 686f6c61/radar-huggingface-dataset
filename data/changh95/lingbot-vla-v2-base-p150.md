# changh95/lingbot-vla-v2-base-p150

## Resumen

lingbot-vla-v2-base-p150 es un paquete de megakernel persistente para el modelo de vision-lenguaje-accion (VLA) LingBot-VLA v2, portado a hardware Tenstorrent Blackhole (chips `p150` y QuietBox 2 `p300c`, con una rejilla escalable de Tensix de 11×10). El modelo subyacente es un VLA de 6,38B parametros y 36 capas que combina un backbone Qwen3-VL-4B con un expert de accion Sparse-MoE de 32 expertos y Top-4 con AdaRMS, pensado para control robotico de extremo a extremo en manipulado bimanual y tareas de mesa.

El problema que resuelve es la inferencia de baja latencia de un VLA grande en placas aceleradoras que no son GPU: el paquete organiza la ejecucion en tres etapas persistentes con `ttnn.generic_op` (vision, prefijo de lenguaje y expert de accion) y una tecnica de omision dinamica de expertos activos en DRAM, de modo que solo se leen de memoria los expertos enrutados en cada paso. Con un chip Blackhole se obtienen latencias de 39,99 ms (N=1) a 144,69 ms (N=10), con una aceleracion de 70,1× respecto a la CPU en el preset por defecto.

Es relevante ahora porque demuestra que un VLA de 6B con razonamiento visual y control continuo puede ejecutarse en bucle cerrado sobre silicio Tenstorrent con paridad numerica casi exacta frente a FP32 (PCC de 0,999995 en RoboTwin 2.0 y 0,999948 en LIBERO-Spatial). El repositorio pesa 1,0 GB y se distribuye como imagen OCI y servidor FastAPI sobre la libreria `tt-lerobot`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: Qwen3-VL-4B (tower de vision + LM de 36 capas) + expert de accion Sparse-MoE de 32 expertos Top-4 con AdaRMS; inferencia por flow matching (Euler, 1..16 pasos) |
| Parametros totales | 6,38B |
| Parametros activos | Top-4 de 32 expertos en la etapa de accion; parametros activos no disponibles |
| Longitud de contexto | Buckets de prompt compilados de 320, 384 y 512 tokens |
| Tipos de cuantizacion | No disponible (la paridad se reporta frente a FP32; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (modelo de robótica; no se publica lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cargados desde Hugging Face Hub en cache local (paquete OCI `tt-model/lingbot-vla-v2-base-p150:fbf6bb1dea2f`); formato de fichero no disponible |

## Arquitectura y entrenamiento

El modelo consta de tres bloques ejecutados como etapas persistentes en una rejilla Tensix de 11×10: una tower de vision Qwen3-VL-4B que procesa hasta tres camaras (6,90 ms), un prefijo de lenguaje de 36 capas (21,34 ms a 180,4 GB/s) y un expert de accion de 36 capas con Sparse-MoE de 32 expertos y enrutado Top-4 (50×14 y 55D, con N=1..16 en tiempo de ejecucion sin recaptura). El kernel compilado usa anillos de 5 RISC ELF de 63,9, 59,3 y 99,7 KiB, por debajo del limite de 128 KiB por nucleo, con digest de codigo `f8d000a3b952a7b2`.

La innovacion tecnica principal es el saltado dinamico de expertos activos en DRAM: en lugar de mantener todos los expertos residiendo en memoria, la etapa de accion transmite solo los expertos enrutados seleccionados para cada token, lo que reduce el trafico de memoria en un MoE disperso. El control de los pasos de integracion Euler (`num_steps` de 1 a 16, con 10 por defecto) se realiza en un buffer de control en tiempo de ejecucion, sin recaptura de grafo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplico RLHF o DPO; el paquete es un port de inferencia sobre los checkpoints `lerobot/lingbot_vla_v2_robotwin` y `openroboto-ai/lingbot-vla-v2-6b-libero`.

## Capacidades

- Control robotico de extremo a extremo: genera acciones continuas de 7D y 55D a partir de observaciones visuales y el estado del robot, mediante flow matching con hasta 16 pasos Euler.
- Manipulacion bimanual: validado en 8 tareas de doble brazo AgileX en RoboTwin 2.0 (`beat_block_hammer`, `place_empty_cup`, `pick_dual_bottles`, `adjust_bottle`, `click_bell`, `stack_blocks_two`, entre otras).
- Percepcion visual multi-camara: la tower de vision acepta hasta 3 camaras simultaneas en la configuracion `c3`.
- Razonamiento visual-lenguaje a traves del prefijo Qwen3-VL-4B de 36 capas.
- Ejecucion en bucle cerrado: soporta rollouts cerrados en simuladores SAPIEN 3 y MuJoCo EGL.
- Inferencia con N variable: la etapa de expertos admite N de 1 a 16 sin recaptura de kernel, lo que permite ajustar latencia frente a precision.
- Despliegue como servicio: servidor FastAPI con endpoints `/health` e `/info` en el puerto 20000, e imagen OCI con `tt-model-manager`.
- No se documenta tool calling, function calling, soporte de agentes ni capacidades de audio. El soporte multilingue no esta especificado.

## Casos de uso

- Manipulacion bimanual en simulacion: ejecutar politicas entrenadas en RoboTwin 2.0 sobre SAPIEN 3 con 75,0% de exito y 147,18 ms por paso, lo que permite validar checkpoints antes de transferir a hardware real.
- Evaluacion de politicas en LIBERO-Spatial: usar el checkpoint de LIBERO para repetir tareas de mesa en MuJoCo con 100% de exito (20/20) y 141,48 ms de latencia, util como test de regresion en integracion continua de modelos roboticos.
- Servicio de inferencia remoto para robots: exponer el modelo por HTTP en el puerto 20000 para que un controlador externo envie imagenes y estado y reciba acciones, con RTT de 182,86 ms en la prueba de humo.
- Aceleracion de bucles de control a bordo: con N=1 se alcanzan 39,99 ms (25 Hz) y con N=5 86,64 ms (11,54 Hz), suficiente para tareas de frecuencia de control moderada sin GPU.
- Prototipado en hardware Tenstorrent: el paquete demuestra el port de un VLA de 6B a `p150` y `p300c`, util para equipos que evaluan Blackhole como alternativa a GPU en robotica de borde.
- Investigacion en MoE disperso para robotica: comparar el efecto del numero de pasos Euler (1..16) y del saltado de expertos activos en DRAM sobre la tasa de exito y la latencia.
- Generacion de datos sinteticos en simulador: rollouts cerrados con 70,1× de aceleracion frente a CPU reducen el coste de recolectar trayectorias exitosas para reentrenamiento o evaluacion de politicas.

## Benchmarks y rendimiento

| Benchmark | Simulador | Checkpoint | Tasa de exito | Latencia dispositivo / E2E | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas bimanuales) | SAPIEN 3 | `lerobot/lingbot_vla_v2_robotwin` | 12/16 (75,0%) | 147,18 ms / 150,04 ms (68,1× CPU) | 0,999995 |
| LIBERO-Spatial (10 tareas × 2 episodios) | MuJoCo EGL | `openroboto-ai/lingbot-vla-v2-6b-libero` | 20/20 (100,0%; IC Wilson 95%: 83,9%-100,0%) | 141,48 ms / 142,57 ms (58,7× CPU) | 0,999948 (7D) / 0,999963 (55D) |

Rendimiento por preset en un chip Blackhole (3 camaras, `tensix`):

| Preset | Mediana | p10 | p90 | Rendimiento |
|---|---|---|---|---|
| `c3_p320_s64_n1` | 39,99 ms | 39,92 ms | 40,02 ms | 25,01 Hz |
| `c3_p320_s64_n5` | 86,64 ms | 86,56 ms | 86,67 ms | 11,54 Hz |
| `c3_p320_s64_n10` (por defecto) | 144,69 ms (145,62 ms E2E) | 144,62 ms | 144,78 ms | 70,1× frente a CPU (10.208,5 ms) |
| `c3_p384_s64_n10` | 147,2 ms | no disponible | no disponible | 6,79 Hz |

Desglose por etapas en el preset por defecto: vision 6,90 ms, prefijo 21,34 ms (180,4 GB/s) y expert de accion 116,53 ms con N=10. No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta sobre memoria DRAM y memorias de los chips Tenstorrent, no sobre VRAM de GPU. El peso del repositorio es de 1,0 GB.
- Hardware objetivo: un chip Tenstorrent Blackhole con rejilla Tensix de 11×10, en placa `p150` o QuietBox 2 `p300c`. No se comercializa ni documenta version para GPU NVIDIA o AMD.
- No cabe en GPU de consumo: el paquete esta compilado para `ttnn`/`tt-metal` y el grafo y los kernels son especificos de Blackhole.
- Despliegue: imagen OCI `tt-model/lingbot-vla-v2-base-p150:fbf6bb1dea2f` lanzada con `tt-model serve changh95/lingbot-vla-v2-base-p150` o `docker run` con `/dev/tenstorrent/0`, `--ipc host` y montaje de hugepages de 1G; alternativa directa en Python con `tt-lerobot` y `uvicorn` en el puerto 20000.
- Requisitos del contenedor: variables `TT_METAL_PINNED_MEMORY_CACHE_LIMIT_BYTES=0`, `PI05_DISPATCH=tensix` y `HF_MODEL=lerobot/lingbot_vla_v2_robotwin`; volumenes para la cache de Hugging Face y de `tt-metal`.
- Latencia: 39,99 ms en N=1, 144,69 ms en N=10 y 141,48 ms en LIBERO-Spatial; prueba de humo con arranque en frio y captura de traza en 77,26 s, 141,58 ms de dispositivo y 182,86 ms de RTT HTTP.
- No se dispone de estimaciones de VRAM, latencia ni throughput para GPU (vLLM, llama.cpp, Ollama o TGI) porque el modelo no se distribuye en esos formatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-vla-v2-base-p150 | 6,38B (Top-4 de 32 expertos en accion) | 320/384/512 tokens | RoboTwin 2.0: 75,0%; LIBERO-Spatial: 100,0%; 144,69 ms en 1 chip Blackhole | Apache 2.0 | Paquete OCI y `tt-lerobot` para Tenstorrent; pesos en `lerobot/lingbot_vla_v2_robotwin` |
| lingbot_vla_v2_robotwin (modelo base) | 6,38B | No disponible | Referencia de los pesos portados; rendimiento en el mismo hardware no disponible | No disponible | Hugging Face (`lerobot/lingbot_vla_v2_robotwin`) |
| lingbot-vla-v2-6b-libero | 6B | No disponible | 20/20 en LIBERO-Spatial en este port | No disponible | Hugging Face (`openroboto-ai/lingbot-vla-v2-6b-libero`) |
| Otros VLA comparables (no documentados en la informacion disponible) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se incluyen en la informacion proporcionada benchmarks de modelos VLA alternativos para una comparacion numerica directa.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole: no hay soporte documentado para GPU, CPU de produccion ni formatos GGUF o safetensors estandar, lo que limita la portabilidad.
- Longitud de prompt restringida a buckets de 320, 384 o 512 tokens; prompts mas largos no estan contemplados en la compilacion.
- La tasa de exito en RoboTwin 2.0 es del 75,0% (12/16), con 4 episodios fallidos; en LIBERO-Spatial la muestra es de 20 episodios, con un intervalo de confianza del 95% que llega hasta el 100% pero parte del 83,9%, por lo que no debe extrapolarse sin repeticiones.
- La paridad de 0,999995 y 0,999948 es frente a FP32 en el mismo hardware; no informa sobre la precision absoluta de las acciones ni sobre la transferencia a robot real.
- No se documentan sesgos, comportamiento fuera de distribucion, idiomas soportados ni rendimiento en entornos no simulados; el riesgo de alucinacion en la salida de lenguaje no se ha evaluado.
- Las pruebas se han realizado en simuladores (SAPIEN 3 y MuJoCo EGL); no se ha validado en robot fisico.
- Licencia Apache 2.0 en el paquete; la licencia de los checkpoints base (`lerobot/lingbot_vla_v2_robotwin` y `openroboto-ai/lingbot-vla-v2-6b-libero`) no se detalla y debe verificarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, por lo que la comunidad de usuarios y el mantenimiento son inexistentes.
- Requiere montaje de hugepages de 1G y permisos sobre `/dev/tenstorrent/0`; la cache de memoria fijada debe desactivarse para evitar errores de asignacion.
- El ejemplo de Quickstart que lanza `uvicorn` aparece truncado en la model card (`...lingbot_vla_v2.serv`), por lo que el comando exacto del servidor Python no esta completo.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/lingbot-vla-v2-base-p150
- Pesos base: https://huggingface.co/lerobot/lingbot_vla_v2_robotwin
- Checkpoint LIBERO: https://huggingface.co/openroboto-ai/lingbot-vla-v2-6b-libero
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo RoboTwin 2.0: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/robotwin2/README.md
- Manifiesto RoboTwin 2.0: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/robotwin2/manifest.json
- Demo LIBERO-Spatial: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/README.md
- Manifiesto LIBERO: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/manifest.json
- Resultado de la prueba de humo: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/smoke_result.json
- Manifiesto de kernel: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/tt_kernel_manifest.json
- Video RoboTwin 2.0: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/robotwin2/lingbot_vla_v2_robotwin2_showcase.mp4
- Video LIBERO-Spatial: https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/lingbot_vla_v2_libero_spatial.mp4
