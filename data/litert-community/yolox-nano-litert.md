# litert-community/yolox-nano-litert

## Resumen

YOLOX-Nano es un detector de objetos de tipo CNN pura, originalmente desarrollado por Megvii y entrenado sobre COCO 2017, ahora reempaquetado por la comunidad litert-community como un archivo `.tflite` GPU-native para LiteRT, el runtime on-device de Google (antes TensorFlow Lite). El objetivo es ofrecer detección de objetos en tiempo real en dispositivos Android, con toda la grafo ejecutándose en el delegado GPU sin fallback a CPU.

La conversión se ha realizado con `litert_torch` (el antiguo `ai-edge-torch`), sin pasar por `onnx2tf`. Para conseguir compatibilidad total con la GPU, el stem Focus de YOLOX (un slicing space-to-depth de stride 2 que se loweriza a `GATHER_ND`, rechazado por el delegado GPU) se ha fusionado con la convolución 3x3 siguiente en una única convolución 6x6 de stride 2 numéricamente exacta. El resultado es un modelo FP16 de 2,2 MB con entrada 416x416, salida `[1, 3549, 85]` en crudo y residencia completa en GPU verificada en un Pixel 8a.

La relevancia actual es práctica: permite desplegar detección de 80 clases COCO en móviles y otros dispositivos de borde usando el nuevo runtime LiteRT y su API `CompiledModel` con acelerador GPU, sin dependencias de conversión propietarias y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLOX-Nano, detector anchor-free con head decoupled) |
| Parametros totales | no disponible en la model card (peso del archivo: 2,2 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tamano de entrada | 416 x 416 x 3 (NHWC, BGR, rango 0-255 sin normalizar) |
| Tipos de cuantizacion | FP16 (red espacial); cuantizaciones int8 no disponibles en la ficha |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT / TensorFlow Lite); safetensors y GGUF no disponibles |
| Salida | `[1, 3549, 85]` = 4 box + 1 obj + 80 clases COCO (obj y clase ya sigmoidizados) |
| Libreria | litert |

## Arquitectura y entrenamiento

YOLOX-Nano es una red convolucional de un solo shot, anchor-free, en la familia YOLOX de Megvii. La particularidad técnica del empaquetado LiteRT es la eliminación de operaciones no soportadas por el delegado GPU: el stem Focus (slicing space-to-depth de stride 2 que se convierte en `GATHER_ND`) y su convolución 3x3 posterior se han fusionado en una convolución 6x6 de stride 2 equivalente. Con ello el grafo resultante no contiene `GATHER`, `GATHER_ND`, `TopK` ni `Cast`, ni tensores de dimensión superior a 4. Las activaciones SiLU se lowerizan a `LOGISTIC + MUL`.

El modelo original fue entrenado por Megvii sobre COCO 2017 `train2017`, un conjunto académico público bajo licencia Creative Commons. Los pesos son la versión oficial de Megvii sin modificar; solo se ha reconstruido el grafo de operaciones para hacerlo GPU-clean. No se ha usado dato adicional ni privado, y la model card indica que no se modelan nombres, identidades ni atributos personales: la salida es únicamente `class id + box`. La decodificación de cajas (aplicar grid y stride, `exp()` sobre w/h y NMS por clase) se deja fuera del grafo y se realiza en el host.

## Capacidades

- Detección de objetos en 80 clases COCO (persona, vehículo, animal, mobiliario, etc.) en imágenes RGB.
- Ejecución completamente en GPU en dispositivos Android mediante LiteRT `CompiledModel` con acelerador `GPU` (residencia total `LITERT_CL`, sin fallback a CPU, verificado en Pixel 8a).
- Inferencia en tiempo real en GPU móvil (Pixel 8a, Tensor G3).
- Decodificación de cajas y NMS en host (Kotlin o Python, con código de referencia incluido en la model card).
- Compatible con el runtime LiteRT 2.x y con el `benchmark_model` estándar de TFLite (verificado con `TfLiteGpuDelegateV2`, 482/482 nodos en GPU).
- No incluye clasificación de lenguaje, generación de texto ni tool calling: es un detector de objetos puro.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Detección de objetos en tiempo real en apps Android: la entrada 416x416 y el tamaño de 2,2 MB permiten inferencia por frame con `CompiledModel` GPU. Adecuado para apps de cámara que necesiten señalar personas, vehículos o animales sobre el flujo de vídeo sin salir del dispositivo.
- Vigilancia y analítica de afluencia en comercio: contar personas en áreas delimitadas y clasificar vehículos en accesos, ejecutando todo on-device para evitar enviar vídeo a la nube. La decodificación en host y el NMS por clase permiten umbralizar y filtrar por clase de forma directa.
- Asistencia a la conducción de bajo coste en dispositivos empotrados: detección de peatones, señales de tráfico y vehículos como capa auxiliar en cuadros de ciclomotores o dashcams Android, aprovechando la ejecución 100 % GPU para no bloquear el hilo de UI.
- Apps de accesibilidad: describir objetos presentes en la escena captada por la cámara del móvil (detección de superficies, muebles y personas cercanas) para usuarios con discapacidad visual, con latencia adecuada al interactuar en tiempo real.
- Automatización de inventario doméstico o de almacén en dispositivos Android: escanear estantes con la cámara y obtener, por frame, cajas y clases predefinidas, ejecutando el modelo localmente para mantener la privacidad y funcionar sin conectividad.
- Prototipado y validación de pipelines LiteRT en Python de escritorio: verificar la conversión y comparar frente a la referencia PyTorch (la model card reporta correlación >= 0,999 frente al CPU/PyTorch) antes de portar el modelo a producción en Android.
- Filtrado selectivo de galerías fotográficas en el propio móvil: preetiquetar fotos con las clases COCO (persona, perro, coche, etc.) para búsqueda o clasificación sin enviar imágenes a servidores externos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| COCO val2017 AP | 25.8 | referencia FP32 (YOLOX-Nano oficial) |
| Nodos en GPU (Pixel 8a, TfLiteGpuDelegateV2) | 482 / 482 | grafo completo en GPU OpenCL |
| Correlación frente a CPU/PyTorch | >= 0,999 | verificado (referencia del autor) |
| XNNPACK CPU | Grafo rechazado | `failed to delegate DEPTHWISE_CONV_2D`; sin número CPU válido |
| Throughput / latencia | no disponible numéricamente en la model card | solo se indica "real-time en Pixel 8a GPU" |

