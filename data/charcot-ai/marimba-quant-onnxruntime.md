# charcot-ai/marimba-quant-onnxruntime

## Resumen

Marimba-quant-onnxruntime es un paquete de exportaciones ONNX del codificador de audio (audio encoder) del modelo Marimba, desarrollado por charcot-ai. No es un modelo completo de extremo a extremo: contiene únicamente el codificador de audio de Qwen/Qwen3-ASR-0.6B, exportado a formato ONNX Runtime en fp32, fp16 y diversas variantes cuantizadas a 8 bits.

El repositorio resuelve un problema de despliegue: permite ejecutar el codificador de Marimba en infraestructura sin PyTorch, usando ONNX Runtime 1.32.0 con proveedores CPU, CUDA o TensorRT, y ofrece variantes cuantizadas que reducen el tamaño de 739 MB (fp32) hasta 186 MB (int8 estático). El paquete incluye dos grafos (`tower_l12.onnx` y `tower_l13_18.onnx`) y el banco de filtros mel, con métricas de calidad (AUROC) y latencia publicadas para cada variante.

Es relevante porque documenta de forma exhaustiva el compromiso entre tamaño, latencia y degradación de decisiones para cada esquema de cuantización, un dato poco habitual en paquetes de exportación ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de audio de Qwen/Qwen3-ASR-0.6B, 18 capas) |
| Parametros totales | No disponible (el modelo base Qwen3-ASR-0.6B tiene 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio fijas de 8 segundos, 128.000 muestras a 16 kHz) |
| Tipos de cuantizacion | fp32, fp16, int8 dinámico (per-tensor y per-channel), int8 estático QDQ (calibración MinMax, entropy, percentile), variantes híbridas con nodos en float |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos grafos: `tower_l12.onnx` y `tower_l13_18.onnx`) + `mel_filters.npy` |

## Arquitectura y entrenamiento

El paquete contiene el codificador de audio de Qwen/Qwen3-ASR-0.6B dividido en dos grafos ONNX. El primero, `tower_l12.onnx`, mapea la entrada mel `[B, 128, 800]` a los estados `layer9` y `layer12`; el segundo, `tower_l13_18.onnx`, mapea `layer12` a `layer18`. Todos los estados tienen forma float32 `[B, 104, 896]`. Una llamada que no solicita detección de fin de turno solo ejecuta el primer grafo.

No se proporciona información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). Las variantes estáticas de 8 bits se calibraron con 192 ventanas públicas de ocho segundos fuera del conjunto de evaluación, procedentes de Smart Turn v3.2 train, VoxConverse dev, AMI train, ESC-50 y FLEURS train (`pt_br`, `en_us`). Las variantes fp16 y dinámicas no requieren datos de calibración.

## Capacidades

- Extracción de características de audio (pipeline `feature-extraction`): produce representaciones de capas 9, 12 y 18 a partir de ventanas de audio de 8 segundos.
- Detección de fin de turno (turn end) mediante la capa 18.
- Preguntas binarias sobre audio evaluadas por AUROC: actividad de voz (voice activity), mismo hablante (same speaker) y cambio de hablante (speaker change).
- Recuento de hablantes (speaker count), evaluado por exactitud.
- No incluye cabezales de lectura (readouts), API de preguntas ni generación de texto: el codificador solo produce estados, y la conexión con los readouts queda a cargo del usuario.
- No dispone de tool calling, capacidades de agente ni generación de texto.

## Casos de uso

- Segmentación de conversaciones (turn-taking) en sistemas de voz: el grafo `tower_l13_18.onnx` produce la capa 18 necesaria para detectar el fin de turno, con AUROC de 0,9310 en la referencia fp32. Adecuado para pipelines de diálogo en tiempo real que necesitan decidir cuándo el usuario ha terminado de hablar.
- Diarización de hablantes: las preguntas binarias de mismo hablante (AUROC 0,9926) y cambio de hablante (AUROC 0,9557) permiten segmentar y atribuir turnos en grabaciones de reuniones o llamadas.
- Detección de actividad de voz (VAD) en preprocesado de audio: AUROC entre 0,9960 y 0,9970 en todas las variantes, útil como filtro previo antes de pasar audio a un ASR o a un modelo de transcripción.
- Despliegue en servidores sin GPU: las variantes int8 dinámicas alcanzan 16,6 ventanas/s con 15 hilos en un AMD EPYC 7702 (frente a 13,6 de fp32), lo que permite procesar audio en CPU con throughput razonable.
- Inferencia de baja latencia en GPU: la variante `fp16` con proveedor CUDA procesa un lote de 1 en 4,1 ms (frente a 11,1 ms de PyTorch bf16), adecuada para aplicaciones interactivas con presupuesto de latencia estricto.
- Integración en servicios ONNX Runtime existentes: al ser grafos ONNX estándar, se pueden cargar con `onnxruntime` sin dependencia de PyTorch, lo que simplifica contenedores y despliegues en producción.
- Recuento de hablantes en grabaciones: la exactitud de 0,7862 (fp32) a 0,7954 (int8 entropy) permite estimar el número de participantes en una ventana de audio.

## Benchmarks y rendimiento

Calidad (AUROC para preguntas binarias, exactitud para recuento de hablantes):

