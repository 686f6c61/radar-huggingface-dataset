# khkstudios/meerkat

## Resumen

meerkat es un prototipo en Python desarrollado por khkstudios para reconocimiento facial en tiempo real mediante webcam, orientado a un unico usuario enrolado. Combina deteccion de rostro, extraccion de embeddings, seguimiento, verificacion de vida (liveness) y medicion de distancia con un pipeline completamente local, sin envio de imagenes a servicios externos. El objetivo declarado es responder a una pregunta concreta: a que distancia puede la camara seguir identificando al usuario.

El proyecto no es un modelo de lenguaje ni una red neuronal propia: es una aplicacion que orquesta modelos preentrenados de terceros (YuNet para deteccion facial y cinco puntos de referencia, SFace o AuraFace-v1 para embeddings de 128 y 512 dimensiones respectivamente, MiniFASNetV2 para anti-spoofing, y los HandLandmarker y PoseLandmarker de MediaPipe). La inferencia se realiza con OpenCV 5.0 y ONNX Runtime, y el seguimiento emplea un filtro de Kalman combinado con solapamiento IoU.

Su relevancia actual reside en el enfoque de privacidad y despliegue en el borde: todo el procesamiento ocurre en local, las dependencias tienen licencias permisivas (MIT y Apache-2.0, con la excepcion de los pesos de liveness) y el codigo esta pensado para macOS con Apple Silicon, aunque funciona en Linux y Windows con limitaciones documentadas. El repositorio de Hugging Face actua unicamente como model card; el codigo y los tests viven en GitHub y los pesos no se redistribuyen, sino que se descargan desde las fuentes originales con verificacion SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: YuNet (deteccion facial) + filtro de Kalman/IoU (seguimiento) + SFace o AuraFace-v1 (embeddings) + MiniFASNetV2 (liveness) + MediaPipe HandLandmarker y PoseLandmarker |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (los modelos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (etiqueta de idioma en la model card); la interfaz de vision no depende del idioma |
| Licencia | MIT para el codigo de meerkat; pesos con licencias individuales (MIT, Apache-2.0 y pesos de liveness restringidos a investigacion no comercial) |
| Formato de pesos | ONNX |
| Libreria | MediaPipe |
| Version | 0.1.0 |
| Python soportado | 3.12 a 3.14 |
| OpenCV | 5.0 |
| NumPy | 2.x |

## Arquitectura y entrenamiento

El pipeline documentado sigue la secuencia: fotograma de entrada, deteccion con YuNet, seguimiento con filtro de Kalman e IoU, alineacion con cinco puntos, extraccion de embeddings con SFace (128 dimensiones) o AuraFace-v1 (512 dimensiones), comparacion por coseno maximo contra una galeria de un unico usuario enrolado, fusion promediada de embeddings con bloqueo por histeresis, estimacion de distancia mediante modelo de camara estenopeica, y salida como superposicion visual y eventos JSON.

No se documenta entrenamiento propio por parte de khkstudios. Los componentes son modelos preentrenados de terceros: YuNet 2026may/2023mar para deteccion y landmarks, SFace 2021dec y AuraFace-v1 para reconocimiento, MiniFASNetV2 para deteccion de vida (entrenado sobre CelebA-Spoof), y HandLandmarker v1 y PoseLandmarker heavy/full v1 de MediaPipe para manos y postura corporal. La innovacion tecnica del proyecto esta en la orquestacion: seguimiento con Kalman para estabilidad entre fotogramas, fusion de embeddings promediados con histeresis para reducir falsos positivos, medicion de distancia por geometria pinhole y verificacion de integridad de pesos mediante SHA-256 fijado en el momento de la descarga.

## Capacidades

- Deteccion facial en tiempo real con cinco puntos de referencia mediante YuNet.
- Extraccion de embeddings faciales de 128 dimensiones con SFace y, de forma opcional, de 512 dimensiones con AuraFace-v1.
- Verificacion de identidad para un unico usuario enrolado mediante comparacion por coseno maximo.
- Seguimiento de rostro entre fotogramas con filtro de Kalman e IoU.
- Deteccion de vida y anti-spoofing con MiniFASNetV2.
- Medicion de distancia entre la camara y el rostro mediante modelo pinhole.
- Seguimiento de manos con 21 puntos clave mediante MediaPipe HandLandmarker.
- Reconocimiento de gestos derivado del seguimiento de manos.
- Estimacion de postura corporal con PoseLandmarker, orientada a ajuste de bicicleta (bike fit).
- Generacion de eventos en formato JSON y superposicion visual con rectangulo de confianza en vivo.
- Cifrado de la galeria biometrica mediante Keychain en macOS, keyring del sistema operativo en otras plataformas o la variable de entorno `MEERKAT_GALLERY_KEY`.
- Ejecucion completamente local con procesamiento en el borde, sin dependencia de servicios en la nube.

## Casos de uso

- Control de acceso personal en un puesto de trabajo: el sistema enrola un unico rostro y verifica la identidad en cada fotograma, con deteccion de vida que impide suplantaciones mediante fotos o pantallas, y bloqueo por histeresis que evita parpadeos en la decision.
- Desbloqueo de sesion en equipos de sobremesa o portatiles: al ejecutarse en local con ONNX y sin salida de red, las imagenes de la camara no abandonan el dispositivo, lo que reduce la superficie de exposicion biometrica.
- Ajuste de bicicleta (bike fit): PoseLandmarker heavy/full estima la postura corporal del ciclista sobre la bicicleta y permite medir angulos de rodilla, cadera y espalda en tiempo real para ajustar la geometria del cuadro y la posicion de la tija.
- Interaccion sin contacto con la interfaz: HandLandmarker v1 con 21 puntos y reconocimiento de gestos permite controlar aplicaciones o presentaciones mediante gestos de la mano capturados por webcam.
- Pruebas de distancia operativa de un sistema de reconocimiento: la medicion por camara estenopeica responde a la pregunta de a que distancia sigue funcionando la verificacion, lo que resulta util para definir el radio de cobertura de un lector de acceso.
- Prototipado de investigacion en vision por computador: al ser codigo MIT con dependencias permisivas y modelos descargados con verificacion SHA-256, sirve como base reproducible para experimentar con distintos backends de embeddings (SFace frente a AuraFace-v1) manteniendo el resto del pipeline constante.
- Auditoria de privacidad en entornos de borde: el cifrado de la galeria con Keychain o keyring del sistema y el almacenamiento en `~/.meerkat` (configurable con `MEERKAT_HOME`) facilitan el cumplimiento de requisitos de minimizacion de datos en despliegues locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los modelos son ONNX de deteccion facial, embeddings y landmarks, de tamano reducido por su orientacion a ejecucion en el borde; el proyecto no publica cifras de memoria.
- GPU recomendadas: no disponible. El proyecto no documenta requisitos de GPU dedicada ni recomienda modelos concretos.
- Compatibilidad con GPU de consumo: no disponible como dato explicito; el diseno orientado a webcam en tiempo real y procesamiento en el borde sugiere ejecucion viable en equipos de consumo, incluidos Apple Silicon, pero no se aportan mediciones.
- Plataformas verificadas en CI: Ubuntu y macOS con Apple Silicon, con Python 3.12 a 3.14.
- Limitacion de plataforma: MediaPipe no dispone de wheel para Mac con procesador Intel, por lo que las funciones de gestos requieren Apple Silicon, Linux o Windows.
- Opciones de despliegue: instalacion local con `pip install -e .` y el comando `meerkat`; descarga de modelos con `meerkat fetch-models`; inferencia con OpenCV 5.0 y ONNX; captura de camara con AVFoundation en macOS y con indices numericos de OpenCV en el resto.
- Latencia y throughput estimados: no disponible. No se publican cifras de FPS ni de tiempo por fotograma.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelos base | Licencia | Disponibilidad |
|---|---|---|---|---|
| meerkat | Pipeline local de reconocimiento facial con liveness, seguimiento y distancia | YuNet, SFace/AuraFace-v1, MiniFASNetV2, MediaPipe | MIT para el codigo; pesos con licencias mixtas | GitHub y model card en Hugging Face |
| OpenCV Zoo (face detection y recognition) | Coleccion de modelos ONNX para deteccion y reconocimiento facial | YuNet, SFace | Licencias por modelo (MIT, Apache-2.0) | Repositorio OpenCV Zoo |
| MediaPipe Solutions | Framework de soluciones de vision en el borde | Face Detection, Face Landmarker, Hand Landmarker, Pose Landmarker | Apache-2.0 | Repositorio y documentacion de Google |

La comparativa se limita a los componentes y proyectos referenciados en la informacion disponible; no se aportan datos de rendimiento comparativo ni de parametros para los proyectos alternativos.

## Limitaciones y advertencias

- Licencia de los pesos de liveness: MiniFASNetV2 se entreno sobre CelebA-Spoof, cuyos pesos estan restringidos a investigacion no comercial. El uso comercial de meerkat depende de sustituir o revisar esa dependencia, aunque el codigo propio sea MIT.
- Unico usuario enrolado: el diseno responde a una sola persona; no es un sistema de identificacion multiusuario ni de reconocimiento en multitudes.
- Riesgo de alucinacion no aplica como tal, pero si existe riesgo de falsos positivos y falsos negativos en la verificacion facial, mitigado parcialmente por la fusion de embeddings y la histeresis, sin metricas publicadas de FAR/FRR.
- Restricciones de plataforma: las funciones de gestos no estan disponibles en Mac con procesador Intel por la ausencia de wheel de MediaPipe; algunas comodidades (camara integrada, sonidos de cuenta atras y lanzamiento, Keychain) son exclusivas de macOS y en otros sistemas se degradan a alternativas basicas.
- Dependencia de la calidad de la camara y de la iluminacion: la medicion de distancia por modelo pinhole y la deteccion facial dependen de la calibracion y de las condiciones de captura; no se documentan margenes de error.
- No se redistribuyen pesos en Hugging Face: la reproducibilidad exige descargar desde las fuentes originales y verificar los SHA-256 fijados; cambios en los repositorios de origen pueden afectar a la instalacion.
- El repositorio de Hugging Face solo contiene la model card; el codigo, los tests y el seguimiento de incidencias estan en GitHub, lo que implica que la documentacion de la Hub no refleja necesariamente el estado del codigo.
- Proyecto en version 0.1.0 con 0 descargas y 0 likes en el momento de la consulta: madurez y adopcion limitadas, sin comunidad establecida ni soporte documentado.
- Idiomas: la model card declara unicamente ingles; no hay informacion sobre localizacion de la interfaz ni de los mensajes de eventos JSON.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/khkstudios/meerkat
- Repositorio en GitHub: https://github.com/khkstudios/meerkat
- Releases: https://github.com/khkstudios/meerkat/releases
- Historial de commits: https://github.com/khkstudios/meerkat/commits/main
- Licencia: https://github.com/khkstudios/meerkat/blob/main/LICENSE
- Documento de investigacion: https://github.com/khkstudios/meerkat/blob/main/RESEARCH.md
- YuNet (pollen-robotics): https://huggingface.co/pollen-robotics/face_detection_yunet_2026may
- YuNet (OpenCV): https://huggingface.co/opencv/face_detection_yunet
- SFace: https://huggingface.co/opencv/face_recognition_sface
- AuraFace-v1: https://huggingface.co/fal/AuraFace-v1
- Anti-spoofing ONNX: https://github.com/facenox/face-antispoof-onnx
- MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker
- MediaPipe Pose Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
- OpenCV: https://opencv.org/
- ONNX: https://onnx.ai/
- NumPy: https://numpy.org/
- Python: https://www.python.org/
- AVFoundation: https://developer.apple.com/av-foundation/
- pip y venv: https://pip.pypa.io/
