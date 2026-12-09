# hugocornellier/object_detection-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo byte a byte de dos detectores de objetos EfficientDet-Lite en formato TensorFlow Lite (`.tflite`), los mismos que Google publica para la tarea MediaPipe Object Detector. El autor, hugocornellier, los redistribuye sin modificacion alguna para que el paquete Flutter `object_detection` pueda consumirlos desde Hugging Face. Cada fichero conserva el mismo SHA-256 que el asset original de la release `models-v1` del repositorio GitHub del autor.

Los modelos originales son EfficientDet-Lite0 y EfficientDet-Lite2, arquitecturas de deteccion de objetos derivadas de EfficientDet (Tan, Pang y Le, CVPR 2020) y entrenadas sobre COCO. EfficientDet-Lite0 pesa unos 13,8 MB y EfficientDet-Lite2 unos 23,1 MB, ambos en precision float32 y sin cuantizar. Estan pensados para inferencia en dispositivo (edge), no para servidor, y su relevancia aqui es practica: ofrecen deteccion de objetos ligera y lista para usar en movil, web o escritorio mediante LiteRT/TFLite y MediaPipe.

La ficha se centra, por tanto, en lo que realmente aporta el repositorio: artefactos de deteccion listos para produccion en entornos con recursos limitados, con licencia Apache 2.0 y trazabilidad verificable mediante hashes. No hay pesos de lenguaje, tokenizador ni ventana de contexto que describir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite (detector de objetos de una etapa, backbone tipo EfficientNet-Lite con BiFPN) |
| Parametros totales | no disponible (el autor no publica recuento; el tamano del fichero es 13,8 MB para Lite0 y 23,1 MB para Lite2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | solo float32 en este repositorio; no se incluyen variantes int8 ni float16 |
| Idiomas soportados | no disponible (no procesa texto; las clases detectadas son las 80 categorias de COCO en ingles) |
| Licencia | Apache-2.0 (Copyright Google LLC) |
| Formato de pesos | TensorFlow Lite (`.tflite`), consumible via LiteRT y MediaPipe |

## Arquitectura y entrenamiento

EfficientDet-Lite es la variante optimizada para dispositivo de EfficientDet. Combina un backbone EfficientNet-Lite con una red de fusion de caracteristicas bidireccional (BiFPN) y cabezas de clasificacion y regresion de cajas ancladas. La version Lite reduce el coste computacional respecto a EfficientDet estandar mediante operaciones compatibles con aceleradores moviles (por ejemplo, convoluciones separables en profundidad y ausencia de operaciones no soportadas por TFLite). Los dos ficheros del repositorio corresponden a las escalas Lite0 (la mas rapida y pequena) y Lite2 (mayor precision a costa de tamano y latencia).

El entrenamiento se realizo sobre el dataset COCO, segun indica la model card. No se documenta en la informacion disponible el numero de imagenes, epocas, aumentos de datos ni si hubo destilacion o ajuste fino adicional; el autor solo confirma que los ficheros son copias sin reentrenar, cuantizar ni podar. La innovacion relevante no esta en el entrenamiento sino en el empaquetado: modelos float32 listos para LiteRT/MediaPipe con hashes SHA-256 verificables y redistribucion bajo Apache 2.0.

## Capacidades

- Deteccion de objetos en imagenes con las 80 clases de COCO (persona, vehiculo, animales, utensilios, etc.).
- Salida de cajas delimitadoras con etiqueta de clase y puntuacion de confianza.
- Inferencia en dispositivo mediante LiteRT (antiguo TensorFlow Lite) y la tarea MediaPipe Object Detector.
- Dos puntos de operacion: Lite0 para maxima velocidad y Lite2 para mayor precision.
- Integracion en Flutter a traves del paquete `object_detection`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No incluye modo thinking, vision generativa, audio ni segmentacion.

## Casos de uso

- Deteccion de personas y objetos en apps moviles Flutter: el paquete `object_detection` carga estos `.tflite` y ejecuta inferencia en el dispositivo, adecuado para funciones de camara en tiempo real sin enviar imagenes a un servidor.
- Conteo de objetos en retail o inventario: Lite2 ofrece mejor precision para contar productos o personas en estanterias y pasillos, con latencia aceptable en movil.
- Moderacion basica de imagenes subidas por usuarios: filtrar contenido por clases COCO (por ejemplo, deteccion de personas) antes de un analisis mas costoso en servidor.
- Vision en dispositivos de bajo consumo (Raspberry Pi, moviles de gama media): Lite0 prioriza velocidad y tamano reducido para pipelines continuos de camara.
- Preprocesado en aplicaciones de accesibilidad: localizar objetos y personas para describir escenas o guiar navegacion asistida en el dispositivo.
- Prototipado rapido de pipelines de vision: al ser artefactos verificables con SHA-256 y Apache 2.0, sirven para validar integraciones LiteRT/MediaPipe antes de entrenar un detector propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mAP, latencia ni comparativas numericas; solo referencia el paper de EfficientDet (arXiv:1911.09070) y los enlaces oficiales de MediaPipe.

## Requisitos de hardware

- VRAM estimada: no disponible; son modelos de inferencia en dispositivo, no pensados para GPU de servidor.
- GPU recomendadas: no aplica en el sentido habitual; se ejecutan en CPU movil, GPU integrada o aceleradores como NNAPI, Core ML o GPU delegate de LiteRT.
- Cabe en cualquier dispositivo con unos pocos MB de RAM libre: Lite0 ocupa 13,8 MB de fichero y Lite2 23,1 MB, mas el overhead del runtime.
- Opciones de despliegue: LiteRT/TFLite (interprete o delegates), MediaPipe Object Detector, paquete Flutter `object_detection`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite0 (este repo) | no disponible (13,8 MB) | no aplica | no disponible | Apache-2.0 | Hugging Face, MediaPipe |
| EfficientDet-Lite2 (este repo) | no disponible (23,1 MB) | no aplica | no disponible | Apache-2.0 | Hugging Face, MediaPipe |
| SSD MobileNet V2 (TFLite) | no disponible | no aplica | no disponible | Apache-2.0 | TensorFlow Hub / MediaPipe |
| YOLOv8n | no disponible | no aplica | no disponible | AGPL-3.0 (según variante) | Ultralytics |

No se dispone de datos numericos comparativos en la informacion proporcionada; la tabla solo contrasta disponibilidad y licencia.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; cualquier objeto fuera de ese vocabulario no se reconocera correctamente.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones.
- Los ficheros son float32 sin cuantizar; en dispositivos muy limitados puede ser necesario convertir a int8 por cuenta propia, lo que alteraria los hashes y la equivalencia con el original.
- La precision y el sesgo heredan los del dataset COCO y del entrenamiento original de Google; no se documentan evaluaciones de sesgo en la informacion disponible.
- Riesgo de falsos positivos y negativos en condiciones de poca luz, oclusion o dominios distintos de COCO.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright de Google LLC y el fichero NOTICE.
- El repositorio es un espejo: no hay garantia de mantenimiento ni de actualizacion a nuevas versiones upstream.
- Las anotaciones COCO son CC BY 4.0 y las imagenes estan sujetas a los terminos de Flickr; conviene revisarlos si se redistribuyen datos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugocornellier/object_detection-models
- Release original `models-v1`: https://github.com/hugocornellier/object_detection/releases/tag/models-v1
- Repositorio GitHub del autor: https://github.com/hugocornellier/object_detection
- Paquete Flutter: https://pub.dev/packages/object_detection
- Paper EfficientDet: https://arxiv.org/abs/1911.09070
- Implementacion de referencia: https://github.com/google/automl
- Guia MediaPipe Object Detector: https://ai.google.dev/edge/mediapipe/solutions/vision/object_detector
- EfficientDet-Lite0 upstream: https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite0/float32/1/efficientdet_lite0.tflite
- EfficientDet-Lite2 upstream: https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite2/float32/1/efficientdet_lite2.tflite
- Terminos de uso de COCO: https://cocodataset.org/#termsofuse
