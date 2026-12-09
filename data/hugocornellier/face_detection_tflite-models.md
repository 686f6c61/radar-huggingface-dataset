# hugocornellier/face_detection_tflite-models

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un espejo byte a byte de los activos `.tflite` publicados en la release `models-v1` del proyecto `face_detection_tflite`. Se trata de un conjunto de modelos de vision por computador de Google MediaPipe (BlazeFace para deteccion de rostros, Face Mesh para landmarks, Iris para puntos del iris, Blendshapes para expresiones faciales y Selfie Segmentation para segmentacion de personas), redistribuidos sin modificacion bajo licencia Apache 2.0. El autor, hugocornellier, mantiene este espejo para que el paquete Flutter `face_detection_tflite` pueda descargar los modelos desde Hugging Face en lugar de depender de las URLs de Google Cloud Storage.

El problema que resuelve es puramente de distribucion: ofrece una copia estable y verificable (con SHA-256 documentado para cada fichero) de los modelos que consume el paquete Flutter, evitando roturas por cambios o caidas en los buckets de MediaPipe. No hay reentrenamiento, cuantizacion ni poda: cada fichero coincide en bytes con el activo original de la release.

Es relevante para desarrolladores de aplicaciones moviles y de escritorio con Flutter que necesiten deteccion facial, landmarks, iris, blendshapes o segmentacion de selfies en el dispositivo, sin depender de infraestructura de inferencia remota. Los modelos son de tipo TFLite/LiteRT y estan pensados para ejecucion en CPU movil, con tamanos que van desde los 229 KB de `face_detection_short_range.tflite` hasta los 16,4 MB de `selfie_multiclass.tflite`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales ligeras de Google MediaPipe (BlazeFace, Face Mesh, Iris, Blendshape, Selfie Segmentation); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (el autor no publica recuento de parametros; solo tamanos de fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | float16 y float32 segun el fichero (p. ej. `selfie_segmenter.tflite` es float16; `selfie_multiclass.tflite` es float32); no hay versiones int8 en este espejo |
| Idiomas soportados | no disponible (no aplica; modelos de vision sin componente linguistico) |
| Licencia | Apache 2.0 (Copyright Google LLC) |
| Formato de pesos | `.tflite` (TensorFlow Lite / LiteRT) |

Tamano del repositorio: 0,0 GB segun Hugging Face; suma de ficheros listados aproximadamente 25,4 MB.

## Arquitectura y entrenamiento

Los ficheros son modelos convolucionales de deteccion y segmentacion facial desarrollados por Google para MediaPipe. BlazeFace (variantes short range, full range y full range sparse) es un detector de rostros basado en anchors con una red troncal convolucional muy ligera, disenado para inferencia en tiempo real en movil. Face Mesh V2 (`face_landmark.tflite`) predice una malla densa de landmarks faciales; `iris_landmark.tflite` anade puntos del iris; `face_blendshapes.tflite` estima coeficientes de blendshapes faciales. Los modelos de segmentacion (`selfie_segmenter`, `selfie_segmenter_landscape`, `selfie_multiclass`) generan mascaras de persona o de clases multiples (pelo, piel, ropa, fondo, etc.).

No se dispone de informacion sobre el numero de tokens, composicion del dataset ni proceso de entrenamiento (RLHF, DPO u otros) en la informacion proporcionada; ademas, al tratarse de modelos de vision, esos conceptos no aplican. La innovacion tecnica relevante es la propia familia BlazeFace/Face Mesh de MediaPipe, optimizada para latencia baja en dispositivos moviles, y el hecho de que este repositorio garantiza integridad byte a byte mediante SHA-256 documentado por fichero.

## Capacidades

- Deteccion de rostros en imagen o video (BlazeFace short range, full range y full range sparse).
- Prediccion de landmarks faciales densos (Face Mesh V2).
- Prediccion de landmarks del iris.
- Estimacion de blendshapes faciales (coeficientes de expresion).
- Segmentacion de personas (selfie segmenter, versiones vertical y apaisada).
- Segmentacion multiclase de personas y elementos asociados (pelo, piel, ropa, fondo).
- Inferencia en dispositivo mediante TensorFlow Lite / LiteRT, sin necesidad de servidor.
- Integracion con el paquete Flutter `face_detection_tflite` y con el ecosistema MediaPipe.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Filtros y efectos faciales en apps moviles: usar `face_landmark.tflite` e `iris_landmark.tflite` para anclar efectos (gafas, maquillaje virtual, mascaras) a landmarks estables en tiempo real.
- Deteccion de presencia y encuadre en videollamadas: `face_detection_short_range.tflite` permite saber si hay un rostro en camara y su bounding box para encuadre automatico o difuminado de fondo.
- Animacion de avatares: `face_blendshapes.tflite` proporciona coeficientes de expresion que se pueden mapear a blendshapes de un avatar 3D o 2D.
- Segmentacion de fondo en selfies: `selfie_segmenter.tflite` y `selfie_multiclass.tflite` permiten sustituir o desenfocar el fondo en fotos y video, con variante apaisada para capturas horizontales.
- Analitica de atencion o presencia: usar la deteccion de rostros para contar personas en camara en aplicaciones de kiosco o senalizacion digital, ejecutando todo en el dispositivo.
- Verificacion de integridad en pipelines de build: dado que el repositorio documenta SHA-256 por fichero, se puede usar como fuente de activos verificables en CI para el empaquetado de la app Flutter.
- Prototipado rapido en Flutter: el paquete `face_detection_tflite` carga estos modelos directamente, lo que permite validar funcionalidades de vision facial sin montar infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; son modelos TFLite para CPU movil. Los ficheros ocupan entre 229 KB y 16,4 MB, por lo que la memoria de trabajo es del orden de decenas de MB.
- GPU recomendadas: no requiere GPU dedicada; estan disenados para CPU de movil y, opcionalmente, aceleracion por GPU movil o NPU mediante delegados de LiteRT.
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo movil moderno; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteRT / TensorFlow Lite (interprete nativo), MediaPipe Tasks, paquete Flutter `face_detection_tflite`; no estan pensados para vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; dependeran del dispositivo y del delegado usado (CPU, GPU o NPU).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face_detection_tflite-models (este repositorio) | Conjunto de modelos TFLite de vision facial | ~25,4 MB en total; ficheros de 229 KB a 16,4 MB | no aplica | Apache 2.0 | Hugging Face y GitHub |
| MediaPipe Face Landmarker / Face Detector (Google) | Modelos TFLite originales | Similar; los mismos ficheros | no aplica | Apache 2.0 | Google Cloud Storage y GitHub de MediaPipe |
| Modelos de deteccion facial genericos en TFLite (p. ej. variantes de BlazeFace de terceros) | Deteccion facial | Variable | no aplica | Variable segun autor | Hugging Face y otros |
| Modelos de segmentacion de personas en TFLite (p. ej. Selfie Segmentation de MediaPipe) | Segmentacion | Similar | no aplica | Apache 2.0 | Google Cloud Storage |

La comparativa con modelos de lenguaje no procede: este repositorio no contiene un modelo de lenguaje y no compite en tareas de texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no hace codigo ni matematicas y no soporta tool calling ni agentes.
- Es un espejo sin modificaciones; cualquier limitacion de los modelos originales de MediaPipe aplica igual aqui.
- Los modelos estan pensados para rostros y personas; el rendimiento puede degradarse con oclusiones, angulos extremos, iluminacion pobre o rostros muy pequenos.
- Riesgo de falsos positivos y negativos en deteccion facial en escenas complejas; no debe usarse como unico mecanismo en sistemas de seguridad o autenticacion.
- Posibles sesgos de los datasets de entrenamiento originales de Google (demografia, tono de piel, accesorios); no se documentan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Google LLC y el fichero NOTICE.
- El uso esta limitado a lo previsto por las model cards de Google; usos fuera de alcance (p. ej. vigilancia, identificacion biometrica) pueden quedar restringidos por las politicas de Google y por la legislacion aplicable (RGPD en la UE).
- `mobilefacenet.tflite` de la misma release no esta incluido en este espejo; si se necesita, hay que obtenerlo de la fuente original.
- El repositorio no incluye pesos en safetensors ni GGUF; solo `.tflite`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hugocornellier/face_detection_tflite-models
- Repositorio GitHub del proyecto: https://github.com/hugocornellier/face_detection_tflite
- Release `models-v1`: https://github.com/hugocornellier/face_detection_tflite/releases/tag/models-v1
- Paquete Flutter: https://pub.dev/packages/face_detection_tflite
- MediaPipe (Google AI Edge): https://github.com/google-ai-edge/mediapipe
- Guia Face Detector: https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector
- Guia Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- Guia Image Segmenter: https://ai.google.dev/edge/mediapipe/solutions/vision/image_segmenter
- Model card BlazeFace short range: https://storage.googleapis.com/mediapipe-assets/MediaPipe%20BlazeFace%20Model%20Card%20(Short%20Range).pdf
- Model card BlazeFace full range: https://storage.googleapis.com/mediapipe-assets/MediaPipe%20BlazeFace%20Model%20Card%20(Full%20Range).pdf
- Model card BlazeFace sparse full range: https://storage.googleapis.com/mediapipe-assets/MediaPipe%20BlazeFace%20Model%20Card%20(Sparse%20Full%20Range).pdf
- Model card Face Mesh V2: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20MediaPipe%20Face%20Mesh%20V2.pdf
- Model card Blendshape V2: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Blendshape%20V2.pdf
- Model card Selfie Segmentation: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20MediaPipe%20Selfie%20Segmentation.pdf
- Model card Multiclass Segmentation: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Multiclass%20Segmentation.pdf
- Copias archivadas de las model cards: https://github.com/hugocornellier/face_detection_tflite/tree/main/doc/model_cards
