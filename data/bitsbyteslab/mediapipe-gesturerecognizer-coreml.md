# bitsbyteslab/MediaPipe-GestureRecognizer-CoreML

## Resumen

MediaPipe-GestureRecognizer-CoreML es una conversión a Core ML de los modelos de reconocimiento de gestos de manos de MediaPipe, publicada por el usuario bitsbyteslab a partir de `litert-community/MediaPipe-GestureRecognizer`, que a su vez es idéntico byte a byte al `gesture_recognizer.task` oficial de Google (SHA-256 `97952348cf6a6a4915c2ea1496b4b37ebabc50cbbf80571435643c455f2b0482`). El paquete resuelve la detección y el seguimiento en tiempo real de manos múltiples con 21 puntos 3D por mano, clasificación de lateralidad, reconocimiento de 8 gestos y generación de embeddings de 128 dimensiones, todo ejecutándose de forma nativa en Apple Silicon (iOS 18+ y macOS 15+).

El interés de esta conversión está en la eficiencia: el conjunto de tres modelos ocupa 8,49 MB y el modelo de visión se ejecuta al 100 % en la Neural Engine (248 de 248 operaciones, sin caídas a GPU ni CPU). Con ello se alcanzan 0,403 ms por fotograma en un iPhone 17 Pro con una mano (unos 2.480 FPS), lo que deja margen para pipelines de visión por computador a 60 FPS o superiores sin penalización térmica.

