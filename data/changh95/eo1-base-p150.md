# changh95/eo1-base-p150

## Resumen

`changh95/eo1-base-p150` es un paquete de megakernel persistente modular para el modelo EO-1, una política VLA (vision-language-action) unificada de 3.8B construida sobre Qwen2.5-VL-3B con un cabezal de flow-matching, ejecutada sobre hardware Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`). Lo publica el usuario `changh95` como derivado de `lerobot/eo1-base`, y no contiene pesos: estos se descargan en tiempo de ejecución desde el Hugging Face Hub.

El problema que resuelve es la ejecución eficiente de un VLA de 3.8B en aceleradores Tenstorrent mediante TTNN y tt-metal, evitando la puesta en marcha repetida del kernel entre la fase de visión, el prefijo del modelo de lenguaje y el bucle de denoising. Para ello agrupa las tres etapas en un único megakernel persistente de tres fases (`EO1_VISION`, `EO1_PREFIX`, `EO1_DENOISE_LOOP`) que comparte una arena de backbone de 3.01 GB en `bfp8` y 8 bancos, con una malla escalable de 11 × 10 trabajadores `tensix`.

Su relevancia radica en la paridad medida frente a PyTorch FP32 (5 de 5 observaciones con PCC entre 0.9983 y 0.9997, determinismo bit-exacto con `max_diff = 0.0`) y en la aceleración de 76.9× a 116.5× respecto a CPU FP32, con 118.75 ms de dispositivo y 120.7 ms extremo a extremo para `N=10`. El repositorio complementario `tt-lerobot` ofrece el port completo de LeRobot v0.7.1 a Blackhole y un servidor HTTP `/predict`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA unificada: Qwen2.5-VL-3B como prefijo vision-language más bucle de denoising por flow-matching; ejecutada como megakernel persistente de 3 etapas sobre TTNN/tt-metal |
| Parámetros totales | 3.8B (EO-1, según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Arena de backbone en `bfp8` (8 bancos, 3.01 GB); pesos servidos desde `lerobot/eo1-base`; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No se incluyen pesos en este repositorio; se descargan en tiempo de ejecución desde `lerobot/eo1-base`. Formato concreto de los ficheros de pesos: no disponible |

## Arquitectura y entrenamiento

La pieza central es un megakernel persistente de tres etapas con arena compartida. `EO1_VISION` procesa la entrada visual, `EO1_PREFIX` ejecuta el prefijo del modelo de lenguaje Qwen2.5-VL-3B y `EO1_DENOISE_LOOP` realiza el bucle de denoising por flow-matching con 36 pasos (`36L`) y `N=1..16` sin recaptura, apoyándose en un búfer de control en DRAM (`ctrl_buf`). Las tres etapas comparten una única arena de backbone de 3.01 GB en `bfp8` con 8 bancos, lo que evita duplicar el peso del modelo entre prefijo y denoising.

Los anillos ELF de 5-RISC están todos por debajo de 128 KiB: `EO1_VISION` ocupa 98.32 KiB, `EO1_PREFIX` 75.48 KiB y `EO1_DENOISE_LOOP` 73.19 KiB. El digest del código fuente del kernel es `5dad4f853b31704d`. El bucle de denoising sostiene 8.47 ms por paso con un ancho de banda efectivo de DRAM de 355.7 GB/s.

No hay información disponible en la model card sobre los datos de entrenamiento del modelo base EO-1, el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los pesos no se distribuyen en este repositorio: se descargan del Hub en tiempo de ejecución y se referencian desde `lerobot/eo1-base`.

## Capacidades

- Generación de acciones robóticas por flow-matching a partir de observaciones visuales y de lenguaje (política VLA).
- Comprensión de entradas vision-language heredada del prefijo Qwen2.5-VL-3B.
- Ejecución de un bucle de denoising configurable con `N` de 1 a 16 sin recaptura de estado.
- Inferencia determinista bit a bit (`max_diff = 0.0`) en la implementación Blackhole.
- Servicio HTTP mediante `/predict` en el servidor incluido en `tt-lerobot`.
- Compatibilidad con la librería LeRobot v0.7.1 a través del port Blackhole.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Control de robots manipuladores en bucle cerrado: el megakernel persistente elimina la puesta en marcha repetida del kernel entre visión, prefijo y denoising, de modo que el bucle de control se ejecuta en 42.50 ms con `N=1` y 118.75 ms con `N=10` en un solo chip Blackhole.
- Despliegue en QuietBox 2 (`p300c`) y sistemas `p150`: el paquete está específicamente adaptado a la malla `11 × 10` de trabajadores `tensix`, lo que permite integrar la política en equipos de inferencia Tenstorrent sin transcodificar los pesos.
- Inferencia con presupuesto de latencia variable: los presets `b256`, `b384` y `b512` combinados con `N=1`, `N=5` y `N=10` permiten elegir el equilibrio entre tiempo de cómputo y calidad de la trayectoria generada, desde 42.50 ms hasta 138.91 ms.
- Servicio remoto de políticas robóticas: el servidor `code/server/app.py` expone `/predict` por HTTP en el puerto indicado, lo que permite desacoplar la política del brazo robótico y consumirla desde un cliente de control.
- Investigación en robótica con paridad numérica frente a PyTorch: la verificación de 5 de 5 observaciones con PCC 0.9983–0.9997 y determinismo bit-exacto facilita validar implementaciones TTNN frente a la referencia en CPU/GPU.
- Búsqueda de hiperparámetros de denoising: la ausencia de recaptura entre pasos (`N=1..16` sobre `ctrl_buf`) permite barrer el número de pasos de flow-matching sin reconstruir el contexto visual en cada iteración.
- Integración con pipelines LeRobot: el port `tt-lerobot` permite reutilizar las convenciones de datos y entrenamiento de LeRobot v0.7.1 manteniendo los pesos de `lerobot/eo1-base`.

## Benchmarks y rendimiento

Resultados medidos en un único chip Blackhole con malla escalable `11 × 10` `tensix`:

| Preset (`11×10` `tensix`) | Mediana de replay | p10 | p90 | Ancho de banda efectivo de DRAM |
|---|---|---|---|---|
| `b256_n1` | 42.50 ms | 42.44 ms | 42.62 ms | 157.8 GB/s |
| `b256_n5` | 76.34 ms | 76.28 ms | 76.48 ms | 245.7 GB/s |
| `b256_n10` | 118.75 ms | 118.67 ms | 118.83 ms | 284.8 GB/s |
| `b384_n1` | 57.49 ms | 57.45 ms | 57.67 ms | 116.7 GB/s |
| `b384_n5` | 91.91 ms | 91.81 ms | 92.01 ms | 204.1 GB/s |
| `b384_n10` | 134.94 ms | 134.87 ms | 135.10 ms | 250.7 GB/s |
| `b512_n1` | 59.41 ms | 59.29 ms | 59.53 ms | 112.9 GB/s |
| `b512_n5` | 94.76 ms | 94.65 ms | 94.88 ms | 198.0 GB/s |
| `b512_n10` | 138.91 ms | 138.75 ms | 139.12 ms | 243.5 GB/s |

Otros datos de rendimiento declarados:

| Métrica | Valor |
|---|---|
| Paridad frente a PyTorch FP32 | 5 de 5 observaciones PASS; PCC 0.9983–0.9997 |
| Determinismo | Bit-exacto, `max_diff = 0.0` |
| Aceleración frente a CPU FP32 | 76.9×–116.5× |
| Latencia con `N=10` | 118.75 ms en dispositivo; 120.7 ms extremo a extremo |
| Bucle de denoising | 8.47 ms por paso con 355.7 GB/s efectivos de DRAM |
| Anillo ELF `EO1_VISION` | 98.32 KiB |
| Anillo ELF `EO1_PREFIX` | 75.48 KiB |
| Anillo ELF `EO1_DENOISE_LOOP` | 73.19 KiB |
| Digest del código fuente del kernel | `5dad4f853b31704d` |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks de lenguaje en la información disponible; las métricas anteriores son exclusivamente de ejecución y paridad numérica.

## Requisitos de hardware

- Acelerador requerido: un chip Tenstorrent Blackhole, ya sea en tarjeta `p150` o en QuietBox 2 `p300c`.
- Malla de cómputo: `11 × 10` trabajadores `tensix` escalables.
- Memoria: la arena de backbone compartida ocupa 3.01 GB en `bfp8` sobre memoria del dispositivo; el requisito total de memoria del sistema no está disponible.
- VRAM para inferencia: no aplica en el sentido de GPU; no disponible como cifra para GPU.
- GPU recomendadas: no aplica; el paquete es específico de Tenstorrent Blackhole y no se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se describe ruta de ejecución en GPU de consumo.
- Opciones de despliegue: servidor HTTP `/predict` incluido en `tt-lerobot` (`python code/server/app.py --weights lerobot/eo1-base --port 20000`); vLLM, llama.cpp, Ollama y TGI no están soportados por este paquete.
- Latencia: entre 42.50 ms (`b256_n1`) y 138.91 ms (`b512_n10`) por inferencia en un chip Blackhole.
- Throughput: no disponible como cifra de peticiones por segundo; el ancho de banda efectivo de DRAM medido oscila entre 112.9 GB/s y 284.8 GB/s según el preset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/eo1-base-p150` | 3.8B | No disponible | 42.50–138.91 ms por inferencia en 1 Blackhole; PCC 0.9983–0.9997 frente a PyTorch FP32 | MIT | Hugging Face + repo `tt-lerobot` |
| `lerobot/eo1-base` | 3.8B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (pesos de referencia) |
| Alternativas VLA de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparaciones con otros modelos VLA, por lo que no se dispone de datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Dependencia estricta de hardware: requiere Tenstorrent Blackhole con malla `11 × 10` `tensix`; no hay ruta documentada para GPU NVIDIA, AMD ni CPU.
- Los pesos no están incluidos en el repositorio y se descargan en tiempo de ejecución desde `lerobot/eo1-base`; la reproducibilidad depende de la disponibilidad y la versión de ese repositorio.
- No se han publicado métricas de calidad de tarea (tasa de éxito en manipulación, generalización a escenas no vistas), solo métricas de paridad numérica y latencia.
- No se declaran idiomas soportados ni capacidades multilingües.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de distribución en robótica.
- No hay datos sobre el entrenamiento del modelo base, por lo que se desconoce la composición del dataset y sus posibles sesgos.
- La licencia MIT se aplica a este paquete; deben verificarse por separado las condiciones de los pesos de `lerobot/eo1-base` y de las dependencias (Qwen2.5-VL-3B, TTNN, tt-metal) antes de un uso comercial.
- El paquete es reciente (creado el 26 de diciembre de 2026) y no registra descargas ni "likes", por lo que carece de validación comunitaria.
- El digest del código fuente del kernel (`5dad4f853b31704d`) debe comprobarse si se requiere trazabilidad de la compilación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/eo1-base-p150
- Modelo base (pesos): https://huggingface.co/lerobot/eo1-base
- Port de LeRobot v0.7.1 a Blackhole: https://github.com/changh95/tt-lerobot
- Documentación de servicio: `SERVING.md` en el repositorio `tt-lerobot`
- Detalles de presets de rendimiento: `PERF_PRESETS.md` en el repositorio `tt-lerobot`
