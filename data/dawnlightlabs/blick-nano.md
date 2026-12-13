# DawnlightLabs/blick-nano

## Resumen

Blick-Nano v1.0.1 es una red neuronal ligera de 2,18 millones de parámetros desarrollada por Dawnlight Labs, entrenada desde cero mediante destilación offline de un profesor RGB. No es un modelo generativo ni un VLM completo: es un módulo de "visión periférica" que opera directamente sobre el dominio comprimido de vídeo H.264, leyendo los vectores de movimiento de macrobloques y ocho características de telemetría del códec en CPU, sin decodificar píxeles RGB.

El problema que resuelve es el coste de muestrear vídeo para modelos de lenguaje visual (VLM) en streaming. En lugar de decodificar cada fotograma a RGB y aplicar un muestreo uniforme a 1 FPS o heurísticas de diferencia de píxeles, Blick-Nano decide cuándo ocurre un cambio visual semántico y predice una máscara ROI espacial (22×40) que indica dónde se produjo el cambio. Esto permite a un VLM aguas abajo recibir solo los fotogramas relevantes y recortes de región, reduciendo drásticamente los tokens de prompt.

Es relevante ahora porque el coste de tokens y latencia en pipelines de vídeo-LLM es un cuello de botella real en agentes de escritorio y análisis de vídeo largo. Blick-Nano ofrece latencia de 0,81 ms por fotograma en INT8 (1.241 FPS) y un ahorro medido de hasta el 86,8% en tokens de ROI, con artefactos ONNX de 2,35 MB (INT8) y 8,35 MB (FP32) bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoordConv (6+2=8 canales) → CNN depthwise-separable (48→96→160→256) → attention/max pooling + telemetría de 8 dims → GRU causal de 2 capas (h=384) → cabezas Trigger/Active + cabeza de máscara espacial FiLM (22×40) |
| Parametros totales | ~2,18 M (2.183.853 elementos de estado, incluidos buffers de coordenadas CoordConv) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming causal fotograma a fotograma; estado oculto GRU de 2×1×384) |
| Tipos de cuantizacion | INT8 (QUInt8 dinámico en MatMul/Gemm) y FP32 |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache-2.0 (Copyright 2026 Dawnlight Labs) |
| Formato de pesos | ONNX (blick_nano_v1.0.1_int8.onnx de 2,35 MB; blick_nano_v1.0.1.onnx de 8,35 MB) |

## Arquitectura y entrenamiento

La arquitectura es una red híbrida convolucional-recurrente diseñada para inferencia causal en streaming. La entrada espacial `spatial_t` (float32, [1, 6, 22, 40]) contiene seis canales: `dx`, `dy`, `mag`, `ldx`, `ldy`, `lmask`, derivados de los vectores de movimiento L0/L1 de H.264 con signo alineado, redimensionados a 22×40, normalizados por FPS ((fps/30)/16, recortados a [-4, 4]) y con componentes de movimiento local tras sustraer el movimiento global. La entrada de telemetría `tele_t` (float32, [1, 8]) aporta `b_rel_causal`, `b_delta`, `is_iframe`, `is_bframe`, `active_frac_local`, `gm_mag`, `log_fps_ratio` y `log_bpp`, con medias móviles exponenciales causales (alpha=0,05, ema_pb >= 6,5). El estado oculto `h_in` (float32, [2, 1, 384]) se retroalimenta entre fotogramas.

El entrenamiento combina destilación de un profesor RGB sobre vídeo H.264 real con endurecimiento mediante negativos sintéticos de escritorio/IDE y fotogramas I estáticos (271 clips de entrenamiento, 49 de validación). Las salidas son `p_active` (probabilidad de actividad de movimiento), `p_trigger` (probabilidad de inicio de evento), `roi_mask` (mapa de calor ROI [1, 1, 22, 40]) y `h_out` (estado GRU actualizado). Se definen tres puntos de operación calibrados con enfriamiento de 0,5 s y puerta de ruido de bajo bpp (bytes/(W*H) < 0,0015 y active_frac_local == 0,0): high_recall 0,35, balanced 0,45 (por defecto) y ultra_saver 0,60. La paridad con PyTorch es de 7,15e-07.

## Capacidades

