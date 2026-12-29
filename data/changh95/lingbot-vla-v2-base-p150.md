# changh95/lingbot-vla-v2-base-p150

## Resumen

lingbot-vla-v2-base-p150 es un paquete de megakernels persistentes de tipo Sparse-MoE para el chip Tenstorrent Blackhole (p150 y QuietBox 2 p300c, con una rejilla Tensix escalable de 11×10) que implementa el modelo de visión-lenguaje-acción LingBot-VLA v2. El modelo base, lerobot/lingbot_vla_v2_robotwin, combina un backbone Qwen3-VL-4B de 36 capas (6,38B parámetros) con un experto de acción Sparse-MoE de 32 expertos con enrutamiento Top-4 y AdaRMS, y genera acciones mediante flow matching.

El propósito del paquete es ofrecer una inferencia de baja latencia en hardware de Tenstorrent: tres etapas persistentes ttnn.generic_op (VISION, PREFIX y EXPERT) con omisión dinámica de expertos inactivos en DRAM, de modo que el kernel solo transfiere los expertos efectivamente enrutados. Está orientado a robótica bimanual y manipulación en bucle cerrado, con soporte de hasta tres cámaras.

Su relevancia radica en la combinación de un VLA de 6,38B con un megakernel especializado que logra latencias de 141-147 ms en simuladores cerrados (LIBERO-Spatial 20/20, RoboTwin 2.0 12/16) con paridad numérica muy alta frente a FP32 (PCC ≥ 0,999948), lo que lo hace útil como referencia de despliegue en aceleradores Tenstorrent. El autor es changh95 y el repositorio del port es changh95/tt-lerobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: Qwen3-VL-4B (36 capas) como backbone + experto de acción Sparse-MoE (32 expertos, Top-4, AdaRMS) con flow matching por pasos Euler |
| Parametros totales | 6,38B |
| Parametros activos | Top-4 de 32 expertos en el experto de acción (número exacto de activos no disponible) |
| Longitud de contexto | No disponible (buckets de prompt compilados: 320, 384 y 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (paquete de megakernel para tt-metal/ttnn; pesos en lerobot/lingbot_vla_v2_robotwin) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de visión-lenguaje-acción compuesto por tres bloques. El primero es una torre de visión Qwen3-VL-4B que procesa hasta tres cámaras (etapa VISION, 6,90 ms). El segundo es el LM Qwen3-VL-4B de 36 capas (etapa PREFIX, 21,34 ms a 180,4 GB/s). El tercero es un experto de acción de 32 expertos con enrutamiento Top-4 y AdaRMS que genera la acción mediante flow matching con un número de pasos Euler configurable en tiempo de ejecución (de 1 a 16, por defecto 10), sin recaptura del kernel (etapa EXPERT, 116,53 ms con N=10).

El paquete en sí no entrena un modelo nuevo: es un port a Tenstorrent Blackhole del checkpoint lerobot/lingbot_vla_v2_robotwin, con kernels persistentes identificados por un digest (f8d000a3b952a7b2) y cinco anillos ELF de RISC con tamaños de 63,9, 59,3 y 99,7 KiB (todos por debajo de 128 KiB). La innovación técnica destacable es la omisión dinámica de expertos activos en DRAM y la reconfiguración en tiempo de ejecución de N=1..16 sin recaptura. No se han documentado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en bucle cerrado a partir de observaciones visuales (hasta 3 cámaras) y de instrucción textual.
- Manipulación bimanual de doble brazo, evaluada en RoboTwin 2.0 con tareas AgileX.
- Manipulación de un solo brazo y tareas espaciales, evaluada en LIBERO-Spatial.
- Razonamiento visual-lenguaje heredado del backbone Qwen3-VL-4B (etapa PREFIX).
- Generación de acciones con flow matching configurable en pasos Euler (1..16 en runtime).
- Ejecución de inferencia en acelerador Tenstorrent Blackhole con rejilla Tensix 11×10.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Manipulación bimanual en simulación: desplegar el modelo sobre SAPIEN 3 con el checkpoint lerobot/lingbot_vla_v2_robotwin para tareas de doble brazo como apilar bloques o colocar tazas, aprovechando la inferencia de 147 ms por paso con paridad PCC 0,999995 frente a FP32.
- Evaluación de algoritmos espaciales en MuJoCo: ejecutar LIBERO-Spatial con el checkpoint openroboto-ai/lingbot-vla-v2-6b-libero, donde se obtiene un 100% de éxito (20/20) con latencia E2E de 142,57 ms, útil como línea base reproducible para comparar políticas.
- Servir el modelo como endpoint HTTP: el repositorio tt-lerobot incluye una API FastAPI en code/server/app.py con endpoints /health, /info y /predict, lo que permite integrar la política en un orquestador de robots o en un bucle de control remoto.
- Prototipado de control a diferentes frecuencias: los presets c3_p320_s64_n1 (39,99 ms, 25,01 Hz) y c3_p320_s64_n5 (86,64 ms, 11,54 Hz) permiten elegir el compromiso entre frecuencia de control y pasos de preparación de la acción.
- Investigación en aceleradores Tenstorrent: usar el paquete como referencia de megakernel Sparse-MoE con omisión de expertos en DRAM para medir rendimiento y paridad numérica frente a implementaciones CPU FP32 (aceleración documentada de 58,7× a 70,1×).
- Validación de precisión numérica en robótica: la paridad PCC de 0,999948 (7D) y 0,999963 (55D) permite verificar que el despliegue en Blackhole no degrada la política frente a la referencia FP32 antes de llevarlo a hardware físico.

## Benchmarks y rendimiento

| Benchmark | Simulador | Checkpoint | Tasa de éxito | Latencia dispositivo / E2E | PCC vs FP32 |
|---|---|---|---|---|---|
| RoboTwin 2.0 (8 tareas bimanuales) | SAPIEN 3 | lerobot/lingbot_vla_v2_robotwin | 12/16 (75,0%) | 147,18 ms / 150,04 ms (68,1× CPU) | 0,999995 |
| LIBERO-Spatial (10 tareas × 2 episodios) | MuJoCo EGL | openroboto-ai/lingbot-vla-v2-6b-libero | 20/20 (100,0%) | 141,48 ms / 142,57 ms (58,7× CPU) | 0,999948 (55D: 0,999963) |

| Preset (3 cámaras, tensix) | Mediana | p10 | p90 | Rendimiento |
|---|---|---|---|---|
| c3_p320_s64_n1 | 39,99 ms | 39,92 ms | 40,02 ms | 25,01 Hz |
| c3_p320_s64_n5 | 86,64 ms | 86,56 ms | 86,67 ms | 11,54 Hz |
| c3_p320_s64_n10 (por defecto) | 144,69 ms (E2E 145,62 ms) | 144,62 ms | 144,78 ms | 70,1× vs CPU (10.208,5 ms) |
| c3_p384_s64_n10 | 147,2 ms | — | — | 6,79 Hz |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores corresponden a evaluaciones de simulación robótica en bucle cerrado y a mediciones de latencia del paquete.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (p150 o QuietBox 2 p300c) con rejilla Tensix de 11×10; el paquete no está pensado para GPU NVIDIA en su forma actual.
- VRAM de GPU: no aplica al paquete de megakernel; no se indica el tamaño exacto de pesos en disco (el repositorio ocupa 0,0 GB y los pesos se descargan de lerobot/lingbot_vla_v2_robotwin).
- GPU recomendadas: no disponible; el paquete requiere tt-metal/ttnn sobre Blackhole.
- GPU de consumo: no disponible; no hay soporte documentado para RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: servidor FastAPI incluido en changh95/tt-lerobot (app.py en el puerto 20000), más el entorno scripts/tt_env.sh con el modo 1chip; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 39,99 ms (25,01 Hz) con N=1, 144,69 ms (70,1× frente a CPU) con N=10 por defecto, y 147,2 ms con prompt de 384 en la configuración de tres cámaras.
- Memoria del kernel: cinco anillos ELF de RISC con tamaños de 63,9, 59,3 y 99,7 KiB, todos por debajo de 128 KiB.
- Parámetros de compilación: worker_grid 11×10 y prompt_buckets (320, 384, 512) se fijan en compilación; num_steps (1..16) es runtime sin recaptura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-vla-v2-base-p150 | 6,38B (Sparse-MoE Top-4) | No disponible (buckets 320/384/512) | RoboTwin 2.0 75,0%; LIBERO-Spatial 100,0% | Apache-2.0 | HF (changh95) |
| lerobot/lingbot_vla_v2_robotwin | Base de 6,38B (arquitectura equivalente) | No disponible | Mismo checkpoint base; usado en RoboTwin 2.0 | No disponible | HF (lerobot) |
| openroboto-ai/lingbot-vla-v2-6b-libero | 6B (checkpoint afinado) | No disponible | LIBERO-Spatial 100,0% | No disponible | HF (openroboto-ai) |

La información disponible no permite comparar con políticas VLA de otros fabricantes (por ejemplo, de la familia π0 o similares) porque no se aportan datos de esos modelos en la búsqueda; la comparativa se limita a los tres checkpoints de LingBot-VLA v2 documentados.

## Limitaciones y advertencias

- El paquete está acoplado a Tenstorrent Blackhole (ttnn/tt-metal); no se documenta portabilidad a GPU NVIDIA, Apple u otros aceleradores.
- worker_grid (11×10) y los buckets de prompt (320, 384, 512) se fijan en compilación, por lo que cambiar de rejilla o de longitud de prompt exige recompilar; solo num_steps es runtime.
- El resultado de RoboTwin 2.0 es de 12/16 (75,0%) y el intervalo de confianza al 95% de LIBERO-Spatial es [83,9%, 100,0%] con 20 episodios, una muestra pequeña que no garantiza generalización a condiciones reales.
- Los pesos se descargan del hub al arrancar el servidor; el repositorio del paquete pesa 0,0 GB y no incluye los pesos.
- No se documentan los idiomas soportados, la cuantización, ni los datos de entrenamiento (tokens, dataset, si hubo RLHF/DPO), lo que limita el análisis de sesgos y de alucinación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache-2.0 del paquete no aclara si cubre también los pesos del checkpoint base lerobot/lingbot_vla_v2_robotwin ni el checkpoint de LIBERO, cuya licencia no se indica; conviene comprobarlo antes de un uso comercial.
- El digest del kernel (f8d000a3b952a7b2) identifica una compilación concreta; cambios de versión de tt-metal o del firmware podrían invalidar los resultados de paridad y latencia reportados.
- No se documenta la latencia de extremo a extremo en hardware físico, solo en simuladores cerrados (SAPIEN 3 y MuJoCo).

## Enlaces

- Hugging Face del paquete: https://huggingface.co/changh95/lingbot-vla-v2-base-p150
- Checkpoint base: https://huggingface.co/lerobot/lingbot_vla_v2_robotwin
- Checkpoint LIBERO: https://huggingface.co/openroboto-ai/lingbot-vla-v2-6b-libero
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo RoboTwin 2.0 (vídeo): https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/robotwin2/lingbot_vla_v2_robotwin2_showcase.mp4
- Demo LIBERO-Spatial (vídeo): https://huggingface.co/changh95/lingbot-vla-v2-base-p150/resolve/main/demo/lingbot_vla_v2_libero_spatial.mp4
- Manifiesto RoboTwin 2.0: demo/robotwin2/manifest.json (en el repositorio del paquete)
- Manifiesto LIBERO: demo/manifest.json (en el repositorio del paquete)
- Documentación de servicio y presets: SERVING.md y PERF_PRESETS.md (en el repositorio del paquete)
