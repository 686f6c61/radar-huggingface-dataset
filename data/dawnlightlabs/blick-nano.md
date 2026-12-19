# DawnlightLabs/blick-nano

## Resumen

Blick-Nano 1 es una red neuronal de 2,18 millones de parámetros desarrollada por Dawnlight Labs, entrenada desde cero mediante destilación offline de un profesor RGB. Su función no es generar texto ni imágenes, sino actuar como un módulo de "visión periférica" que decide cuándo se produce un cambio visual semántico y dónde ocurre en la pantalla, operando directamente sobre el dominio comprimido de vídeo H.264.

La innovación clave es que no decodifica fotogramas a píxeles RGB: lee los vectores de movimiento de macrobloques (`AV_FRAME_DATA_MOTION_VECTORS`) y ocho características de telemetría del bitstream en CPU a unos 0,81 ms por fotograma en INT8. A partir de esa información emite dos probabilidades (actividad y disparo de evento) y una máscara espacial de región de interés de 22×40.

Es relevante porque ataca un cuello de botella real en pipelines de Video-LLM y agentes de escritorio: el muestreo uniforme a 1 FPS y los heurísticos de diferencia de píxeles son caros y poco selectivos. Blick-Nano reduce el número de fotogramas enviados al VLM en un 41,9% en Video-MME manteniendo o mejorando la precisión, con un coste de CPU tres veces menor que la diferencia RGB de OpenCV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CoordConv (8 canales) → CNN depthwise-separable (48→96→160→256) → pooling con atención + telemetría de 8 dimensiones → GRU causal de 2 capas (h=384) → cabezas de disparo/actividad + cabeza de máscara espacial FiLM (22×40) |
| Parámetros totales | ~2,18 M (2.183.853 elementos de estado, incluidos los buffers de coordenadas de CoordConv) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de ventana de texto; estado recurrente GRU causal de 2 capas con h=384, procesamiento fotograma a fotograma |
| Tipos de cuantización | INT8 dinámico QUInt8 en MatMul/Gemm (artefacto principal, 2,35 MB) y FP32 (8,35 MB, paridad con PyTorch de 7,15e-07) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (Copyright 2026 Dawnlight Labs) |
| Formato de pesos | ONNX (onnxruntime), con variantes INT8 y FP32 |

## Arquitectura y entrenamiento

La red recibe tres tensores por fotograma con lote fijo 1: `spatial_t` (float32, [1, 6, 22, 40]) con componentes de movimiento `[dx, dy, mag, ldx, ldy, lmask]` derivados de los vectores L0/L1 de H.264, normalizados por FPS y con el movimiento global sustraído; `tele_t` (float32, [1, 8]) con telemetría de códec (ratio de bits causal, delta de bits, indicadores de I-frame y B-frame, fracción activa local, magnitud de movimiento global, log del ratio de FPS y log de bits por píxel) con medias móviles exponenciales causales (alpha=0,05); y `h_in` (float32, [2, 1, 384]) con el estado oculto de la GRU. Las salidas son `p_active`, `p_trigger`, `roi_mask` (mapa de calor 22×40) y `h_out`.

El entrenamiento combina destilación sobre vídeo H.264 real con endurecimiento negativo sintético sobre escritorios, IDE e I-frames estáticos, con 271 clips de entrenamiento y 49 de validación. Los puntos de operación calibrados en `blick_nano_v1.0.1_config.json` son 0,35 (alta recall), 0,45 (equilibrado, por defecto) y 0,60 (ultra ahorro), con un tiempo de enfriamiento de 0,5 s y una puerta de ruido por bajo bpp (`bytes/(W*H) < 0.0015` y fracción activa local nula).

## Capacidades

- Detección de límites de evento en vídeo en modo zero-shot, sin decodificar píxeles.
- Predicción de máscara espacial de región de interés (22×40) para recortar el envío de tokens al VLM.
- Procesamiento causal fotograma a fotograma con estado recurrente persistente entre llamadas.
- Tres umbrales de operación calibrados para ajustar el compromiso entre recall y ahorro de tokens.
- Lectura de vectores de movimiento y telemetría de códec H.264 directamente del bitstream.
- Integración con SDK de Python (`blick-sdk` v1.0.0 en PyPI), CLI y servidor MCP.
- No dispone de generación de texto, razonamiento lingüístico, tool calling ni capacidades multilingües propias.

