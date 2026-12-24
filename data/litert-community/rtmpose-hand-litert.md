# litert-community/RTMPose-Hand-LiteRT

## Resumen

RTMPose-Hand-LiteRT es una conversión a LiteRT del modelo RTMPose-Hand de MMPose (OpenMMLab), especializado en estimación de pose de mano con 21 keypoints sobre una única mano centrada en la imagen. Lo publica la comunidad litert-community como artefacto TFLite/LiteRT listo para ejecución on-device en Android, navegador y dispositivos embebidos, con soporte de aceleración GPU (ML Drift) y NPU (Hexagon/QNN).

El modelo parte de la arquitectura RTMPose (backbone CSPNeXt con cabeza RTMCC/SimCC), cuantizada en fp16 y transformada con litert-torch para eliminar operadores problemáticos y mantener una correlación de 0.999 frente a PyTorch. Su relevancia radica en que ofrece inferencia de keypoints de mano en milisegundos (1.25 ms en NPU de gama alta, 5.71 ms en GPU) con un fichero de 28 MB, lo que lo hace viable para aplicaciones en tiempo real en móvil sin depender de la nube.

No es un modelo de lenguaje: no genera texto ni razonamiento. Es un modelo de visión por computador de propósito específico, empaquetado con receta de conversión reproducible y mediciones de latencia verificadas en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose (CSPNeXt backbone + cabeza RTMCC/SimCC) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Entrada | imagen 1x3x256x256 NCHW, normalización ImageNet 0-255 |
| Salida | simcc_x [1,21,512] y simcc_y [1,21,512]; keypoint = argmax / 2 |
| Tipos de cuantizacion | fp16 |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (.tflite) |
| Tamano del fichero | 28 MB (fp16) |
| Tarea | keypoint-detection (21 keypoints de mano) |
| Runtime | LiteRT 2.2.0 / TFLite, LiteRT.js 2.5.3 |
| Aceleradores | GPU (ML Drift / OpenCL), NPU Hexagon/QNN, CPU (XNNPACK limitado) |
| Modelo base | open-mmlab/mmpose (relación: cuantizado) |

## Arquitectura y entrenamiento

La arquitectura corresponde a RTMPose en su variante para mano, con backbone CSPNeXt y cabeza RTMCC/SimCC que predice distribuciones 1D (simcc_x y simcc_y) de 512 bins por eje para cada uno de los 21 keypoints. El pipeline es top-down: se asume una mano centrada en la imagen, se recorta a cuadrado, se redimensiona a 256x256 y se aplica normalización ImageNet (media [123.675, 116.28, 103.53], desviación [58.395, 57.12, 57.375]) en formato NCHW (RGB, 0-255).

La conversión a LiteRT se realizó con litert-torch aplicando dos transformaciones para evitar operadores no soportados: ScaleNorm (RMS) sustituido por SafeRMSNorm para evitar desbordamientos en fp16 (escalando la activación por S=64 antes del cuadrado), y el producto BMM de la GAU act@act reemplazado por multiplicación broadcast y suma reducida. El resultado es un grafo sin operadores prohibidos, con todos los tensores en 4D o menos, correlación tflite-vs-torch de 1.0 y correlación dispositivo-vs-torch de 0.999 (21/21 keypoints). No se detallan datos de entrenamiento (tokens, diseño del dataset ni procesos de RLHF/DPO), ya que el modelo es una conversión del original de MMPose y no se ha reentrenado.

## Capacidades

- Estimación de pose de mano con 21 keypoints estándar (muñeca y 4 articulaciones por cada uno de los 5 dedos) para una mano centrada.
- Salida directa de coordenadas en píxeles sobre la imagen de entrada 256x256 mediante argumento máximo de las distribuciones SimCC (dividiendo por split=2).
- Ejecución completamente en GPU (333/333 nodos en GPU con ML Drift) en Android, y aceleración por NPU Hexagon v81 con compilación JIT en dispositivo.
- Ejecución en navegador vía LiteRT.js con WebGPU, con resultados coincidentes con CPU.
- Ejecución en CPU (Raspberry Pi 5) aunque XNNPACK rechaza los grafos fp16, por lo que el rendimiento CPU es limitado.
- Modelo de un solo propósito: no dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Seguimiento de gestos en tiempo real en móvil: con 5.71 ms en GPU y 1.25 ms en NPU, el modelo permite procesar vídeo a 30-60 fps en dispositivos de gama alta para reconocimiento de gestos o control por mano.
- Captura de movimiento de manos en aplicaciones de realidad aumentada: la predicción de 21 keypoints en 256x256 proporciona esqueletos de mano listos para renderizado de overlays o avatares sobre la cámara.
- Interacción natural en aplicaciones de accesibilidad: el modelo puede alimentar interfaces que interpreten señas o movimientos de mano para usuarios con discapacidades motoras o auditivas en dispositivos Android sin conexión.
- Autenticación o verificación de gestos: combinado con una lógica de comparación de poses, puede usarse para detección de gestos específicos (por ejemplo, "OK", puño, palma abierta) en控制 de acceso en entornos sin red.
- Telemedicina y rehabilitación: seguimiento de la movilidad de dedos y muñeca en sesiones de fisioterapia mediante la grabación de poses y el cálculo de rangos articulares, procesado on-device para preservar la privacidad.
- Monitorización de manipulación de objetos: en robótica o automatización industrial ligera, el modelo puede detectar alineación de dedos con herramientas o piezas en una cámara de bajo coste (Raspberry Pi 5) si la latencia de ~58 ms es aceptable.
- Extracción de keypoints para pipelines de visión más complejos: como paso top-down dentro de un sistema mayor de reconocimiento de acciones, donde el modelo aporta la etapa de estimación de pose con un footprint de 28 MB.

