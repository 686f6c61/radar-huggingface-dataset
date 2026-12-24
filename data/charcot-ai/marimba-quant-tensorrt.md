# charcot-ai/marimba-quant-tensorrt

## Resumen

Marimba-quant-tensorrt es un paquete de artefactos de despliegue para el codificador de audio de Marimba (base `charcot-ai/marimba`), que a su vez contiene el codificador de audio del modelo Qwen/Qwen3-ASR-0.6B. Desarrollado por charcot-ai, no es un modelo nuevo con pesos entrenados, sino una colección de motores TensorRT, grafos ONNX y scripts de carga obtenidos mediante cuantización del codificador original.

El codificador se divide en dos partes encadenadas: `part_a`, que transforma un log-mel de `[B, 128, 800]` en los estados ocultos de las capas 9 y 12, y `part_b`, que proyecta la capa 12 hasta la capa 18, con estados de salida `[B, 104, 896]`. El repositorio incluye variantes en fp32, fp16 con tipado fuerte, fp16 con tipado débil, Torch-TensorRT y tres configuraciones INT8 con calibración.

Su relevancia radica en la ingeniería de despliegue: documenta el impacto exacto de cada esquema de precisión sobre las métricas de detección de fin de turno, cambio de hablante, conteo de hablantes y actividad de voz, además de proporcionar rendimiento medido en términos de ventanas por segundo sobre una NVIDIA L4. El repositorio ocupa 5,4 GB y se publica bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de tipo transformer (extraído de Qwen/Qwen3-ASR-0.6B), dividido en dos subgrafos `part_a` (capas 1-12) y `part_b` (capas 12-18) |
| Parametros totales | No disponible (solo codificador; el modelo base tiene 0,6 B en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; procesa ventanas de exactamente 8 segundos (128.000 muestras a 16 kHz) con lotes de 1 a 32 |
| Tipos de cuantizacion | fp32, fp16 (tipado fuerte y débil), Torch-TensorRT fp16, INT8 Q/DQ (tres variantes: completa, convoluciones solo y hasta capa 12) |
| Idiomas soportados | No disponible (el codificador es acústico; el modelo base ASR admite varios idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Motores TensorRT (`.engine`/`.plan`), grafos ONNX (fp32, fp16 e INT8 Q/DQ), programas Torch-TensorRT y script Python `marimba_trt.py` |

## Arquitectura y entrenamiento

Los artefactos no entrenan de cero: derivan del codificador de Qwen/Qwen3-ASR-0.6B (revisión `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`), que es un codificador de audio tipo transformer sobre características log-mel. El repositorio expone únicamente el codificador, no los módulos de lectura (readouts), la API de preguntas ni el protocolo de evaluación, que residen en la tarjeta de Marimba.

El proceso de conversión incluye compilación con TensorRT 10.12.0.36 y 10.16.1.11 en una NVIDIA L4, exportación a ONNX en fp32 y fp16, y cuantización INT8 mediante NVIDIA Model Optimizer 0.48.0 con calibración por entropía sobre 352 ventanas públicas de 8 segundos extraídas de Smart Turn v3.2 train, VoxConverse dev, AMI train y FLEURS train (inglés y español), fuera del conjunto de evaluación. La construcción de motores desde ONNX tarda aproximadamente un minuto en una L4.

## Capacidades

- Extracción de características de audio a partir de log-mel de `[B, 128, 800]`, devolviendo estados ocultos `[B, 104, 896]` en las capas 9, 12 y 18.
- Soporte para preguntas binarias y de conteo sobre el audio mediante las cabezas de lectura externas definidas en Marimba: detección de fin de turno, mismo hablante, cambio de hablante, número de hablantes y actividad de voz.
- Procesamiento por lotes de 1 a 32 ventanas de exactamente 8 segundos de audio mono a 16 kHz.
- Carga de motores precompilados para NVIDIA L4 con TensorRT 10.12.0.36 o 10.16.1.11, y compilación a demanda desde los grafos ONNX para otras GPU o versiones.
- Cálculo del front-end log-mel en GPU mediante PyTorch dentro de `marimba_trt.py` (no incluido en los motores).
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un codificador de características.

## Casos de uso

- Detección de fin de turno en sistemas de voz conversacional: la variante `trt-fp16-strong` mantiene un AUROC de 0,9308 (frente a 0,9310 de la referencia fp32) y procesa 599 ventanas por segundo a lote 16, lo que permite cerrar el turno con latencia de milisegundos en un pipeline de ASR en streaming.
- Diarización y segmentación por hablante: combinando las salidas de las capas 12 y 18 con las cabezas de Marimba se obtienen AUROC de 0,9927 para mismo hablante y 0,9557 para cambio de hablante, con una precisión de conteo de hablantes de 0,7851.
- Detección de actividad de voz (VAD) en telefonía o atención al cliente: todas las variantes excepto `trt-fp16` alcanzan un AUROC de 0,9968-0,9969, apto para filtrar silencios antes del reconocimiento.
- Despliegue de bajo consumo en GPUs de inferencia (L4, A10, T4 con compilación propia): la variante `trt-int8-conv` ocupa 373 MB y ofrece 633 ventanas/s con métricas prácticamente idénticas a fp32, útil en servidores multi-tenant.
- Investigación acústica reproducible: los grafos ONNX fp32 y fp16 permiten recompilar motores para cualquier GPU y verificar la fidelidad de la cuantización frente a la referencia PyTorch en CPU.
- Integración en pipelines de ASR propios: al ser Apache-2.0 y entregar estados ocultos estandarizados, se puede acoplar a cabezas de clasificación o lectura de preguntas personalizadas sin reentrenar el codificador.

## Benchmarks y rendimiento

Mediciones sobre una NVIDIA L4 con TensorRT 10.12.0.36. "Turn end", "Same speaker", "Speaker change" y "Speaker count" son AUROC para preguntas binarias y precisión para el conteo de hablantes. Las ventanas por segundo corresponden a las capas 1-12 con lote 16.

| Variante | Esquema | Tamano (MB) | Turn end | Same speaker | Speaker change | Speaker count | Decisiones cambiadas | Ventanas/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| fp32 referencia (PyTorch, CPU) | fp32 | - | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 | - |
| PyTorch bf16 (`marimba-audio`) | bf16 | - | - | - | - | - | - | 465 |
| `trt-fp16-strong` | fp16, tipado fuerte | 377 | 0,9308 | 0,9927 | 0,9557 | 0,7851 | 4 | 599 |
| `trt-fp16-strong-2p` | fp16, tipado fuerte, dos perfiles de lote | 489 | 0,9308 | 0,9927 | 0,9557 | 0,7851 | 4 | 610 |
| `torchtrt-fp16-strong` | fp16, tipado explícito (Torch-TensorRT) | 502 | 0,9311 | 0,9926 | 0,9557 | 0,7862 | 3 | 609 |
| `trt-int8-a` | INT8 Q/DQ hasta capa 12, fp16 por encima | 249 | 0,9294 | 0,9945 | 0,9559 | 0,7874 | 132 | 794 |
| `trt-int8-conv` | INT8 Q/DQ solo en convoluciones, fp16 en el resto | 373 | 0,9304 | 0,9927 | 0,9561 | 0,7885 | 49 | 633 |
| `trt-int8` | INT8 Q/DQ completo, fp16 donde no se cuantiza | 192 | 0,8151 | 0,9945 | 0,9559 | 0,7874 | 409 | 794 |
| `trt-fp16` | fp16 con tipado débil (elección de TensorRT) | 377 | 0,5029 | 0,6281 | 0,5431 | 0,2805 | 3.579 | 598 |
| `trt-fp32` | float de 32 bits | 743 | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 1 | 294 |

Además, el AUROC de actividad de voz es de 0,9968 o 0,9969 en todas las filas salvo `trt-fp16`. La variante `trt-fp16` compilada con TensorRT 10.12.0.36 diverge de la referencia; recompilada con 10.16.1.11 alcanza 0,9307 de AUROC en fin de turno con 5 decisiones cambiadas.

## Requisitos de hardware

- Los motores precompilados solo cargan en el modelo de GPU (NVIDIA L4) y la versión de TensorRT (10.12.0.36 o 10.16.1.11) con los que se construyeron.
- Para otras GPU es necesario recompilar desde los grafos ONNX; el proceso tarda aproximadamente un minuto en una L4.
- Tamaños de motor en disco: de 192 MB (`trt-int8`) a 743 MB (`trt-fp32`); las variantes fp16 rondan los 377-502 MB.
- No se proporcionan cifras de VRAM pico en la información disponible; puede estimarse un valor del orden de 1-2 GB para lotes de 1 a 32 ventanas más el front-end log-mel en PyTorch.
- Rendimiento medido únicamente en una NVIDIA L4: entre 294 ventanas/s (fp32) y 794 ventanas/s (variantes INT8 completas).
- Opciones de despliegue documentadas: TensorRT directamente vía Python con `marimba_trt.py`, o Torch-TensorRT 2.8.0. Entornos probados: `tensorrt-cu12` 10.12.0.36, `torch` 2.8.0+cu128 y CUDA 12.8.
- No se documenta compatibilidad con llama.cpp, Ollama o vLLM: es un codificador de audio, no un modelo de lenguaje generativo.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparaciones con otros codificadores de audio ni con variantes de cuantización de otros modelos. La única referencia interna es el propio Marimba y Qwen/Qwen3-ASR-0.6B, de los que este repositorio reutiliza el codificador.

## Limitaciones y advertencias

- `trt-fp16` compilado con TensorRT 10.12.0.36 produce estados ocultos divergentes de la referencia; no debe usarse. Recompilarlo con 10.16.1.11 corrige el problema.
- `trt-int8` degrada significativamente la detección de fin de turno (AUROC 0,8151 frente a 0,9310) porque esa tarea depende de la lectura de la capa 18; se recomienda usar `trt-int8-a` o `trt-int8-conv`.
- Las variantes INT8 parciales conservan los AUROC pero cambian más decisiones que fp16 (132 y 49 frente a 4).
- Los motores aceptan únicamente lotes de 1 a 32 ventanas de exactamente 8 segundos; no hay procesamiento de audio de duración variable sin segmentación previa.
- El front-end log-mel no está incluido en los motores y se calcula con PyTorch en GPU, por lo que se requiere una instalación de PyTorch compatible.
- La latencia y el rendimiento solo se han medido en una NVIDIA L4; los motores no son portables entre modelos de GPU ni entre versiones de TensorRT.
- No se dispone de información sobre sesgos, idiomas del codificador ni sobre el riesgo de alucinación, ya que el repositorio no implementa decodificación generativa.
- La licencia Apache-2.0 permite uso comercial; los pesos subyacentes provienen de Qwen/Qwen3-ASR-0.6B, también Apache-2.0, con las obligaciones de atribución que ello conlleva.

## Enlaces

- Repositorio del modelo: https://huggingface.co/charcot-ai/marimba-quant-tensorrt
- Modelo base de Marimba: https://huggingface.co/charcot-ai/marimba
- Evaluación y protocolo de encoders cuantizados: https://huggingface.co/charcot-ai/marimba#quantized-encoders
- Codificador original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Nota: no se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este repositorio.
