# christianengel/smolvla-jetson-onnx

## Resumen

SmolVLA Jetson ONNX es una exportación estática a ONNX del modelo `lerobot/smolvla_base`, un modelo visión-lenguaje-acción (VLA) orientado a robótica. Lo publica el usuario christianengel con el objetivo de eliminar la dependencia de PyTorch en la inferencia y habilitar despliegues de baja latencia en dispositivos edge, concretamente en la familia NVIDIA Jetson. El repositorio incluye tres variantes (FP16, INT8 W8A32 y FP32 de referencia) junto con un runtime de I/O binding de copia cero.

El problema que resuelve es la latencia y el consumo de memoria del stack PyTorch original al ejecutar SmolVLA en hardware limitado. Según los datos del autor, la variante FP16 con I/O binding alcanza 78,17 ms de latencia media (639,6 acciones/s) en una RTX 3090, frente a los 243,05 ms del baseline PyTorch FP32 CUDA, con una reducción de RSS de entre 3,12 y 3,86 GB. La similitud coseno de las acciones de 10 pasos respecto a FP32 es de 0,999983.

Es relevante ahora porque los modelos VLA están pasando de laboratorio a robots reales, y el cuello de botella de despliegue suele ser el coste computacional del decodificador de acciones y del codificador visual. Esta exportación demuestra que se puede mantener una fidelidad numérica prácticamente exacta con una fracción del coste en memoria, lo que abre la puerta a control robótico en tiempo real sobre Jetson Orin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en `lerobot/smolvla_base`; exportacion estatica ONNX con subgrafos vision, prefix y expert |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, INT8 (W8A32, MatMulNBits), FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (manifest JSON por variante); repo de 2,9 GB |

Variantes y tamanos en disco:

| Variante | Ruta | Tamano en disco | Objetivo recomendado | Coseno acciones 10 pasos |
|---|---|---:|---|---:|
| FP16 (por defecto) | `fp16/` | 751,57 MB | Jetson / GPU CUDA (`SmolVLAOnnxRunner`) | 0,999983 |
| INT8 (W8A32) | `int8/` | 538,52 MB | CPU / CUDA de baja huella (`MatMulNBits`) | 0,999727 (CUDA) / 0,999268 (CPU) |
| FP32 (referencia) | `fp32/` | 1.501,61 MB | Paridad FP32 exacta y entrada para `trtexec --fp16` | 1,000000 |

## Arquitectura y entrenamiento

El modelo subyacente es SmolVLA, un VLA que combina un codificador visual (procesa 3 camaras a 512x512), un prefijo multimodal y un experto de accion que ejecuta pasos de integracion Euler (10 pasos en los benchmarks). La exportacion descompone el grafo en tres subgrafos independientes: `vision` (embeddings de imagen), `prefix` (claves y valores pasados) y `expert` (pasos de accion). El runtime implementa I/O binding de copia cero para evitar transferencias redundantes entre host y dispositivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card solo documenta el proceso de exportacion y cuantizacion, no el entrenamiento original de `lerobot/smolvla_base`. La innovacion tecnica destacable es la exportacion estatica sin PyTorch con paridad numerica verificada por subgrafo (umbrales: FP32 MaxAbsErr < 1e-4 y coseno >= 0,99999; FP16 coseno >= 0,999; INT8 coseno >= 0,995), ademas de la cuantizacion INT8 W8A32 compatible con `MatMulNBits` de ONNX Runtime.

## Capacidades

- Generacion de acciones roboticas a partir de observaciones visuales (3 camaras 512x512) e instrucciones en lenguaje natural.
- Control de robot de extremo a extremo mediante chunks de accion (12,79 chunks/s en FP16 con I/O binding).
- Inferencia sin PyTorch: runtime propio (`SmolVLAOnnxRunner`) con I/O binding de copia cero.
- Ejecucion en GPU CUDA y CPU (variante INT8 para CPU de baja huella).
- Exportacion compatible con TensorRT (`trtexec --fp16` sobre la variante FP32).
- Soporte multilingue limitado al ingles (`language: en`).
- No se documentan capacidades de tool calling, agentes multi-paso ni modos de razonamiento extendido; es un modelo de accion, no un LLM conversacional.

