# hugocornellier/hand_detection-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo (mirror) byte a byte de los cuatro artefactos TensorFlow Lite que utiliza el paquete Flutter `hand_detection` para la deteccion de manos y la clasificacion de gestos. Los ficheros son modelos de Google MediaPipe redistribuidos sin modificacion bajo Apache 2.0: el detector de palmas (`palm_detection_full`), el extractor de landmarks de mano (`hand_landmark_full`), un embedder de gestos y un clasificador de gestos predefinidos. El autor del repositorio, hugocornellier, se limita a publicar los mismos bytes y los mismos hashes SHA-256 que los assets de la release `models-v1` de su proyecto en GitHub.

La relevancia de esta ficha es acotada: no se trata de un modelo generativo ni de un transformer, sino de un conjunto de redes convolucionales ligeras optimizadas para inferencia en dispositivo (edge), empaquetadas en formato `.tflite` y pensadas para ejecutarse con LiteRT o el runtime de MediaPipe. Su interes practico esta en el pipeline completo de hand tracking en tiempo real sobre movil o web, con modelos de entre 7 KB y 5,5 MB, lo que permite integrarlos en aplicaciones Flutter sin dependencias de servidor.

No hay informacion sobre arquitectura interna detallada, datos de entrenamiento, idiomas ni parametros totales en la model card proporcionada; los datos disponibles se limitan a tamanos de fichero, hashes, licencia y origen upstream. Cualquier cifra de rendimiento o de benchmark no esta publicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales ligeras de MediaPipe (detector de palmas, extractor de landmarks, embedder y clasificador de gestos); no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | Los ficheros distribuidos son los artefactos oficiales de MediaPipe; el paquete de gestos upstream se publica en float16, pero la model card no detalla el esquema de cuantizacion de cada `.tflite` |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow Lite (`.tflite`) y LiteRT |

Desglose de ficheros del repositorio:

| Fichero | Tamano (bytes) | Funcion | Origen upstream |
|---|---:|---|---|
| `canned_gesture_classifier.tflite` | 7.773 | Clasificador de gestos predefinidos | `gesture_recognizer.task` (float16, v1) |
| `gesture_embedder.tflite` | 546.000 | Embedding de gestos | `gesture_recognizer/gesture_embedder.tflite` |
| `hand_detection.tflite` | 2.339.846 | Detector de palmas | `palm_detection_full.tflite` |
| `hand_landmark_full.tflite` | 5.478.917 | Landmarks de mano (21 puntos) | `hand_landmark_full.tflite` |

## Arquitectura y entrenamiento

Los cuatro ficheros corresponden a modelos de vision de Google MediaPipe, no a modelos de lenguaje. El detector de palmas localiza la mano en la imagen y recorta la region de interes; el modelo de landmarks predice los puntos clave de la mano sobre ese recorte; el embedder genera una representacion vectorial del gesto y el clasificador predefinido asigna una de las clases de gestos canonicos de MediaPipe. El pipeline sigue el esquema habitual de MediaPipe Hands/Gesture Recognizer: deteccion, recorte, regresion de landmarks y clasificacion opcional.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas especificas en la model card facilitada. La model card upstream de MediaPipe Hand Tracking (Lite/Full) con analisis de fairness de octubre de 2021 y la de clasificacion de gestos de 2022 son las referencias que el autor enlaza para obtener detalles de entrenamiento y evaluacion. Este repositorio no ha reentrenado, cuantizado ni podado ningun fichero: es una copia byte a byte.

## Capacidades

- Deteccion de manos en imagen o flujo de video (detector de palmas).
- Prediccion de landmarks de mano (puntos clave) sobre el recorte detectado.
- Generacion de embeddings de gestos para comparacion o clasificacion personalizada.
- Clasificacion de gestos predefinidos de MediaPipe (canned gestures).
- Inferencia en dispositivo con LiteRT/TensorFlow Lite, sin necesidad de GPU de servidor.
- Integracion con Flutter mediante el paquete `hand_detection`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No soporta agentes, modo thinking, audio ni capacidades multilingues.

## Casos de uso

