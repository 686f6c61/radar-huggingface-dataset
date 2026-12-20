# khkstudios/Meerkat

## Resumen

Meerkat es un prototipo en Python de reconocimiento facial por webcam para una unica persona inscrita, con seguimiento, rectangulo de confianza en vivo y medicion de distancia. Lo desarrolla khkstudios y no es un modelo de lenguaje: es una aplicacion de vision por computador que orquesta varios modelos preentrenados (YuNet para deteccion, SFace o AuraFace para embeddings, MiniFASNet para liveness, MediaPipe para manos y pose) bajo una licencia MIT propia.

El problema que resuelve es acotado y medible: determinar hasta que distancia puede la camara seguir identificando al usuario, con un pipeline de deteccion, tracking con filtro de Kalman e IoU, alineacion de 5 puntos, calculo de embeddings y fusion por promedio con bloqueo por histeresis. La distancia se estima con un modelo de camara pinhole y la salida se emite como overlay y eventos JSON.

Su relevancia es practica: todo el procesado ocurre en local, sin subir video a la nube, y los pesos se descargan de sus publicadores originales con verificacion SHA-256 en lugar de redistribuirse. La ficha se basa en la model card y en los metadatos del repositorio; no se han publicado benchmarks de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: YuNet (deteccion facial + 5 landmarks) + tracker Kalman/IoU + SFace o AuraFace (embeddings) + MiniFASNetV2 (liveness) + MediaPipe HandLandmarker y PoseLandmarker |
| Parametros totales | no disponible (no se especifican tamanos de los modelos individuales) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (vision por computador; ventana de frames en tiempo real) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (solo documentacion y mensajes de la aplicacion) |
| Licencia | MIT para el codigo propio; pesos con licencias propias (ver advertencias) |
| Formato de pesos | ONNX (YuNet, SFace, AuraFace, MiniFASNet) y modelos de MediaPipe |

## Arquitectura y entrenamiento

Meerkat no entrena ningun modelo propio. Es un orquestador que encadena componentes preentrenados: un detector YuNet que devuelve bounding box y cinco puntos faciales, un tracker basado en filtro de Kalman e IoU para mantener la identidad entre frames, una alineacion de cinco puntos, un extractor de embeddings (SFace de 128 dimensiones por defecto, con AuraFace-v1 de 512 dimensiones como backend opcional) y una comparacion por coseno maximo contra la galeria del usuario inscrito. Sobre esa base se anade fusion por promedio de embeddings con bloqueo por histeresis para evitar parpadeo en la decision de identidad, y un modelo pinhole para estimar distancia.

Los modelos auxiliares cubren liveness y anti-spoofing con MiniFASNetV2, seguimiento de 21 puntos de la mano con MediaPipe HandLandmarker v1 y estimacion de pose corporal con PoseLandmarker heavy/full v1, orientado a ajuste de bicicleta. La pila tecnica es Python 3.12 a 3.14, OpenCV 5.0, NumPy 2.x, ONNX y MediaPipe. La distribucion de pesos es bajo demanda mediante `meerkat fetch-models`, que descarga cada modelo desde su publicador original y lo valida con un SHA-256 fijado.

## Capacidades

- Deteccion facial en tiempo real con YuNet y extraccion de cinco landmarks.
- Reconocimiento y verificacion facial para una unica persona inscrita, con comparacion por coseno maximo.
- Seguimiento entre frames mediante filtro de Kalman e IoU, con bloqueo por histeresis para estabilidad.
- Deteccion de liveness y anti-spoofing con MiniFASNetV2.
- Seguimiento de manos de 21 puntos y reconocimiento de gestos con MediaPipe HandLandmarker.
- Estimacion de pose corporal con PoseLandmarker, orientada a bike fit.
- Medicion de distancia mediante modelo pinhole.
- Salida en tiempo real como overlay visual y eventos JSON.
- Ejecucion en local con enfoque de privacidad: el video no sale del equipo.
- Backend de embeddings intercambiable: SFace (128-d) o AuraFace-v1 (512-d).
- Soporte de plataformas: Ubuntu y macOS Apple Silicon en CI; Windows y Linux para gestos; Intel Mac sin rueda de MediaPipe.

## Casos de uso

