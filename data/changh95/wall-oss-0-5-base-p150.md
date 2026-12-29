# changh95/wall-oss-0.5-base-p150

## Resumen

`wall-oss-0.5-base-p150` es un paquete de megakernel persistente para el modelo Wall-OSS-0.5, un VLA (Vision-Language-Action) de X Square Robot con arquitectura Mixture-of-Transformers de 4.100 millones de parametros, 36 capas y enrutado duro, construido sobre un backbone Qwen2.5-VL y un modulo de accion con flow-matching. El paquete lo publica el usuario `changh95` como portabilidad especifica a aceleradores Tenstorrent Blackhole (`p150` y QuietBox 2 `p300c`), con una malla Tensix escalable de 11x10, y se distribuye como repositorio de Lerobot.

El problema que resuelve es la ejecucion de baja latencia de un VLA de gran tamano sobre hardware no-GPU: el paquete compila tres etapas persistentes `ttnn.generic_op` (vision, prefijo VLM y expert de accion) que consiguen una traza unificada de 55,01 ms frente a 3.502,9 ms de CPU FP32, un factor de 63,7x. Es relevante porque demuestra inferencia de un modelo de robotica de 4,1B en un chip Tenstorrent manteniendo una paridad de PCC de 0,999362 respecto al original en PyTorch FP32.