## Casos de uso

- Control de robots manipuladores en tiempo real: el modelo genera chunks de accion a 12,79 chunks/s en FP16, suficiente para bucles de control de baja latencia en brazos roboticos con camaras multiples.
- Despliegue en NVIDIA Jetson Orin Nano 8 GB: las estimaciones de memoria total se mantienen por debajo de 6.144 MB (8.192 MB LPDDR5 menos margen para SO y camaras), lo que permite ejecutar el modelo integramente en el dispositivo.
- Pick-and-place industrial: la variante INT8 (538,52 MB) reduce la huella en disco y memoria para entornos con recursos restringidos, manteniendo coseno de 0,999727 en CUDA.
- Investigacion en robotica de imitacion: al ser una exportacion fiel de `lerobot/smolvla_base`, sirve como referencia reproducible para comparar pipelines ONNX frente a PyTorch en tareas de manipulacion.
- Prototipado rapido en estaciones de trabajo: la variante FP16 en RTX 3090 ofrece 78,17 ms de latencia, adecuada para ciclos de iteracion de politicas de control sin reentrenar.
- Integracion en pipelines de CI/CD de robotica: el runtime sin PyTorch simplifica el empaquetado en contenedores y reduce dependencias, facilitando pruebas automatizadas de politicas de accion.
- Validacion numerica de cuantizaciones: los subgrafos con paridad documentada permiten auditar el impacto de FP16 e INT8 antes de desplegar en hardware real.

## Benchmarks y rendimiento

Host: Ryzen 9 5950X + RTX 3090. 8 batches, B=1, 10 pasos Euler, 3 camaras 512x512.

