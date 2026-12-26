# changh95/lingbot-vla-v2-base-p150

## Resumen

`changh95/lingbot-vla-v2-base-p150` es un paquete de despliegue para el modelo de vision-lenguaje-accion (VLA) **LingBot-VLA v2**, una arquitectura de 6.380 millones de parametros que combina un Qwen3-VL-4B con un experto de accion Sparse-MoE de 32 expertos y top-4, mas un cabezal de flow matching orientado a control robotico. El modelo subyacente es `lerobot/lingbot_vla_v2_robotwin`, y este repositorio no contiene pesos, sino un **megakernel persistente modular para hardware Tenstorrent Blackhole** (`p150` y QuietBox 2 `p300c`), con una malla escalable de workers `tensix` de 11 x 10.

El problema que resuelve es la inferencia de baja latencia de un VLA de 6,38 B en aceleradores Tenstorrent, donde no existe un stack de ejecucion equivalente a CUDA/vLLM. La propuesta divide el grafo en tres etapas persistentes (`VISION`, `PREFIX` y `EXPERT`) y evita recapturar la ejecucion entre pasos, ademas de saltar en DRAM los expertos no activos. Los pesos se descargan de Hugging Face en tiempo de ejecucion desde `lerobot/lingbot_vla_v2_robotwin` y nunca se incluyen en el repositorio.

