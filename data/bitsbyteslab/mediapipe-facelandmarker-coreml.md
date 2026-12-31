# bitsbyteslab/MediaPipe-FaceLandmarker-CoreML

## Resumen

MediaPipe-FaceLandmarker-CoreML es una conversión a Core ML (formato `MLProgram` para iOS 18+ y macOS 15+) del modelo litert-community/MediaPipe-FaceLandmarker, a su vez idéntico bit a bit al modelo oficial `face_landmarker/float16/latest/face_landmarker.task` de Google MediaPipe. El modelo realiza detección facial y estimación de una malla facial 3D de 478 puntos junto con 52 blendshapes compatibles con ARKit, en tiempo real sobre Apple Silicon aprovechando la Neural Engine (ANE).

Lo desarrolla el usuario bitsbyteslab (bitsbyteslab en Hugging Face) y resuelve el problema de ejecutar el pipeline de Face Landmarker de MediaPipe en dispositivos Apple sin depender del runtime de TFLite/LiteRT, con residencia del 100 % de las operaciones de visión en la ANE y latencias sub-milisegundo en hardware reciente. El repositorio empaqueta tres modelos (detector, landmarks y blendshapes) con un tamaño total de 3,86 MB en `.mlmodelc`, e incluye las versiones sin compilar `.mlpackage` y un script de verificación frente al `.task` oficial.

