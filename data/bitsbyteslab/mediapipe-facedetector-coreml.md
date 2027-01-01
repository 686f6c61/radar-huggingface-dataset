# bitsbyteslab/MediaPipe-FaceDetector-CoreML

## Resumen

MediaPipe-FaceDetector-CoreML es una conversión a Core ML (formato `.mlmodelc` y `.mlpackage`, tipo `MLProgram`) de los tres modelos oficiales de detección facial de Google MediaPipe basados en la arquitectura BlazeFace. El paquete lo publica el usuario `bitsbyteslab` en Hugging Face y está pensado para ejecutarse en Apple Silicon (iOS 18+ y macOS 15+), aprovechando la Apple Neural Engine (ANE). Resuelve la detección de cajas delimitadoras de rostros junto con 6 puntos clave faciales (ojos, orejas, nariz y boca) en tiempo real.

Incluye tres variantes: `blaze_face_full_range_sparse` (recomendada, `192×192`, 2.304 anchors, pesos dispersos sin pérdida de precisión, 0,596 MB), `blaze_face_full_range` (densa, `192×192`, 2.304 anchors, 1,198 MB) y `blaze_face_short_range` (ultraligera, `128×128`, 896 anchors, 0,292 MB, orientada a selfies y distancias cortas). El conjunto completo de los tres `.mlmodelc` compilados ocupa 2,09 MB.

