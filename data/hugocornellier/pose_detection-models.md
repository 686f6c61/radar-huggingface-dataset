# hugocornellier/pose_detection-models

## Resumen

`pose_detection-models` es un repositorio espejo (mirror) de los ficheros `.tflite` empleados por el paquete Flutter `pose_detection`, mantenido por el usuario `hugocornellier`. No es un modelo entrenado por el autor: cada fichero replica byte a byte (mismo SHA-256) los assets publicados en las releases del repositorio GitHub `hugocornellier/pose_detection`, concretamente la release `models-v3` (usada por las versiones 4.0.0 y posteriores del paquete) mas `yolov8n_float32.tflite` de `models-v1`, que las versiones modernas ya no emplean.

El conjunto resuelve un pipeline clasico de estimacion de pose: un detector de persona (YOLOX-tiny modificado, o YOLOv8n en versiones antiguas) que recorta la region de interes y tres modelos BlazePose GHUM 3D (lite, full y heavy) que predicen los puntos clave del cuerpo. Los tamanos oscilan entre 2,8 MB y 27,7 MB, lo que los hace adecuados para inferencia en dispositivo movil.

Su relevancia practica radica en que permite consumir los modelos sin depender de las releases de GitHub y con trazabilidad de licencias: tres ficheros son Apache 2.0 y uno (YOLOv8n) es AGPL 3.0, una distincion critica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de persona (YOLOX-tiny o YOLOv8n, CNN) + estimador de keypoints BlazePose GHUM 3D (CNN) |
| Parametros totales | no disponible (no se publican recuentos de parametros; solo tamanos de fichero) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision, no secuenciales) |
| Tipos de cuantizacion | float32 (YOLOX-tiny, YOLOv8n); los `pose_landmark_*` provienen de ficheros `.task` float16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 para los tres `pose_landmark_*` y `yolox_tiny_person_512_float32.tflite`; AGPL 3.0 para `yolov8n_float32.tflite` |
| Formato de pesos | TensorFlow Lite (`.tflite`), libreria `litert` |

Tabla de ficheros del repositorio:

| Fichero | Tamano (bytes) | Licencia | Origen |
|---|---:|---|---|
| `pose_landmark_lite.tflite` | 2.818.390 | Apache 2.0 | MediaPipe `pose_landmarker_lite.task` v1 float16 |
| `pose_landmark_full.tflite` | 6.438.874 | Apache 2.0 | MediaPipe `pose_landmarker_full.task` v1 float16 |
| `pose_landmark_heavy.tflite` | 27.704.918 | Apache 2.0 | MediaPipe `pose_landmarker_heavy.task` v1 float16 |
| `yolox_tiny_person_512_float32.tflite` | 20.328.904 | Apache 2.0 | Megvii `yolox_tiny.onnx` 0.1.1rc0, modificado |
| `yolov8n_float32.tflite` | 12.865.523 | AGPL 3.0 | Ultralytics `yolov8n.pt`, exportado con Ultralytics 8.3.224 |

## Arquitectura y entrenamiento

El pipeline combina un detector de persona con un estimador de landmarks. `yolox_tiny_person_512_float32.tflite` deriva de `yolox_tiny.onnx` de Megvii: se convirtio de ONNX a TFLite float32, se cambio la entrada de 416x416 a 512x512, se plegaron en el grafo la conversion de entrada y la decodificacion de cajas, y la salida se redujo a la clase `person` de COCO. Los pesos no se reentrenaron; Megvii los entreno sobre COCO train2017. `yolov8n_float32.tflite` es una exportacion directa de `yolov8n.pt` con Ultralytics 8.3.224, entrada 640x640, float32 y sin NMS embebido; los pesos no se modificaron y el entrenamiento original usa COCO con 80 clases (el paquete emplea la clase `person`).

Los tres modelos `pose_landmark_*` son los detectores de landmarks `pose_landmarks_detector.tflite` extraidos de los ficheros `.task` oficiales de MediaPipe (variantes lite, full y heavy, v1 float16), sin modificar y bajo Apache 2.0 de Google. Corresponden a la arquitectura BlazePose GHUM 3D. No hay informacion sobre tecnicas de regularizacion, subconjuntos de datos adicionales ni fases de ajuste fino mas alla de lo indicado.

## Capacidades