| Variante | MB | Turn end | Same speaker | Speaker change | Speaker count | Decisiones cambiadas |
|---|---:|---:|---:|---:|---:|---:|
| fp32 referencia (PyTorch) | — | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `fp32/` | 739 | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `fp16/` | 370 | 0,9312 | 0,9926 | 0,9557 | 0,7862 | 2 |
| `int8_dynamic/` | 198 | 0,9290 | 0,9916 | 0,9534 | 0,7874 | 179 |
| `int8_dynamic_pc/` | 199 | 0,9364 | 0,9920 | 0,9545 | 0,7828 | 107 |
| `int8_minmax/` | 187 | 0,9282 | 0,9928 | 0,9555 | 0,7920 | 308 |
| `int8_entropy/` | 187 | 0,9251 | 0,9931 | 0,9537 | 0,7954 | 275 |
| `int8_percentile/` | 187 | 0,9186 | 0,9922 | 0,9544 | 0,7874 | 185 |
| `int8_minmax_u8/` | 187 | 0,9153 | 0,9926 | 0,9533 | 0,7954 | 365 |
| `int8_minmax_lin/` | 186 | 0,9192 | 0,9927 | 0,9528 | 0,7931 | 298 |
| `int8_minmax_lin_fout/` | 186 | 0,9293 | 0,9931 | 0,9540 | 0,7943 | 208 |
| `int8_minmax_x20/` | 244 | 0,9253 | 0,9931 | 0,9530 | 0,7908 | 203 |
| `int8_minmax_x25/` | 300 | 0,9248 | 0,9918 | 0,9547 | 0,7931 | 171 |
| `int8_minmax_x30/` | 657 | 0,9312 | 0,9927 | 0,9553 | 0,7897 | 10 |

Latencia en una NVIDIA L4 (mediana por llamada, en milisegundos, incluyendo el log-mel):

| Variante | Capas 1-12, lote 1 | Capas 1-12, lote 16 | Capas 1-18, lote 16 | Ventanas/s (1-12, lote 16) |
|---|---:|---:|---:|---:|
| PyTorch bf16 (`marimba-audio`) | 11,1 | 34,3 | 40,0 | 464 |
| `fp32`, CUDA | 6,4 | 69,7 | 80,0 | 229 |
| `fp16`, CUDA | 4,1 | 40,2 | 46,6 | 392 |
| `fp32`, TensorRT (motor fp16) | 4,4 | 27,3 | 32,5 | 584 |

En CPU AMD EPYC 7702 (solo AVX2) con 4 hilos, las variantes dinámicas e `int8_minmax_x30` igualan a fp32 (2,8 frente a 2,7 ventanas/s con lote 16, capas 1-12); con 15 hilos, `int8_dynamic` alcanza 16,6 ventanas/s frente a 13,6 de fp32. No se midieron CPU con VNNI.

## Requisitos de hardware

- VRAM/tamaño en disco: de 186 MB (int8 estático) a 739 MB (fp32); el repositorio completo ocupa 3,8 GB.
- GPU recomendadas: NVIDIA L4 (medido), H100, A100, RTX 4090; cualquier GPU con soporte CUDA para `onnxruntime-gpu` o TensorRT.
- Cabe en GPU de consumo: sí, con holgura, dado que el mayor grafo ocupa menos de 1 GB.
- Opciones de despliegue: ONNX Runtime 1.32.0 (proveedores CPU, CUDA, TensorRT), con dependencias `onnxruntime`, `numpy`, `torch` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 4,1 ms por llamada (fp16, CUDA, lote 1) y 27,3 ms (TensorRT, lote 16) en NVIDIA L4; throughput de 392 a 584 ventanas/s en las mejores configuraciones GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marimba-quant-onnxruntime | Codificador de audio ONNX (Qwen3-ASR-0.6B) | Ventanas fijas de 8 s | Turn end AUROC 0,9310; latencia 4,1 ms (L4) | Apache 2.0 | Hugging Face |
| charcot-ai/marimba | Modelo base con readouts y API de preguntas | No disponible | Protocolo de evaluación en su model card | No disponible | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | Modelo ASR completo (0,6B) | No disponible | No disponible | No disponible | Hugging Face |
| PyTorch bf16 (`marimba-audio`) | Ruta de referencia | Ventanas de 8 s | Turn end AUROC 0,9310; 11,1 ms (L4, lote 1) | Apache 2.0 (paquete) | Hugging Face |

## Limitaciones y advertencias

- Solo contiene el codificador: no incluye readouts ni API de preguntas; el usuario debe conectar los estados con los cabezales.
- Las ventanas deben ser exactamente de 8 segundos; el audio más corto debe rellenarse por la izquierda (left-padding) por el llamador.
- La mayoría de las variantes int8 cambian muchas decisiones (entre 107 y 365); solo `int8_minmax_x30` se mantiene cerca de la referencia (10 decisiones cambiadas) a costa de 657 MB.
- Las latencias se midieron en una única NVIDIA L4 y en un único servidor CPU con AVX2; no se midieron CPU con VNNI.
- Los motores TensorRT son específicos del dispositivo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación del codificador.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de atribución.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-onnxruntime
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Codificador original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Protocolo de evaluación de codificadores cuantizados: https://huggingface.co/charcot-ai/marimba#quantized-encoders
