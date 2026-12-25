# litert-community/Ultra-Fast-Lane-Detection-LiteRT

## Resumen

Ultra-Fast-Lane-Detection-LiteRT es una conversión a LiteRT del modelo Ultra-Fast-Lane-Detection (ECCV 2020), una red convolucional de detección de carriles para conducción autónoma y sistemas ADAS. El modelo original, desarrollado por el autor de GitHub cfzd, reformula la detección de carriles como una clasificación fila por fila sobre una rejilla horizontal, lo que permite una inferencia muy rápida en comparación con enfoques de segmentación semántica. Esta versión, mantenida por la comunidad litert-community, lo exporta para su ejecución íntegra en el delegado GPU de LiteRT en dispositivos Android, sin caídas a CPU.

La relevancia del modelo radica en su eficiencia en el borde: con un backbone ResNet18 de 178 MB, las mediciones en un Snapdragon 8 Elite Gen 5 (Galaxy S26) reportan 2,96 ms de inferencia en la NPU Hexagon y 6,51 ms en GPU Adreno, con un pico de 7,46 ms p50 en el navegador (LiteRT.js sobre WebGPU en un M4 Max). Está pensado para despliegues on-device en vehículos y aplicaciones Android donde la latencia de detección de carril es crítica.

El modelo procesa imágenes RGB de 288×800 píxeles y devuelve hasta cuatro carriles como puntos por fila, mediante una decodificación ligera en el host.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (ResNet18 + cabeza de clasificación por fila) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (se publica en formato TFLite/LiteRT; no se detalla cuantización) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT) |
| Entrada | `[1, 3, 288, 800]` NCHW, RGB, /255 con normalización ImageNet |
| Salida | `[1, 201, 18, 4]` (rejilla+1, filas, carriles) |
| Tamaño | 178 MB (repo de 0,2 GB) |
| Runtime | LiteRT 2.2.0 / TFLite |
| Aceleradores | GPU (CompiledModel, OpenCL), NPU Hexagon, CPU (XNNPACK) |

## Arquitectura y entrenamiento

El modelo es una red convolucional pura compuesta por un backbone ResNet18 y una cabeza de clasificación por anclas de fila. La detección de carriles se plantea como una tarea de clasificación por fila: para cada una de las 18 anclas de fila y cada uno de los 4 carriles, la red emite logits sobre 200 celdas horizontales más una clase "sin carril" (201 clases totales). La decodificación en el host aplica softmax y toma la expectativa sobre las celdas para obtener la columna de cada carril, descartando las filas cuyo argmax corresponde a "sin carril". Las coordenadas de columna se mapean mediante `linspace(0, 799, 200)` y las de fila mediante las anclas de CULane escaladas desde 288.

Los pesos proceden de la implementación original `cfzd/Ultra-Fast-Lane-Detection` entrenada sobre el dataset CULane con backbone ResNet18. La conversión se realizó con `litert-torch` (antes `ai-edge-torch`). Para que el grafo fuera compatible con la GPU se aplicó un único parche: el `MaxPool2d(padding=1)` del stem de ResNet18 se sustituye por un padding a cero con un maxpool sin padding, ya que Mali rechaza el PADV2 con valor `-inf`; el resultado es equivalente tras la ReLU. Tras la conversión, los 41 nodos del grafo quedan en el delegado GPU en una sola partición, con correlación de dispositivo 0,999982 frente a PyTorch y correlación CPU de 0,9999999999996.

No se dispone de detalles sobre el régimen de entrenamiento, composición exacta del dataset ni técnicas de ajuste adicionales (RLHF/DPO no aplican en un modelo de visión).

## Capacidades

- Detección de hasta cuatro carriles mediante puntos por fila (18 anclas de fila).
- Clasificación por fila y celda horizontal, con clase explícita "sin carril".
- Inferencia íntegra en GPU o NPU en dispositivos Android mediante LiteRT `CompiledModel`.
- Ejecución también en navegador con LiteRT.js sobre WebGPU.
- Ejecución en CPU con XNNPACK para entornos sin aceleración (por ejemplo, Raspberry Pi 5).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la imagen de entrada.
- No es un modelo de lenguaje: no gestiona texto ni diálogo.

## Casos de uso

- Asistencia de mantenimiento de carril en vehículos: el modelo detecta los bordes de carril en cada fotograma a 2,96 ms en NPU o 6,51 ms en GPU, lo que permite avisos de salida de carril en tiempo real en un sistema ADAS embebido.
- Sistemas ADAS embarcados en Android Automotive: al ejecutarse con LiteRT `CompiledModel` sobre GPU o NPU sin caídas a CPU, puede integrarse en un head unit sin depender de servidores externos.
- Prototipado en navegador: con LiteRT.js sobre WebGPU (7,46 ms p50 en un M4 Max) se pueden construir demos de detección de carril sobre vídeo de dashcam sin instalación.
- Análisis offline de grabaciones: el modelo procesa secuencias de vídeo en un Raspberry Pi 5 (151 ms p50 en CPU con 4 hilos), suficiente para revisión no en tiempo real de trayectos.
- Investigación y comparación de modelos de detección de carriles: al ser una conversión fiel del modelo CULane ResNet18 con correlación 0,9999999999996 frente a PyTorch, sirve como referencia reproducible en trabajos de conducción autónoma.
- Monitorización de flota con hardware de bajo coste: la ventana de contexto no aplica, pero el tamaño de 178 MB permite desplegar el modelo en dispositivos con recursos limitados y ejecutar detección de carril por lotes.
- Integración en pipelines de segmentación de imagen: al declararse como `image-segmentation` y emitir una rejilla de carriles por fila, puede combinarse con otros modelos de percepción en un pipeline de visión por computador.