La evaluacion se realiza en modo abierto sobre el dataset real X2Real de X Square Robot (brazos duales de 26 grados de libertad), no en simulacion en bucle cerrado, con 730 frames reales sobre cuatro tareas: `hammer`, `scale`, `flowers` y `buttons`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) VLA con enrutado duro, backbone Qwen2.5-VL y expert de accion con flow-matching, empaquetada en megakernel persistente para Tenstorrent Blackhole (malla Tensix 11x10) |
| Parametros totales | 4.1B (modelo base Wall-OSS-0.5) |
| Parametros activos | 2 expertos (enrutado duro, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card no especifica cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (repositorio de Lerobot; tamaño del repo reportado como 0.0 GB) |

## Arquitectura y entrenamiento

El modelo base Wall-OSS-0.5 es un VLA de 4.100 millones de parametros y 36 capas con una arquitectura Mixture-of-Transformers de enrutado duro con dos expertos, sobre un backbone Qwen2.5-VL (ViT + VLM) y un expert de accion entrenado con flow-matching. El paquete `-p150` propietario reestructura la ejecucion en tres etapas persistentes `ttnn.generic_op` que operan sobre el hardware Blackhole:

- **Stage 1 (`W05_VISION`)**: ViT de Qwen2.5-VL con 64 tiles y zero-padding, 18,48 ms.
- **Stage 2 (`W05_PREFIX`)**: VLM de Qwen2.5-VL de 36 capas, 24,66 ms con bucket `b704`.
- **Stage 3 (`W05_EXPERT`)**: action expert de 36 capas, 13,86 ms con N=10 y 314,7 GB/s de ancho de banda efectivo de DRAM; admite N=1..16 en tiempo de ejecucion sin recaptura.

El kernel usa anillos de 5 RISC con ELF de 106,3 / 88,7 / 67,0 KiB (por debajo de 128 KiB) y digest de codigo `4cfe351d481005d5`. La grid de workers y los buckets de prompt se fijan en compilacion (11x10 y `(704, 768)`), mientras que el numero de pasos Euler (1..16, por defecto 10) es un parametro de tiempo de ejecucion via `ctrl_buf` sin recaptura.

No se proporcionan datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de acciones continuas para robots manipuladores duales de 26 grados de libertad mediante el action expert con flow-matching.
- Percepcion visual a traves del ViT de Qwen2.5-VL.
- Comprension de instrucciones en lenguaje natural a traves del VLM Qwen2.5-VL de 36 capas.
- Inferencia de baja latencia (55,01 ms en traza unificada, 56,81 ms en vivo) sobre Tenstorrent Blackhole en modo abierto, con numero variable de pasos Euler N=1..16.
- Paridad numerica con la implementacion de referencia PyTorch FP32 del `WallOSS05Policy` (PCC medio 0,999362, MAE 0,00511).
- Servicio HTTP via FastAPI con endpoints `/health`, `/info` y contrato `/predict` documentado en `SERVING.md`.
- Capacidades de tool calling, agentes, razonamiento, codigo, matematicas o multilingues: no documentadas en la informacion proporcionada.

## Casos de uso

- **Manipulacion dual con brazos roboticos**: ejecutar la politica Wall-OSS-0.5 en un chip Blackhole para tareas de 26 DoF como las del benchmark X2Real (`hammer`, `scale`, `flowers`, `buttons`), usando la ventana de 730 frames reales evaluados y la baja latencia (56,81 ms en vivo) para control en tiempo casi real.
- **Despliegue en edge sin GPU**: sustituir un servidor CPU FP32 (3.502,9 ms por inferencia) por una malla Tensix 11x10 en una tarjeta Blackhole `p150` o QuietBox 2 `p300c`, obteniendo un speedup de 63,7x con paridad numerica verificada (PCC ≥ 0,999).
- **Prototipado de politicas VLA en hardware Tenstorrent**: usar el megakernel como base para evaluaciones open-loop sobre datasets reales de robotica antes de llevar el modelo a bucle cerrado, gracias a la capacidad de cambiar `num_steps` (1..16) en runtime sin recaptura.
- **Servicio de inferencia HTTP de robotica**: levantar el servidor FastAPI (`python code/server/app.py --weights lerobot/wall-oss-0.5 --port 20000`) y consumir `/predict` desde un controlador de robot o un pipeline de datos, integrando el contrato documentado en `SERVING.md`.
- **Ajuste de presupuesto de latencia**: seleccionar presets compilados (`b704_n1` a 44,05 ms, `b704_n10` a 55,01 ms, `b768_n1` a 44,03 ms) segun el throughput de control requerido y el bucket de prompt adecuado.
- **Benchmarking reproducible de politicas**: reproducir el benchmark sobre `x-square-robot/X2Real-Dataset` con el manifest publico (`demo/manifest.json`) para comparar nuevas variantes del modelo base frente a la linea base de 55,01 ms y PCC 0,999362.

## Benchmarks y rendimiento

| Preset (malla `tensix` 11x10) | Mediana | p10 | p90 | Ancho de banda DRAM efectivo |
|---|---:|---:|---:|---:|
| `b704_n1` | 44,05 ms | 43,91 ms | 44,14 ms | 91,2 GB/s |
| `b704_n5` | 48,97 ms | 48,60 ms | 49,11 ms | 117,6 GB/s |
| `b704_n10` (por defecto) | 55,01–55,36 ms | 54,91 ms | 55,50 ms | 144,3 GB/s (314,7 GB/s en Expert) |
| `b768_n1` | 44,03 ms | — | — | — |
| `b768_n10` | 55,8 ms | — | — | — |

Métricas de paridad y comparación entre backends:

| Metrica | Valor |
|---|---|
| Traza unificada (`b704`, `N=10`) | 55,01 ms |
| Inferencia en vivo | 56,81 ms |
| CPU FP32 de referencia | 3.502,9 ms |
| Speedup frente a CPU FP32 | 63,7x |
| PCC medio (4 tareas) | 0,999362 (rango 0,999055–0,999839) |
| MAE | 0,00511 |
| Datos de evaluacion | 730 frames reales, 4 tareas dual-arm |

No se proporcionan datos de benchmarks clasicos (MMLU, HumanEval, GSM8K) porque el modelo es de robotica/accion; no se han publicado datos de ese tipo en la informacion disponible.

## Requisitos de hardware

- **Hardware objetivo**: acelerador Tenstorrent Blackhole, concretamente `p150` o QuietBox 2 `p300c`, con malla Tensix compilada de 11x10.
- **VRAM/DRAM**: no se indica la huella de memoria exacta; el modelo base tiene 4,1B de parametros y la model card reporta 314,7 GB/s de ancho de banda efectivo de DRAM en el stage Expert. El consumo de memoria no esta explicitado.
- **GPU consumer**: no aplica; el paquete esta compilado para TTNN/tt-metal sobre Blackhole, no para CUDA. No hay datos en la informacion proporcionada sobre ejecucion en RTX 4090 u otras GPU consumer.
- **Opciones de despliegue**: servidor FastAPI incluido en el repo `changh95/tt-lerobot` (`python code/server/app.py --weights lerobot/wall-oss-0.5 --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- **Latencia y throughput**: medianas de 44,05 ms (`b704_n1`) a 55,01–55,36 ms (`b704_n10`); inferencia en vivo 56,81 ms; speedup 63,7x frente a CPU FP32. El throughput no se reporta en peticiones por segundo.

## Comparativa con modelos similares

| Aspecto | wall-oss-0.5-base-p150 | lerobot/wall-oss-0.5 (base) | Alternativas VLA de tamano similar |
|---|---|---|---|
| Tamano | 4,1B (misma arquitectura) | 4,1B | no disponible |
| Arquitectura | MoT con Qwen2.5-VL + flow-matching | MoT con Qwen2.5-VL + flow-matching | no disponible |
| Hardware objetivo | Tenstorrent Blackhole `p150`/`p300c` (malla 11x10) | CPU FP32 / PyTorch (segun la model card) | no disponible |
| Latencia | 44–56 ms segun preset | 3.502,9 ms en CPU FP32 | no disponible |
| Paridad | PCC 0,999362 respecto al base (FP32) | Referencia | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |
| Disponibilidad | HF `changh95/wall-oss-0.5-base-p150` | HF `lerobot/wall-oss-0.5` | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos VLA comparables de 4B con los que tabular parametros, contexto o rendimiento.

## Limitaciones y advertencias

- **Cobertura de evaluacion limitada a un modo**: la evaluacion publicada es open-loop sobre datasets reales, no en bucle cerrado ni en simulacion; el rendimiento real en un bucle de control cerrado no esta documentado.
- **Restriccion de hardware**: el paquete solo esta compilado para mallas Tensix 11x10 en Tenstorrent Blackhole (`p150`, `p300c`); `worker_grid` y `prompt_buckets` se fijan en compilacion y no se pueden cambiar sin recompilar.
- **Memoria y cuantizacion no documentadas**: la model card no especifica la huella de memoria en DRAM/VRAM ni los esquemas de cuantizacion soportados, lo que dificulta planificar despliegues en configuraciones distintas de las probadas.
- **Riesgo de alucinacion y sesgos**: no documentado para este paquete ni para el modelo base en la informacion proporcionada; los VLA heredan los sesgos del backbone Qwen2.5-VL y del dataset de robotica empleado.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el uso en produccion depende tambien de la licencia del modelo base `lerobot/wall-oss-0.5` y de las condiciones del dataset `x-square-robot/X2Real-Dataset`.
- **Idiomas y contexto**: no hay informacion disponible sobre idiomas soportados ni sobre la longitud de contexto del modelo base.
- **Diapositiva de seguridad**: los parametros de prompt y el numero de pasos Euler estan acotados (`prompt_buckets` 704/768, `num_steps` 1..16); salir de esos rangos no esta soportado.
- **Popularidad**: 0 descargas y 0 likes en el momento de la informacion; no hay validacion comunitaria independiente del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/wall-oss-0.5-base-p150
- Modelo base: https://huggingface.co/lerobot/wall-oss-0.5
- Repositorio de portado: https://github.com/changh95/tt-lerobot
- Dataset X2Real: https://huggingface.co/datasets/x-square-robot/X2Real-Dataset
- Demo README: https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/demo/README.md
- Demo manifest: https://huggingface.co/changh95/wall-oss-0.5-base-p150/blob/main/demo/manifest.json
- Documentacion de serving: `SERVING.md` (en el repositorio tt-lerobot)
- Presets de rendimiento: `PERF_PRESETS.md` (en el repositorio tt-lerobot)
