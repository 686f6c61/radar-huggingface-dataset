# litert-community/YuNet-Face-LiteRT

## Resumen

YuNet-Face-LiteRT es la conversión a LiteRT (formato `.tflite`) del detector de caras YuNet originalmente publicado en el repositorio ShiqiYu/libfacedetection. Lo mantiene la comunidad `litert-community` y está pensado para ejecución íntegra en dispositivo (*on-device*), con especial atención al acelerador GPU de `CompiledModel` (ML Drift) en Android. El modelo detecta caras y cinco puntos de referencia faciales (dos ojos, nariz, dos comisuras de la boca), lo que resuelve la necesidad de detección facial en tiempo real sin depender de la nube.

Su relevancia radica en el tamaño: 0,076 millones de parámetros y 0,3 MB en fp16, con los 146 nodos del grafo alojados completamente en GPU. Las mediciones publicadas por el autor van de 1,85 ms p50 en NPU Hexagon de un Galaxy S26 a 33,7 ms p50 en CPU con hilos XNNPACK sobre una Raspberry Pi 5, lo que lo sitúa como candidato claro para pipelines de visión en móvil, navegador y dispositivos embebidos.

Es un modelo puramente de visión: no es un modelo de lenguaje, no tiene ventana de contexto ni capacidades multilingües en el sentido habitual. La "longitud de contexto" en esta ficha se refiere a la resolución de entrada fija de 640×640 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pura con bloques `ConvDPUnit` (convolución depthwise-separable), cuello con `nearest-upsample` (`F.interpolate(mode="nearest")`) y `MaxPool2d` sin padding; sin anchor boxes (anchor-free) |
| Parametros totales | 0,076 M (76.000 parámetros aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 640×640 píxeles (NCHW, 3 canales) |
| Tipos de cuantizacion | fp16 (pesos de 0,3 MB); no se documentan otras variantes |
| Idiomas soportados | no disponible (modelo de visión, independiente de idioma) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `.tflite` (LiteRT), 12 salidas en orden fijo: cls ×3, obj ×3, bbox ×3, kps ×3 |

## Arquitectura y entrenamiento

El modelo hereda de `ShiqiYu/libfacedetection` y la model card lo etiqueta como `base_model_relation: quantized`, es decir, una conversión/quantización del modelo base. La red es una CNN compacta sin mecanismos de atención: bloques `ConvDPUnit` con convoluciones separables en profundidad, un cuello que hace *upsampling* por vecino más cercano en lugar de convoluciones transpuestas, y un `MaxPool2d` sin padding para evitar operadores `PADV2` en el grafo LiteRT. La cabeza de detección está integrada en tres escalas (strides 8, 16 y 32) y expone directamente las permutaciones, *reshapes* y sigmoides ya "horneadas", de modo que el modelo devuelve 12 tensores listos para decodificar en host.

La conversión se hizo con `litert-torch` sin reescritura manual, con correlación tflite-vs-torch de 1,0 y correlación dispositivo-vs-PyTorch de 0,9999 en las 12 salidas sobre un Pixel 8a (Tensor G3). No se documenta el esquema de entrenamiento (número de tokens, composición del dataset, RLHF o DPO) porque no aplica al paradigma de detección: no se dispone de esa información en la model card. El preprocesado exige *letterbox* a 640×640, canales BGR y valores 0-255 sin normalización.

## Capacidades

- Detección de caras en imagen con caja delimitadora y puntuación de confianza por rostro.
- Predicción de 5 puntos de referencia faciales (landmarks) por cara: ojos izquierdo y derecho, punta de la nariz y dos comisuras de la boca.
- Inferencia anchor-free con decodificación en host (`score = cls · obj`, `box = centro + exp(wh) · stride`, landmarks `kps · s + prior`) y NMS codicioso con IoU 0,45.
- Ejecución totalmente en GPU mediante `CompiledModel` con acelerador `LITERT_CL` (146/146 nodos en GPU) y también sobre el delegado clásico `TfLiteGpuDelegateV2` (146/146 nodos).
- Aceleración alternativa en NPU Hexagon v81 con JIT en dispositivo (1,79× más rápida que la GPU y 5,75× más rápida en carga).
- Ejecución en navegador vía LiteRT.js 2.5.3 con WebGPU (medida sobre Chromium 151 en M4 Max, 6,53 ms p50, salida coincidente con CPU).
- No soporta *tool calling*, razonamiento multi-paso, generación de texto, visión generalista ni capacidades de agente: es un detector de caras puro.

## Casos de uso

- Desbloqueo y verificación de identidad en móvil Android: el modelo carga en 100 ms en NPU Hexagon e infiere en 1,85 ms p50, por lo que encaja en el flujo de desbloqueo facial sin percepciones de latencia y con una huella de 0,3 MB en la APK.
- Detección en tiempo real en cámara de videollamada o streaming: con 3,31 ms p50 en GPU de un Galaxy S26 y 33,7 ms en Raspberry Pi 5, permite procesar fotogramas a 30 fps en móvil y en placas embebidas con margen.
- *Preprocessing* para pipelines de reconocimiento facial: las cajas y los 5 landmarks (ojos, nariz, boca) sirven para alinear y recortar caras antes de pasarlas a un modelo de *embedding* de identidad.
- Redacción de rostros en aplicaciones de privacidad y edición de vídeo: el NMS con IoU 0,45 y la puntuación `cls · obj` permiten filtrar candidatos con umbral ajustable (el ejemplo de la ficha usa > 0,6) para difuminar caras en un flujo web con LiteRT.js y WebGPU.
- Aplicaciones web sin backend: el modelo corre en Chromium con WebGPU a 6,53 ms p50, de forma que un editor de fotos o un *upload* con detección de caras puede procesarse en la máquina del usuario sin subir imágenes a un servidor.
- Robótica e interacción gestual con Raspberry Pi 5: 33,7 ms p50 en CPU con XNNPACK a 4 hilos sobre una placa de 4 GB permite seguimiento de presencia y dirección de la mirada usando los landmarks de ojos y nariz.
- Automatización de fotografía y composición: detección de caras y puntos clave en el visor para encuadre asistido y recortes centrados antes del servicio de revelado o publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, puesto que es un modelo de detección y no de lenguaje. Sí hay mediciones de latencia y correlación publicadas por el autor:

| Plataforma | Runtime y backend | Resultado |
|---|---|---|
| Galaxy S26 (Snapdragon) | LiteRT 2.2.0 · NPU (QNN/HTP, Hexagon v81, JIT en dispositivo) | 1,85 ms p50 de inferencia; 100 ms de carga |
| Galaxy S26 (Snapdragon) | LiteRT 2.2.0 · GPU (ML Drift, Adreno) | 3,31 ms p50 (mín. 2,20 ms); 577 ms de carga |
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` (`LITERT_CL`) | 146/146 nodos en GPU; ejecuta |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` (`TfLiteGpuDelegateV2`, OpenCL) | 146/146 nodos en GPU; ejecuta (más lento que `LITERT_CL`) |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` CPU (XNNPACK, 4 hilos) | XNNPACK rechaza el grafo (`failed to delegate DEPTHWISE_CONV_2D`) |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | 33,7 ms p50 |
| M4 Max, Chromium 151 | LiteRT.js 2.5.3 · WebGPU | 6,53 ms p50; salida coincidente con CPU |
| Pixel 8a (verificación de precisión) | Dispositivo frente a PyTorch | Correlación 0,9999 en las 12 salidas |

## Requisitos de hardware

- Huella de memoria: 0,3 MB de pesos en fp16, por lo que el modelo cabe holgadamente en cualquier dispositivo; el consumo dominante es el búfer de entrada 1×3×640×640 en float32 (unos 4,9 MB).
- Móviles Android: Galaxy S26 con NPU Hexagon v81 (100 ms de carga, 1,85 ms de inferencia) o GPU Adreno vía ML Drift (577 ms de carga, 3,31 ms de inferencia); Pixel 8a con Tensor G3 verificado a 146/146 nodos en GPU.
- Placas embebidas: Raspberry Pi 5 con 4 hilos XNNPACK a 33,7 ms p50; no se documentan mediciones en Jetson ni en otras SBC.
- Navegador: CPU con GPU integrada o dedicada compatible con WebGPU; medido sobre M4 Max con 6,53 ms p50 en Chromium 151.
- Consumer GPU de sobremesa: no se aportan mediciones, pero el tamaño del grafo (146 nodos) y la ausencia de memoria de activaciones relevante indican que cualquier GPU con soporte de LiteRT o de un runtime compatible puede ejecutarlo; no hay número publicado.
- Opciones de despliegue: LiteRT (`CompiledModel` en Android, API de Python `ai_edge_litert.interpreter`), TFLite `benchmark_model` con `TfLiteGpuDelegateV2` o XNNPACK, LiteRT.js con WebGPU, y NNPACK/Hexagon vía QNN para NPU Snapdragon.
- Throughput: no se publica un valor de imágenes por segundo; las latencias p50 permiten estimar en torno a 540 fps en NPU y 300 fps en GPU de Galaxy S26, pero es una proyección, no una medición del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Plataformas documentadas |
|---|---|---|---|---|
| YuNet-Face-LiteRT | 0,076 M (0,3 MB fp16) | 640×640 fija | BSD-3-Clause | Android (LiteRT GPU/NPU, TFLite), Raspberry Pi 5, navegador WebGPU |
| YuNet original (ShiqiYu/libfacedetection) | mismo orden (0,076 M) | resolución configurable en C++ | MIT (`libfacedetection`) | C++ nativo en CPU |
| BlazeFace (propuesta de detección en TensorFlow Lite) | no disponible en la información suministrada | no disponible | no disponible | no disponible |
| RetinaFace (variante móvil) | no disponible en la información suministrada | no disponible | no disponible | no disponible |

La comparación cuantitativa con BlazeFace o RetinaFace móvil requiere datos de precisión (por ejemplo mAP en WIDER FACE) que no constan en la información disponible.

## Limitaciones y advertencias

- El modelo solo detecta caras: no clasifica identidad, no reconoce emociones ni atributos, y los 5 landmarks no incluyen contorno facial completo.
- Entrada fija de 640×640 BGR 0-255 sin normalización: cualquier preprocesado distinto (RGB, normalización a [0,1], redimensionado sin *letterbox*) degrada la precisión.
- XNNPACK rechaza estos grafos en fp16 (`failed to delegate DEPTHWISE_CONV_2D`) en Pixel 8a, de modo que no hay ruta CPU acelerada por delegado en Android para esta variante.
- Sesgos heredados del dataset de entrenamiento del modelo base, no documentados en la model card: la detección puede ser más débil en caras muy pequeñas, giros extremos, oclusiones severas o condiciones de iluminación pobres.
- Riesgo de falsos positivos y negativos en escenas con muchas caras o con pareidolia; el umbral de puntuación (0,6 en el ejemplo) y el NMS IoU (0,45) se deben calibrar por aplicación.
- Licencia BSD-3-Clause: permisiva, permite uso comercial, pero exige conservar aviso de copyright, lista de condiciones y exención de garantía, y prohíbe endosar el nombre de los autores sin permiso.
- El modelo base `ShiqiYu/libfacedetection` figura con su propia licencia MIT; conviene revisar la cadena de atribución al redistribuir la conversión.
- No hay documentación de comprobaciones de tipo en compiladores de NPU distintos de Hexagon v81 ni de despliegues en iOS; las mediciones de NPU son específicas del Galaxy S26.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/YuNet-Face-LiteRT
- Repositorio del modelo base (libfacedetection): https://github.com/ShiqiYu/libfacedetection
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/yunet-face/CARD.md
- Documentación de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