## Requisitos de hardware

- VRAM/huella: archivo `.tflite` de 2,2 MB en FP16; el modelo cabe en cualquier GPU móvil moderna (Pixel 8a verificado con residencia completa en `LITERT_CL`).
- GPU objetivo: delegado GPU de LiteRT / OpenCL; verificado en Pixel 8a (Tensor G3). No se documentan resultados en GPU de escritorio (RTX 4090, A100, etc.) en la model card.
- CPU: XNNPACK declina los grafos FP16 (`DEPTHWISE_CONV_2D`); desactivándolo se cae a kernels de referencia, más lentos que la GPU y no representativos. No hay número CPU utilizable.
- Opciones de despliegue: LiteRT `CompiledModel` con `Accelerator.GPU` (Kotlin, Android); `ai_edge_litert.interpreter` en Python para verificación en escritorio; `benchmark_model` de TFLite para mediciones.
- Latencia y throughput: la model card solo confirma ejecución "real-time" en Pixel 8a GPU; cifras concretas (ms/frame, FPS) no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | GPU-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/yolox-nano-litert | no disponible (archivo 2,2 MB FP16) | 416x416 | Si (sin GATHER/TopK/Cast) | Apache-2.0 | Hugging Face, LiteRT |
| Megvii YOLOX-Nano (original PyTorch/ONNX) | ~0,9 M params (referencia pública) | 416x416 | No (Focus → GATHER_ND) | Apache-2.0 | GitHub Megvii |
| Otros detectores LiteRT en litert-community | no disponible | no disponible | variable | Apache-2.0 | Hugging Face |
| Alternativas YOLO ligeras (YOLOv8n, YOLOv5n) | no disponible en esta ficha | 320/416/640 | no verificado | AGPL-3.0 (YOLOv5) / AGPL-3.0 (Ultralytics) | GitHub, requiere conversión |

## Limitaciones y advertencias

- AP 25,8 en COCO val2017: precisión propia de un detector nano; los modelos nano cometen errores en objetos pequeños, ocluidos o poco habituales. No es adecuado para aplicaciones de seguridad crítica sin validación adicional.
- Sesgos de COCO: el dataset contiene principalmente escenas de EE. UU. y Europa; el rendimiento puede degradarse en contextos demográficos o geográficos subrepresentados. La model card asume explícitamente que "persona" es una de las 80 clases.
- Solo 80 clases COCO fijas: no soporta categorías personalizadas sin reentrenamiento.
- Sin cuantización int8 verificada: XNNPACK declina los grafos FP16 y no hay cifra CPU usable; el despliegue debe planificarse sobre el delegado GPU (`LITERT_CL`), lo que excluye dispositivos sin aceleración GPU compatible.
- Cambio de nombre del runtime: el modelo usa LiteRT 2.x (antes TFLite) y la librería `litert`; los pipelines antiguos con `tflite` clásico pueden requerir ajustes de API.
- Decodificación y NMS obligatorios en host: la salida es cruda `[1, 3549, 85]`; no incluir el postprocesado en producción deriva en salidas sin usar o erróneas.
- Licencia Apache-2.0 sin restricciones comerciales declaradas por la model card; sí conviene verificar las condiciones del dataset COCO original (Creative Commons) para productos derivados.
- Idiomas no aplicables (modelo de visión), pero la model card no documenta ningún análisis de robustez frente a condiciones de iluminación, oclusión o dominios de imagen distintos de COCO.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/yolox-nano-litert
- Sample app + script de conversión (Android, CompiledModel GPU): https://github.com/google-ai-edge/litert-samples (directorio `compiled_model_api/object_detection`)
- Benchmark modelo LiteRT / TensorFlow Lite: https://ai.google.dev/edge/litert/models/measurement
- Medición de paridad LiteRT 2.2.0 en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Repositorio original de YOLOX (Megvii): https://github.com/Megvii-BaseDetection/YOLOX