## Benchmarks y rendimiento

| Hardware / Runtime | Backend | Latencia p50 | Carga | Observaciones |
|---|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81), LiteRT 2.2.0 | NPU (QNN/HTP) | 1.25 ms | 117 ms (cacheada; compilación JIT inicial 1.0 s) | N=50, 5 warm-up, sin throttling (headroom 0.78-0.79) |
| Galaxy S26 (Adreno), LiteRT 2.2.0 | GPU | 5.71 ms | 1420 ms | Medición del 2026-08-26 |
| Pixel 8a (Tensor G3), LiteRT CompiledModel (LITERT_CL) | GPU | runs (333/333 nodos) | no disponible | sin número de latencia publicado |
| Pixel 8a, TFLite benchmark_model (TfLiteGpuDelegateV2) | GPU (OpenCL) | runs (333/333 nodos) | no disponible | delegado más lento que LITERT_CL |
| Raspberry Pi 5 (8 GB), LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 58.1 ms | no disponible | Medición del 2026-08-31 |
| Chromium 151 sobre M4 Max, LiteRT.js 2.5.3 | WebGPU | 6.17 ms | no disponible | Salida coincide con CPU; medición del 2026-08-11 |
| Pixel 8a, XNNPACK | CPU | no utilizable | — | XNNPACK rechaza el grafo (failed to delegate DEPTHWISE_CONV_2D) |

Precisión: correlación dispositivo-vs-PyTorch de 0.999 con 21/21 keypoints; correlación tflite-vs-torch de 1.0. El NPU resulta 4.56x más rápido que la GPU en inferencia y 12.18x más rápido en carga.

## Requisitos de hardware

- Inferencia GPU en Android: 333/333 nodos ejecutados en GPU con LiteRT CompiledModel (ML Drift), fichero de 28 MB; verificado en Pixel 8a (Tensor G3).
- Inferencia NPU: requiere Hexagon v81 (por ejemplo Snapdragon 8 Elite Gen 5). Compilación JIT en dispositivo la primera vez (1.0 s) y carga cacheada posterior de 117 ms.
- Inferencia en CPU: Raspberry Pi 5 con 8 GB y sistema de 64 bits, ~58.1 ms p50 usando XNNPACK con 4 hilos. En Android XNNPACK no es viable porque rechaza el grafo fp16.
- Navegador: WebGPU en Chromium 151 sobre Apple M4 Max con LiteRT.js 2.5.3, ~6.17 ms.
- Despliegue: LiteRT CompiledModel (Kotlin/Java en Android), TFLite benchmark_model, LiteRT.js (navegador), ai_edge_litert.interpreter (Python para verificación en escritorio).
- Memoria: no se publica VRAM/RAM exacta; el fichero fp16 ocupa 28 MB y la imagen de entrada es 1x3x256x256, lo que implica un footprint muy reducido apto para dispositivos móviles y embebidos.
- No se publican cifras de throughput más allá de las latencias p50 anteriores.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | 21 keypoints | Licencia | Ejecución on-device | Rendimiento publicado |
|---|---|---|---|---|---|---|
| RTMPose-Hand-LiteRT (este) | Keypoint hand pose | TFLite/LiteRT fp16 | Sí | Apache 2.0 | Android GPU/NPU, WebGPU, RPi 5 | 1.25 ms NPU / 5.71 ms GPU / 58.1 ms RPi CPU |
| RTMPose-Hand (open-mmlab/mmpose) | Keypoint hand pose | PyTorch | Sí | Apache 2.0 | No nativo on-device | no disponible en la información |
| MediaPipe Hands | Keypoint hand pose | TFLite (propio) | Sí | Apache 2.0 | Android, iOS, escritorio | no disponible en la información |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible; los datos de rendimiento son mediciones propias del autor en hardware concreto.

## Limitaciones y advertencias

- Asume una única mano centrada en la imagen (pipeline top-down); no detecta ni rastrea múltiples manos ni realiza detección previa.
- La precisión depende de un recorte correcto a cuadrado y redimensionado a 256x256; el preprocesado debe replicarse exactamente (media y desviación ImageNet, NCHW, RGB 0-255).
- XNNPACK rechaza el grafo en fp16 en Android, por lo que la inferencia en CPU en dispositivos Android no está soportada de forma práctica; las opciones viables son GPU o NPU.
- Las mediciones de latencia corresponden a hardware específico (Galaxy S26, Pixel 8a, Raspberry Pi 5, M4 Max) y no son extrapolables a otros dispositivos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias y condiciones de los modelos base (open-mmlab/mmpose) y de los datasets empleados en el entrenamiento original.
- Al ser una conversión cuantizada a fp16, cualquier divergencia numérica frente al modelo original debe tenerse en cuenta en pipelines sensibles a precisión (la correlación reportada es 0.999).
- No dispone de capacidades de lenguaje, tool calling ni razonamiento; no debe utilizarse para tareas fuera de la estimación de pose de mano.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/RTMPose-Hand-LiteRT
- Repositorio RTMPose en MMPose: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Tarjeta de resultados edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/rtmpose-hand/CARD.md
- Guía NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guía GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta de medición TFLite benchmark_model: https://ai.google.dev/edge/litert/models/measurement
- Repositorio de conversión: https://github.com/john-rocky/hf-to-litertlm