## Benchmarks y rendimiento

| Plataforma | Runtime / backend | Latencia | Carga | Fecha |
|---|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5, Hexagon v81) | LiteRT CompiledModel, NPU | 2,96 ms mediana / 2,92 ms mín | 113 ms | — |
| Galaxy S26 (Adreno) | LiteRT CompiledModel, GPU | 6,51 ms mediana / 6,22 ms mín | 840 ms | — |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU XNNPACK, 4 hilos | 151 ms p50 | — | 2026-08-31 |
| Chromium 151, M4 Max | LiteRT.js 2.5.3, WebGPU | 7,46 ms p50 | — | 2026-08-11 |

En el Pixel 8a (Tensor G3, Android 16) se midió con `benchmark_model` el reparto del grafo: 41/41 nodos en GPU tanto con `LITERT_CL` (LiteRT `CompiledModel`) como con `TfLiteGpuDelegateV2` (OpenCL), aunque no se publican cifras de latencia para esa plataforma.

No se han publicado resultados de benchmarks de precisión (mIoU, F1 de CULane) en la información disponible.

## Requisitos de hardware

- Tamaño del modelo: 178 MB, por lo que cabe holgadamente en la memoria de cualquier GPU móvil o de escritorio actual.
- Inferencia en NPU Hexagon v81 (Snapdragon 8 Elite Gen 5): 2,96 ms mediana; requiere artefactos compilados adelantados con QAIRT 2.47.0 o compilación en el dispositivo al primer uso.
- Inferencia en GPU Adreno (Samsung Galaxy S26): 6,51 ms mediana.
- Navegador con WebGPU (Chromium 151, M4 Max): 7,46 ms p50 con LiteRT.js.
- CPU: Raspberry Pi 5 con XNNPACK a 4 hilos rinde 151 ms p50; no se dispone de datos de latencia en RTX 4090, A100, H100 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android), `ai-edge-litert` Interpreter (Python), LiteRT.js (navegador), TFLite `benchmark_model`; no se indican despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CNN de visión).
- En el caso de la NPU, LiteRT puede compilar el modelo en el dispositivo al primer load, aunque requiere diez librerías de runtime adicionales (el detalle está truncado en la información disponible).
- Consumo térmico: las ejecuciones en NPU mantuvieron estado térmico `NONE` con headroom de 0,66-0,67 (umbral de throttling 1,0).

## Comparativa con modelos similares

| Modelo | Backbone / arquitectura | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultra-Fast-Lane-Detection-LiteRT (este) | ResNet18 + cabeza por fila | Imagen 288×800 | 2,96 ms NPU / 6,51 ms GPU / 151 ms RPi5 CPU | MIT | Hugging Face (litert-community) |
| Ultra-Fast-Lane-Detection original (cfzd) | ResNet18 / ResNet34 + cabeza por fila | Imagen 288×800 (estándar CULane) | no disponible en esta ficha | MIT | GitHub cfzd/Ultra-Fast-Lane-Detection |
| Alternativas de segmentación semántica de carriles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables adicionales (por ejemplo, enfoques de segmentación semántica de carriles con backbone segmentador); se indica "no disponible".

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión para detección de carriles; no procesa texto ni mantiene contexto conversacional.
- No se publican métricas de precisión (mIoU, F1) en la información disponible, por lo que el rendimiento de detección no está cuantificado aquí.
- La salida está restringida a un máximo de cuatro carriles y 18 anclas de fila; escenarios con más carriles o configuraciones de carretera atípicas pueden quedar fuera de su representación.
- La conversión modifica el stem de ResNet18 (padding del MaxPool2d), por lo que el despliegue debe usar los archivos TFLite publicados y no un export propio sin validar la equivalencia.
- La ruta NPU requiere artefactos compilados con QAIRT 2.47.0 para SM8850 o la compilación en el dispositivo con las diez librerías de runtime mencionadas en la model card, cuyo listado está incompleto.
- Riesgo de degradación en condiciones de iluminación adversas, oclusión o marcas viales desgastadas: son limitaciones intrínsecas del dataset CULane que no se cuantifican en la ficha.
- Licencia MIT: permite uso comercial y modificación, pero obliga a conservar el aviso de copyright y la licencia.
- No hay información sobre sesgos ni sobre distribución geográfica del conjunto de entrenamiento.
- Es un modelo de percepción auxiliar: no debe usarse como único sistema de seguridad en un vehículo sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ultra-Fast-Lane-Detection-LiteRT
- Repositorio original: https://github.com/cfzd/Ultra-Fast-Lane-Detection
- Tarjeta de compatibilidad edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/ultra-fast-lane-detection/CARD.md
- Resultados de benchmark en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Documentación de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