Es relevante porque ofrece paridad numérica y geométrica prácticamente exacta frente a los `.tflite` oficiales de MediaPipe Tasks (IoU ≥ 0,9931 en las seis fotografías 4K–8K evaluadas) con latencias sub-milisegundo en ANE, lo que permite desplegar detección facial de alta calidad en dispositivos Apple sin depender del runtime de TensorFlow Lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlazeFace (detector de una etapa basado en CNN con FPN ligero en la variante full-range); conversión a Core ML `MLProgram` |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `FLOAT16` en todas las variantes; la variante sparse emplea pesos dispersos sin pérdida ("lossless sparse") |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` (compilado) y `.mlpackage` (Core ML `MLProgram`) |

Resolucion de entrada y anchors por variante:

| Variante | Entrada | Anchors | Precisión | Tamaño `.mlmodelc` | Compute units recomendadas |
|---|---:|---:|---|---:|---|
| `blaze_face_full_range_sparse` | 192×192 | 2.304 (`48×48×1`) | FLOAT16, sparse sin pérdida | 0,596 MB | `.cpuAndNeuralEngine` |
| `blaze_face_full_range` | 192×192 | 2.304 (`48×48×1`) | FLOAT16, densa | 1,198 MB | `.cpuAndNeuralEngine` |
| `blaze_face_short_range` | 128×128 | 896 (`16×16×2 + 8×8×6`) | FLOAT16 | 0,292 MB | `.cpuAndNeuralEngine` |

## Arquitectura y entrenamiento

Los tres modelos son conversiones directas de los detectores de rostro BlazeFace oficiales de Google MediaPipe (`litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range-Sparse`, `Full-Range` y `Short-Range`). BlazeFace es un detector de una etapa con una arquitectura CNN muy ligera y cabezales de regresión de cajas y clasificación sobre anchors. La variante full-range emplea un FPN (feature pyramid network) que mejora la detección de rostros pequeños o lejanos, mientras que la variante sparse logra una reducción del 49,2 % en tamaño (0,596 MB frente a 1,198 MB) manteniendo un diff de 0,00e+00 respecto a la versión densa, es decir, paridad exacta.

En cuanto a los detalles de la conversión a Core ML, todos los grafos ejecutan el 100 % de las operaciones en ANE según `MLComputePlan` (163/163 en sparse, 191/191 en full-range, 108/108 en short-range), con 0 operaciones innecesarias de `pad`, `transpose` o `reshape` (layouts 4D NCHW). No se proporcionan datos de entrenamiento de los modelos originales (número de imágenes, composición del dataset ni si hubo fine-tuning o destilación), por lo que esa información no está disponible. Lo que sí documenta el autor son mediciones de latencia en ANE: 0,494 ms (full-range sparse, 4,8× más rápido que en GPU), 0,585 ms (full-range, 3,9× vs GPU) y 0,429 ms (short-range, 3,9× vs GPU) en un Mac M1 Pro.

## Capacidades

- Detección de cajas delimitadoras de rostros en imágenes y vídeo, con hasta ~5 m de rango en las variantes full-range y ≤2 m en short-range.
- Regresión de 6 puntos clave faciales (ojos, orejas, nariz y boca) por rostro detectado.
- Detección multi-rostro: la variante sparse detectó 2/2 rostros en una escena callejera donde full-range detectó 1/1.
- Capacidad de detectar rostros pequeños o lejanos (hasta ~5 % de la altura del fotograma en full-range) y rostros desenfocados de fondo.
- Cero falsos positivos en la imagen negativa evaluada (`ruslananaida`, 5401×3605) con las tres variantes.
- Ejecución acelerada en Apple Neural Engine mediante Core ML, con los tres modelos configurados para `.cpuAndNeuralEngine`.
- Integración con el pipeline de `object-detection` de Hugging Face y con los formatos `.mlmodelc` / `.mlpackage` propios de iOS 18 y macOS 15.
- No dispone de capacidades generativas, multilingües, tool calling ni agentes: es un modelo puramente de visión por ordenador.

## Casos de uso

- **Desbloqueo y autenticación en apps iOS 18+**: usar `blaze_face_short_range` (0,292 MB, 0,429 ms en ANE) para localizar el rostro y sus 6 puntos clave en tiempo real en el feed de la cámara frontal; la latencia sub-milisegundo y el tamaño mínimo son adecuados para procesos de liveness y alineación facial con Face ID o sistemas propios.
- **Edición fotográfica con retoque automático en macOS**: `blaze_face_full_range_sparse` (0,596 MB, 0,494 ms) permite detectar todos los rostros de fotos 4K–8K, incluyendo los desenfocados de fondo, para aplicar enfoque, correcciones de exposición o etiquetado por lotes en apps de escritorio sin GPU dedicada.
- **Videollamadas y seguimiento de encuadre**: `blaze_face_short_range` procesa frames de cámara a resolución 128×128 con 896 anchors; con 0,429 ms por inferencia en ANE es viable el seguimiento a 60 fps o más y el recorte automático del encuadre en apps tipo cámara o centro de reuniones.
- **Análisis de escenas y aforo en tiempo real**: `blaze_face_full_range_sparse` detecta varios rostros en escenas de calle o salas hasta ~5 m; el rendimiento ANE permite procesar vídeo 4K en directo en iPhone o Mac para contar personas y estimar orientación con los puntos clave.
- **Etiquetado y organización de bibliotecas fotográficas**: las tres variantes mantienen paridad con MediaPipe oficial (IoU ≥ 0,9931 en las fotos evaluadas), por lo que un pipeline de inferencia en dispositivo puede usar la variante dense para máxima SNR o la sparse para ahorrar memoria al clasificar miles de fotos sin conexión.
- **Preprocesado para reconocimiento facial o avatares**: los 6 keypoints devueltos (con error de 0,10–6,89 px según variante y escena) sirven para alinear caras antes de un modelo de embeddings faciales o para animar avatares en apps de AR; la conversión Core ML permite ejecutar todo el pipeline en el dispositivo sin enviar imágenes a servidores.
- **Cámara de seguridad y videoporteros compatibles con HomeKit**: con 0,292–0,596 MB y arranque rápido, la detección puede ejecutarse en Apple Silicon de forma continua en segundo plano y activar la notificación o grabación solo cuando aparece un rostro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de métricas estándar (MMLU, HumanEval, etc.), al tratarse de un modelo de visión. El autor sí proporciona medidas de fidelidad y rendimiento específicas:

| Métrica | `full_range_sparse` | `full_range` | `short_range` |
|---|---:|---:|---:|
| Tamaño `.mlmodelc` | 0,596 MB | 1,198 MB | 0,292 MB |
| Operaciones en ANE (`MLComputePlan`) | 163/163 (100 %) | 191/191 (100 %) | 108/108 (100 %) |
| Latencia ANE en Mac M1 Pro | 0,494 ms | 0,585 ms | 0,429 ms |
| Aceleración frente a GPU | 4,8× | 3,9× | 3,9× |
| SNR FPN (peor caso) | No disponible | 50,6–56,0 dB | No disponible |
| Rango de detección | ~5 m | ~5 m | ≤2 m |

Paridad end-to-end frente a los `.tflite` oficiales de MediaPipe en seis fotos reales de 4K a 8K:

| Foto | Resolución | `short_range` (MP/CoreML · IoU · kp err) | `full_range` (MP/CoreML · IoU · kp err) | `full_range_sparse` (MP/CoreML · IoU · kp err) |
|---|---:|---|---|---|
| `dion-martins` (frontal) | 4480×6720 | 1/1 · 0,9964 · 1,76 px | 1/1 · 0,9961 · 0,10 px | 1/1 · 0,9947 · 0,46 px |
| `gabbiistudios` (interior) | 4548×5685 | 1/1 · 0,9973 · 2,07 px | 1/1 · 0,9979 · 0,73 px | 1/1 · 0,9972 · 2,22 px |
| `georgi-kalaydzhiev` (calle) | 4205×6032 | 1/1 · 0,9946 · 6,89 px | 1/1 · 0,9953 · 1,17 px | 2/2 · 0,9939 · 1,46 px |
| `amonwat-dumkrut` (cuerpo entero) | 3998×5997 | 0/0 (fuera de 2 m) | 1/1 · 0,9931 · 0,96 px | 1/1 · 0,9943 · 0,41 px |
| `sou-jest` (retrato 8K) | 8256×5504 | 1/1 · 0,9971 · 4,35 px | 1/1 · 0,9987 · 0,87 px | 1/1 · 0,9986 · 0,31 px |
| `ruslananaida` (negativa) | 5401×3605 | 0/0 | 0/0 | 0/0 |

Los `|Δscore|` máximos frente a los `.tflite` son ≤ 0,0042 (sparse), ≤ 0,0024 (full-range) y ≤ 0,0016 (short-range).

## Requisitos de hardware

- **Hardware objetivo**: Apple Silicon (ANE) bajo iOS 18+ y macOS 15+; el paquete está convertido a Core ML y no se distribuye versión para GPU NVIDIA, CUDA ni x86.
- **VRAM / memoria**: los tres modelos compilados suman 2,09 MB; en ejecución ANE la huella de memoria es mínima (no se proporciona una cifra formal de VRAM, pero el tamaño de los pesos en FP16 es 0,292–1,198 MB).
- **GPU o chip recomendado**: Apple M1 Pro o superior en Mac; cualquier dispositivo Apple con Neural Engine de al menos 16 núcleos (iPhone 15/16, iPad con chip M, Mac M-series). El autor midió las latencias en Mac M1 Pro.
- **Cabe en dispositivos de consumo**: sí, en todos los dispositivos Apple con ANE compatibles con iOS 18 / macOS 15; no está pensado para GPUs de consumo tipo RTX.
- **Opciones de despliegue**: Core ML de forma nativa (Xcode, Swift, `coremltools`); compute units `.cpuAndNeuralEngine`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo. El formato `.mlpackage` puede convertirse posteriormente con `coremltools` a otros runtimes si se desea.
- **Latencia y throughput estimados**: 0,429 ms (short-range), 0,494 ms (full-range sparse) y 0,585 ms (full-range) por inferencia en ANE en Mac M1 Pro, lo que equivale a más de 1.600 inferencias por segundo en el caso sparse en ese chip. No se proporcionan cifras de throughput en iPhone.

## Comparativa con modelos similares

| Modelo | Tamaño | Entrada | Licencia | Plataforma | Rendimiento / notas |
|---|---:|---:|---|---|---|
| **MediaPipe-FaceDetector-CoreML (sparse)** | 0,596 MB | 192×192 | Apache 2.0 | iOS 18+, macOS 15+ (ANE) | 0,494 ms en M1 Pro; IoU 0,9939–0,9986 vs MediaPipe |
| MediaPipe-FaceDetector-BlazeFace-Full-Range (`.tflite` de LiteRT) | 1,198 MB (densa; sparse 0,596 MB) | 192×192 | Apache 2.0 | Android, Linux, TensorFlow Lite / LiteRT | Referencia oficial; el paquete Core ML mantiene paridad (IoU ≥ 0,9931) |
| MediaPipe-FaceDetector-BlazeFace-Short-Range (`.tflite`) | 0,292 MB | 128×128 | Apache 2.0 | Android, Linux, TensorFlow Lite / LiteRT | 0,429 ms en ANE; rango ≤2 m; 896 anchors |
| Otras alternativas de detección facial en Core ML | No disponible | No disponible | No disponible | iOS / macOS | No se dispone de una comparativa directa en la información suministrada |

La ventaja diferencial de este paquete frente a los `.tflite` oficiales es la ejecución nativa en ANE con latencias sub-milisegundo y sin el runtime de TensorFlow Lite; en contrapartida, solo funciona en el ecosistema Apple.

## Limitaciones y advertencias

- **Plataforma restringida**: requiere iOS 18+ o macOS 15+ y Apple Silicon; no es ejecutable en Android, Windows ni Linux(x86) con los formatos incluidos.
- **Sesgos**: no se documentan sesgos del modelo; al proceder de BlazeFace entrenado por Google, hereda los sesgos de su dataset de entrenamiento (no especificado en la información disponible).
- **Rango y tamaño de rostro**: `short_range` no detecta rostros a más de ~2 m (en la foto `amonwat-dumkrut` dio 0/0); `full_range` y `full_range_sparse` detectan hasta ~5 m. Rostros extremadamente pequeños o muy ocluidos pueden quedar sin detectar.
- **Error de keypoints**: el error de puntos clave varía entre 0,10 px y 6,89 px según la variante y la escena; `short_range` es el que más error registra en el caso de la foto callejera (6,89 px).
- **Licencia Apache 2.0**: permite uso comercial con atribución y aviso de cambios; conviene revisar las obligaciones de la licencia de los modelos base de LiteRT en caso de redistribución.
- **Sin datos de entrenamiento**: no se documentan los datos de entrenamiento ni los parámetros del modelo original, por lo que no se puede auditar el origen de los pesos ni reproducir el entrenamiento.
- **Alucinaciones**: no aplica en el sentido de generación de texto, pero al ser un detector pueden producirse falsos positivos en escenas con formas faciales ambiguas fuera de las imágenes probadas; el autor solo valida con una imagen negativa.
- **Uso en producción**: el rendimiento está medido solo en Mac M1 Pro; conviene validar la latencia y la paridad en el dispositivo objetivo (iPhone/iPad) antes de desplegar. Los bundles `.mlmodelc` deben generarse con la versión de Xcode/coremltools compatible con iOS 18.
- **Tamaño del repo**: la página indica 0.0 GB y el autor no detalla los ficheros `.mlpackage` completos; conviene verificar que el `.mlpackage` está completo antes de usarlo en iOS 18.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bitsbyteslab/MediaPipe-FaceDetector-CoreML
- Modelos base (LiteRT):
  - https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range-Sparse
  - https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Full-Range
  - https://huggingface.co/litert-community/MediaPipe-FaceDetector-BlazeFace-Short-Range
- MediaPipe Face Detection (documentación oficial de Google): https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector
- BlazeFace (artículo original): https://arxiv.org/abs/1907.05019
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- coremltools (repositorio): https://github.com/apple/coremltools
