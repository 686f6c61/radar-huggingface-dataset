# hugocornellier/pose_detection-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo byte a byte de los artefactos `.tflite` publicados en la release `models-v1` del proyecto [github.com/hugocornellier/pose_detection](https://github.com/hugocornellier/pose_detection). Agrupa cuatro modelos de visión por computador para detección de personas y estimación de pose: un detector YOLOv8n y tres variantes de BlazePose (lite, full y heavy). El autor, hugocornellier, mantiene el paquete Flutter `pose_detection` que consume estos ficheros.

El interés del repositorio es práctico: ofrece los binarios listos para usar en LiteRT (antes TensorFlow Lite) sin necesidad de exportarlos desde los repositorios originales de Google MediaPipe y Ultralytics. Los ficheros son idénticos a los publicados en la release, con los mismos hashes SHA-256, y no han sido reentrenados, cuantizados ni podados.

La relevancia actual radica en la combinación de dos licencias muy distintas: los tres modelos BlazePose son Apache 2.0, mientras que el detector YOLOv8n es AGPL-3.0, lo que condiciona seriamente su uso comercial en productos cerrados. El tamaño total del repositorio es de 0.0 GB según Hugging Face, aunque la suma de los ficheros ronda los 49,8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos, CNN) + BlazePose GHUM 3D (regresor de keypoints) |
| Parametros totales | no disponible (no se publica el recuento; los tamanos de fichero son 12,9 MB, 2,8 MB, 6,4 MB y 27,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | float32 en YOLOv8n; float16 en las tres variantes BlazePose (segun el asset upstream `.task` float16 v1) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (BlazePose) + AGPL-3.0 (YOLOv8n); licencia combinada declarada como `apache-2.0-and-agpl-3.0` |
| Formato de pesos | TensorFlow Lite (`.tflite`), compatible con LiteRT |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de modelos independientes. Por un lado, `yolov8n_float32.tflite` es la exportación TFLite del checkpoint oficial `yolov8n.pt` de Ultralytics (versión 8.3.224, exportado el 2025-11-03), en float32, con entrada de 640x640 y sin NMS integrado. Está entrenado sobre COCO (80 clases) y el paquete Flutter utiliza únicamente la clase `person`. Por otro lado, los tres ficheros `pose_landmark_*` son los detectores de landmarks extraídos de los bundles `pose_landmarker_{lite,full,heavy}.task` de Google MediaPipe, correspondientes a la familia BlazePose GHUM 3D.

BlazePose es un modelo de dos etapas: un detector de persona localiza la región de interés y un regresor de keypoints predice las articulaciones (33 puntos en la variante MediaPipe). Las tres variantes (lite, full, heavy) ofrecen un compromiso distinto entre precisión y coste computacional, con tamanos de 2,8 MB, 6,4 MB y 27,7 MB respectivamente. No se documentan en la información disponible detalles sobre el dataset de entrenamiento de BlazePose, número de tokens (no aplica) ni procesos de RLHF/DPO (no aplica a modelos de visión).

## Capacidades

- Detección de personas en imágenes: YOLOv8n identifica la clase `person` de COCO dentro de un fotograma de 640x640.
- Estimación de pose 2D/3D: las tres variantes BlazePose predicen landmarks corporales (33 puntos en la configuración estándar de MediaPipe).
- Tres niveles de precisión/latencia: lite para dispositivos de bajos recursos, full como equilibrio y heavy para máxima precisión.
- Inferencia en dispositivo: los modelos están pensados para ejecutarse en móvil y edge mediante LiteRT/TFLite y el runtime de MediaPipe.
- Integración con Flutter: el paquete `pose_detection` de pub.dev encapsula estos ficheros para apps móviles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión general más allá de persona/pose: YOLOv8n está limitado a la clase `person` en este uso, y BlazePose solo devuelve keypoints corporales.

## Casos de uso

- Aplicaciones de fitness en móvil: el paquete Flutter usa YOLOv8n para localizar al usuario y BlazePose para estimar articulaciones, permitiendo contar repeticiones o corregir postura en tiempo real en el dispositivo.
- Análisis deportivo en vídeo: la variante heavy ofrece mayor precisión de keypoints para estudiar técnica de carrera o levantamiento, procesando fotogramas con el detector y el regresor en cascada.
- Rehabilitación y fisioterapia: la variante lite permite ejecutar la estimación de pose en dispositivos de gama baja, facilitando ejercicios guiados sin enviar vídeo a la nube.
- Seguridad y aforo: YOLOv8n puede detectar personas en cámaras para contar ocupantes o detectar intrusiones, aunque la licencia AGPL-3.0 limita su uso en productos cerrados.
- Realidad aumentada y avatares: los landmarks de BlazePose alimentan el rigging de avatares o efectos visuales en apps móviles con latencia baja.
- Investigación en visión por computador: sirve como línea base reproducible (hashes verificables) para comparar detectores y regresores de pose en entornos LiteRT.
- Prototipado rápido en edge: al ser ficheros `.tflite` listos para usar, se pueden desplegar con el intérprete de TensorFlow Lite en Raspberry Pi o dispositivos Android sin pipeline de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; son modelos TFLite para CPU/GPU móvil. En memoria, los ficheros ocupan entre 2,8 MB (lite) y 27,7 MB (heavy), más el detector de 12,9 MB.
- GPU recomendadas: no requiere GPU de datacenter; está diseñado para GPU integradas móviles (Adreno, Mali) y CPU ARM. En escritorio puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer: incluso en iGPU y en dispositivos móviles de gama baja con la variante lite.
- Opciones de despliegue: intérprete TensorFlow Lite / LiteRT, MediaPipe Tasks (Pose Landmarker), el paquete Flutter `pose_detection` y, con conversión adicional, runtimes compatibles con TFLite.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del dispositivo y de la variante elegida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (YOLOv8n + BlazePose) | Detector + keypoints TFLite | 12,9 MB + 2,8–27,7 MB | Apache-2.0 + AGPL-3.0 | Hugging Face, GitHub release, pub.dev |
| MediaPipe Pose Landmarker oficial | Keypoints TFLite | Bundles `.task` de tamano similar | Apache-2.0 | Google AI Edge |
| Ultralytics YOLOv8n (original) | Detector de objetos | ~6 MB (`.pt`) | AGPL-3.0 / Enterprise | GitHub Ultralytics |
| MoveNet (TensorFlow Hub) | Keypoints | Thunder y Lightning, decenas de MB | Apache-2.0 | TensorFlow Hub |

La ventaja de este repositorio frente a los originales es la disponibilidad de los binarios ya extraídos y verificables por hash; la desventaja es la mezcla de licencias, que obliga a revisar el uso comercial del componente YOLOv8n.

## Limitaciones y advertencias

- Licencia mixta: el componente YOLOv8n es AGPL-3.0, lo que exige cumplimiento total de la AGPL o una licencia Enterprise de Ultralytics para uso comercial o cerrado. Los BlazePose son Apache-2.0 y no presentan esa restricción.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier ficha que lo trate como LLM sería incorrecta.
- Sesgos: YOLOv8n está entrenado sobre COCO, con posibles sesgos de representación en personas según contexto, iluminación o vestimenta; no se documentan evaluaciones de equidad en la información disponible.
- Alucinación en sentido figurado: como todo estimador de pose, puede producir keypoints plausibles pero incorrectos en oclusiones, cuerpos parciales o imágenes de baja resolución.
- Limitaciones de contexto: no aplica ventana de texto; la precisión decae con personas pequeñas en el fotograma o poses atípicas.
- Restricciones de producción: el detector no incluye NMS en el grafo exportado, por lo que el consumidor debe aplicar post-procesado; conviene verificar hashes antes de desplegar.
- El repositorio es un espejo sin mantenimiento propio: las actualizaciones dependen de la release upstream `models-v1`.

## Enlaces

- Hugging Face: https://huggingface.co/hugocornellier/pose_detection-models
- Repositorio GitHub: https://github.com/hugocornellier/pose_detection
- Release `models-v1`: https://github.com/hugocornellier/pose_detection/releases/tag/models-v1
- Paquete Flutter en pub.dev: https://pub.dev/packages/pose_detection
- Model card BlazePose GHUM 3D: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20BlazePose%20GHUM%203D.pdf
- Guía MediaPipe Pose Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
- Licencia Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Licencia comercial Ultralytics: https://www.ultralytics.com/license
- Assets YOLOv8: https://github.com/ultralytics/assets/releases/tag/v8.3.0