| Backend / variante | Media (ms) | p50 (ms) | p95 (ms) | Chunks/s | Acciones/s | RSS pico (MB) | Disco (MB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pytorch_fp32_cuda` | 243,05 | 244,27 | 251,23 | 4,11 | 205,7 | 4.848,49 | 864,71 |
| `pytorch_bf16_cuda` | 199,41 | 200,16 | 204,54 | 5,02 | 250,8 | 5.590,92 | 864,71 |
| `pytorch_fp32_cpu` | 1.979,85 | 1.981,06 | 2.021,18 | 0,51 | 25,3 | 5.947,50 | 864,71 |
| `onnx_fp32_cuda` | 146,44 | 135,49 | 189,23 | 6,83 | 341,5 | 1.638,61 | 1.501,61 |
| `onnx_fp32_cuda_iobind` | 132,92 | 125,71 | 155,82 | 7,52 | 376,2 | 1.655,88 | 1.501,61 |
| `infer_iobind_fp32_cuda` (sin PyTorch) | 130,78 | 130,45 | 132,77 | 7,65 | 382,3 | no disponible | 1.501,61 |
| `onnx_fp16_cuda` | 85,98 | 86,09 | 89,56 | 11,63 | 581,5 | 1.698,50 | 751,57 |
| `onnx_fp16_cuda_iobind` | 79,85 | 80,06 | 81,86 | 12,52 | 626,2 | 1.730,90 | 751,57 |
| `infer_iobind_fp16_cuda` (sin PyTorch) | 78,17 | 78,22 | 79,73 | 12,79 | 639,6 | no disponible | 751,57 |
| `onnx_int8_cuda_iobind` (W8A32) | 102,79 | 102,58 | 105,37 | 9,73 | 486,4 | 1.513,15 | 538,52 |
| `onnx_int8_cpu` (W8A32) | 2.689,45 | 3.013,86 | 3.121,58 | 0,37 | 18,6 | 2.126,59 | 538,52 |
| `onnx_fp32_cpu` | 3.790,80 | 4.280,23 | 4.382,89 | 0,26 | 13,2 | 3.184,72 | 1.501,61 |

Desglose de latencia FP16 con I/O binding (sin PyTorch): vision 35,63 ms, prefix 4,10 ms, expert 10x 37,36 ms. Compute-only (excluyendo 1,024 ms H2D y 0,047 ms D2H): 77,10 ms de media (p50 77,12 ms, p95 78,75 ms, min 74,84 ms).

Paridad numerica frente a referencia PyTorch FP32 (subgrafo `actions_10step`): ONNX FP32 MaxAbsErr 3,742e-06 y coseno 1,000000; PyTorch BF16 MaxAbsErr 0,04519 y coseno 0,999975.

## Requisitos de hardware

- VRAM estimada: en RTX 3090, el pico asignado en FP16 ronda 2,1-2,3 GB (2.126 MB en `onnx_fp16_cuda`, 2.344 MB con I/O binding); INT8 baja a 1.513-2.126 MB de RSS.
- GPU recomendadas: NVIDIA RTX 3090 (host de referencia), GPUs CUDA en general; Jetson Orin Nano 8 GB como objetivo edge declarado.
- Cabe en GPU de consumo: si, con 2,1-2,3 GB de VRAM en FP16 y 1,5 GB en INT8; tambien en CPU con la variante INT8.
- Opciones de despliegue: ONNX Runtime (CUDA y CPU), TensorRT (`trtexec --fp16` sobre FP32), runtime propio `SmolVLAOnnxRunner` con I/O binding.
- Latencia y throughput: FP16 sin PyTorch 78,17 ms / 639,6 acciones/s; INT8 CUDA 102,79 ms / 486,4 acciones/s; INT8 CPU 2.689,45 ms / 18,6 acciones/s.
- Estimacion en Jetson Orin Nano 8 GB: memoria total estimada por debajo de 6.144 MB en FP16 (1.849,57 MB) e INT8 (1.634,02 MB), segun las cifras del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Jetson ONNX (FP16) | no disponible | no disponible | 78,17 ms (RTX 3090) | apache-2.0 | Hugging Face + GitHub |
| `lerobot/smolvla_base` (PyTorch FP32) | no disponible | no disponible | 243,05 ms (RTX 3090) | apache-2.0 | Hugging Face |
| `lerobot/smolvla_base` (PyTorch BF16) | no disponible | no disponible | 199,41 ms (RTX 3090) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos VLA comparables (por ejemplo OpenVLA, RT-2 o pi0) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se documenta cobertura multilingue.
- Es un modelo de accion robotica, no un LLM de proposito general: no genera texto libre ni soporta tool calling ni razonamiento multi-paso.
- Los benchmarks se han medido en una RTX 3090 de host compartido; los numeros en Jetson son estimaciones de memoria, no mediciones de latencia publicadas.
- La cuantizacion INT8 introduce desviacion numerica (coseno 0,999727 en CUDA, 0,999268 en CPU) frente a FP32; en tareas de precision critica conviene validar la politica resultante.
- No se documentan sesgos, tasas de alucinacion ni composicion del dataset de entrenamiento original, lo que limita la evaluacion de riesgos.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base `lerobot/smolvla_base`; conviene verificar las condiciones del modelo original y de los datos de entrenamiento.
- El repositorio tiene un solo like y 129 descargas: es una exportacion reciente y poco validada por la comunidad, sin garantias de mantenimiento.
- El despliegue requiere ONNX Runtime o TensorRT; no hay soporte directo en vLLM, llama.cpp ni Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christianengel/smolvla-jetson-onnx
- Demo interactiva (Space): https://huggingface.co/spaces/christianengel/smolvla-jetson-onnx-demo
- Repositorio de codigo, harness y tests: https://github.com/protortyp/smolvla-jetson-onnx
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Revision concreta del modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Paper de referencia (arXiv:2506.01844): https://arxiv.org/abs/2506.01844