- Control de acceso en puesto de trabajo: el modelo identifica al usuario inscrito en la webcam y aplica liveness con MiniFASNetV2 para rechazar fotos o pantallas, con bloqueo por histeresis que evita desbloqueos intermitentes.
- Medicion de distancia en escritorio: la estimacion pinhole permite avisar cuando el usuario se sienta demasiado cerca de la pantalla, un caso de ergonomia directamente cubierto por el pipeline.
- Ajuste de bicicleta (bike fit): PoseLandmarker heavy/full extrae la pose corporal y Meerkat la usa para evaluar angulos y postura del ciclista frente a la camara.
- Interaccion sin contacto con gestos: HandLandmarker de 21 puntos permite controlar una aplicacion mediante gestos de mano en lugar de raton o teclado.
- Prototipado de sistemas de verificacion biometrica: el pipeline completo (deteccion, alineacion, embedding, coseno maximo) sirve como referencia reproducible para evaluar umbrales y distancias de reconocimiento.
- Investigacion sobre anti-spoofing: la integracion de MiniFASNetV2 con deteccion y tracking facilita experimentos de liveness en condiciones controladas.
- Aplicaciones de privacidad en el borde: al ejecutarse en local y no redistribuir pesos, encaja en escenarios donde el video no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos ONNX y MediaPipe son ligeros y estan pensados para ejecucion en CPU en el borde.
- GPU recomendadas: no se especifican; el diseno apunta a portatiles con webcam (macOS Apple Silicon, Linux y Windows).
- Cabe en GPU de consumo: si, aunque no se detalla el rendimiento por modelo de GPU.
- Opciones de despliegue: ejecucion local via `pip install -e .` y el comando `meerkat`; modelos ONNX con OpenCV y modelos de MediaPipe; descarga de pesos con `meerkat fetch-models`.
- Latencia y throughput: no disponibles; el objetivo declarado es tiempo real por webcam.
- Requisitos de plataforma: Python 3.12 a 3.14, OpenCV 5.0, NumPy 2.x; MediaPipe no tiene rueda para Intel Mac, por lo que los gestos requieren Apple Silicon, Linux o Windows.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelos base | Licencia | Disponibilidad |
|---|---|---|---|---|
| Meerkat (khkstudios) | Pipeline completo de reconocimiento facial + liveness + manos + pose | YuNet, SFace/AuraFace, MiniFASNetV2, MediaPipe | MIT (codigo); pesos con licencias propias | GitHub + model card en Hugging Face |
| OpenCV Zoo (face detection/recognition) | Deteccion y reconocimiento facial por separado | YuNet, SFace | MIT / Apache-2.0 | Repositorio OpenCV |
| MediaPipe Solutions | Landmarks de mano, pose y rostro | Modelos propios de Google | Apache-2.0 | Google AI Edge |
| DeepFace | Framework de reconocimiento facial con multiples backends | Varios (VGG-Face, ArcFace, etc.) | MIT (framework) | GitHub |

No se dispone de datos de rendimiento comparativos publicados para Meerkat.

## Limitaciones y advertencias

- Reconocimiento limitado a una unica persona inscrita; no es un sistema de identificacion multiusuario.
- La licencia MIT del codigo propio no cubre los pesos: los pesos de liveness de MiniFASNetV2 se entrenaron con CelebA-Spoof y son solo para investigacion no comercial, lo que condiciona el uso comercial del pipeline completo.
- SFace se distribuye bajo Apache-2.0 y AuraFace-v1 bajo Apache-2.0; YuNet bajo MIT; MediaPipe bajo Apache-2.0. Es necesario revisar cada licencia antes de produccion.
- No se redistribuyen pesos en el repositorio de Hugging Face; la descarga depende de los publicadores originales y de la verificacion SHA-256.
- MediaPipe no ofrece rueda para Intel Mac, por lo que las funciones de gestos y pose no estan disponibles en esa plataforma.
- Algunas comodidades son exclusivas de macOS (seleccion de camara integrada via AVFoundation, sonidos con `afplay`, clave de galeria en Keychain); en otros sistemas hay mecanismos de respaldo.
- No hay benchmarks publicados que permitan estimar precision, tasa de falsos positivos o robustez ante condiciones de iluminacion adversas.
- La estimacion de distancia con modelo pinhole es sensible a la calibracion de la camara y a la pose del rostro.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto), pero si existe riesgo de falsos positivos en la verificacion facial y de fallos de liveness ante ataques no representados en CelebA-Spoof.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/khkstudios/Meerkat
- Repositorio GitHub: https://github.com/khkstudios/meerkat
- Releases: https://github.com/khkstudios/meerkat/releases
- Documento de investigacion: https://github.com/khkstudios/meerkat/blob/main/RESEARCH.md
- Licencia: https://github.com/khkstudios/meerkat/blob/main/LICENSE
- YuNet (pollen-robotics): https://huggingface.co/pollen-robotics/face_detection_yunet_2026may
- YuNet (OpenCV): https://huggingface.co/opencv/face_detection_yunet
- SFace: https://huggingface.co/opencv/face_recognition_sface
- AuraFace-v1: https://huggingface.co/fal/AuraFace-v1
- MiniFASNetV2: https://github.com/facenox/face-antispoof-onnx
- MediaPipe HandLandmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- MediaPipe PoseLandmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
