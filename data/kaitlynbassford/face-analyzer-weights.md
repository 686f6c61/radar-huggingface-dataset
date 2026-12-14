# kaitlynbassford/face-analyzer-weights

## Resumen

`face-analyzer-weights` es un repositorio espejo de pesos de visión por computador para análisis facial, mantenido por el usuario kaitlynbassford. No es un modelo único entrenado por el autor, sino un conjunto de 15 ficheros de modelos preentrenados de terceros (detección de rostro, landmarks, edad, género, emoción, mascarilla, colorización y reconstrucción 3D) empaquetados para la aplicación `multimodel-face-analyzer`.

El repositorio existe para que dicha aplicación pueda descargar sus dependencias de forma verificable (con comprobación de sha256 contra un manifiesto) y con licencias claras. Solo se incluyen ficheros cuyas licencias permiten redistribución (MIT, Apache-2.0, BSD-2-Clause, CC BY 4.0 o Intel BSD-style); los pesos con licencias restrictivas o ambiguas no se replican y se obtienen de su fuente original.

Con 0,4 GB de tamaño total, 0 descargas y 0 likes en el momento de la consulta, se trata de un repositorio auxiliar de infraestructura más que de un modelo publicable. Su relevancia es práctica: agrupa en un solo lugar un pipeline completo de análisis facial con licencias auditadas, algo poco común en este tipo de utilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: CNN (RetinaFace MobileNet-0.25, FairFace, MiVOLO v2, FER+, mini-Xception, mask detector), MediaPipe Face/Hand Landmarker, Caffe (colorización), cascadas Haar |
| Parametros totales | No disponible (suma de 15 ficheros; el mayor es `colorization_release_v2.caffemodel` con ~129 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en precisión original (ONNX, safetensors, H5, Caffe, TFLite task) |
| Idiomas soportados | No aplica (visión); etiquetas de emoción y raza en inglés |
| Licencia | Mixta permisiva (`mixed-permissive`), con licencias por fichero: MIT, Apache-2.0, BSD-2-Clause, CC BY 4.0 e Intel License Agreement |
| Formato de pesos | ONNX, safetensors, H5 (Keras), Caffe (`.caffemodel` + `.prototxt`), MediaPipe `.task`, `.pbtxt`, `.npy`, `.mat`, `.xml` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: agrega pesos de proyectos upstream ya publicados. Cada fichero conserva su arquitectura original:

- **Detección de rostro:** `retinaface_mobilenet0.25.onnx` (RetinaFace con backbone MobileNet-0.25, ~1,77 MB) y `opencv_face_detector.pbtxt` (configuración del detector DNN de OpenCV).
- **Atributos demográficos:** `fairface_7class.onnx` (~85 MB, clasificador FairFace de 7 clases de raza más edad y género) y `mivolo_v2.safetensors` (~115 MB, MiVOLO v2 para estimación conjunta de edad y género).
- **Emoción:** `emotion_ferplus.onnx` (~35 MB, FER+ del ONNX Model Zoo) y `mini_xception_fer.h5` (~873 KB, mini-Xception entrenado sobre FER2013).
- **Landmarks y seguimiento:** `face_landmarker.task` (MediaPipe Face Landmarker, Face Mesh V2) y `hand_landmarker.task` (MediaPipe Hand Landmarker).
- **Otros:** `mask_detector.h5` (detección de mascarilla), `colorization_release_v2.caffemodel` + `.prototxt` + `pts_in_hull.npy` (colorización de Zhang et al., ECCV 2016), `haarcascade_eye.xml` (cascada Haar de ojos) y `BFM/similarity_Lm3D_all.mat` (plantilla de alineación de landmarks para reconstrucción 3D).

No hay información sobre datasets de entrenamiento propios, procesos de RLHF/DPO ni innovaciones técnicas del autor: la información disponible se limita a la procedencia y licencia de cada fichero.

## Capacidades

- Detección de rostros en imagen (RetinaFace MobileNet-0.25 y detector DNN de OpenCV).
- Estimación de edad, género y raza percibida (FairFace y MiVOLO v2).
- Clasificación de emoción facial en 8 clases (FER+ y mini-Xception).
- Extracción de landmarks faciales, estimación de mirada y liveness (MediaPipe Face Landmarker).
- Extracción de landmarks de mano (MediaPipe Hand Landmarker).
- Detección de mascarilla facial.
- Colorización de imágenes en escala de grises.
- Alineación de landmarks para reconstrucción facial 3D.
- Detección de ojos mediante cascada Haar.
- No incluye generación de texto, razonamiento, código, tool calling ni capacidades de agentes: es un conjunto de modelos de visión, no un LLM.

## Casos de uso

- **Verificación de identidad y control de acceso:** combinar RetinaFace para detección, MediaPipe Face Landmarker para landmarks y liveness, y MiVOLO v2 para estimar edad; útil en flujos de onboarding con comprobación de mayoría de edad.
- **Análisis de audiencia en retail:** usar FairFace y MiVOLO v2 para estimar distribución demográfica agregada de personas que pasan frente a una cámara, con fines estadísticos y no identificativos.
- **Moderación de contenido en redes sociales:** emplear el detector de rostros y el clasificador de emoción para señalar imágenes con expresiones potencialmente problemáticas antes de revisión humana.
- **Accesibilidad y experiencias interactivas:** integrar MediaPipe Face Landmarker y Hand Landmarker para control por gestos y seguimiento de mirada en aplicaciones de realidad aumentada o interfaces sin contacto.
- **Restauración y archivo fotográfico:** aplicar `colorization_release_v2` para colorear fotografías históricas en blanco y negro y `haarcascade_eye` para alineación previa.
- **Reconstrucción 3D facial:** usar `BFM/similarity_Lm3D_all.mat` junto con landmarks de MediaPipe para generar mallas 3D aproximadas de rostros en aplicaciones de avatares o efectos.
- **Cumplimiento de normativa de mascarillas:** el `mask_detector.h5` permite auditar imágenes de aforos o grabaciones para verificar uso de mascarilla en contextos donde sea obligatorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, latencia ni comparativas numéricas para ninguno de los ficheros.

## Requisitos de hardware

- **VRAM estimada:** el conjunto completo ocupa 0,4 GB en disco; en inferencia, cada modelo se carga por separado. Los modelos más pesados (`colorization_release_v2.caffemodel` ~129 MB, `mivolo_v2.safetensors` ~115 MB, `fairface_7class.onnx` ~85 MB) caben holgadamente en menos de 1 GB de VRAM.
- **GPU recomendadas:** cualquier GPU con al menos 2 GB de VRAM es suficiente; también funciona en CPU. Para procesamiento en tiempo real se recomienda una GPU de gama media (GTX 1660, RTX 3060) o superior.
- **Consumer GPU:** sí, cabe en cualquier GPU de consumo moderna e incluso en Raspberry Pi para los modelos ligeros (RetinaFace, MediaPipe, mini-Xception).
- **Opciones de despliegue:** ONNX Runtime (para los `.onnx`), MediaPipe (para los `.task`), OpenCV DNN (para `.pbtxt` y Caffe), TensorFlow/Keras (para los `.h5`), y el script `tools/fetch_models.py` del repositorio de la aplicación para descarga y verificación.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `face-analyzer-weights` | Conjunto de 15 modelos de visión facial | 0,4 GB total | Mixta permisiva por fichero | Hugging Face (espejo) |
| InsightFace (model pack) | Conjunto de modelos faciales (detección, reconocimiento, atributos) | Variable, cientos de MB | MIT en código; pesos con licencias variables | GitHub / pip |
| DeepFace | Framework que agrupa modelos de reconocimiento y atributos | Variable | Apache-2.0 (código) | GitHub / pip |
| MediaPipe Face Solutions | Suite de Google para detección, landmarks y atributos | Decenas de MB | Apache-2.0 | Google / pip |

No hay datos de rendimiento comparativo disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos en atributos demográficos:** FairFace y MiVOLO v2 estiman raza y género percibidos; estos modelos pueden reflejar sesgos de sus datasets de entrenamiento y su uso para decisiones sobre personas está sujeto a regulación (RGPD, AI Act).
- **Riesgo de error en estimación de edad:** la edad estimada por MiVOLO v2 y FairFace es aproximada y no debe usarse como única fuente en verificaciones legales de edad.
- **Licencias heterogéneas:** cada fichero tiene su propia licencia; antes de uso comercial hay que revisar caso por caso (especialmente `fairface_7class.onnx` bajo CC BY 4.0, que exige atribución, y `haarcascade_eye.xml` bajo Intel License Agreement).
- **Ficheros sin origen documentado:** la model card indica que el origen de la conversión ONNX de FairFace "no está registrado", lo que dificulta la trazabilidad completa.
- **No es un modelo de lenguaje:** no soporta generación de texto, razonamiento ni tool calling; no debe confundirse con un LLM.
- **Sin métricas publicadas:** no hay benchmarks ni evaluaciones de precisión en la información disponible, lo que impide estimar su rendimiento en producción sin pruebas propias.
- **Repositorio con 0 descargas y 0 likes:** no hay evidencia de uso comunitario ni de mantenimiento continuado más allá de la actualización de octubre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaitlynbassford/face-analyzer-weights
- Aplicación que lo consume: https://github.com/dpologdvinity/multimodel-face-analyzer
- RetinaFace (AMD): https://huggingface.co/amd/retinaface
- FairFace: https://github.com/dchen236/FairFace
- MiVOLO v2: https://huggingface.co/iitolstykh/mivolo_v2
- FER+ (ONNX Model Zoo): https://github.com/onnx/models/tree/main/validated/vision/body_analysis/emotion_ferplus
- mini-Xception FER: https://github.com/oarriaga/face_classification
- MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- Face Mask Detection: https://github.com/chandrikadeb7/Face-Mask-Detection
- Colorful Image Colorization: https://github.com/richzhang/colorization
- OpenCV face detector: https://github.com/opencv/opencv/tree/4.x/samples/dnn/face_detector
- Deep3DFaceRecon: https://github.com/sicxu/Deep3DFaceRecon_pytorch
