# lightcella/face-pipeline-ncnn

## Resumen

Lightcella Face Models (ncnn) es un repositorio de conversiones al formato ncnn de tres modelos de vision para procesamiento facial: un detector de rostros (YuNet), un refinador de 478 puntos clave (MediaPipe Face Mesh) y un extractor de embeddings faciales de 512 dimensiones (GhostFaceNet W1.3 S2 ArcFace). Lo publica el usuario lightcella y esta orientado a inferencia en dispositivo (on-device) sobre hardware de baja potencia, como Raspberry Pi 4 o NAS, donde ncnn ofrece mejor rendimiento que alternativas como ONNX Runtime.

No se trata de un modelo entrenado desde cero, sino de una redistribucion de pesos convertidos (tf2onnx, onnxsim y pnnx) y validados frente a sus referencias ONNX en onnxruntime. El pipeline cubre el flujo completo de reconocimiento facial: deteccion, extraccion de landmarks y generacion de embeddings, con un peso total inferior a 13 MB entre los tres componentes.

Su relevancia radica en ofrecer una alternativa ligera y con licencias permisivas (dos MIT y una Apache-2.0) para pipelines de vision facial en entornos sin GPU, donde el coste computacional y el tamano del binario son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YuNet, Face Mesh, GhostFaceNet) convertidas a ncnn |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible (pesos ncnn en formato param/bin) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | other (mixed-permissive: 2 MIT + 1 Apache-2.0) |
| Formato de pesos | ncnn (.param y .bin) |

Desglose por componente:

| Modelo | Ficheros | Tamano | Funcion | Licencia |
|---|---|---|---|---|
| YuNet | `detector/yunet_2023mar.ncnn.{param,bin}` | 0,22 MB | Deteccion facial | MIT (© 2020 Shiqi Yu) |
| Face Mesh | `refiner/mediapipe_facemesh_478.ncnn.{param,bin}` | 4,8 MB | 478 landmarks 3D | Apache-2.0 |
| GhostFaceNet | `embedder/ghostfacenet_w1.3_s2.ncnn.{param,bin}` | 8,1 MB | Embedding facial 512-d | MIT (© 2022 HamadYA) |

## Arquitectura y entrenamiento

Los tres componentes son redes neuronales convolucionales (CNN) ligeras, no transformers. YuNet es un detector facial de una sola etapa con cabeceras de clasificacion, objeto, bounding box y keypoints a tres strides (8, 16 y 32) sobre entradas de 640×640 en RGB. MediaPipe Face Mesh predice 478 landmarks 3D y un score de presencia a partir de un recorte facial de 256×256. GhostFaceNet W1.3 S2 es un extractor de embeddings entrenado con ArcFace que produce vectores de 512 dimensiones a partir de una cara alineada de 112×112.

No se ha realizado reentrenamiento: el repositorio contiene exclusivamente conversiones de formato. El proceso de conversion empleo tf2onnx, onnxsim y pnnx, y los modelos detector y refinador se validaron contra sus referencias ONNX en onnxruntime. Los artefactos originales, fijados con SHA-256, estan archivados en el repositorio `lightcella/face-pipeline-sources`. Los nombres de blobs siguen la convencion de pnnx (`in0` / `out0…`).

## Capacidades

