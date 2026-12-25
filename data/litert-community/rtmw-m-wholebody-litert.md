# litert-community/RTMW-m-WholeBody-LiteRT

## Resumen

RTMW-m (Whole-Body) en formato LiteRT es la conversión a inferencia en dispositivo del modelo RTMW-m de mmpose (OpenMMLab), un estimador de pose 2D de cuerpo completo capaz de localizar 133 puntos clave de una sola persona: 17 de cuerpo, 6 de pies, 68 faciales y 42 de manos. Lo publica la organización litert-community y deriva directamente del proyecto RTMPose de mmpose, con relación de cuantización respecto al modelo base.

El modelo está pensado para ejecución totalmente en GPU dentro del runtime `CompiledModel` de LiteRT en Android, con residencia completa del grafo (531 de 531 nodos en `LITERT_CL`) y un tamaño de 66 MB en fp16, lo que lo hace adecuado para aplicaciones móviles que necesitan estimación de pose densa sin depender de la nube. Sus latencias medidas son de 11,9 ms p50 en GPU (ML Drift) y 2,66 ms p50 en NPU Hexagon sobre un Galaxy S26, y de 13,3 ms p50 con WebGPU en navegador.

La relevancia actual radica en que demuestra que un head SimCC de 133 keypoints con cuello CSPNeXtPAFPN puede convertirse y ejecutarse íntegramente en aceleradores móviles con una correlación de 0,999 frente a PyTorch y desviaciones inferiores a 0,2 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de estimacion de pose top-down: backbone CSPNeXt, cuello CSPNeXtPAFPN y cabeza RTMW/SimCC (dos salidas 1D por eje) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen fija 1x3x256x192) |
| Tipos de cuantizacion | fp16 (unica variante publicada, `rtmw_fp16.tflite`); no disponible cuantizacion int8 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`); modelo base en PyTorch dentro de mmpose |

Otras especificaciones relevantes: 133 keypoints COCO-WholeBody, entrada RGB 192x256 en NCHW normalizada con media [123.675, 116.28, 103.53] y desviación [58.395, 57.12, 57.375], salidas `simcc_x[1,133,384]` y `simcc_y[1,133,512]`, y tamaño del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un estimador de pose 2D de tipo top-down de la familia RTMPose/RTMW: un backbone CSPNeXt extrae características de un recorte centrado de una sola persona, un cuello CSPNeXtPAFPN fusiona las escalas y una cabeza RTMW de SimCC produce dos mapas unidimensionales (uno por eje) de 384 y 512 bins para los 133 keypoints. La coordenada final se obtiene con `argmax` dividido entre dos, lo que da resolución subpíxel. No es un modelo generativo ni un transformer de lenguaje; no hay datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO documentados en la información disponible.

La innovación técnica de esta conversión está en el proceso de reescritura de operadores para LiteRT (litert-torch), que hace viable la ejecución en GPU móvil: `ScaleNorm` (RMS) se sustituye por `SafeRMSNorm` porque la suma de cuadrados del input (≈3,6 M) desborda fp16 (máximo 65504) en Mali y produce normas infinitas y una cabeza de salida a ceros; el BMM `act@act` de la GAU se reescribe como multiplicación broadcast con reducción; y el `PixelShuffle` de la cabeza se sustituye por un `ConvTranspose2d` depth-to-space (`ZeroStuffConvT2d`) porque el upsample original se traduce a un tensor de 6 dimensiones que la GPU rechaza. El resultado declarado es cero operadores prohibidos, todos los tensores con 4 dimensiones o menos, correlación tflite frente a PyTorch de 1,0 y correlación en dispositivo frente a PyTorch de 0,999.

## Capacidades

- Detección de pose 2D de cuerpo completo con 133 keypoints: 17 de cuerpo, 6 de pies, 68 de cara y 42 de manos.
- Ejecución top-down sobre un único sujeto centrado en el recorte de entrada.
- Predicción con coordenadas subpíxel mediante SimCC (`argmax / 2`).
- Inferencia completamente en GPU móvil con `CompiledModel` de LiteRT (ML Drift) y aceleración opcional en NPU Hexagon (QNN/HTP).
- Ejecución en escritorio con `ai_edge_litert.interpreter` y en navegador con LiteRT.js sobre WebGPU.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de lenguaje, por ser un modelo puramente visual.
- No dispone de modo thinking ni de entradas de audio o texto.

## Casos de uso

- Fitness y entrenamiento guiado en móvil: el modelo da las 133 articulaciones a 11,9 ms p50 en GPU, lo que permite dibujar el esqueleto en tiempo real a 30 fps o más en un teléfono Android sin enviar vídeo a la nube.
- Rehabilitación y seguimiento ortopédico: los 68 keypoints faciales y 42 de manos, junto con los 17 corporales, permiten medir rangos de movimiento de dedos, cabeza y extremidades para registrar la evolución de ejercicios con precisión subpíxel.
- Captura de movimiento y animación de avatares: el esqueleto completo extraído por fotograma alimenta rigs 3D o avatares en aplicaciones de realidad aumentada, con latencia de 2,66 ms p50 en un dispositivo con NPU Hexagon.
- Control gestual en interfaces sin contacto: las 42 keypoints de mano y las 68 faciales habilitan reconocimiento de gestos y expresión facial para kioscos, automoción o accesibilidad, ejecutándose en el propio dispositivo con el recorte centrado de 192x256.
- Análisis deportivo en Raspberry Pi 5: con 110 ms p50 en CPU/XNNPACK a 4 hilos se puede procesar vídeo pregrabado en un dispositivo de bajo coste para generar estadísticas de postura sin GPU.
- Aplicaciones web de análisis de postura: mediante LiteRT.js y WebGPU (13,3 ms p50 en Chromium 151 sobre M4 Max) se integra en una página web con salida idéntica a la de CPU, útil para demos o herramientas de ergonomía en navegador.
- Detección de posturas de riesgo en entornos laborales: el modelo se ejecuta localmente en cámaras edge, evitando el coste de privacidad de subir imágenes, y soporta el pipeline top-down con un detector de persona como etapa previa.

## Benchmarks y rendimiento

Latencias medidas en dispositivo con el modelo publicado:

| Plataforma | Runtime y backend | Latencia p50 | Notas |
|---|---|---|---|
| Galaxy S26 (Snapdragon 8 Elite Gen 5) | LiteRT 2.2.0, GPU (ML Drift) | 11,9 ms | Carga: 1267 ms; mediana de 50 ejecuciones tras 5 calentamientos |
| Galaxy S26 (Hexagon v81) | LiteRT 2.2.0, NPU (QNN/HTP) | 2,66 ms | Carga en cache: 125 ms; compilacion JIT inicial: 1,2 s; 4,47x mas rapido que GPU |
| Raspberry Pi 5 | LiteRT 2.2.0.dev20260804, CPU/XNNPACK, 4 hilos | 110 ms | Medido el 2026-08-31 |
| Chromium 151 sobre M4 Max | LiteRT.js 2.5.3, WebGPU | 13,3 ms | Salida coincide con CPU |
| Pixel 8a (Tensor G3) | CompiledModel `LITERT_CL`, GPU | no disponible en ms | 531/531 nodos en GPU; correlacion dispositivo frente a PyTorch 0,999, keypoints dentro de 0,2 px |

Sobre el Pixel 8a, con `TfLiteGpuDelegateV2` (OpenCL) el grafo tambien se ejecuta con 531/531 nodos, pero es mas lento que `LITERT_CL`. XNNPACK rechaza estos grafos fp16 (fallo en `DEPTHWISE_CONV_2D` y asignacion de tensores), por lo que no hay cifra de CPU utilizable para ese dispositivo. No se han publicado resultados de benchmarks academicos (AP, mAP en COCO-WholeBody) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada: 66 MB para el archivo fp16; el consumo real de memoria depende del runtime y del tejido de fotogramas, dato no disponible.
- GPU recomendadas: GPU móviles con soporte de LiteRT `CompiledModel` (ML Drift), como Adreno en Snapdragon 8 Elite Gen 5 o Mali en Tensor G3; en escritorio, cualquier GPU con WebGPU para LiteRT.js.
- Aceleradores alternativos: NPU Hexagon v81 (QNN/HTP) con mejora de 4,47x en inferencia y 10,12x en carga frente a la GPU del mismo dispositivo.
- Cabida en hardware de consumo: si, en Raspberry Pi 5 por CPU/XNNPACK (110 ms p50 con 4 hilos) y en navegador con WebGPU.
- Opciones de despliegue: LiteRT `CompiledModel` (Kotlin en Android), `ai_edge_litert.interpreter` en Python para escritorio, LiteRT.js sobre WebGPU, y `benchmark_model` de TFLite para medicion. XNNPACK no acepta los grafos fp16 publicados, lo que descarta el despliegue practico en CPU con ese delegado.
- Latencia y throughput estimados: 2,66-2,75 ms p50 en NPU (equivalente a unas 360-375 inferencias por segundo), 11,9 ms p50 en GPU móvil (unas 84 por segundo) y 13,3 ms en WebGPU de escritorio. El modelo base se comercializa con la relación cuantizada respecto a `open-mmlab/mmpose`.

## Comparativa con modelos similares

| Modelo | Keypoints | Arquitectura | Formato y objetivo | Latencia movil | Licencia |
|---|---|---|---|---|---|
| RTMW-m WholeBody LiteRT (este) | 133 | CSPNeXt + PAFPN + SimCC | LiteRT, GPU/NPU Android | 11,9 ms GPU; 2,66 ms NPU (Galaxy S26) | Apache 2.0 |
| RTMW-m WholeBody (open-mmlab/mmpose) | 133 | CSPNeXt + PAFPN + SimCC | PyTorch, servidor o escritorio | no disponible en esta ficha | Apache 2.0 (proyecto mmpose) |
| RTMPose (familia mmpose) | 17 (cuerpo) | CSPNeXt + SimCC | PyTorch y conversiones | no disponible | Apache 2.0 |
| MoveNet (TFLite) | 17 | MobileNet/Feature Pyramid | TFLite, movil | no disponible en esta ficha | Apache 2.0 |

La diferencia clave frente a las alternativas de cuerpo estandar es la cobertura de 133 keypoints (manos y cara incluidas) junto con una residencia total del grafo en GPU móvil; frente al RTMW-m original, la ventaja es el despliegue en dispositivo con cuantizacion fp16 y desviacion inferior a 0,2 px. Los datos de latencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El pipeline es top-down y espera un unico sujeto centrado en el recorte de entrada (aspecto 3:4, redimensionado a 192x256); con varias personas o sujetos descentrados los keypoints no son fiables.
- El recorte de 192x256 limita la precision en manos y cara cuando la persona ocupa una fraccion pequena de la imagen original.
- Riesgo de error en oclusiones, poses extremas, iluminacion adversa y motion blur, habitual en modelos de pose de este tamano; no hay metricas publicadas de mAP para cuantificar el margen.
- XNNPACK rechaza los grafos fp16 publicados: no existe un camino CPU usable en Android con ese delegado, lo que obliga a GPU o NPU en movil.
- Advertencia numerica documentada por la conversion: `ScaleNorm` desborda fp16 en Mali y, sin el reemplazo por `SafeRMSNorm`, la cabeza devuelve ceros; cualquier reexportacion que no aplique estas reescrituras puede fallar en silencio.
- La primera carga en NPU implica compilacion JIT en dispositivo (1,2 s en Galaxy S26); la carga en cache posterior es de 125 ms.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de las dependencias del proyecto mmpose y de los pesos originales.
- No es un modelo de lenguaje: no acepta texto ni genera descripciones, y no tiene aplicacion fuera del analisis de imagenes de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/RTMW-m-WholeBody-LiteRT
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/rtmw-m-wholebody/CARD.md
- Proyecto RTMPose en mmpose: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- Herramienta de medicion de LiteRT: https://ai.google.dev/edge/litert/models/measurement
