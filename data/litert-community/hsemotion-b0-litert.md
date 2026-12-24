# litert-community/HSEmotion-B0-LiteRT

## Resumen

HSEmotion-B0-LiteRT es la conversión a LiteRT (TFLite) de HSEmotion, un clasificador de expresiones faciales basado en EfficientNet-B0 y ajustado sobre AffectNet para reconocer 8 emociones (anger, contempt, disgust, fear, happiness, neutral, sadness, surprise). Lo publica la comunidad litert-community a partir de los pesos originales de av-savchenko/face-emotion-recognition (EmotiEffLib, licencia Apache-2.0), y su objetivo es ejecutar toda la red en el delegado GPU de LiteRT `CompiledModel` en dispositivos Android, sin retorno a CPU.

El modelo tiene 224×224 de entrada, un cabezal de 8 clases y un tamaño de 8 MB en fp16, lo que lo hace apto para inferencia en el borde. La conversión resuelve dos problemas técnicos concretos: el pickle antiguo de timm (se traslada el state dict a un `tf_efficientnet_b0` actual con `num_classes=8`) y el desbordamiento en fp16 de la reducción global del bloque SqueezeExcite, que se sustituye por una media jerárquica con `avg_pool2d` por ventanas iguales (≤ 49 elementos cada una).

Es relevante ahora porque demuestra una ruta reproducible para llevar modelos de visión pequeños a GPU y NPU Android con LiteRT: 342/342 nodos en el delegado GPU en un Pixel 8a, 2,56 ms p50 en WebGPU (Chromium 151, M4 Max) y 0,823 ms medianos en NPU Hexagon v81 de un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (`tf_efficientnet_b0`), entrada 224×224, cabezal de 8 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | fp16 (artefacto publicado); no se documentan otras precisiones |
| Idiomas soportados | no disponible (salida de etiquetas en ingles: anger, contempt, disgust, fear, happiness, neutral, sadness, surprise) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (`hsemotion_b0_fp16.tflite`), 8 MB; pesos originales PyTorch (`enet_b0_8_best_afew.pt`) |

## Arquitectura y entrenamiento

La red es una EfficientNet-B0 (`tf_efficientnet_b0`) con cabeza de clasificación de 8 clases, tomada de HSEmotion (EmotiEffLib) y ajustada sobre el conjunto AffectNet para las 8 emociones del benchmark. La entrada es `[1, 3, 224, 224]` en NCHW, RGB y normalizada con estadísticas de ImageNet, y debe ser una cara recortada estrechamente; la salida son logits `[1, 8]` en el orden anger, contempt, disgust, fear, happiness, neutral, sadness, surprise.

La conversión a LiteRT introduce dos cambios relevantes. Primero, los pesos originales venían en un pickle de una versión antigua de timm cuyo forward está roto con timm actual (falta `conv_s2d`); el state dict se carga en un `tf_efficientnet_b0` nuevo con `num_classes=8`, remapeando `classifier.0.*` a `classifier.*` (358/360 tensores coinciden por nombre y forma). Segundo, el bloque SqueezeExcite calcula `x.mean((2,3))` sobre el mapa de 112×112 del stem en una única reducción fp16 cuyo sumatorio parcial desborda 65504 y produce una salida completamente NaN en el delegado GPU; se sustituye por una media jerárquica con `avg_pool2d` sobre ventanas de igual tamaño (≤ 49 elementos), matemáticamente equivalente y segura en fp16. No se documentan datos de entrenamiento propios de esta conversión ni etapas de RLHF/DPO.

## Capacidades

- Clasificación de expresiones faciales en 8 clases a partir de una cara recortada.
- Inferencia completamente en GPU LiteRT (`CompiledModel`) o NPU Hexagon, sin retorno a CPU: 342/342 nodos en un único particionado en el Pixel 8a.
- Compatibilidad con el delegado OpenCL clásico de TFLite (`TfLiteGpuDelegateV2`), que también ejecuta los 342 nodos.
- Ejecución en navegador con LiteRT.js y WebGPU (2,56 ms p50 en Chromium 151 sobre M4 Max), con salida coincidente con CPU.
- Precisión numérica: top-1 en fp16 de dispositivo coincide con fp32 de escritorio (correlación de logits 0,99997); fp16 en CPU de escritorio vs PyTorch, correlación 1,0.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es un clasificador de imagen puro.

## Casos de uso

- Reconocimiento emocional en tiempo real en Android: el modelo corre en el delegado GPU de LiteRT a 1,67 ms medianos en Adreno, o 0,823 ms en Hexagon, combinado con `android.media.FaceDetector` para recortar la cara; apto para análisis de reacción de usuario en apps de videollamada o pruebas de UX.
- Detección de emociones en el navegador: con LiteRT.js y WebGPU se puede clasificar la cara del usuario en una webcam sin enviar vídeo al servidor, útil para estudios de usabilidad o demos interactivas.
- Analítica de audiencia en quioscos y señalización digital: los 8 MB fp16 y la latencia sub-milisegundo en NPU permiten procesar fotogramas de una cámara en un dispositivo empotrado sin conectividad.
- Sistemas de accesibilidad: estimación de estado emocional a partir de la expresión facial para adaptar la interfaz (por ejemplo, avisos o ritmo de notificaciones) en dispositivos de gama media.
- Validación de pipelines de captura facial: clasificar el sesgo emocional de un dataset de caras o filtrar imágenes antes de pasarlas a un modelo mayor, ejecutándolo en Raspberry Pi 5 (24,8 ms p50 con CPU/XNNPACK, 4 hilos).
- Investigación en visión en el borde: comparar rendimiento real entre GPU Adreno, NPU Hexagon y WebGPU manteniendo el mismo artefacto graceas a la compilación ahead-of-time con QAIRT o a la compilación en dispositivo en la primera carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (afecto, F1, exactitud sobre AffectNet) en la información proporcionada. Los datos de rendimiento medidos en dispositivo son:

| Plataforma | Runtime / backend | Grafo en GPU | Resultado |
|---|---|---|---|
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` (`LITERT_CL`) | 342 / 342 | ejecuta |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` (`TfLiteGpuDelegateV2`, OpenCL) | 342 / 342 | ejecuta |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` CPU (XNNPACK, 4 hilos) | — | XNNPACK rechaza el grafo (fallo en `DEPTHWISE_CONV_2D`) |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | — | 24,8 ms p50 |
| Navegador, Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | — | 2,56 ms p50; salida coincide con CPU |
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81, Android 16) | LiteRT `CompiledModel` 2.2.0, NPU | — | 0,823 ms mediana / 0,803 ms mínimo; carga 108 ms |
| Galaxy S26 | LiteRT `CompiledModel` 2.2.0, GPU Adreno | — | 1,67 ms mediana / 1,52 ms mínimo; carga 634 ms |

Medidas de la NPU: 5 ejecuciones de calentamiento y N=50, con estado térmico `NONE` y headroom 0,69-0,70 (umbral de throttling en 1,0). Los artefactos de la NPU se compilaron ahead-of-time para SM8850 con QAIRT 2.47.0; las filas de GPU usaron los ficheros publicados tal cual. La NPU es 2,02 veces más rápida que la GPU y carga 5,86 veces más rápido.

## Requisitos de hardware

- Espacio en disco y memoria: 8 MB de artefacto fp16; no se publican cifras de RAM/VRAM.
- Android: Pixel 8a con Tensor G3 (GPU) y Galaxy S26 con Snapdragon 8 Elite Gen 5 (GPU Adreno y NPU Hexagon v81).
- Navegador: Chromium 151 sobre M4 Max con WebGPU.
- Placa única: Raspberry Pi 5 con LiteRT 2.2.0.dev20260804 y CPU/XNNPACK a 4 hilos.
- No hay datos de CUDA ni de GPU de escritorio; el modelo está orientado a delegados LiteRT (GPU, NPU) y a XNNPACK.
- Opciones de despliegue: Android mediante LiteRT `CompiledModel` con `Accelerator.GPU`, delegado OpenCL de TFLite (`TfLiteGpuDelegateV2`), NPU Hexagon con librerías de runtime (receta de NPU documentada), Python con `ai_edge_litert.compiled_model.CompiledModel` y LiteRT.js sobre WebGPU.
- Latencia: 1,67 ms (GPU Adreno), 0,823 ms (NPU Hexagon), 2,56 ms (WebGPU), 24,8 ms (Raspberry Pi 5 CPU). No se publica throughput agregado.
- Requisito funcional: el modelo espera una cara ya recortada, por lo que hay que añadir un detector facial externo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (mismo tamaño o misma tarea) en la información disponible. Como referencia dentro del propio artefacto, la única comparación documentada es entre backends (NPU Hexagon v81 frente a GPU Adreno, 0,823 ms frente a 1,67 ms) y frente al path CPU/XNNPACK, que rechaza el grafo fp16.

## Limitaciones y advertencias

- Requiere una cara recortada y normalizada con estadísticas de ImageNet; sin ese preprocesado los logits no son fiables.
- No se publican métricas de exactitud ni de sesgo; el rendimiento real sobre AffectNet u otros conjuntos no está verificado en esta información.
- El conjunto AffectNet está sesgado hacia ciertas demografías y expresiones; no se documenta ningún análisis de equidad ni de cobertura por género, edad o tono de piel.
- XNNPACK rechaza los grafos fp16 (error en `DEPTHWISE_CONV_2D`), por lo que no hay ruta CPU viable en Android con ese delegado; desactivarlo recurre a kernels de referencia más lentos.
- El bloque SqueezeExcite original en fp16 produce NaN en el delegado GPU; cualquier reexportación debe mantener la media jerárquica o usar otra precisión.
- La ejecución en NPU requiere artefactos compilados para el SoC (QAIRT 2.47.0 para SM8850) o la compilación en dispositivo en la primera carga, con las librerías de runtime correspondientes.
- Los pesos originales de timm no se pueden cargar directamente con versiones actuales de la librería; hay que remapear el state dict.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene revisar las condiciones del dataset AffectNet si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/HSEmotion-B0-LiteRT
- Repositorio HSEmotion / EmotiEffLib (av-savchenko): https://github.com/av-savchenko/face-emotion-recognition
- Registro de medidas edge-compat (HSEmotion-B0): https://github.com/john-rocky/edge-compat/blob/main/cards/hsemotion-b0/CARD.md
- Receta de NPU Android (hf-to-litertlm): https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Herramienta de medición LiteRT/TFLite `benchmark_model`: https://ai.google.dev/edge/litert/models/measurement