- Deteccion de personas en imagen: `yolox_tiny_person_512_float32.tflite` devuelve cajas de la clase `person`; `yolov8n_float32.tflite` devuelve las 80 clases de COCO sin NMS (requiere post-procesado de supresion de no maximos en el cliente).
- Estimacion de keypoints corporales: los tres modelos BlazePose GHUM 3D predicen landmarks 2D/3D del cuerpo humano sobre el recorte de persona.
- Tres niveles de coste/precision: variante lite (2,8 MB), full (6,4 MB) y heavy (27,7 MB), seleccionables segun el presupuesto de computo.
- Inferencia en dispositivo mediante TensorFlow Lite / LiteRT, sin dependencias de servidor.
- Integracion con Flutter a traves del paquete `pose_detection` de pub.dev.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un conjunto de modelos de vision puramente tensorial.

## Casos de uso

- Aplicaciones moviles de fitness y yoga: el paquete Flutter ejecuta deteccion de persona y landmarks en el dispositivo con los modelos lite o full (2,8 a 6,4 MB), lo que permite corregir posturas en tiempo real sin subir video a la nube.
- Rehabilitacion fisica y telemedicina: los landmarks de BlazePose GHUM 3D permiten medir angulos articulares (rodilla, hombro, codo) para cuantificar rangos de movimiento y progreso del paciente en sesiones domesticas.
- Analisis deportivo y biomecanico: la variante heavy (27,7 MB) ofrece mayor precision de landmarks para estudiar la tecnica de carrera, salto o lanzamiento en grabaciones de video, donde el coste computacional no es critico.
- Control gestual e interfaces sin contacto: usar los landmarks de manos, brazos y cabeza como entrada para sistemas de interaccion en pantallas tactiles, kioscos o entornos sanitarios donde no conviene tocar superficies.
- Seguridad laboral y deteccion de caidas: el detector de persona combinado con los landmarks permite estimar la orientacion del cuerpo y disparar alertas ante posturas de suelo prolongadas en videovigilancia industrial o residencias.
- Animacion y motion capture de bajo coste: extraer esqueletos 2D/3D desde video monoculo para previsualizacion de animaciones o para alimentar rigs en herramientas de creacion, usando la variante full como compromiso de calidad y tamano.
- Prototipado offline en Flutter: el mirror permite fijar las versiones exactas de los binarios (con SHA-256 verificable) en un pipeline de build reproducible, evitando depender de las releases de GitHub o de los asset de MediaPipe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tamanos de fichero, hashes SHA-256, licencias y origenes de los modelos; no incluye metricas de precision (por ejemplo, OKS/AP en COCO, PCK o MPJPE) ni comparaciones cuantitativas entre las variantes lite, full y heavy.

## Requisitos de hardware

- Inferencia en CPU, GPU movil (NNAPI, GPU delegate de TFLite) o aceleradores LiteRT; todos los modelos estan en formato `.tflite`, pensados para ejecucion en dispositivo.
- VRAM/RAM: no disponible como cifra publicada. Como referencia por tamano de fichero, la variante lite (2,8 MB) es apta para telefonos de gama baja; la pareja YOLOX-tiny (20,3 MB) + heavy (27,7 MB) ronda los 48 MB de pesos en float32, mas buffers de activacion en float32, lo que la excluye de dispositivos muy limitados.
- GPU de escritorio o servidor: no es el escenario objetivo, pero pueden ejecutarse con el interprete de TFLite en CPU o con delegados GPU; no hay requisitos de A100, H100 ni RTX 4090 documentados.
- Consumer GPU: no aplica de forma relevante; el consumo de memoria (decenas de MB) cabe en cualquier GPU integrada o discreta.
- Opciones de despliegue: intérprete de TensorFlow Lite / LiteRT, delegados GPU/NNAPI/XNNPACK y el paquete `pose_detection` de Flutter. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision TFLite.
- Latencia y throughput: no disponibles. Dependen del dispositivo, del delegado y del tamano de entrada (512x512 para YOLOX-tiny, 640x640 para YOLOv8n).

## Comparativa con modelos similares

| Modelo | Tamano | Tarea | Licencia | Formato | Disponibilidad |
|---|---:|---|---|---|---|
| `pose_landmark_lite.tflite` (este repo) | 2,8 MB | Keypoints corporales (BlazePose) | Apache 2.0 | TFLite | HF + MediaPipe |
| `pose_landmark_full.tflite` (este repo) | 6,4 MB | Keypoints corporales (BlazePose) | Apache 2.0 | TFLite | HF + MediaPipe |
| `pose_landmark_heavy.tflite` (este repo) | 27,7 MB | Keypoints corporales (BlazePose) | Apache 2.0 | TFLite | HF + MediaPipe |
| `yolox_tiny_person_512_float32.tflite` | 20,3 MB | Deteccion de persona | Apache 2.0 | TFLite | HF + Megvii YOLOX |
| `yolov8n_float32.tflite` | 12,9 MB | Deteccion (80 clases COCO) | AGPL 3.0 | TFLite | HF + Ultralytics |
| MediaPipe Pose Landmarker (`.task` oficial) | equivalente a los anteriores | Deteccion + keypoints | Apache 2.0 | `.task` | storage.googleapis.com |
| MoveNet (TensorFlow Hub) | no disponible | Keypoints corporales | Apache 2.0 | SavedModel/TFLite | TF Hub |