Es relevante ahora porque documenta cifras medidas y reproducibles de latencia extremo a extremo (144,69 ms en el preset de 10 pasos, equivalente a 6,91 Hz, y 39,99 ms a 1 paso, 25,01 Hz) con paridad de 15 sobre 15 casos de prueba y determinismo bit-exacto, sobre un acelerador distinto de las GPU NVIDIA. El paquete esta creado el 26 de diciembre de 2026, con 0 descargas y 0 likes, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrido: torre de vision Qwen3-VL-4B + LM Qwen3-VL-4B de 36 capas + experto de accion 36 capas Sparse-MoE (32 expertos, top-4) con flow matching; megakernel persistente en 3 etapas sobre Tenstorrent Blackhole |
| Parametros totales | 6,38 B (Qwen3-VL-4B + MoE de 32 expertos) |
| Parametros activos | No disponible en la informacion proporcionada (top-4 de 32 expertos, sin cifra de parametros activos) |
| Longitud de contexto | No disponible (entrada multimodal de 3 camaras; presets con resolucion de imagen de 320, 384 y 512 px y 64 tokens de estado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio: los pesos se descargan en tiempo de ejecucion desde `lerobot/lingbot_vla_v2_robotwin`; el paquete contiene ELF de kernel (5-RISC) y no pesos |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre Qwen3-VL-4B. La torre de vision procesa tres camaras y alimenta un LM de 36 capas; a continuacion, un **experto de accion de 36 capas con 32 expertos y enrutamiento top-4** genera las acciones mediante flow matching, con salida de 50 x 14 (50 pasos de accion por 14 dimensiones) y soporte para `N = 1..16` sin recaptura. El repositorio de despliegue implementa tres etapas persistentes: `VISION` (6,90 ms), `PREFIX` (21,34 ms a 180,4 GB/s) y `EXPERT` (116,53 ms con `N = 10`), con omision dinamica en DRAM de los expertos no activos, de modo que solo se transmiten los expertos enrutados.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El modelo base declarado es un finetune de `lerobot/lingbot_vla_v2_robotwin`, que corresponde al dataset de robotica RoboTwin. En el lado de sistemas, el paquete verifica tres anillos ELF de 5 RISC con tamano inferior a 128 KiB (`VISION` 63,86 KiB, `PREFIX` 59,25 KiB, `EXPERT` 99,71 KiB), un digest de codigo de kernel `f8d000a3b952a7b2`, y reporta paridad de 15 de 15 casos de prueba con PCC minimo de 0,999893 y determinismo bit-exacto (diferencia 0,0). El despliegue completo se realiza mediante el port de LeRobot v0.7.1 a Blackhole en `changh95/tt-lerobot`.

## Capacidades

- Control robotico por imitacion (politica de acciones): prediccion de trayectorias de 50 x 14 desde observaciones de tres camaras y estado del robot.
- Percepcion visual mediante la torre de Qwen3-VL-4B sobre tres flujos de camara simultaneos.
- Generacion de acciones por flow matching, con el numero de acciones `N` configurable entre 1 y 16.
- Enrutamiento disperso MoE (top-4 de 32 expertos) para reducir el trafico de pesos por paso.
- Inferencia determinista bit-exacta, apta para validacion y replicacion de politicas entrenadas.
- Despliegue en hardware Tenstorrent Blackhole, incluido el chasis QuietBox 2 (`p300c`), con una malla escalable de 11 x 10 workers `tensix`.
- Servicio HTTP mediante un servidor de inferencia con endpoint `/predict` (segun `SERVING.md`).
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, razonamiento multi-paso generativo ni soporte multilingue: el uso previsto es robotico, no de chat general.

## Casos de uso

- Manipulacion robotica en laboratorio con RoboTwin: el modelo base esta entrenado sobre `lerobot/lingbot_vla_v2_robotwin`, por lo que se puede desplegar directamente como politica de imitacion en tareas de manipulacion de dos brazos con observaciones de tres camaras.
- Servidor de politica de baja latencia en bucle de control: con 39,99 ms a `N = 1` (25,01 Hz), el preset `c3_p320_s64_n1` encaja en bucles de control a decenas de hercios, donde la latencia debe ser estable (p10 de 39,92 ms y p90 de 40,02 ms).
- Ejecucion por lotes de acciones en planificacion: con `N = 10` se obtienen 144,69 ms (6,91 Hz), util para predecir diez pasos de accion y reducir la frecuencia de inferencia en tareas con dinamica lenta.
- Evaluacion de portabilidad entre hardware: la paridad de 15 de 15 casos con PCC minimo de 0,999893 permite contrastar la salida del port Blackhole frente a la referencia CPU, util para validar politicas antes de produccion.
- Prototipado en aceleradores no NVIDIA: equipos con `p150` o QuietBox 2 `p300c` pueden ejecutar un VLA de 6,38 B sin depender de CUDA, con 70,1x de aceleracion frente a la CPU de referencia (10.208,5 ms a 144,69 ms en dispositivo, 145,62 ms extremo a extremo).
- Investigacion reproducible en robotica: el determinismo bit-exacto y la digest de kernel documentada permiten replicar resultados y comparar politicas de forma controlada.
- Servicio remoto de inferencia robotica: el servidor HTTP con `/predict` permite desacoplar el robot del acelerador mediante red en una configuración cliente-servidor.

## Benchmarks y rendimiento

Los datos medidos por el autor sobre un chip Blackhole con malla 11 x 10 y tres camaras son los siguientes (tiempos de replay de la politica):

| Preset | Mediana | p10 | p90 | Throughput |
|---|---:|---:|---:|---:|
| `c3_p320_s64_n1` | 39,99 ms | 39,92 ms | 40,02 ms | 25,01 Hz |
| `c3_p320_s64_n5` | 86,64 ms | 86,56 ms | 86,67 ms | 11,54 Hz |
| `c3_p320_s64_n10` | 144,69 ms | 144,62 ms | 144,78 ms | 6,91 Hz |
| `c3_p384_s64_n1` | 40,74 ms | 40,67 ms | 40,79 ms | 24,54 Hz |
| `c3_p384_s64_n5` | 87,67 ms | 87,62 ms | 87,77 ms | 11,41 Hz |
| `c3_p384_s64_n10` | 145,87 ms | 145,81 ms | 145,96 ms | 6,86 Hz |
| `c3_p512_s64_n1` | 42,97 ms | 42,88 ms | 43,02 ms | 23,27 Hz |
| `c3_p512_s64_n5` | 90,61 ms | 90,55 ms | 90,72 ms | 11,04 Hz |
| `c3_p512_s64_n10` | 149,81 ms | 149,79 ms | 149,91 ms | 6,67 Hz |

Desglose por etapa con `N = 10` y resolucion de 320 px: `VISION` 6,90 ms, `PREFIX` 21,34 ms (180,4 GB/s) y `EXPERT` 116,53 ms. La comparacion frente a CPU es de 70,1x (10.208,5 ms a 144,69 ms en dispositivo, 145,62 ms extremo a extremo). La paridad es de 15 de 15 casos con PCC minimo de 0,999893.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni metricas de exito de tareas RoboTwin) en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: Tenstorrent Blackhole, en tarjeta `p150` o chasis QuietBox 2 `p300c`.
- Malla de computo: 11 x 10 workers `tensix` escalables; las cifras publicadas corresponden a un chip Blackhole.
- VRAM/DRAM: no disponible en la informacion proporcionada.
- No cabe ni esta soportado en GPU de consumo: el paquete es especifico de Tenstorrent (`ttnn` / `tt-metal`) y no incluye ruta CUDA.
- Pesos: no se almacenan en el repositorio; se descargan en tiempo de ejecucion desde `lerobot/lingbot_vla_v2_robotwin`, por lo que se requiere acceso a Hugging Face Hub y almacenamiento local para el checkpoint completo.
- Despliegue: clonado de `tt-lerobot`, entorno con `scripts/tt_env.sh` y servidor `code/server/app.py` con endpoint `/predict` en el puerto indicado.
- Latencia medida: entre 39,99 ms (`N = 1`, 320 px) y 149,81 ms (`N = 10`, 512 px); desviacion entre p10 y p90 inferior a 0,15 ms en todos los presets.
- Throughput: de 25,01 Hz a 6,67 Hz segun `N` y resolucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/lingbot-vla-v2-base-p150` (este) | 6,38 B (Qwen3-VL-4B + 32 expertos top-4) | No disponible | 39,99-149,81 ms por inferencia en 1 Blackhole; 25,01-6,67 Hz | Apache 2.0 | Repo de despliegue para Tenstorrent; pesos en `lerobot/lingbot_vla_v2_robotwin` |
| `lerobot/lingbot_vla_v2_robotwin` (base) | 6,38 B | No disponible | No disponible | Apache 2.0 | Pesos disponibles en Hugging Face; es el checkpoint que consume este paquete |
| Alternativas VLA en GPU (familias comparables de Qwen3-VL) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

La comparacion se limita al modelo base: no se han facilitado datos de otros modelos VLA comparables, por lo que las cifras de parametros, contexto y rendimiento de alternativas se marcan como no disponibles.

## Limitaciones y advertencias

- Alcance de hardware muy restringido: el megakernel solo funciona en Tenstorrent Blackhole (`p150` / `p300c`) con `ttnn` y `tt-metal`; no hay backend CUDA ni ruta de despliegue en GPU de consumo.
- El repositorio no contiene pesos: cualquier despliegue depende de descargar `lerobot/lingbot_vla_v2_robotwin` de Hugging Face Hub, con el coste de almacenamiento y de red correspondiente.
- Los benchmarks publicados miden latencia, throughput y paridad numerica, no tasas de exito de tareas roboticas; el rendimiento real de la politica en un robot no esta documentado en la informacion disponible.
- Todas las cifras se han medido en un unico chip Blackhole con malla 11 x 10 y tres camaras; no hay datos de escalado a varias tarjetas ni de despliegue con menos workers.
- Las metricas de cuantizacion no estan disponibles, lo que impide estimar el impacto en precision de reducir el tipo de dato.
- El repositorio tiene 0 descargas y 0 likes y se creo el 26 de diciembre de 2026; no hay evidencia de validacion por terceros ni de mantenimiento a largo plazo.
- Las preferencias de preset dependen de la tarea (`N` de 1 a 16 y resolucion de 320 a 512 px); elegir un preset inadecuado cambia la frecuencia de control entre 25,01 Hz y 6,67 Hz.
- No se documentan sesgos linguisticos, de vision ni de dominio, ni el numero de idiomas soportados; el uso previsto es robotico, no de generacion de texto general.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base `lerobot/lingbot_vla_v2_robotwin` y del codigo `tt-lerobot`.
- Ausencia de datos de seguridad: no hay informacion sobre limites de fuerza, colisiones ni validacion en robot fisico, aspectos criticos antes de cualquier despliegue real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/lingbot-vla-v2-base-p150
- Modelo base con los pesos: https://huggingface.co/lerobot/lingbot_vla_v2_robotwin
- Port de LeRobot v0.7.1 a Blackhole (`tt-lerobot`): https://github.com/changh95/tt-lerobot
- Documentacion de servicio HTTP `/predict`: `SERVING.md` en el repositorio `tt-lerobot`
- Detalles de presets de rendimiento: `PERF_PRESETS.md` en el repositorio `tt-lerobot`
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