Es relevante porque la conversión mantiene una paridad muy alta con la implementación oficial (error de 0,13 % del IOD y correlación r = 0,99983 en blendshapes en una foto frontal) mientras reduce la huella a menos de 4 MB y permite inferencia a 0,665 ms por fotograma en un iPhone 17 Pro, lo que lo hace útil para filtros de realidad aumentada, avatares y animación facial en iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres redes: BlazeFace Short Range (detección), FaceMesh V2 con backbone CNN/regresor de landmarks y un MLP-Mixer de blendshapes; empaquetado como Core ML `MLProgram` |
| Parametros totales | no disponible (el repo ocupa 3,86 MB en `.mlmodelc` con pesos FP16 y W16A32; no se publica el recuento de parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija: 128x128 para detección, 256x256 para landmarks) |
| Tipos de cuantizacion | FP16 para detector y landmarks; W16A32 (`BNNSGraph`) para blendshapes |
| Idiomas soportados | no disponible (no aplica, es un modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML `.mlmodelc` (compilado) y `.mlpackage` (`MLProgram`); también incluye `metadata.json` y `geometry_pipeline_metadata_landmarks.binarypb` |

## Arquitectura y entrenamiento

El pipeline reproduce la arquitectura de Face Landmarker de MediaPipe en tres etapas. Primero, un `face_detector` basado en BlazeFace Short Range procesa una imagen RGB 128x128 con zero-padding para mantener la relación de aspecto y devuelve un tensor de regresores de 896 anchors con 16 valores (caja más 6 keypoints) y un tensor de clasificación por anchor. Segundo, un `face_landmarks_detector` de FaceMesh V2 procesa un ROI cuadrado rotado a 256x256 (`scale = 1.5`, alineado mediante los keypoints 0 y 1 del detector) y predice 478 landmarks 3D, un logit de `face_presence` y un logit de `tongue_out`. Tercero, un `face_blendshapes` implementado como MLP-Mixer recibe una selección de 146 landmarks en coordenadas de píxel isotrópicas y produce 52 blendshapes compatibles con ARKit.

No hay datos de entrenamiento propios: el autor ha convertido el modelo base de litert-community, que es idéntico bit a bit al `.task` oficial de Google, por lo que el entrenamiento (procedimiento original de MediaPipe/Google) no se detalla en la información disponible. La innovación técnica de esta publicación es la conversión en sí: se reasignan operaciones para maximizar la ejecución en Apple Neural Engine (100 % ANE en la fase de visión, sin caídas a GPU, CPU ni operaciones de padding), las normalizaciones de entrada se pliegan dentro del grafo (`(x - 127.5) / 127.5` y `x / 255.0`), y el mixer de blendshapes se exporta en W16A32 sobre `BNNSGraph` ejecutado en CPU.

## Capacidades

- Detecta caras en imágenes con el detector BlazeFace Short Range (rango recomendado inferior a 2 metros).
- Predice 478 landmarks faciales 3D (FaceMesh V2) con coordenadas en píxeles del recorte.
- Genera 52 blendshapes compatibles con ARKit (expresiones faciales como sonrisa, boca abierta, cejas, etc.).
- Produce las señales auxiliares `face_presence` y `tongue_out`.
- Ejecución en tiempo real en Apple Silicon con latencias sub-milisegundo por fotograma en el dispositivo de referencia.
- Integración directa en aplicaciones iOS 18+ y macOS 15+ mediante Core ML `MLProgram`.
- Capacidad de seguimiento de vídeo mediante la reutilización del ROI entre fotogramas y re-detección si es necesario (el资源优势 del tracking no se detalla en la información disponible).
- No tiene capacidades de texto, lenguaje, razonamiento, código ni multilingües; es exclusivamente un modelo de visión.

## Casos de uso

- Filtros de realidad aumentada en iOS: el modelo entrega 478 landmarks 3D y 52 blendshapes con una latencia de 0,665 ms en un iPhone 17 Pro, lo que permite superponer máscaras y filtros faciales alineados al fotograma a 60 FPS o más sin cuello de botella en la ANE.
- Captura de expresiones faciales para avatares o Memoji: los blendshapes compatibles con ARKit se pueden mapear directamente al rig facial de un avatar en tiempo real, dado que la salida es la misma que usa la API ARKit.
- Seguimiento facial en videollamadas y efectos de vídeo: el pipeline de tres modelos y su ROI rotado permiten seguir caras parcialmente giradas (hasta 90 grados con degradación medida) y alimentar efectos de belleza o retoque sobre el recorte detectado.
- Aplicaciones médicas o de rehabilitación facial: los 52 blendshapes cuantifican movilidad facial (simetría de la sonrisa, apertura de boca) y permiten registrar su evolución; el modelo se ejecuta en el dispositivo, sin enviar imágenes a la nube.
- Detección de la cara y alineación previa a otros modelos: el `face_detector` y el ROI alineado sirven de etapa de preprocesado para redes de reconocimiento facial, análisis de atención o verificación biométrica que se ejecuten después en el mismo dispositivo.
- Validación de orientación y encuadre en apps de fotografía: la señal `face_presence`, los keypoints de los ojos y la detección de orientación permiten guiar al usuario para una selfie correcta, en un paquete de apenas 3,86 MB que cabe en casi cualquier app.
- Procesamiento local con privacidad: al residir 100 % del cómputo de visión en la ANE del dispositivo, se pueden procesar vídeos o fotos personales para animación facial, control por gestos o efectos sin salida a red.

## Benchmarks y rendimiento

Los datos disponibles son de verificación de paridad frente al modelo oficial de MediaPipe y de latencia en hardware Apple, no benchmarks académicos.

| Escena de prueba | Resolución | Detección (MP / CoreML) | Error E2E de 478 landmarks | 52 blendshapes E2E | CoreML vs TFLite con la misma entrada (256x256) |
|---|---:|---|---|---|---|
| Sonrisa frontal | 4480x6720 | 1 / 1 (score=0,859) | 0,66 px (0,13 % IOD), p95 1,17 px | MAE 0,00266, r=0,99983 | 0,0364 px (máx. 0,0955 px) |
| Vista 3/4 con visera de gorra | 4205x6032 | 1 / 1 (score=0,546) | 1,36 px (0,34 % IOD), p95 3,05 px | MAE 0,00819, r=0,99611 | 0,0428 px (máx. 0,1229 px) |
| Recorte de retrato 3/4 | 2102x2654 | 1 / 1 (score=0,879) | 0,44 px (0,11 % IOD), p95 0,90 px | MAE 0,00189, r=0,99984 | no disponible |
| Cuerpo entero, perfil 90 grados | 3998x5997 | 0 / 0 (máx. 0,188) | comportamiento fuera de rango idéntico (BlazeFace Short Range < 2 m) | no disponible | no disponible |
| Recorte de cara en perfil 90 grados | 1199x1199 | 1 / 1 (score=0,868) | 2,36 px (0,88 % face_w) | MAE 0,01112, r=0,98814 | no disponible |

| Métrica de rendimiento | Valor |
|---|---|
| Tamaño total `.mlmodelc` | 3,86 MB (3 modelos) |
| Residencia en cómputo de visión (A19 Pro) | 100,00 % ANE (0 GPU, 0 CPU, 0 `pad`) |
| Backend de blendshapes | W16A32 `BNNSGraph` (0,939 MB, 114 µs) |
| Latencia por fotograma (iPhone 17 Pro) | 0,665 ms (0,550 ms malla + 0,114 ms mixer) |
| Paridad misma entrada blendshapes vs `.task` oficial | MAE 1,32e-7, máximo delta 8,64e-7 |

## Requisitos de hardware

- El modelo está diseñado para ejecutarse en Apple Silicon con soporte de Core ML `MLProgram`, es decir, iOS 18+ y macOS 15+.
- El dispositivo de referencia es un iPhone 17 Pro (A19 Pro), donde la fase de visión ocupa el 100 % en la ANE y la latencia total medida es de 0,665 ms por fotograma.
- No se proporcionan estimaciones de VRAM ni requisitos de memoria para otros dispositivos; por tamaño (3,86 MB) el consumo de memoria del modelo es mínimo.
- En modelos más antiguos con Neural Engine (A14 o posteriores) se espera compatibilidad, pero no hay mediciones publicadas en la información disponible.
- La etapa de blendshapes se ejecuta en CPU con `BNNSGraph` (`MLComputeUnits.cpuOnly`); el detector y el detector de landmarks usan `.cpuAndNeuralEngine`.
- No hay soporte para despliegues fuera de Core ML (no se publican pesos GGUF, safetensors ni ONNX); para otros ecosistemas debe usarse el modelo base de MediaPipe.
- No se dispone de datos de throughput en vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a este modelo Core ML.

## Comparativa con modelos similares

| Modelo | Tipo y formato | Tamaño | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe-FaceLandmarker-CoreML | Pipeline Core ML `.mlmodelc` | 3,86 MB (3 modelos) | 478 landmarks + 52 blendshapes | Apache 2.0 | Hugging Face (bitsbyteslab) |
| litert-community/MediaPipe-FaceLandmarker | Modelo base LiteRT/TFLite para Android y multiplataforma | no disponible en la información | 478 landmarks + 52 blendshapes | Apache 2.0 | Hugging Face |
| Google MediaPipe `face_landmarker.task` oficial | `.task` para MediaPipe Tasks (TFLite) | no disponible en la información | 478 landmarks + 52 blendshapes | Apache 2.0 | Almacenamiento de Google |
| FaceMesh V2 (MediaPipe) | Modelo original de Face Landmarker | no disponible en la información | 468 landmarks (V2 amplía con iris; 478 con los 10 puntos de iris) | Apache 2.0 | MediaPipe |

La conversión Core ML es la única opción de la lista que combina ejecución íntegra en Neural Engine en Apple y paridad verificada con el `.task` oficial; las alternativas de MediaPipe funcionan en otros runtimes y plataformas. Los datos de rendimiento de los modelos comparables no se recogen en la información disponible.

## Limitaciones y advertencias

- Sesgos: al ser un modelo facial, puede degradarse con rostros de tonos de piel oscuros, personas mayores, barba densa u ocultaciones (gafas de sol, mascarillas), sesgos propios del entrenamiento original de MediaPipe y no evaluados en esta publicación.
- Detección a distancia: el detector BlazeFace Short Range no detecta caras a más de aproximadamente 2 metros; la prueba de cuerpo entero a unos 4-6 metros no detecta ninguna cara.
- Perfiles de 90 grados: el error de landmarks sube a 2,36 px (0,88 % del ancho de cara) y la correlación de blendshapes baja a r = 0,98814; además, `FACE_OVAL` no es adecuado para segmentar máscaras 2D en perfiles, y el autor recomienda usar el convex hull 2D o la teselación en su lugar.
- Restricción de formato: solo funciona en Core ML con iOS 18+ / macOS 15+; no hay exportación a ONNX, TFLite ni PyTorch en el repositorio.
- Contrato de entrada estricto: el detector de blendshapes espera 146 landmarks concretos en coordenadas de píxel isotrópicas `(x * W, y * H)`, no en `[0, 1]`; un preprocesado incorrecto produce salidas erróneas.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación del aviso de licencia; el modelo base también es Apache 2.0.
- Capacidades limitadas al dominio visual: no hay generación de texto, razonamiento ni soporte multilingüe, por lo que no debe evaluarse como modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido de texto generado, pero los landmarks y blendshapes pueden producir valores plausibles aunque incorrectos en caras ocluidas o muy giradas.
- Al ser una conversión reciente (creada en diciembre de 2026) con 0 descargas y 0 likes en la información disponible, no hay validación comunitaria ni pruebas de terceros publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bitsbyteslab/MediaPipe-FaceLandmarker-CoreML
- Modelo base: https://huggingface.co/litert-community/MediaPipe-FaceLandmarker
- Modelo oficial `.task` de Google MediaPipe: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task
- Script de verificación incluido en el repositorio: `scripts/verify_mediapipe_facelandmarker_e2e.py`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
