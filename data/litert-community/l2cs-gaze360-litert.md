# litert-community/L2CS-Gaze360-LiteRT

## Resumen

L2CS-Gaze360-LiteRT es la conversión a LiteRT (el formato on-device de Google, antes conocido como TFLite) del modelo L2CS-Net de Ahmednull, una red ResNet50 entrenada sobre el dataset Gaze360 para estimar la dirección de la mirada (yaw y pitch) a partir de un recorte de cara centrado. El modelo predice ángulos de mirada en grados mediante una clasificación sobre 90 bins de 4 grados que cubren el rango [-180, 180].

La relevancia de esta versión está en la ejecución completamente on-device: los 139 nodos del grafo se delegan al acelerador GPU de LiteRT (`CompiledModel`, ML Drift) en Android, con un tamaño de 47,9 MB en fp16 y una correlación de 0,9999 frente a la implementación original en PyTorch. Los tiempos medidos en dispositivo son de 11,1 ms p50 en GPU y 3,59 ms p50 en NPU (Hexagon v81) sobre un Galaxy S26, lo que lo hace apto para seguimiento de mirada en tiempo real sin salir del dispositivo.

El pipeline declarado es `image-classification`, con tres salidas sobre 90 bins de ángulo (yaw y pitch) y una licencia MIT. Está pensado para integrarse en aplicaciones Android mediante Kotlin, en navegador vía LiteRT.js con WebGPU y en placas como Raspberry Pi 5 sobre CPU con XNNPACK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 con dos cabezas fully-connected (yaw y pitch) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen [1, 3, 448, 448]) |
| Tipos de cuantizacion | fp16 (fichero `gaze_fp16.tflite`, 47,9 MB); no se detallan otras variantes |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | LiteRT / tflite (`gaze_fp16.tflite`) |
| Entrada | Imagen RGB centrada en la cara, 448x448, normalización ImageNet, layout NCHW |
| Salidas | `yaw[1,90]` y `pitch[1,90]`, softmax sobre bins de 4 grados en [-180, 180] |
| Decodificacion | Expectativa de la softmax: `Σ p_i · i · 4 − 180` grados |
| Modelo base | Ahmednull/L2CS-Net (relación: quantized) |
| Biblioteca | LiteRT |

## Arquitectura y entrenamiento

La arquitectura es una CNN pura: backbone ResNet50 seguido de dos cabezas fully-connected que producen distribuciones softmax sobre 90 bins angulares de 4 grados cada uno, cubriendo el rango completo de [-180, 180] grados. La dirección de mirada se obtiene calculando la expectativa de la distribución (`Σ p_i · i · 4 − 180`), con la softmax ya integrada dentro del grafo. El backbone fue entrenado en el dataset Gaze360, según indica la model card.

La conversión a LiteRT se realizó con `litert-torch` y requirió dos correcciones numéricamente exactas para lograr residencia completa en GPU: sustituir el `MaxPool2d(3, s2, p1)` del stem por un zero-pad seguido de max-pool válido, dado que tras una ReLU el padding con cero es equivalente al padding con `-inf` de PyTorch y evita un nodo `PADV2` que el delegado Mali no compila; y reemplazar el `AdaptiveAvgPool2d(1)` global por `mean(3).mean(2)`. El resultado son cero operadores prohibidos, todos los tensores de dimensión ≤ 4D, correlación 1,0 entre tflite y PyTorch y correlación 0,9999 entre dispositivo y PyTorch. No se detalla en la información disponible si hubo fases de RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Estimación de dirección de mirada (yaw y pitch) en grados a partir de un recorte de cara centrado.
- Clasificación sobre 90 bins angulares de 4 grados, con decodificación por expectativa de la softmax.
- Inferencia completamente on-device con residencia total del grafo en GPU (139 de 139 nodos en LiteRT `CompiledModel`).
- Ejecución acelerada en NPU Snapdragon (Hexagon v81) mediante compilación JIT en dispositivo.
- Ejecución en CPU con XNNPACK (multihilo) para plataformas sin acelerador, como Raspberry Pi 5.
- Ejecución en navegador mediante LiteRT.js con backend WebGPU.
- Integración con Android mediante la API `CompiledModel` en Kotlin.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades multilingües: es un modelo de visión especializado.

## Casos de uso

- Seguimiento de mirada en tiempo real en Android: con 11,1 ms p50 en GPU y 3,59 ms p50 en NPU sobre un Galaxy S26, el modelo permite estimar la mirada por frame en aplicaciones de móvil sin enviar imágenes a la nube.
- Atención y fatiga en entornos de conducción o vigilancia: la salida angular (yaw/pitch) permite detectar desviaciones de mirada sostenidas y generar alertas locales, con la ventaja de que el procesamiento no sale del dispositivo.
- Analítica de atención en aplicaciones de educación o formación: integrado en una app Android, se puede usar para medir hacia dónde mira el usuario durante una sesión y adaptar el contenido.
- Investigación de interacción persona-ordenador: el modelo sirve como estimador ligero de mirada en estudios de usabilidad donde se necesita latencia baja y ejecución local.
- Inferencia en navegador con WebGPU: mediante LiteRT.js 2.5.3 y WebGPU (11,8 ms p50 medidos en Chromium 151 sobre M4 Max), se puede desplegar en demos web sin backend.
- Prototipado en placas embebidas: en Raspberry Pi 5 con CPU/XNNPACK y 4 hilos se obtienen 349 ms p50, suficiente para aplicaciones de baja frecuencia de muestreo o sistemas de registro.
- Automatización de pruebas de accesibilidad: la estimación de dirección de mirada puede alimentar sistemas de control por mirada para usuarios con movilidad reducida en dispositivos Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de latencia y fidelidad numérica en dispositivo:

| Medicion | Plataforma | Backend | Resultado |
|---|---|---|---|
| Latencia p50 | Galaxy S26 (LiteRT 2.2.0) | GPU (ML Drift) | 11,1 ms |
| Latencia p50 | Galaxy S26 (LiteRT 2.2.0) | NPU (QNN/HTP) | 3,59 ms |
| Latencia p50 | Raspberry Pi 5 (LiteRT 2.2.0.dev20260804) | CPU/XNNPACK, 4 hilos | 349 ms |
| Latencia p50 | Chromium 151 sobre M4 Max (LiteRT.js 2.5.3) | WebGPU | 11,8 ms |
| Inferencia (mediana / min) | Galaxy S26, Hexagon v81 | NPU (JIT en dispositivo) | 3,59 ms / 3,53 ms |
| Inferencia (mediana / min) | Galaxy S26, Adreno | GPU | 11,05 ms / 10,69 ms |
| Carga | Galaxy S26, Hexagon v81 | NPU | 126 ms (compilación inicial 5,4 s) |
| Carga | Galaxy S26, Adreno | GPU | 1172 ms |
| Nodos en GPU | Pixel 8a, Tensor G3 | LiteRT `CompiledModel` | 139 / 139 |
| Correlación dispositivo vs PyTorch | Pixel 8a | GPU | 0,9999 (error angular ~0,1°) |
| Correlación tflite vs PyTorch | — | — | 1,0 |

## Requisitos de hardware

- VRAM: no aplica; el modelo ocupa 47,9 MB en fp16 y está diseñado para memoria unificada de dispositivos móviles y embebidos.
- GPU recomendadas: aceleradores GPU de móviles Android compatibles con LiteRT `CompiledModel` (ML Drift), como Adreno en Snapdragon 8 Elite Gen 5; también Tensor G3 en Pixel 8a (verificado con 139/139 nodos en GPU).
- NPU: Hexagon v81 en Snapdragon 8 Elite Gen 5 (SM8850), con compilación JIT en dispositivo en la primera carga (5,4 s) y carga cacheada de 126 ms.
- Consumer GPU: no aplica al estar orientado a dispositivo; la ejecución en escritorio se ha verificado con el intérprete de Python y en navegador con WebGPU.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android), TFLite `benchmark_model` con delegado GPU OpenCL o CPU XNNPACK, LiteRT.js con WebGPU en navegador, intérprete `ai_edge_litert` en Python para verificación en escritorio.
- Latencia y throughput: 11,1 ms p50 en GPU y 3,59 ms p50 en NPU sobre Galaxy S26; 11,8 ms p50 en WebGPU sobre M4 Max; 349 ms p50 en CPU de Raspberry Pi 5 con 4 hilos. La NPU es 3,08 veces más rápida que la GPU y carga 9,27 veces más rápido.
- Condiciones térmicas: las mediciones en Galaxy S26 se realizaron con estado térmico `NONE` constante y headroom de 0,77.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L2CS-Gaze360-LiteRT | ResNet50 + 2 FC | 47,9 MB (fp16) | Android GPU/NPU, navegador, Raspberry Pi | MIT | Hugging Face (litert-community) |
| L2CS-Net (Ahmednull) | ResNet50 + 2 FC | no disponible | PyTorch (escritorio/servidor) | MIT | GitHub y Hugging Face |
| Otros estimadores de mirada on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Ahmednull/L2CS-Net: misma arquitectura, pero la versión LiteRT añade ejecución on-device con aceleración GPU y NPU, formato tflite y verificación numérica frente a PyTorch (correlación 0,9999). No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo requiere un recorte de cara centrado como entrada; no incluye detección de cara, por lo que el pipeline debe preprocesar la imagen (detección, recorte centrado, redimensionado a 448x448 y normalización ImageNet).
- La salida es una distribución sobre 90 bins de 4 grados, por lo que la resolución angular efectiva está limitada por ese binning.
- No se han publicado evaluaciones de sesgo por edad, género, etnia, iluminación o uso de gafas; el rendimiento en condiciones fuera de las del dataset Gaze360 no está documentado.
- Al ser un modelo de visión, no tiene capacidades de lenguaje, tool calling ni agentes; no debe usarse para tareas de texto.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset Gaze360 tienen sus propias condiciones que conviene revisar antes de un despliegue en producción.
- Las mediciones de rendimiento corresponden a dispositivos concretos (Galaxy S26, Pixel 8a, Raspberry Pi 5, M4 Max) y a versiones específicas de LiteRT; el rendimiento en otros dispositivos puede variar.
- La compilación JIT en NPU añade 5,4 s en la primera carga; en aplicaciones con requisitos de arranque estricto hay que considerar ese coste inicial.
- No se detalla el número de parámetros ni el volumen de datos de entrenamiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/L2CS-Gaze360-LiteRT
- Repositorio L2CS-Net (modelo base): https://github.com/Ahmednull/L2CS-Net
- Ficha edge-compat con el registro de mediciones: https://github.com/john-rocky/edge-compat/blob/main/cards/l2cs-gaze360/CARD.md
- Guía de NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Guía de GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Herramienta `benchmark_model` de LiteRT: https://ai.google.dev/edge/litert/models/measurement