No es un modelo de lenguaje: es un conjunto de redes convolucionales ligeras orientadas a la percepción visual de manos en el dispositivo, pensado para desarrolladores de apps iOS/macOS que quieran gestos en tiempo real sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres redes: BlazePalm FPN (detector de palmas, 192×192), HandMesh V2 (detector de 21 puntos 3D, 224×224) y MLP fusionado para embeddings y clasificador de gestos |
| Parametros totales | no disponible (peso total del paquete `.mlmodelc`: 8,49 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | Peso nativo FP16 en los dos modelos de visión y FP32 en el clasificador `BNNSGraph` |
| Idiomas soportados | no disponibles (salida de etiquetas de gesto en inglés: 8 clases) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML `.mlmodelc` (compilado) y `.mlpackage` (iOS 18, `MLProgram`) |

Desglose de los tres componentes del paquete:

| Componente | Tamaño | Precisión | Unidad de cómputo recomendada | Salida |
|---|---:|---|---|---|
| `hand_detector.mlmodelc` | 2,404 MB | FLOAT16 | `.cpuAndNeuralEngine` | 2.016 anclas, 7 puntos clave de palma |
| `hand_landmarks_detector.mlmodelc` | 5,526 MB | FLOAT16 | `.cpuAndNeuralEngine` | 21×3 puntos clave + presencia + lateralidad + 21×3 coordenadas de mundo |
| `hand_gesture_classifier.mlmodelc` | 0,561 MB | FLOAT32 | `.cpuOnly` (`BNNSGraph`) | Vector `[1, 8]` de gestos + embedding `[1, 128]` |

## Arquitectura y entrenamiento

El paquete replica la arquitectura del `gesture_recognizer.task` oficial de MediaPipe, que originalmente agrupa cuatro submodelos TFLite: `hand_detector`, `hand_landmarks_detector`, `gesture_embedder` y `canned_gesture_classifier`. En esta conversión los dos últimos, que son MLP muy pequeños, se fusionan en un único `hand_gesture_classifier.mlmodelc` con doble salida (gestos y embedding), manteniendo los tres paquetes separados según la unidad de cómputo óptima.

El detector de palmas es un BlazePalm con FPN a resolución 192×192 y 2.016 anclas, que predice 7 puntos clave de palma para estimar la ROI de la mano. Sobre esa ROI, HandMesh V2 a 224×224 regresa 21 puntos clave en 3D, un indicador de presencia, la lateralidad (izquierda/derecha) y 21×3 coordenadas de mundo. El clasificador de gestos procesa la concatenación de estos puntos clave con un MLP de dos capas que produce 8 probabilidades de gesto y un embedding de 128 dimensiones para clasificadores personalizados descendentes.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si se aplicaron técnicas de refuerzo o ajuste fino posteriores. La conversión es fiel al modelo original de Google, por lo que hereda su entrenamiento sin alteraciones.

## Capacidades

- Detección de manos múltiples en imagen o vídeo, con seguimiento entre fotogramas.
- Predicción de 21 puntos clave en 3D por mano (coordenadas de imagen y de mundo).
- Estimación de lateralidad de la mano (izquierda o derecha) con puntuación de confianza.
- Clasificación de 8 gestos canónicos (pulgar arriba, pulgar abajo, victoria, apuntar hacia arriba, OK, puño, mano abierta y ninguno) con probabilidades por clase.
- Generación de embeddings de 128 dimensiones por mano para entrenar clasificadores personalizados de gestos.
- Procesamiento de imágenes de alta resolución con remuestreo anti-aliasing en la fase de letterbox, lo que evita perder manos pequeñas en fotos de 45 MP.
- Ejecución nativa en Apple Silicon con residencia total en Neural Engine para los modelos de visión.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni audio.

## Casos de uso

- Control por gestos en apps de iOS: el modelo permite mapear gestos como victoria o pulgar arriba a acciones de la interfaz con latencia por debajo de 0,5 ms por fotograma, lo que encaja en bucles de renderizado de 60 o 120 Hz.
- Accesibilidad: personas con movilidad reducida o sordera pueden usar gestos de mano para controlar dispositivos o comunicarse, con la ventaja de que la inferencia ocurre en el dispositivo y no hay latencia de red ni envío de vídeo a servidores.
- Videollamadas y realidad aumentada: el seguimiento de 21 puntos clave en 3D alimenta filtros, avatares o efectos que reaccionan a la posición de la mano, funcionando en tiempo real incluso en fotogramas de alta resolución.
- Interacción sin contacto en pantallas compartidas o kioscos: en un iPad o Mac con cámara, el modelo detecta gestos de varias manos simultáneamente para navegar menús o presentaciones sin tocar la pantalla.
- Educación y rehabilitación: aplicaciones que registran la posición de la mano a lo largo del tiempo para corregir posturas, enseñar lengua de signos simplificada o hacer seguimiento de ejercicios de fisioterapia con las coordenadas 3D y la serie temporal de landmarks.
- Sistemas de firma de datos para clasificadores propios: el embedding de 128 dimensiones permite entrenar sobre el dispositivo un clasificador de gestos específicos de una app sin reentrenar el modelo base, reutilizando el extractor de características.
- Automatización de flujos con foto: el detector funciona sobre imágenes de 45 MP con letterbox anti-aliasing, útil para procesar fotos de archivo o de cámaras de alta resolución en las que las manos ocupan una fracción pequeña del encuadre.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de paridad y rendimiento, no de benchmarks académicos como MMLU o HumanEval (no aplicables a este tipo de modelo).

| Escena de prueba | Resolución | Manos (MediaPipe / CoreML) | Lateralidad (MP / CoreML) | Gesto (MP / CoreML) | Error medio 21 puntos |
|---|---:|---|---|---|---|
| `thumbs_up` oficial | 420×420 | 1 / 1 | Right (0,98) / Right (0,98) | Thumb_Up (0,732) / Thumb_Up (0,719) | 1,31 px (1,65 % del span) |
| `pointing_up` oficial | 419×419 | 1 / 1 | Left (0,99) / Left (1,00) | Pointing_Up (0,819) / Pointing_Up (0,809) | 1,58 px (1,49 % del span) |
| `victory` oficial | 418×418 | 1 / 1 | Right (0,99) / Right (0,99) | Victory (0,908) / Victory (0,952) | 3,19 px (2,03 % del span) |
| `thumbs_down` oficial | 427×640 | 1 / 1 | Right (0,99) / Right (0,99) | Thumb_Down (0,773) / Thumb_Down (0,900) | 10,00 px (2,83 % del span) |
| Dos manos en mejillas | 8256×5504 | 1 / 2 | Right / Right + Left | None / None + None | 4,57 % del span (H0) |
| Dos manos en pelo | 4548×5685 | 2 / 2 | Left + Right / Left + Right | None / None | 5,57 % / 2,37 % del span |
| Mano cosiendo | 5401×3605 | 1 / 1 | Right (0,95) / Right (0,99) | None (0,531) / None (0,563) | 1,93 % del span |

Métricas de rendimiento adicionales publicadas:

| Métrica | Valor |
|---|---|
| Tamaño total `.mlmodelc` | 8,49 MB (3 modelos) |
| Residencia en Neural Engine (A19 Pro) | 100,00 % (248/248 operaciones, 0 GPU, 0 CPU, 0 `pad`) |
| Backend del clasificador de gestos | `BNNSGraph` FP32 puro (0,561 MB, 5,3 µs) |
| Fotograma de seguimiento (iPhone 17 Pro, 1 mano) | 0,403 ms (2.480 FPS: 0,398 ms malla + 0,005 ms clasificador) |
| Paridad por recorte idéntico frente a TFLite | 0,043–0,089 px (0,13 mm en 3D), 127–148 dB en clasificador |

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente: iOS 18+ y macOS 15+ con Neural Engine.
- Residencia recomendada: `.cpuAndNeuralEngine` para `hand_detector` y `hand_landmarks_detector`; `.cpuOnly` (`BNNSGraph`) para `hand_gesture_classifier`.
- No requiere GPU dedicada ni VRAM en el sentido habitual: consume la Neural Engine y alrededor de 8,49 MB de almacenamiento y memoria de pesos.
- Rendimiento medido en iPhone 17 Pro (chip A19 Pro): 0,403 ms por fotograma con una mano, suficiente para 2.480 FPS nominales.
- Compatible con cualquier dispositivo Apple con Neural Engine y sistema operativo iOS 18 / macOS 15 o superior, aunque las cifras de rendimiento publicadas corresponden a A19 Pro.
- Opciones de despliegue: Core ML nativo en Xcode, `.mlmodelc` compilado o `.mlpackage` para compilar en tiempo de instalación. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Precisión | Plataforma | Licencia | Notas |
|---|---|---:|---|---|---|---|
| MediaPipe-GestureRecognizer-CoreML (este) | Detector + landmarks + clasificador de gestos | 8,49 MB | FP16 (visión) / FP32 (clasificador) | Apple Silicon, iOS 18+ / macOS 15+ | Apache-2.0 | 100 % Neural Engine, 0,403 ms por fotograma en A19 Pro |
| `litert-community/MediaPipe-GestureRecognizer` | Detector + landmarks + clasificador de gestos | no disponible | no disponible | Android / Linux / TensorFlow Lite | Apache-2.0 | Modelo base; mismo `gesture_recognizer.task` que el oficial de Google |
| `gesture_recognizer.task` oficial de Google (MediaPipe) | Detector + landmarks + clasificador de gestos | no disponible | float16 | Multiplataforma (TFLite) | Apache-2.0 | Referencia de paridad; menor resolución efectiva en fotos de alta resolución por remuestreo `INTER_LINEAR` |

## Limitaciones y advertencias

- Solo se ejecuta en Apple Silicon con Core ML (iOS 18+ / macOS 15+); no es portable a Android, Linux ni Windows sin reconvertir a otro formato.
- Reconoce solo 8 gestos canónicos; los gestos personalizados requieren entrenar un clasificador propio sobre los embeddings de 128 dimensiones.
- La lateralidad se estima con puntuaciones de confianza que pueden ser erróneas cuando la mano está parcialmente ocluida o girada, como se observa en la escena de dos manos en mejillas, donde MediaPipe detecta una mano y CoreML dos.
- En escenas muy pobladas o con manos pequeñas puede haber discrepancias entre versiones; el propio modelo documenta un caso de 45 MP donde la versión oficial de MediaPipe pierde una mano por aliasing.
- No se han publicado datos de sesgo demográfico, tono de piel ni condiciones de iluminación; el rendimiento puede degradarse en manos con guantes, movimientos rápidos o fondos con texturas similares a la piel.
- Aunque la licencia es Apache-2.0, cualquier redistribución debe conservar el aviso de licencia y la atribución correspondiente.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; se trata de una conversión recién publicada, por lo que la madurez de la comunidad y el soporte son limitados.
- No se han encontrado resultados de benchmarks académicos; las métricas disponibles son de paridad numérica y latencia, no de precisión global en conjuntos estándar.

## Enlaces

- Página de Hugging Face: https://huggingface.co/bitsbyteslab/MediaPipe-GestureRecognizer-CoreML
- Modelo base: https://huggingface.co/litert-community/MediaPipe-GestureRecognizer
- Modelo `.task` oficial de Google (referencia de paridad): https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task
- Documentación de MediaPipe Gesture Recognizer: no disponible en la información proporcionada.