## Casos de uso

- Muestreo selectivo para Video-LLM: el modelo decide qué fotogramas merecen enviarse a un VLM como Gemini, reduciendo tokens de prompt un 41,9% en Video-MME con precisión de MCQ del 78,1% frente al 75,2% del muestreo a 1 FPS.
- Agentes de escritorio con visión periférica: en grabaciones de pantalla reales detecta cambios de interfaz sin decodificar RGB, con 14 falsos positivos en I-frames estáticos frente a 327 en la auditoría de 11 vídeos, lo que evita despertar al VLM en pantallas quietas.
- Indexación y segmentación de archivos de vídeo: detección de límites de evento en Kinetics-GEBD con F1@0,05 de 0,546 a 0,91 ms por fotograma, útil para generar capítulos o marcas de corte en pipelines de transcodificación.
- Monitorización de vídeo en tiempo real en CPU: a 1.241 FPS en microbenchmark sintético y 1,09 ms por fotograma en streams reales de hasta 4K, cabe en servidores sin GPU para vigilancia o control de calidad de emisión.
- Recorte de región de interés para OCR o reconocimiento de UI: la máscara 22×40 permite enviar solo la zona cambiada al modelo de visión, con un ahorro de tokens de ROI del 86,8% en la auditoría de 11 vídeos.
- Puerta de activación en asistentes de captura de pantalla: el umbral `ultra_saver` (0,60) con enfriamiento de 0,5 s filtra animaciones y ruido de bajo bpp antes de invocar a un modelo mayor.
- Análisis de vídeo deportivo o de conducción: en la auditoría zero-shot sobre vídeo de F1 a bordo y cine de Hollywood alcanza F1 de 0,564 con latencia mediana de 80 ms.

## Benchmarks y rendimiento

Video-MME oficial (35 vídeos cortos H.264, 105 MCQ, `gemini-3.5-flash-lite` sin subtítulos, heartbeat de 6 s):

| Condición | Fotogramas enviados | Tokens de prompt | Reducción de tokens | Precisión MCQ | Retención vs 1 FPS | Latencia media |
|---|---|---|---|---|---|---|
| 1 FPS baseline | 2.918 | 3.244.897 | 0,0% | 75,2% (79/105) | 100,0% | 24,46 s |
| Blick equilibrado (0,45) + HB 6 s | 1.692 | 1.885.596 | -41,9% | 78,1% (82/105) | 103,8% | 13,86 s |
| Blick alta recall (0,35) + HB 6 s | 2.278 | 2.535.056 | -21,9% | 80,0% (84/105) | 106,3% | 23,37 s |

Kinetics-GEBD validación (N=51 clips, 13.499 fotogramas, 265 límites primarios, sin heartbeat):

| Método | F1@Rel.Dis=0,05 | P / R (@0,05) | F1 ±0,5 s | Latencia mediana | Coste CPU |
|---|---|---|---|---|---|
| Blick-Nano 1 INT8 (0,45) | 0,546 | 0,482 / 0,629 | 0,442 | 140 ms | 0,91 ms/fotograma |
| Blick-Nano 1 INT8 (0,35) | 0,525 | 0,415 / 0,716 | 0,443 | 120 ms | 0,91 ms/fotograma |
| OpenCV RGB-Diff | 0,537 | 0,373 / 0,956 | 0,463 | 111 ms | 2,80 ms/fotograma (3,08× más lento) |
| 1 FPS baseline | 0,721 | 0,583 / 0,944 | 0,647 | 248 ms | — |

Auditoría zero-shot sobre 11 vídeos (637 eventos de referencia RGB):

| Método | P / R / F1 de evento | Latencia mediana | FP en reposo | FP en I-frame estático | Ahorro de tokens de ROI | CPU media |
|---|---|---|---|---|---|---|
| Blick-Nano 1 INT8 (0,45) | 0,512 / 0,626 / 0,564 | 80 ms | 83 | 14/327 (0 en Hawkeye de 92,5 s+) | +86,8% | 1,09 ms/fotograma |
| 1 FPS | 0,308 / 0,854 / 0,453 | 208 ms | — | — | 0,0% | — |
| OpenCV RGB-Diff | 0,319 / 0,959 / 0,478 | 62 ms | — | — | -8,7% | — |

