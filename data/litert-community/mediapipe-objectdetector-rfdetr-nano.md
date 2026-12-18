# litert-community/MediaPipe-ObjectDetector-RFDETR-Nano

## Resumen

MediaPipe Object Detector — RF-DETR Nano es un conjunto de modelos de deteccion de objetos en dispositivo (on-device) para el conjunto de 80 clases de COCO, derivados de Roboflow RF-DETR Nano y empaquetados como ficheros LiteRT/TFLite con metadatos `TFLITE_METADATA` y etiquetas COCO para la tarea MediaPipe Object Detector (v1.5.0+) y LiteRT. Lo publica la organizacion litert-community, no Roboflow, y su valor radica en que traduce un detector DETR de ultima generacion a un formato ejecutable en movil y escritorio con delegacion completa en aceleradores.

El modelo parte de una arquitectura DETR en tiempo real: backbone DINOv2-with-Registers con atencion en ventana y decoder transformer deformable. Al emitir un conjunto fijo de detecciones ordenadas por confianza, no necesita NMS. Las conversiones reescriben los operadores problematicos en GPU/NPU (`GRID_SAMPLE`, `GATHER_ND`, `TOPK_V2`, `ARG_MAX`, tensores de rango 5 o superior) a matematicas densas de rango maximo 4 con prescalado de LayerNorm seguro en FP16, lo que permite delegacion en una sola particion en LiteRT GPU, TPU Google Tensor (G5/G6), NPU Qualcomm Hexagon y Apple Neural Engine.