- Detección de cambio visual semántico en flujo de vídeo comprimido sin decodificación RGB.
- Predicción de máscara ROI espacial (22×40) que localiza dónde ocurre el cambio en pantalla.
- Detección de límites de evento (event boundary detection) en modo zero-shot sobre vídeo genérico.
- Clasificación de actividad de movimiento por fotograma (`p_active`) y de inicio de evento (`p_trigger`).
- Operación causal en streaming fotograma a fotograma con estado recurrente persistente.
- Tres puntos de operación calibrados (high_recall, balanced, ultra_saver) para ajustar sensibilidad frente a ahorro.
- Puerta de ruido para descartar fotogramas estáticos y de bajo bitrate.
- No soporta tool calling, function calling, agentes multi-step, generación de texto ni capacidades multilingües: es un módulo perceptivo, no un modelo de lenguaje.

## Casos de uso

- Agentes de escritorio con VLM: Blick-Nano filtra en CPU los fotogramas de una grabación de pantalla y solo envía al VLM los que superan el umbral de trigger, reduciendo el coste de tokens en pipelines de automatización de interfaz.
- Análisis de vídeo largo para QA visual: con un latido de anclaje (heartbeat de 6 s) mantiene contexto estático fresco y reduce un 41,9% los tokens de prompt en Video-MME con precisión MCQ del 78,1%, frente al 75,2% del muestreo a 1 FPS.
- Detección de límites de evento en vídeo: utilizable como preprocesador de segmentación para resúmenes automáticos o indexación, con F1@0.05 de 0,546 en Kinetics-GEBD a 0,91 ms/fotograma.
- Vigilancia y monitorización de streams: al operar sobre vectores de movimiento del códec, procesa flujos de hasta 4K en CPU con 1,09 ms/fotograma de media, sin GPU dedicada.
- Recorte ROI para VLM: la máscara espacial permite recortar la región de interés antes de enviarla al modelo visual, con un ahorro medido del 86,8% en tokens de ROI en la auditoría de 11 vídeos.
- Preprocesador en pipelines de CI/CD de vídeo: integrable como paso ONNX previo a un VLM para descartar fotogramas redundantes en la generación de descripciones o subtítulos automáticos.
- Moderación o alerta en grabaciones de reuniones y demos: detecta cambios de pantalla relevantes (cambio de diapositiva, aparición de ventana) sin decodificar píxeles.

## Benchmarks y rendimiento

Video-MME oficial (35 vídeos, 105 MCQ, evaluación puramente visual con gemini-3.5-flash-lite, sin subtítulos):

| Condición | Fotogramas enviados | Tokens de prompt | Reducción de tokens | Precisión MCQ | Retención vs 1 FPS | Latencia media |
|---|---:|---:|---:|---:|---:|---:|
| 1 FPS baseline | 2.918 | 3.244.897 | 0,0% | 75,2% (79/105) | 100,0% | 24,46 s |
| Blick balanced (0,45) + HB 6 s | 1.692 | 1.885.596 | -41,9% | 78,1% (82/105) | 103,8% | 13,86 s |
| Blick high-recall (0,35) + HB 6 s | 2.278 | 2.535.056 | -21,9% | 80,0% (84/105) | 106,3% | 23,37 s |

Kinetics-GEBD validación (N=51 clips, sin heartbeat):

| Método | F1@Rel.Dis=0.05 | P / R (@0.05) | F1 ±0,5 s | Latencia mediana | Coste CPU |
|---|---:|---:|---:|---:|---:|
| Blick v1.0.1 INT8 (0,45) | 0,546 | 0,482 / 0,629 | 0,442 | 140 ms | 0,91 ms/fotograma |
| Blick v1.0.1 INT8 (0,35) | 0,525 | 0,415 / 0,716 | 0,443 | 120 ms | 0,91 ms/fotograma |
| OpenCV RGB-Diff | 0,537 | 0,373 / 0,956 | 0,463 | 111 ms | 2,80 ms/fotograma (3,08× más lento) |
| 1 FPS baseline | 0,721 | 0,583 / 0,944 | 0,647 | 248 ms | no disponible |

Auditoría zero-shot de 11 vídeos (637 eventos de referencia RGB):

| Método | P / R / F1 | Latencia mediana | FP en reposo | FP en I estático | Ahorro de tokens ROI | CPU media |
|---|---:|---:|---:|---:|---:|---:|
| Blick v1.0.1 INT8 (0,45) | 0,512 / 0,626 / 0,564 | 80 ms | 83 | 14/327 | +86,8% | 1,09 ms/fotograma |
| 1 FPS | 0,308 / 0,854 / 0,453 | 208 ms | no disponible | no disponible | 0,0% | no disponible |
| OpenCV RGB-Diff | 0,319 / 0,959 / 0,478 | 62 ms | no disponible | no disponible | -8,7% | no disponible |