Evaluación end-to-end con VLM sobre 4 vídeos (20 preguntas objetivas, `gemini-3.5-flash-lite`): la condición 1 FPS envía 461 fotogramas y 511.635 tokens de prompt con precisión del 80,0% (16/20) y 57,55 s de latencia; la condición Blick a fotograma completo envía 170 fotogramas y 189.xxx tokens (el dato queda truncado en la información disponible). El resto de filas de esa tabla no está disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto INT8 ocupa 2,35 MB en disco y el estado recurrente de la GRU son 2×1×384 floats, por lo que la huella en memoria es de unos pocos megabytes.
- GPU recomendadas: no aplica; el modelo está pensado para ejecución en CPU con onnxruntime.
- Cabe en cualquier CPU de consumo: la latencia medida es de 0,81 ms por fotograma en INT8 y 1,23 ms en FP32 en microbenchmark sintético, y 0,91 a 1,09 ms por fotograma en streams reales de hasta 4K.
- Opciones de despliegue: onnxruntime (librería declarada), SDK de Python `blick-sdk` v1.0.0 (`pip install blick-sdk`), CLI y servidor MCP del repositorio `DawnlightLabs/blick`.
- Throughput: 1.241,3 FPS en INT8 y 809,8 FPS en FP32 en el microbenchmark sintético.
- La decodificación H.264 previa (extracción de vectores de movimiento) corre por cuenta del pipeline de vídeo del usuario, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Enfoque | Coste CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Blick-Nano 1 | Red de visión periférica sobre códec | 2,18 M | Vectores de movimiento H.264 + telemetría, sin RGB | 0,91-1,09 ms/fotograma | Apache-2.0 | ONNX en Hugging Face, SDK en PyPI |
| OpenCV RGB-Diff | Heurístico de diferencia de píxeles | No aplica | Decodifica RGB y compara fotogramas | 2,80 ms/fotograma | OpenCV (Apache-2.0) | Librería estándar |
| Muestreo uniforme 1 FPS | Baseline de muestreo | No aplica | Envía un fotograma por segundo al VLM | No aplica (coste en tokens del VLM) | No aplica | Cualquier pipeline de vídeo |
| Modelos de detección de límites de evento en RGB (p. ej. los evaluados en Kinetics-GEBD) | Redes de visión sobre píxeles | No disponible | Detección sobre fotogramas decodificados | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un VLM: solo emite probabilidades de actividad, disparo y una máscara de ROI; requiere un VLM o un agente externo para interpretar el contenido.
- Los resultados de Video-MME y de la evaluación end-to-end dependen del VLM evaluador (`gemini-3.5-flash-lite`), no son capacidades intrínsecas de Blick-Nano.
- En Kinetics-GEBD su F1@0,05 (0,546) es inferior al del baseline de 1 FPS (0,721), aunque con menor coste y latencia; el modelo prioriza selectividad sobre exhaustividad.
- Depende de que el bitstream H.264 exponga vectores de movimiento (`AV_FRAME_DATA_MOTION_VECTORS`); códecs o perfiles sin esa información degradarán su funcionamiento.
- El punto de operación por defecto (0,45) produce 83 falsos positivos en reposo en la auditoría de 11 vídeos; para pantallas estáticas conviene el umbral 0,60 o la puerta de bajo bpp.
- El modelo se entrenó con 271 clips; la generalización a dominios muy alejados (vídeo médico, cámaras térmicas, animación no estándar) no está documentada.
- La model card no documenta sesgos demográficos ni de contenido, ni evaluation sobre idiomas o regiones.
- La licencia Apache-2.0 permite uso comercial con atribución y sin garantía; el copyright es de Dawnlight Labs (2026).
- Los nombres de checkpoint conservan la etiqueta de build v1.0.1 aunque el modelo se denomine Blick-Nano 1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DawnlightLabs/blick-nano
- Repositorio de código, SDK, CLI y servidor MCP: https://github.com/DawnlightLabs/blick
- Web de Dawnlight Labs: https://dawnlightlabs.com
- Paquete PyPI: `blick-sdk` v1.0.0 (`pip install blick-sdk`)
- Dataset de evaluación citado: `kfkas/streaming-gebd-causal` (Kinetics-GEBD)
- Benchmark Video-MME: no se proporciona enlace en la información disponible.