Es relevante porque cubre el hueco entre un detector de calidad COCO (47,0 AP en la variante 384×384) y el despliegue real en Android, iOS, macOS, Python y C++, con variantes especificas por SoC y pesos en FP16 de unos 56-61 MB por fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real: backbone DINOv2-with-Registers con atencion en ventana + decoder transformer deformable (RF-DETR Nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 en pesos con E/S FP32 en las variantes GPU; variantes especificas para TPU/NPU/ANE |
| Idiomas soportados | no disponible (modelo de vision; etiquetas COCO en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite/LiteRT (`.tflite`) con `TFLITE_METADATA` embebida y `labels.txt` COCO |
| Tarea (pipeline) | object-detection |
| Resolucion de entrada | 320×320 y 384×384 |
| Numero de detecciones (`Q`) | 100 (por defecto) y 300 en la variante 384 GPU |
| Clases | 80 clases COCO |
| Tamano del repo | 1,8 GB |
| Libreria | litert |

## Arquitectura y entrenamiento

RF-DETR es un detector de estilo DETR en tiempo real que combina un backbone DINOv2-with-Registers con atencion en ventana y un decoder transformer deformable. El backbone extrae caracteristicas multiescala y el decoder produce un conjunto fijo de `Q` detecciones (100 o 300 segun variante) ordenadas por puntuacion de confianza, por lo que la supresion de no maximos (NMS) es innecesaria. La cabeza emite cajas y clases sobre las 80 categorias de COCO.

La innovacion de estas conversiones es de despliegue, no de entrenamiento: se reescriben los operadores hostiles a aceleradores (`GRID_SAMPLE`, `GATHER_ND`, `TOPK_V2`, `ARG_MAX` y tensores de rango 5 o superior) como operaciones densas de rango maximo 4, con prescalado de LayerNorm compatible con FP16. El resultado es una delegacion del 100 % en una unica particion: en Google Tensor G5/G6 se reportan 1.643 de 1.643 operaciones en un unico `DISPATCH_OP` en modo de rendimiento burst. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste adicionales; el modelo procede del RF-DETR Nano original de Roboflow (Apache-2.0).

## Capacidades

- Deteccion de objetos en imagenes para las 80 clases de COCO, con cajas delimitadoras y puntuaciones de confianza.
- Salida DETR sin NMS: conjunto fijo de detecciones ordenadas por confianza, lo que simplifica el postprocesado.
- Ejecucion en dispositivo en Android (CPU/GPU/NPU), iOS y macOS (CPU/GPU/Apple Neural Engine), Python y escritorio (CPU/GPU con Metal en macOS y WebGPU en Linux y Windows) y C++ en compilaciones personalizadas.
- Delegacion en aceleradores: LiteRT GPU, TPU Google Tensor G5/G6, NPU Qualcomm Hexagon (SM8550-SM8850) y Apple Neural Engine en iOS 27+ / macOS 27+.
- Variantes por resolucion (320×320 y 384×384) y por numero de detecciones (`Q=100`, `Q=300`).
- Integracion con la API MediaPipe Object Detector (`ObjectDetector`) a partir de la version 1.5.0.
- No soporta Web: el Object Detector web de MediaPipe usa TFLite/WebGL2 heredado, sin soporte de `BATCH_MATMUL` ni de operadores transformer.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en aplicaciones moviles Android: usar `rfdetr_nano_gpu_384_q100_fp16.tflite` con `tasks-vision` y delegacion GPU o NPU para localizar objetos COCO en fotogramas de camara, con postprocesado directo al no requerir NMS.
- Vision por computador en iOS y macOS: integrar la variante GPU con `MediaPipeTasksVision` (Metal) o la variante ANE en iOS 27+ / macOS 27+ para deteccion en tiempo real dentro de apps nativas.
- Automatizacion de escritorio en Python: con `pip install mediapipe`, ejecutar deteccion sobre lotes de imagenes o flujos de video en CPU o GPU (Metal en macOS, WebGPU en Linux y Windows), con respaldo a CPU si falla la inicializacion GPU.
- Sistemas embebidos en Pixel con Tensor G5/G6: desplegar las variantes `tpu_tensor_g5_*` o `tpu_tensor_g6_*` con `Delegate.NPU` para descargar el 100 % de las operaciones al TPU y reducir consumo y latencia.
- Dispositivos con Snapdragon: usar `Delegate.NPU` junto con la libreria de despacho LiteRT del fabricante (`NpuOptions.builder().setDispatchLibraryDirectory(...)`) para ejecutar en Hexagon en el rango SM8550-SM8850.
- Pipelines de analisis de imagen en servidor o borde con C++: compilaciones personalizadas con `Delegate::NPU` y `dispatch_library_directory` para escenarios de control de calidad, conteo de objetos o moderacion visual.
- Prototipado de producto con restricciones de tamano: ficheros de 55-61 MB con FP16 permiten incluir el detector en paquetes de aplicacion sin superar limites habituales de tienda.

## Benchmarks y rendimiento

| Metrica | Valor | Variante |
|---|---|---|
| COCO AP | 47,0 | `rfdetr_nano_gpu_384_q100_fp16.tflite` |
| Operaciones delegadas (TPU) | 1.643 / 1.643 en 1 particion `DISPATCH_OP` | Variantes `tpu_tensor_g5_*` y `tpu_tensor_g6_*` |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (AP por tamano de objeto, latencia en ms, throughput en FPS ni comparativas con otros detectores).

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; los ficheros pesan entre 55,5 MB y 61,5 MB, por lo que la huella de memoria es del orden de decenas de MB en inferencia.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el soporte se define por API (OpenGL/OpenCL en Android, Metal en macOS/iOS, WebGPU sobre Vulkan en Linux y Direct3D 12 en Windows).
- Aceleradores moviles soportados: TPU Google Tensor G5 (Pixel 10) y G6 (Pixel 11), NPU Qualcomm Hexagon SM8550-SM8850, Apple Neural Engine en iOS 27+ / macOS 27+.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 55-61 MB; no se indican modelos concretos.
- Opciones de despliegue: MediaPipe Object Detector (`tasks-vision` en Android, `MediaPipeTasksVision` en iOS/macOS, `mediapipe` en Python), LiteRT en C++ con compilaciones personalizadas.
- Limitacion de despliegue: la NPU no esta habilitada en las wheels precompiladas de PyPI (compiladas con `LITERT_DISABLE_NPU`) ni en las librerias C de escritorio precompiladas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe Object Detector RF-DETR Nano (este) | no disponible | no aplica | 47,0 COCO AP (384×384, `Q=100`) | Apache-2.0 | LiteRT/TFLite para Android, iOS, macOS, Python, C++ |
| Roboflow RF-DETR Nano (upstream) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Repositorio GitHub de Roboflow |
| Otros detectores MediaPipe Object Detector | no disponible | no aplica | no disponible | no disponible | MediaPipe Solutions |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas; la unica referencia cuantitativa es el COCO AP de 47,0 de la variante 384×384.

## Limitaciones y advertencias

- Sin soporte web: el Object Detector web de MediaPipe ejecuta TFLite/WebGL2 heredado, que carece de `BATCH_MATMUL` y de soporte de operadores transformer; estas variantes no funcionan en `@mediapipe/tasks-vision`.
- NPU no disponible en wheels de PyPI ni en librerias C de escritorio precompiladas; requiere compilacion propia y, en Android, la libreria de despacho del fabricante.
- En Python con GPU conviene envolver la inicializacion en un respaldo a CPU, segun indica la propia model card.
- Salida limitada a las 80 clases de COCO; no detecta categorias fuera de ese conjunto.
- Numero maximo de detecciones fijo por variante (`Q=100` o `Q=300`); escenas muy pobladas pueden requerir la variante de 300.
- Riesgo de sesgo heredado del dataset COCO y del modelo upstream: no se documentan analisis de sesgo ni de robustez en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion de avisos; no se indican restricciones adicionales.
- No se publican latencias, consumo energetico ni metricas por tamano de objeto, por lo que la evaluacion en produccion requiere medicion propia en el dispositivo objetivo.
- El repositorio figura con 0 descargas y 0 likes y fechas de creacion en 2026; conviene verificar la vigencia y el soporte de la version de MediaPipe requerida (v1.5.0+).

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/MediaPipe-ObjectDetector-RFDETR-Nano
- Documentacion de MediaPipe Object Detector: https://developers.google.com/edge/mediapipe/solutions/vision/object_detector
- MediaPipe Solutions: https://developers.google.com/edge/mediapipe/solutions/
- Repositorio MediaPipe en GitHub: https://github.com/google-ai-edge/mediapipe
- RF-DETR upstream (Roboflow): https://github.com/roboflow/rf-detr
- LiteRT: https://developers.google.com/edge/litert