Evaluación VLM extremo a extremo de 4 vídeos (20 QA objetivas con gemini-3.5-flash-lite):

| Condición | Fotogramas enviados | Tokens de prompt | Reducción de tokens | Precisión QA | Latencia |
|---|---:|---:|---:|---:|---:|
| 1 FPS | 461 | 511.635 | 0,0% | 80,0% (16/20) | 57,55 s |
| Blick full-frame | 170 | 189.198 | -63,0% | 55,0% (11/20) | 81,46 s |
| Blick + ROI crop | 170 (91 recortados) | 188.427 | -63,2% | 55,0% (11/20) | 27,67 s |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el modelo está diseñado para ejecutarse en onnxruntime sin GPU.
- VRAM estimada: 0 GB (no requiere GPU).
- GPU recomendadas: no aplica; no se han publicado requisitos de GPU.
- Cabe en cualquier CPU consumer moderna; el artefacto INT8 ocupa 2,35 MB en disco.
- Opciones de despliegue: onnxruntime (librería declarada); el autor publica SDK de Python, CLI y servidor MCP en el repositorio DawnlightLabs/blick.
- Latencia: 0,81 ms/fotograma (1.241,3 FPS) en microbenchmark sintético INT8; 0,91 ms/fotograma en Kinetics-GEBD; 1,09 ms/fotograma de media en 11 streams MP4 diversos (hasta 4K). En FP32: 1,23 ms/fotograma sintético y 1,30 ms/fotograma en streams reales.
- Throughput: no se han publicado cifras de throughput agregado más allá de los FPS por fotograma indicados.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible. La model card compara únicamente contra heurísticas no neuronales (muestreo fijo a 1 FPS y diferencia RGB con OpenCV):

| Alternativa | Tipo | Coste CPU | F1 (Kinetics-GEBD @0.05) | Licencia |
|---|---|---:|---:|---|
| Blick-Nano v1.0.1 INT8 | Red neuronal sobre dominio comprimido | 0,91 ms/fotograma | 0,546 | Apache-2.0 |
| OpenCV RGB-Diff | Heurística de diferencia de píxeles | 2,80 ms/fotograma | 0,537 | no disponible |
| Muestreo 1 FPS | Heurística temporal | no disponible | 0,721 | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un VLM: no genera texto, no razona y no responde preguntas; solo produce señales de activación, trigger y máscara ROI.
- En la evaluación VLM extremo a extremo, la precisión QA cae del 80,0% (1 FPS) al 55,0% con Blick full-frame y con ROI crop, pese al ahorro de tokens del 63%.
- En Kinetics-GEBD, el F1@0.05 (0,546) es inferior al del muestreo a 1 FPS (0,721), aunque supera a OpenCV RGB-Diff (0,537).
- La auditoría zero-shot muestra 83 falsos positivos en reposo y 14 falsos positivos en fotogramas I estáticos sobre 327, lo que puede generar envíos innecesarios al VLM.
- Depende de que el flujo de entrada exponga vectores de movimiento H.264 (`AV_FRAME_DATA_MOTION_VECTORS`); códecs distintos o flujos sin esta información no son compatibles según la documentación.
- Los puntos de operación están calibrados para un enfriamiento de 0,5 s y una puerta de ruido concreta; cambios en esos parámetros alteran la sensibilidad.
- No se han publicado datos sobre sesgos, cobertura idiomática ni robustez frente a dominios visuales no representados en entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el copyright pertenece a Dawnlight Labs (2026); conviene revisar los términos del repositorio de código para el SDK y el servidor MCP.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes en el momento de la consulta; el tamaño reportado es 0,0 GB, lo que puede indicar que los artefactos no están alojados allí o que la métrica no está actualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DawnlightLabs/blick-nano
- Repositorio de código, SDK de Python, CLI y servidor MCP: https://github.com/DawnlightLabs/blick
- Sitio del autor: https://dawnlightlabs.com
- Dataset de referencia Kinetics-GEBD citado: `kfkas/streaming-gebd-causal` (no se proporciona URL directa en la información disponible)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