- Control por gestos en aplicaciones moviles: el pipeline detector + landmarks + clasificador permite reconocer gestos de la mano en tiempo real y mapearlos a acciones de la interfaz, con modelos de pocos megabytes que caben en el APK.
- Realidad aumentada y filtros: los 21 landmarks de la mano permiten anclar objetos virtuales o efectos sobre la mano en la camara del dispositivo, ejecutando la inferencia localmente con LiteRT.
- Accesibilidad: traduccion de gestos a comandos para personas con movilidad reducida, usando el clasificador de gestos predefinidos o un clasificador propio entrenado sobre los embeddings del `gesture_embedder`.
- Educacion y fisioterapia: seguimiento de la posicion de la mano y de la apertura de dedos para ejercicios guiados, con retroalimentacion en tiempo real sin enviar video a un servidor.
- Interaccion en kioscos o pantallas tactiles sin contacto: deteccion de palmas y gestos para navegar en entornos con higiene o accesibilidad como requisito.
- Preprocesado para pipelines mayores: usar los landmarks como entrada de un modelo posterior (por ejemplo, reconocimiento de lengua de signos o analisis ergonomico) en lugar de procesar la imagen completa.
- Prototipado rapido en Flutter: el paquete `hand_detection` y estos `.tflite` permiten validar una idea de hand tracking en iOS, Android y web sin entrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni throughput para estos ficheros, y el repositorio es un mirror sin evaluacion propia.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; son modelos para inferencia en dispositivo. El conjunto completo ocupa unos 8,4 MB en disco, por lo que la memoria de trabajo es del orden de decenas de MB, dependiendo del runtime y de la resolucion de entrada.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para CPU movil, GPU integrada o aceleradores de movil (NNAPI, GPU delegate de LiteRT, Core ML en iOS).
- Cabe en cualquier dispositivo consumer: moviles de gama baja, Raspberry Pi, navegadores con WebAssembly/WebGL. No necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT/TensorFlow Lite, runtime de MediaPipe, el paquete Flutter `hand_detection`, y los delegates de GPU/NNAPI/Core ML segun plataforma.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del dispositivo, del delegate y de la resolucion de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hand_detection-models (este repo) | Detector de palmas + landmarks + gestos (TFLite) | ~8,4 MB en 4 ficheros | no aplica | Apache 2.0 | Hugging Face y GitHub |
| MediaPipe Hands / Gesture Recognizer (upstream) | Mismo pipeline, artefactos originales | Similar (los mismos ficheros) | no aplica | Apache 2.0 | Google MediaPipe |
| Alternativas de hand tracking comercial (por ejemplo, SDKs propietarios de vision) | Deteccion y landmarks | no disponible | no aplica | Propietaria | Comercial |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada. La comparativa se limita a licencia, formato y origen, ya que este repositorio es precisamente una copia de los modelos upstream de MediaPipe.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas y no tiene capacidades de agente.
- No hay informacion sobre sesgos en la model card de este repositorio; las model cards upstream de MediaPipe incluyen analisis de fairness que conviene consultar antes de desplegar en produccion.
- Riesgo de fallo en condiciones de oclusion, iluminacion adversa, manos pequenas o fuera de encuadre; es una limitacion inherente a los detectores de palmas y no se cuantifica aqui.
- El repositorio es un mirror sin mantenimiento propio: las actualizaciones y correcciones dependen del proyecto upstream de MediaPipe y del autor del paquete Flutter.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar el aviso de copyright y la licencia; los ficheros son Copyright Google LLC.
- No se especifican los esquemas de cuantizacion de cada `.tflite`; si se necesita precision maxima, conviene verificar los artefactos upstream antes de asumir un comportamiento concreto.
- No hay garantias de soporte ni issues gestionados en este repositorio de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugocornellier/hand_detection-models
- Proyecto en GitHub: https://github.com/hugocornellier/hand_detection
- Release `models-v1`: https://github.com/hugocornellier/hand_detection/releases/tag/models-v1
- Paquete Flutter: https://pub.dev/packages/hand_detection
- MediaPipe: https://github.com/google-ai-edge/mediapipe
- Guia de MediaPipe Gesture Recognizer: https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer
- Model card de Hand Tracking (Lite/Full) con fairness: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Hand%20Tracking%20(Lite_Full)%20with%20Fairness%20Oct%202021.pdf
- Model card de clasificacion de gestos: https://storage.googleapis.com/mediapipe-assets/gesture_recognizer/model_card_hand_gesture_classification_with_faireness_2022.pdf