- Deteccion de rostros con bounding boxes, score de confianza y keypoints faciales (YuNet, entrada 640×640).
- Extraccion de 478 landmarks faciales 3D mas score de presencia (Face Mesh, entrada 256×256).
- Generacion de embeddings faciales de 512 dimensiones para reconocimiento y verificacion (GhostFaceNet, entrada 112×112).
- Inferencia en CPU sobre hardware de baja potencia mediante ncnn (Raspberry Pi 4, NAS).
- Pipeline completo de reconocimiento facial combinando los tres modelos.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Control de acceso en dispositivos embebidos: el pipeline completo (deteccion, landmarks y embedding) se ejecuta en una Raspberry Pi 4 sin GPU, comparando el embedding de 512 dimensiones contra una base de plantillas para autenticar usuarios.
- Organizacion automatica de fotos en un NAS: YuNet detecta caras en lotes de imagenes y GhostFaceNet agrupa fotografias por identidad sin salir del dispositivo, evitando enviar imagenes a la nube.
- Verificacion de identidad en kioscos: Face Mesh extrae landmarks para comprobar vivacidad basica (parpadeo, orientacion) y GhostFaceNet confirma la identidad frente a una plantilla registrada.
- Etiquetado de landmarks para efectos o filtros en tiempo real: los 478 puntos de Face Mesh permiten superponer graficos o medir expresiones en aplicaciones de video en tiempo real sobre CPU.
- Analisis de aforo y presencia: YuNet detecta y cuenta rostros en flujos de camara con un coste de 0,22 MB de modelo, adecuado para vigilancia de bajo consumo en dispositivos IoT.
- Preprocesado para pipelines de vision mayores: los recortes alineados y los embeddings generados pueden alimentar modelos posteriores de clasificacion de atributos o emociones en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el detector y el refinador se validaron frente a sus referencias ONNX en onnxruntime, sin cifras de precision ni latencia.

## Requisitos de hardware

- VRAM: no aplica; los modelos estan pensados para inferencia en CPU con ncnn.
- GPU recomendadas: no disponibles; el caso de uso declarado es hardware de baja potencia sin GPU (Raspberry Pi 4, NAS).
- Cabe en cualquier dispositivo con CPU moderna: el peso total de los tres modelos es inferior a 13 MB.
- Opciones de despliegue: ncnn (framework nativo de los pesos); no se distribuyen pesos en GGUF, safetensors ni ONNX en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Funcion | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet (este repo, ncnn) | Deteccion facial | 0,22 MB | ncnn | MIT | Hugging Face |
| OpenCV Zoo YuNet (ONNX) | Deteccion facial | no disponible | ONNX | MIT | GitHub OpenCV Zoo |
| MediaPipe Face Mesh (este repo, ncnn) | 478 landmarks | 4,8 MB | ncnn | Apache-2.0 | Hugging Face |
| MediaPipe Face Landmarker (original) | 478 landmarks | no disponible | task/TFLite | Apache-2.0 | Google MediaPipe |
| GhostFaceNet W1.3 S2 (este repo, ncnn) | Embedding 512-d | 8,1 MB | ncnn | MIT | Hugging Face |
| GhostFaceNets W1.3 S2 (original) | Embedding 512-d | no disponible | TensorFlow/Keras | MIT | GitHub HamadYA |

La ventaja diferencial de este repositorio es el formato ncnn, optimizado para CPU en dispositivos embebidos, y la agregacion de los tres modelos en un unico pipeline con licencias permisivas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no dispone de contexto, generacion de texto ni capacidades multilingues.
- Los pesos son conversiones sin reentrenamiento; cualquier limitacion de los modelos originales (sesgos de deteccion por iluminacion, pose, oclusion o demografia) se hereda.
- La licencia del repositorio es `other` (mixed-permissive): cada subdirectorio lleva su propia licencia (dos MIT y una Apache-2.0) y es obligatorio respetar la atribucion a los autores originales.
- No se publican metricas de precision ni de latencia; antes de usar en produccion conviene validar el pipeline frente a los modelos ONNX de referencia.
- El pipeline asume entradas RGB con tamanos fijos (640×640, 256×256 y 112×112); requiere preprocesado y alineacion correctos para obtener embeddings utiles.
- No se especifican tecnicas de cuantizacion ni variantes int8; el rendimiento real dependera del soporte de ncnn en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lightcella/face-pipeline-ncnn
- Fuentes archivadas con SHA-256: https://huggingface.co/lightcella/face-pipeline-sources
- OpenCV Zoo YuNet: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- GhostFaceNets (HamadYA): https://github.com/HamadYA/GhostFaceNets
- ncnn (Tencent): https://github.com/Tencent/ncnn
