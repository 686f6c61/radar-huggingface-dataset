# litert-community/Silent-Face-Anti-Spoofing-LiteRT

## Resumen

Silent-Face Anti-Spoofing (MiniFASNetV2) es un modelo de detección de vida facial (face liveness) y anti-suplantación (anti-spoofing) empaquetado en formato LiteRT/TFLite por la comunidad litert-community. Su función es distinguir un rostro real capturado en directo por la cámara de un ataque de presentación: una foto impresa, una pantalla reproducida o un replay mostrado al sensor. Es el componente antifraude típico de sistemas de login facial y verificación de identidad electrónica (e-KYC).

El modelo es una CNN pura de tipo MiniFASNetV2 con convoluciones separables en profundidad, extremadamente compacta (1,85 MB) y pensada para ejecución íntegra en el delegado GPU de LiteRT en el dispositivo, sin fallback a CPU. Los pesos proceden del repositorio original de minivision-ai (variante `2.7_80x80_MiniFASNetV2`), con licencia Apache-2.0, y esta versión añade la conversión y validación para LiteRT con soporte de GPU y NPU Hexagon.

Su relevancia actual radica en que permite incorporar verificación de vida facial en aplicaciones Android de producción con latencias por debajo del milisegundo en hardware reciente y sin dependencia de la nube, lo que reduce coste, latencia y exposición de datos biométricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MiniFASNetV2 (CNN con convoluciones separables en profundidad) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen) |
| Tipos de cuantización | float32 (el archivo publicado no requiere int8 para NPU) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (LiteRT) |
| Entrada | `[1, 3, 80, 80]` NCHW, BGR, valores 0-255 sin normalizar |
| Salida | `[1, 3]` softmax (clase 1 = vivo; clases 0 y 2 = spoof) |
| Tamaño del modelo | 1,85 MB |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo es una red convolucional pura MiniFASNetV2 con convoluciones separables en profundidad, diseñada específicamente para la detección de ataques de presentación facial. Al ser una CNN pura, es totalmente compatible con aceleración GPU: la model card reporta 168 de 168 nodos en el delegado GPU, una sola partición y correlación 1.0 frente a PyTorch en CPU. Las activaciones PReLU se rebajan a operaciones relu compatibles con GPU sin necesidad de parches.

Los pesos originales provienen del proyecto Silent-Face-Anti-Spoofing de minivision-ai. El repositorio original combina dos modelos MiniFASNet (recortes a escala 2,7 y 4,0) junto con un detector de rostros; esta versión LiteRT incluye únicamente el modelo primario `MiniFASNetV2` (escala 2,7). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Clasificación binaria efectiva de vida facial: distingue rostro real (clase 1) de ataque de presentación (clases 0 y 2).
- Detección de ataques por foto impresa y por pantalla reproducida (replay).
- Inferencia totalmente en GPU mediante el delegado `CompiledModel` de LiteRT, sin fallback a CPU.
- Ejecución en NPU Hexagon de Qualcomm tal como se publica, con compilación en el dispositivo y caché del artefacto resultante.
- Ejecución en navegador mediante LiteRT.js con WebGPU.
- Entrada optimizada para recortes de rostro generados al estilo `CropImage` de Minivision (2,7× la caja facial alrededor de su centro).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen especializado.

## Casos de uso

- Login facial en aplicaciones Android: el modelo se ejecuta tras el detector de rostros y antes de la comparación biométrica, rechazando fotos o pantallas para evitar suplantaciones con latencias de ~5 ms por fotograma en un Pixel 8a.
- Verificación de identidad electrónica (e-KYC): integrado en el flujo de captura del documento y selfie, actúa como barrera antifraude que valida que el rostro presentado es una persona real ante la cámara.
- Control de acceso físico: en terminales de entrada con cámara, el modelo filtra intentos de acceso con imágenes impresas o vídeos reproducidos antes de autorizar.
- Autenticación en dispositivos de borde sin conectividad: al ocupar 1,85 MB y ejecutarse en NPU/GPU local, es viable en hardware embebido como Raspberry Pi 5 (2,13 ms p50 en CPU con XNNPACK) o en navegadores con WebGPU (1,39 ms p50).
- Prevención de fraude en banca digital: como paso previo a operaciones sensibles, verifica la presencia de una persona real durante la captura biométrica en la app móvil.
- Filtrado en pipelines de vídeo en tiempo real: su coste de inferencia sub-milisegundo en NPU (0,64 ms en Snapdragon 8 Elite Gen 5) permite procesar cada fotograma de un flujo de cámara sin degradar la experiencia.
- Módulo de evaluación en investigación sobre ataques de presentación: sirve como baseline ligero y reproducible para comparar detectores de liveness en dispositivos de borde.

## Benchmarks y rendimiento

Datos de latencia publicados en la model card:

| Plataforma | Runtime / backend | Grafo en GPU | Latencia |
|---|---|---|---|
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` (LITERT_CL), GPU | 168 / 168 | ~5 ms |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` (TfLiteGpuDelegateV2, OpenCL) | 168 / 168 | 5,1 ms |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model`, CPU (XNNPACK, 4 hilos) | — | 7,9 ms |
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT `CompiledModel`, NPU (primera ejecución) | — | 0,61 ms (mediana/mínimo) |
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT `CompiledModel`, NPU (en caché) | — | 0,64 ms / 0,61 ms |
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Adreno) | LiteRT `CompiledModel`, GPU | — | 0,74 ms / 0,67 ms |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | — | 2,13 ms p50 |
| Navegador (Chromium 151, M4 Max) | LiteRT.js 2.5.3, WebGPU | — | 1,39 ms p50 |

Tiempos de carga en Galaxy S26: NPU primera ejecución 514 ms, NPU en caché 98 ms, GPU 581 ms. No se han publicado resultados de benchmarks de precisión (accuracy, APCER, BPCER) en la información disponible.

## Requisitos de hardware

- VRAM/modelo en memoria: 1,85 MB de pesos; el consumo de memoria es despreciable frente a cualquier modelo de lenguaje.
- GPU recomendadas: cualquier GPU móvil compatible con LiteRT (Adreno en Snapdragon, Mali en Exynos/Tensor) mediante el delegado `CompiledModel`.
- NPU: Qualcomm Hexagon v81 (Snapdragon 8 Elite Gen 5) soportada tal cual; requiere las librerías `libLiteRtDispatch_Qualcomm.so`, `libLiteRtCompilerPlugin_Qualcomm.so` (de `litert_npu_runtime_libraries_jit.zip`, release de google-ai-edge/LiteRT) y `libQnnHtp.so`, `libQnnSystem.so`, `libQnnHtpV81Stub.so` del SDK de Qualcomm, colocadas en `jniLibs/arm64-v8a/`.
- Cabe en cualquier GPU de consumo: no requiere A100, H100 ni RTX 4090; el despliegue objetivo es móvil, embebido y navegador.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android), `ai-edge-litert` Interpreter (Python), TFLite `benchmark_model`, LiteRT.js con WebGPU en navegador.
- Throughput estimado: a ~0,64 ms por inferencia en NPU, el modelo puede procesar más de 1.500 fotogramas por segundo en teoría; en la práctica el límite lo marca la captura de cámara y el detector de rostros previo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Silent-Face-Anti-Spoofing-LiteRT (este) | MiniFASNetV2 CNN | 1,85 MB | no aplica | Apache-2.0 | Hugging Face, TFLite/LiteRT |
| Silent-Face-Anti-Spoofing (original, minivision-ai) | Ensemble de dos MiniFASNet + detector | no disponible | no aplica | Apache-2.0 | GitHub |
| Modelos de liveness facial comerciales (p. ej. SDK de verificación) | no disponible | no disponible | no aplica | propietaria | SDK comercial |

La comparación con alternativas de código abierto específicas de detección de ataques de presentación no está disponible en la información proporcionada. La diferencia principal frente al repositorio original es que esta versión incluye solo el modelo primario (escala 2,7) y no el ensemble completo con el segundo modelo.

## Limitaciones y advertencias

- No incluye el segundo modelo del ensemble original (escala 4,0); para máxima precisión la model card recomienda alimentar un recorte de rostro detectado y, opcionalmente, combinar con el segundo modelo.
- La entrada debe respetar exactamente el formato esperado: `[1, 3, 80, 80]` NCHW, BGR, valores 0-255 sin dividir por 255, con recorte al estilo `CropImage` (2,7× la caja facial alrededor del centro, con reducción de escala si excede la imagen y desplazamiento hacia dentro si cruza un borde).
- Es un clasificador de imagen, no un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- No se han publicado métricas de precisión (tasa de aceptación de impostores, tasa de rechazo de usuarios legítimos) en la información disponible, por lo que no puede evaluarse su robustez frente a ataques sofisticados (máscaras 3D, deepfakes) sin pruebas propias.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de minivision-ai y de las librerías de Qualcomm necesarias para NPU, que no se distribuyen en este repositorio.
- El rendimiento en NPU depende de la versión de LiteRT y del dispositivo; la primera ejecución paga una compilación en el dispositivo (514 ms) y las posteriores cargan desde caché (98 ms).
- Los tiempos medidos corresponden a hardware concreto (Pixel 8a, Galaxy S26, Raspberry Pi 5, M4 Max); el rendimiento en otros dispositivos puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Silent-Face-Anti-Spoofing-LiteRT
- Repositorio original de pesos: https://github.com/minivision-ai/Silent-Face-Anti-Spoofing
- Ficha de compatibilidad en borde: https://github.com/john-rocky/edge-compat/blob/main/cards/silent-face-anti-spoofing/CARD.md
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- Herramienta de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
- Releases de LiteRT (librerías NPU Qualcomm): https://github.com/google-ai-edge/LiteRT/releases
