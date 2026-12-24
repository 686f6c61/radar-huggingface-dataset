# litert-community/DehazeFormer-MCT-LiteRT

## Resumen

DehazeFormer-MCT-LiteRT es una conversión a LiteRT del modelo DehazeFormer (variante MCT, *curve-mapping*) orientada a eliminación de niebla y humo en imágenes directamente en dispositivos *edge*. El modelo original fue desarrollado por IDKiro y publicado en la conferencia TIP 2023; la conversión a LiteRT la mantiene la comunidad `litert-community`, que publica artefactos `.tflite` compatibles con Android, WebGPU y CPU.

La relevancia de esta versión reside en que todo el grafo de la red (2042 de 2042 nodos, una única partición) se ejecuta íntegramente en el delegado GPU de LiteRT `CompiledModel`, sin *fallback* a CPU. El modelo es muy pequeño (1,2 M de parámetros, 17 MB de pesos) y la red se ejecuta siempre a 256×256, prediciendo 72 parámetros de curva por píxel que se aplican a la imagen a resolución completa en el *host* mediante una búsqueda trilineal. Esto permite restauración de imagen a resolución arbitraria con coste de red constante.

Las mediciones publicadas incluyen un Raspberry Pi 5 (CPU, XNNPACK, 4 hilos) con 2183,8 ms de mediana y un navegador Chromium sobre M4 Max con WebGPU (96,3 ms p50). El modelo está disponible bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DehazeFormer basenet (atención por ventanas estilo Swin) con predicción de curvas MCT |
| Parametros totales | 1,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, entrada fija de 256×256) |
| Tipos de cuantizacion | no disponible (artefacto fp16/float32 en LiteRT; no se especifica esquema de cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`) para LiteRT |
| Tamano del repositorio | 0,0 GB (pesos de ~17 MB) |
| Resolucion de entrada de red | 256×256 fija (NCHW, RGB en [-1, 1]) |
| Formato de salida de red | [1, 72, 256, 256] parámetros de curva |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

DehazeFormer es una red *transformer* con atención por ventanas al estilo Swin, adaptada a restauración de imagen. La variante MCT (*Multi-Curve Mapping*) no reconstruye directamente la imagen, sino que predice 72 parámetros de curva por píxel con el layout `[3 canales de salida × 3 canales de entrada × 8 niveles]`. La red se ejecuta siempre sobre una entrada de 256×256 y el mapeo de curvas se aplica a resolución completa en el *host* mediante trilineal con `align_corners=true` y *clamping* de borde, lo que desacopla la resolución de salida del coste de cómputo.

La conversión a LiteRT requirió reescrituras exactas de varias operaciones para que el delegado GPU aceptase el grafo completo: *reflect pads* reemplazados por *slice* + *concat*; partición e inversión de ventanas Swin en ≤4D con sesgo de posición relativa *baked*; fusión SKFusion de 5D a 4D con *softmax* por pares; `Conv + PixelShuffle` reemplazado por `ConvTranspose` con *zero-stuff*; y, como hallazgo clave, medias jerárquicas para la normalización global RLN, porque un único `MEAN` sobre 1,5 M de elementos desborda el acumulador fp16 de Mali y produce NaN. Con estos cambios la correlación frente a PyTorch en escritorio es de 1,0000000 y la correlación de dispositivo es 0,999998. El *checkpoint* original (MIT) proviene del autor, IDKiro, y fue entrenado sobre un dataset mixto para niebla del mundo real; no se publica en la información disponible el número de tokens ni la composición exacta del dataset.

## Capacidades

- Eliminación de niebla, humo y bruma en imágenes, con restauración de contraste y color.
- Predicción de parámetros de curva por píxel, lo que permite aplicar la corrección a resolución completa independientemente de la resolución de la red.
- Ejecución inferencial completamente en GPU LiteRT (`CompiledModel`), sin *fallback* a CPU.
- Compatible con Android (Kotlin + `CompiledModel`), Python (`ai_edge_litert`), navegador (LiteRT.js + WebGPU) y CPU edge (XNNPACK, Raspberry Pi 5).
- Modelo de imagen: no dispone de capacidades de texto, razonamiento, código, *tool calling*, agentes ni multilingüismo por su naturaleza.

## Casos de uso

- Restauración de imágenes de cámaras de vigilancia o domótica: aplicar el modelo a fotogramas capturados en exteriores con niebla para mejorar la visibilidad del contenido sin enviar datos a la nube, aprovechando su tamaño de 17 MB y su ejecución íntegra en GPU de móvil.
- Preprocesado en aplicaciones de fotografía móvil: integrar la red en un pipeline de cámara Android (Kotlin, `CompiledModel` GPU) para eliminar bruma en tiempo real en capturas de 256×256 y aplicar las curvas a la foto completa a resolución nativa.
- Restauración en navegador: usar LiteRT.js con WebGPU (96,3 ms p50 en M4 Max) para ofrecer función de "quitar niebla" en un editor web sin servidor, usando la webcam o archivos subidos por el usuario.
- Procesado edge en Raspberry Pi 5: ejecutar el modelo en CPU con XNNPACK (2183,8 ms p50) en instalaciones de campo como cámaras agrícolas o meteorológicas que capturan imágenes con niebla y necesitan restauración local.
- Investigación y benchmarking de despliegue en dispositivo: servir como caso de referencia de conversión de transformers de visión a LiteRT GPU, con métricas reproducibles de correlación, particiones y latencia para evaluar delegados y *runtimes* (LiteRT `CompiledModel` frente a `TfLiteGpuDelegateV2`).
- Sistemas de visión por computador embebidos en drones o vehículos: aplicar la resta de niebla antes de etapas de detección u orientación, reduciendo el desenfoque atmosférico que degrada los modelos posteriores, con un coste de red constante de 256×256 y el mapeo de curvas a resolución completa en el *host*.

## Benchmarks y rendimiento

| Plataforma | Runtime / backend | Resultado |
|---|---|---|
| Raspberry Pi 5 (CPU, XNNPACK, 4 hilos) | LiteRT `benchmark_model` | 2183,8 ms p50 (rango 2176,8–2232,3 ms; 150 ejecuciones) |
| Navegador, Chromium 151, M4 Max | LiteRT.js 2.5.3, WebGPU | 96,3 ms p50 |
| Pixel 8a (Tensor G3, Android 16) | LiteRT `CompiledModel` (GPU) | 2042/2042 nodos en GPU |
| Pixel 8a (Tensor G3, Android 16) | TFLite `benchmark_model` (`TfLiteGpuDelegateV2`) | 2042/2042 nodos en GPU |
| Samsung Galaxy S26 (SM8850, Hexagon v81) | AOT a NPU (QAIRT 2.47.0) | sin artefacto generado, sin fila de resultado |

Calidad de la conversión: correlación de dispositivo 0,999998 y correlación extremo a extremo frente al pipeline oficial 0,999997; correlación frente a PyTorch en escritorio 1,0000000. No se han publicado resultados de benchmarks de calidad de restauración (PSNR, SSIM u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información; el artefacto pesa 17 MB y la red usa 1,2 M de parámetros, por lo que la huella de memoria GPU es muy reducida (el detalle de pico de memoria del Raspberry Pi 5 aparece truncado en la model card).
- GPU compatibles: delegado GPU LiteRT en Android (Pixel 8a con Tensor G3 validado; cualquier GPU compatible con el delegado OpenCL/GPU de LiteRT), WebGPU en navegador.
- CPU: Raspberry Pi 5 Model B Rev. 1.1 (8 GB, Raspberry Pi OS 64-bit) con XNNPACK a 4 hilos, sin *thermal throttling* durante las ejecuciones medidas.
- Cabe en GPU de consumo y en dispositivos móviles de gama media-alta por su tamaño reducido; no se han publicado pruebas en GPU de escritorio discretas (RTX, A100, H100).
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin/Android, Python `ai_edge_litert`), `benchmark_model` de TFLite (`TfLiteGpuDelegateV2` o XNNPACK), LiteRT.js con WebGPU en navegador. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y *throughput*: 96,3 ms p50 en WebGPU (M4 Max); 2183,8 ms p50 en CPU Raspberry Pi 5; no se publican cifras de latencia en Pixel 8a.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DehazeFormer-MCT-LiteRT (este) | 1,2 M | 256×256 fija, salida resolución completa vía curvas | MIT | LiteRT / TFLite, Hugging Face |
| DehazeFormer original (IDKiro) | 1,2 M (variante basenet) | 256×256 | MIT | Código y checkpoint en GitHub / Hugging Face Space |
| DehazeFormer (otras variantes del paper TIP 2023) | no disponible | no disponible | MIT (proyecto) | GitHub |
| Otros modelos de *dehazing* comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks cuantitativos que permitan comparar frente a alternativas como AOD-Net o DCP, por lo que la comparativa se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no procesa texto, no tiene capacidades de razonamiento, código ni *tool calling*.
- La red opera siempre a 256×256; la calidad en escenas con estructuras muy finas depende del mapeo trilineal aplicado en el *host*, no del modelo en sí.
- El delegado GPU de LiteRT es sensible a operaciones problemáticas (p. ej. `reflection_pad2d` se baja a `GATHER_ND` y el delegado lo rechaza); modificaciones del grafo o cambios de versión de LiteRT pueden degradar el reparto a GPU.
- El acumulador fp16 en GPU Mali desborda con reducciones grandes; la conversión incluye medias jerárquicas para evitarlo, pero la precisión en dispositivos con fp16 puede diferir ligeramente de PyTorch.
- La compilación AOT para NPU Hexagon (SM8850, Galaxy S26) no produjo artefacto, por lo que ese camino no está validado.
- Riesgo de artefactos o alucinaciones visuales en escenas con niebla no representadas en el dataset de entrenamiento; no se publican métricas de calidad de restauración en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar los avisos de copyright del autor original (IDKiro) y de la conversión.
- No se especifican idiomas ni sesgos porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/DehazeFormer-MCT-LiteRT
- Repositorio DehazeFormer original: https://github.com/IDKiro/DehazeFormer
- Demo / checkpoint del autor: https://huggingface.co/spaces/IDKiro/DehazeFormer_Demo
- Ficha edge-compat con mediciones: https://github.com/john-rocky/edge-compat/blob/main/cards/dehazeformer-mct/CARD.md
- Guía GPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Guía NPU Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Herramienta de medición LiteRT: https://ai.google.dev/edge/litert/models/measurement