No se dispone de datos de rendimiento publicados para comparar variantes; la comparativa se limita a tamano, licencia, formato y origen.

## Limitaciones y advertencias

- El repositorio es un mirror de binarios, no un modelo entrenado ni documentado por el autor: no incluye recuentos de parametros, datasets de evaluacion ni metricas de precision.
- Riesgo de alucinacion no aplica como tal, pero si errores de deteccion: oclusiones, personas parcialmente en el encuadre, poses atipicas y escenas con multitud degradan tanto las cajas como los landmarks.
- `yolov8n_float32.tflite` esta bajo AGPL 3.0: cualquier uso comercial o en producto de codigo cerrado exige cumplir la AGPL en su totalidad o adquirir una licencia enterprise de Ultralytics.
- El resto de ficheros son Apache 2.0, pero `yolox_tiny_person_512_float32.tflite` es una modificacion de un modelo de Megvii: las obligaciones de notificacion (seccion 4(b) de Apache 2.0) se recogen en el fichero `NOTICE` del repositorio y conviene conservarlo al redistribuir.
- Los ficheros `pose_landmark_*` provienen de los `.task` de MediaPipe sin modificar; el uso esta sujeto a los terminos de Google MediaPipe y a la model card de BlazePose GHUM 3D.
- Al proceder de ficheros float16, la precision numerica de los landmarks es la del original de MediaPipe; no se ha realizado una conversion adicional documentada.
- `yolov8n_float32.tflite` se exporto sin NMS embebido: el cliente debe implementar la supresion de no maximos o se obtendran cajas duplicadas.
- `yolov8n_float32.tflite` no lo usan las versiones 4.0.0 y posteriores del paquete; se incluye solo por compatibilidad con versiones antiguas.
- Las entradas estan fijadas a 512x512 (YOLOX-tiny) y 640x640 (YOLOv8n): no se documenta soporte de resoluciones dinamicas.
- No hay datos publicados de sesgos por color de piel, genero o vestimenta; en aplicaciones sensibles conviene validar sobre conjuntos propios.

## Enlaces

- [Hugging Face: hugocornellier/pose_detection-models](https://huggingface.co/hugocornellier/pose_detection-models)
- [Repositorio GitHub hugocornellier/pose_detection](https://github.com/hugocornellier/pose_detection)
- [Release models-v3](https://github.com/hugocornellier/pose_detection/releases/tag/models-v3)
- [Release models-v1](https://github.com/hugocornellier/pose_detection/releases/tag/models-v1)
- [Paquete Flutter pose_detection (pub.dev)](https://pub.dev/packages/pose_detection)
- [LICENSE.md del repositorio](https://huggingface.co/hugocornellier/pose_detection-models/blob/main/LICENSE.md)
- [NOTICE del repositorio](https://huggingface.co/hugocornellier/pose_detection-models/blob/main/NOTICE)
- [Model card de BlazePose GHUM 3D (Google)](https://storage.googleapis.com/mediapipe-assets/Model%20Card%20BlazePose%20GHUM%203D.pdf)
- [Guia de MediaPipe Pose Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker)
- [Pose Landmarker full v1 float16](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/1/pose_landmarker_full.task)
- [Pose Landmarker heavy v1 float16](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_heavy/float16/1/pose_landmarker_heavy.task)
- [Pose Landmarker lite v1 float16](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task)
- [Megvii YOLOX](https://github.com/Megvii-BaseDetection/YOLOX) y [release 0.1.1rc0](https://github.com/Megvii-BaseDetection/YOLOX/releases/download/0.1.1rc0/yolox_tiny.onnx)
- [Licencia Apache 2.0 de Megvii YOLOX](https://github.com/Megvii-BaseDetection/YOLOX/blob/main/LICENSE)
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) y [repositorio de assets v8.3.0](https://github.com/ultralytics/assets/releases/tag/v8.3.0)
- [Licencia AGPL 3.0 de Ultralytics](https://github.com/ultralytics/ultralytics/blob/main/LICENSE)
- [Licencias comerciales de Ultralytics](https://www.ultralytics.com/license)
- [Terminos de uso de COCO](https://cocodataset.org/#termsofuse)
