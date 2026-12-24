# litert-community/RTMPose-Face-WFLW-LiteRT

## Resumen

RTMPose-Face-WFLW-LiteRT es la versión convertida a LiteRT (el formato `tflite`/LiteRT de Google para inferencia en dispositivo) del modelo RTMPose de mmpose especializado en alineación facial densa: predice 98 puntos clave faciales (contorno, cejas, ojos, nariz, boca y pupilas) entrenados sobre el conjunto de datos WFLW. El modelo original pertenece a la familia RTMPose de OpenMMLab (`open-mmlab/mmpose`) y aquí se distribuye en fp16 con un tamaño de 33,6 MB.

El problema que resuelve es la detección densa de landmarks faciales en el propio dispositivo (móvil Android, Raspberry Pi, navegador web), sin depender de servidores externos ni de conectividad. Su interés ahora radica en que se ejecuta completamente en la GPU del terminal mediante `CompiledModel` (ML Drift) en Android y también sobre la NPU Hexagon de Snapdragon, con latencias medidas de 1,90 ms p50 en NPU y 6,77 ms p50 en GPU sobre un Galaxy S26, manteniendo una correlación de 0,9995 frente a la salida de PyTorch.

La entrada es una cara centrada y redimensionada a 256×256 en formato NCHW con la normalización media/std de mmpose, y la salida son dos mapas SimCC (`simcc_x` y `simcc_y`, de forma `[1, 98, 512]`) a partir de los cuales cada landmark se extrae con `argmax` dividido por 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMPose (mmpose) con cabeza de decodificación SimCC; cuantizado/convertido a LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×3×256×256) |
| Tipos de cuantizacion | fp16 (tamaño del artefacto: 33,6 MB) |
| Idiomas soportados | no disponible (tarea de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT / TFLite (`rtm_face_fp16.tflite`) |

## Arquitectura y entrenamiento

El modelo es un estimador de puntos clave del tipo RTMPose de OpenMMLab, entrenado sobre WFLW y orientado a 98 landmarks faciales. En la conversión a LiteRT no se ha modificado el grafo de la familia RTMPose: se aplican los mismos arreglos necesarios para Mali (sustitución de `ScaleNorm` por SafeRMSNorm y conversión del producto de matrices `act@act` de la GAU a broadcast-reduce), sin operadores prohibidos, con tensores de dimensión ≤ 4D y una correlación tflite-frente-a-torch de 1,0. La salida se decodifica con SimCC: dos salidas `simcc_x` y `simcc_y` de `[1, 98, 512]`, donde cada bin corresponde a medio píxel dentro de la ventana de 256×256.

El preprocesado consiste en recortar y centrar la cara, redimensionarla a 256×256, aplicar la media/std de mmpose (media RGB `[123.675, 116.28, 103.53]`, std `[58.395, 57.12, 57.375]` sobre escala 0-255) y entregar el tensor en NCHW. No se documentan en la información disponible detalles sobre el número de tokens, la composición exacta del dataset ni técnicas de ajuste como RLHF o DPO, al tratarse de un modelo de visión supervisado y no de un modelo generativo de lenguaje.

## Capacidades

- Detección densa de 98 puntos clave faciales: contorno, cejas, ojos, nariz, boca y pupilas.
- Alineación facial complementaria a detectores de 5 puntos (cara centrada como entrada).
- Inferencia completamente en dispositivo sobre Android con `CompiledModel` en GPU (residencia 333/333 nodos en GPU).
- Ejecución sobre NPU Hexagon de Snapdragon (compilación JIT en dispositivo, 3,56 veces más rápida que en GPU).
- Ejecución en navegador mediante LiteRT.js y WebGPU.
- Ejecución en CPU sobre Raspberry Pi 5 con XNNPACK a 4 hilos.
- Extracción de coordenadas por `argmax` sobre SimCC con precisión de medio píxel.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje natural: su dominio es exclusivamente visual.

## Casos de uso

- Desbloqueo o verificación biométrica facial: el pipeline detecta la cara, la centra a 256×256 y usa los 98 landmarks (incluidas pupilas) para alinear la toma antes de la comparación biométrica, aprovechando la latencia de 1,90 ms en NPU para un bucle en tiempo real.
- Filtros de belleza y efectos AR en apps Android: los 98 puntos permiten deformar o superponer maquillaje virtual sobre labios, ojos y contorno, y la residencia completa en GPU (333/333 nodos) evita transferencias entre CPU y GPU que penalizarían el fotograma.
- Seguimiento de la mirada y dirección de atención: las coordenadas de pupilas y contorno ocular permiten estimar hacia dónde mira el usuario, útil en herramientas de accesibilidad o estudios de usabilidad en móvil y navegador.
- Reencuadre automático de vídeo y foto: con el contorno facial y los ojos se puede recortar o centrar automáticamente al sujeto en aplicaciones de cámara o edición ligera, ejecutando el modelo en navegador con LiteRT.js y WebGPU.
- Detección de fatiga o somnolencia del conductor en dispositivos embebidos: la medición de la apertura ocular y la posición de la cabeza en Raspberry Pi 5 (71,6 ms p50 en CPU) permite un bucle de ~14 fps sobre hardware de bajo coste sin conexión.
- Anonimización o censura de caras en grabaciones: la obtención de 98 puntos permite generar una máscara precisa de la cara en un sistema de edición por lotes en escritorio o servidor edge, sin enviar el vídeo a la nube.
- Análisis de expresiones faciales en investigación: los landmarks de boca, cejas y ojos sirven de base a métricas geométricas de expresión (apertura, elevación de cejas) sobre datos WFLW o nuevos conjuntos.

## Benchmarks y rendimiento

La información disponible no incluye métricas estándar tipo MMLU, HumanEval o GSM8K, porque el modelo no es de lenguaje. Sí se publican mediciones de latencia y fidelidad en dispositivo:

| Plataforma | Runtime / Accelerator | Latencia p50 | Notas |
|---|---|---:|---|
| Samsung Galaxy S26 (Snapdragon 8 Elite Gen 5) | LiteRT 2.2.0, NPU Hexagon v81 | 1,90 ms | carga en caché 115 ms, compilación JIT inicial 1,0 s |
| Samsung Galaxy S26 | LiteRT 2.2.0, GPU (Adreno / ML Drift) | 6,77 ms | carga 1237 ms |
| Raspberry Pi 5 Model B | LiteRT 2.2.0.dev20260804, CPU/XNNPACK 4 hilos | 71,6 ms | — |
| Navegador Chromium 151 en M4 Max | LiteRT.js 2.5.3, WebGPU | 7,40 ms | salida coincide con CPU |
| Pixel 8a (Tensor G3) | CompiledModel (LITERT_CL) GPU | runs | 333/333 nodos en GPU |

Además, la fidelidad de conversión publicada es corr tflite-frente-a-torch 1,0 y correlación device-frente-a-PyTorch (SimCC) 0,9995 sobre 98 landmarks. El NPU es 3,56 veces más rápido que la GPU y carga 10,79 veces más rápido (115 ms frente a 1237 ms). En Pixel 8a, XNNPACK no consiguió delegar el grafo (`DEPTHWISE_CONV_2D`) y no hay cifra utilizable en CPU para ese dispositivo.

## Requisitos de hardware

- Tamaño del artefacto: 33,6 MB en fp16, lo que permite empaquetarlo dentro de un APK o servirlo desde un CDN sin problemas.
- GPU móviles: ejecutable sobre GPU en Android con `CompiledModel` (ML Drift); validado en Pixel 8a (Tensor G3) con 333/333 nodos en GPU y sobre Adreno de Galaxy S26.
- NPU: soporte en Hexagon v81 (Galaxy S26) con compilación JIT en dispositivo y carga en caché de 115 ms.
- CPU: Raspberry Pi 5 Model B con XNNPACK y 4 hilos a 71,6 ms p50; en Pixel 8a XNNPACK rechaza el grafo, por lo que no hay cifra de CPU fiable en móvil.
- Navegador: LiteRT.js 2.5.3 con WebGPU en Chromium 151 sobre M4 Max a 7,40 ms p50.
- No se especifican requisitos de VRAM para GPU de escritorio; las opciones de despliegue documentadas son LiteRT `CompiledModel` (Android), TFLite `benchmark_model`, LiteRT.js y el intérprete de `ai_edge_litert` en Python para escritorio.
- Latencia y throughput: 1,90 ms p50 en NPU (equivalente a más de 500 inferencias por segundo en bucle cerrado, aunque no se declara throughput oficial).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| RTMPose-Face-WFLW-LiteRT (este) | no disponible | 256×256 RGB → 98 landmarks | no aplica | Apache 2.0 | Hugging Face, LiteRT | Fp16, GPU/NPU Android, navegador, Raspberry Pi |
| RTMPose de mmpose (base) | no disponible | 256×256 → 98 landmarks | no aplica | Apache 2.0 | GitHub open-mmlab/mmpose | Requiere PyTorch y no optimizado para dispositivo |
| Detectores de 5 puntos (típicos) | no disponible | variable → 5 puntos | no aplica | según proyecto | múltiples | Menor densidad de landmarks; este modelo es el complemento denso |
| Otros convertidos a LiteRT de la familia RTMPose | no disponible | similar | no aplica | Apache 2.0 | litert-community | Mismo pipeline de conversión; distinto dataset o variante |

Los datos de los modelos de comparación no se detallan en la información proporcionada; los campos marcados como no disponibles no se han podido confirmar con la fuente.

## Limitaciones y advertencias

- Asume una entrada de cara centrada, recortada y redimensionada a 256×256 con la normalización media/std de mmpose; no incluye detección de cara, por lo que debe combinarse con un detector previo.
- Salida SimCC: los landmarks se obtienen con `argmax` sobre bins de medio píxel; no hay mapa de calor continuo ni puntuaciones de confianza por landmark documentadas.
- Precisión reportada por correlación (0,9995) frente a PyTorch, no por métricas de error en píxeles (NME) sobre WFLW, que no están en la información disponible.
- En Pixel 8a, XNNPACK no consigue delegar el grafo en fp16 (`DEPTHWISE_CONV_2D`), lo que impide usar CPU como plan B fiable en Android.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar también las condiciones de `open-mmlab/mmpose` y del dataset WFLW en el que se entrenó el modelo original.
- Sesgos: al ser un modelo de visión, puede presentar menor precisión en caras con determinadas poses, iluminaciones u oclusiones; no se documentan evaluaciones por subgrupo.
- El repositorio aparece con tamaño de 0.0 GB en la ficha de Hugging Face; conviene descargar los archivos directamente y comprobar su integridad antes de usar en producción.
- Los números de latencia corresponden a dispositivos concretos (Galaxy S26, Pixel 8a, Raspberry Pi 5, M4 Max); no son extrapolables sin medición previa en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/RTMPose-Face-WFLW-LiteRT
- Repositorio mmpose (modelo base): https://github.com/open-mmlab/mmpose
- Guía de GPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-gpu.md
- Guía de NPU en Android: https://github.com/john-rocky/hf-to-litertlm/blob/main/docs/android-npu.md
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/rtmpose-face-wflw/CARD.md
- Documentación de `benchmark_model` de LiteRT: https://ai.google.dev/edge/litert/models/measurement
