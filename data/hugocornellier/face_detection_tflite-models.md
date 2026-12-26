# hugocornellier/face_detection_tflite-models

## Resumen

`hugocornellier/face_detection_tflite-models` es un repositorio espejo (mirror) que empaqueta los ficheros `.tflite` empleados por el paquete Flutter `face_detection_tflite`. Su contenido no es un modelo unico, sino una coleccion de 12 ficheros TensorFlow Lite (formato LiteRT) orientados a vision por computador sobre rostros: deteccion facial, mallas de puntos faciales (landmarks), iris, blendshapes, segmentacion de personas y reidentificacion facial.

Once de los doce ficheros son modelos de Google MediaPipe redistribuidos sin modificaciones; el restante, `intel0095_float32.tflite`, es una conversion a float32 del modelo `face-reidentification-retail-0095` de Intel procedente del Open Model Zoo de OpenVINO. Todos los ficheros se publican bajo licencia Apache 2.0 y son copias byte a byte de los assets del release `models-v2` del repositorio GitHub del autor.

Su relevancia practica radica en que agrupa en un unico lugar los modelos necesarios para construir pipelines de analisis facial en dispositivos moviles y entornos con recursos limitados: los ficheros mas pequenos (deteccion frontal, 229 KB) pueden ejecutarse en CPU en tiempo real, mientras que los mayores (segmentacion multiclase, 16,4 MB) cubren tareas de mayor coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales (BlazeFace, FaceMesh/MobileNet y variantes MobileNet-SE) convertidas a TensorFlow Lite / LiteRT |
| Parametros totales | No disponible (el repositorio publica tamanos de fichero, no recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | Float16, float32 y modelos sparse; no se documentan variantes int8 |
| Idiomas soportados | No aplica (modelos de imagen) |
| Licencia | Apache 2.0 (todos los ficheros) |
| Formato de pesos | TensorFlow Lite (`.tflite`), libreria `litert` |

Inventario de ficheros incluidos:

| Fichero | Tamano | Origen |
|---|---:|---|
| `face_detection_short_range.tflite` | 229.032 B | MediaPipe |
| `face_detection_front.tflite` | 229.032 B | Identico a `face_detection_short_range.tflite` |
| `face_detection_back.tflite` | 315.332 B | MediaPipe |
| `face_detection_full_range.tflite` | 1.083.984 B | MediaPipe |
| `face_detection_full_range_sparse.tflite` | 680.736 B | MediaPipe |
| `face_landmark.tflite` | 2.439.440 B | MediaPipe |
| `iris_landmark.tflite` | 2.640.568 B | MediaPipe |
| `face_blendshapes.tflite` | 955.312 B | MediaPipe (extraido de `face_landmarker.task`, float16 v1) |
| `selfie_segmenter.tflite` | 249.537 B | MediaPipe (float16 v1) |
| `selfie_segmenter_landscape.tflite` | 250.177 B | MediaPipe (float16 v1) |
| `selfie_multiclass.tflite` | 16.371.837 B | MediaPipe (`selfie_multiclass_256x256`, float32 v1) |
| `intel0095_float32.tflite` | 4.500.984 B | Conversion de Intel `Mobilenet_se_focal_121000.pt` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrega artefactos preentrenados y documenta su procedencia con SHA-256. La deteccion facial corresponde a la familia BlazeFace de MediaPipe, con variantes de rango corto (`short_range`/`front`, 229 KB) y rango completo (`full_range`, 1,08 MB, y su version `sparse`, 681 KB). Las mallas faciales y el seguimiento de iris emplean las redes MobileNet de MediaPipe usadas en FaceMesh e IrisLandmarker. Los blendshapes provienen del miembro `face_blendshapes.tflite` de `face_landmarker.task` en su version float16 v1. La segmentacion de personas usa `selfie_segmenter` (float16) y `selfie_multiclass_256x256` (float32, 256x256).

`intel0095_float32.tflite` es una modificacion del checkpoint PyTorch `Mobilenet_se_focal_121000.pt` de Intel, base de `face-reidentification-retail-0095`. La conversion anade un wrapper de entrada y transforma la red a TensorFlow Lite float32 sin alterar los pesos. Intel no hace publica la composicion de los datos de entrenamiento de este modelo, y el `NOTICE` del repositorio indica explicitamente que se desconoce. No se documentan datos de entrenamiento, numero de tokens, tecnicas de RLHF/DPO ni innovaciones como decodificacion especulativa, por tratarse de modelos de vision preentrenados de terceros.

## Capacidades

- Deteccion de rostros en imagen o video en dos rangos de distancia (corto y completo), con variantes optimizadas (`sparse`).
- Prediccion de mallas de puntos faciales (landmarks) con `face_landmark.tflite`.
- Seguimiento de iris y puntos oculares con `iris_landmark.tflite`.
- Estimacion de blendshapes faciales (expresiones) con `face_blendshapes.tflite`.
- Segmentacion binaria de persona frente a fondo y segmentacion multiclase (pelo, rostro, fondo, ropa, etc.) con `selfie_segmenter`, `selfie_segmenter_landscape` y `selfie_multiclass`.
- Extraccion de embeddings faciales para reidentificacion y reconocimiento con `intel0095_float32.tflite`.
- Ejecucion en dispositivo mediante LiteRT/TensorFlow Lite, con wrappers de MediaPipe y del paquete Flutter `face_detection_tflite`.
- Sin soporte de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no aplica a este tipo de modelos.

## Casos de uso

- Desbloqueo facial y verificacion en apps moviles: se combina `face_detection_short_range` para localizar el rostro con `intel0095_float32` para comparar embeddings frente a una referencia; la huella ligera (229 KB + 4,5 MB) permite ejecucion en CPU sin GPU.
- Efectos de realidad aumentada y filtros en tiempo real: `face_landmark` y `iris_landmark` alimentan la posicion de ojos y malla facial para anclar overlays, con pesos de 2,4-2,6 MB compatibles con moviles de gama media.
- Analisis de expresiones y comportamiento en videollamadas: `face_blendshapes` genera coeficientes de expresion para metricas de atencion, sonrisa o fatiga en aplicaciones de formacion y accesibilidad.
- Segmentacion de fondo y fondos virtuales: `selfie_segmenter` y `selfie_segmenter_landscape` obtienen mascaras persona/fondo de baja latencia; `selfie_multiclass` añade clases por region para retoque o sustitucion de fondo.
- Procesado masivo offline de imagenes: la redistribucion byte a byte con SHA-256 permite replantear pipelines de vision reproducibles en lotes sobre CPU, validando la integridad de cada asset antes de desplegar.
- Integracion en aplicaciones Flutter: el repositorio es el espejo exacto de los assets del paquete `face_detection_tflite`, por lo que sirve para compilaciones reproducibles, auditoria de licencias y despliegues sin dependencia del release de GitHub.
- Investigacion en biometria responsable y deteccion de vida: los modelos de deteccion y reidentificacion permiten prototipar deteccion de suplantacion, siempre con las salvaguardas indicadas en el apartado de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo documenta tamanos de fichero y hashes SHA-256, sin metricas de precision (por ejemplo, MAP de deteccion o accuracy de reidentificacion) ni datos de latencia.

## Requisitos de hardware

- Inferencia en CPU y en dispositivos moviles como escenario principal, al estar diseñados para LiteRT/TensorFlow Lite.
- Ficheros de deteccion y segmentacion ligeros: `face_detection_short_range` (229 KB), `selfie_segmenter` (250 KB) y `face_detection_back` (315 KB) caben holgadamente en memoria de cualquier telefono.
- Segmentador multiclase: `selfie_multiclass.tflite` (16,4 MB en float32) es el asset mas pesado y aun asi es ejecutable en moviles, aunque con mayor consumo de memoria y latencia.
- Reidentificacion facial: `intel0095_float32.tflite` (4,5 MB) puede ejecutarse en GPU consumer (RTX 4090, RTX 3060) sin problemas de VRAM; no requiere aceleradores de centro de datos.
- Opciones de despliegue: runtime LiteRT/TensorFlow Lite en Android, iOS, Linux y web; wrappers de MediaPipe y del paquete Flutter `face_detection_tflite`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de vision `.tflite`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (espejo MediaPipe + Intel0095) | Deteccion, landmarks, iris, blendshapes, segmentacion y reidentificacion en `.tflite` | 12 ficheros, de 229 KB a 16,4 MB | Apache 2.0 | Hugging Face y GitHub |
| MediaPipe Face Landmarker (`face_landmarker.task`) | Todo-en-uno de deteccion y landmarks en un solo `.task` | No disponible en la informacion | Apache 2.0 | MediaPipe / Google |
| OpenVINO `face-reidentification-retail-0095` | Reidentificacion facial en formato OpenVINO IR | No disponible en la informacion | Apache 2.0 | Open Model Zoo |
| `mobilefacenet.tflite` (release `models-v1`) | Reidentificacion facial ligera | No disponible en la informacion | Apache 2.0 | Excluido del espejo (`SKIPPED.md`) |

La ventaja diferencial del repositorio es su caracter verificable: cada fichero coincide byte a byte con su origen y se publica el SHA-256 de cada asset, algo que no suelen ofrecer los repositorios comparables.

## Limitaciones y advertencias

- `intel0095_float32.tflite` es un modelo biometrico: su uso para identificar personas esta sujeto a normativas de proteccion de datos (por ejemplo, RGPD) y a controles de consentimiento, y no se debe desplegar en produccion sin evaluacion legal y tecnica.
- Intel no publica la composicion de los datos de entrenamiento de `face-reidentification-retail-0095`; el `NOTICE` lo advierte, por lo que no es posible auditar sesgos demograficos a partir de la documentacion.
- Los modelos MediaPipe redistribuidos son copias sin modificar de Google LLC: la licencia Apache 2.0 aplica con las condiciones de Google y las tarjetas de modelo de MediaPipe definen usos previstos y fuera de alcance.
- No hay metricas de precision, sesgo ni robustez publicadas para ninguno de los ficheros; la evaluacion sobre datos propios es obligatoria antes de produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos de deteccion en condiciones de baja iluminacion, oclusiones u angulos extremos, habitual en detectores BlazeFace.
- Sin soporte de idioma ni de texto: no sirve para tareas linguisticas.
- El repositorio no es un modelo entrenado por el autor; los datos de parametros, entrenamiento y benchmarks no existen en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugocornellier/face_detection_tflite-models
- Repositorio GitHub de origen y release `models-v2`: https://github.com/hugocornellier/face_detection_tflite/releases/tag/models-v2
- Paquete Flutter en pub.dev: https://pub.dev/packages/face_detection_tflite
- MediaPipe (Google AI Edge): https://github.com/google-ai-edge/mediapipe
- `face_landmarker.task` (float16, v1): https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
- `face_detection_short_range.tflite`: https://storage.googleapis.com/mediapipe-assets/face_detection_short_range.tflite
- `face_detection_full_range.tflite`: https://storage.googleapis.com/mediapipe-assets/modules/face_detection/face_detection_full_range.tflite
- `face_detection_full_range_sparse.tflite`: https://storage.googleapis.com/mediapipe-assets/modules/face_detection/face_detection_full_range_sparse.tflite
- `face_landmark.tflite`: https://storage.googleapis.com/mediapipe-assets/models/face_landmark.tflite
- `iris_landmark.tflite`: https://storage.googleapis.com/mediapipe-assets/iris_landmark.tflite
- `selfie_multiclass_256x256.tflite` (float32, v1): https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/1/selfie_multiclass_256x256.tflite
- `selfie_segmenter.tflite` (float16, v1): https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/1/selfie_segmenter.tflite
- `selfie_segmenter_landscape.tflite` (float16, v1): https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter_landscape/float16/1/selfie_segmenter_landscape.tflite
- Open Model Zoo `face-reidentification-retail-0095`: https://github.com/openvinotoolkit/open_model_zoo/blob/master/models/intel/face-reidentification-retail-0095/README.md
- Checkpoint PyTorch de Intel `Mobilenet_se_focal_121000.pt`: https://download.01.org/openvinotoolkit/open_model_zoo/training_toolbox_pytorch/models/fr/Mobilenet_se_focal_121000.pt
- MediaPipe BlazeFace Model Card (Short Range): https://storage.googleapis.com/mediapipe-assets/MediaPipe%20BlazeFace%20Model%20Card%20(Short%20Range).pdf
