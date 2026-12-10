# fastforks/rtmo

## Resumen

RTMO (Real-Time Multi-person pose estimation, Lu et al. 2024) es un modelo de estimación de pose humana 2D multi-persona en una sola etapa, desarrollado originalmente en OpenMMLab y empaquetado en este repositorio por fastforks. Resuelve el problema de la detección de keypoints sin necesidad de un detector de personas separado: una única pasada de la red sobre la imagen completa predice simultáneamente la puntuación de persona, la caja delimitadora y el vector de pose para cada celda de la rejilla. Esto elimina la latencia y la complejidad de los pipelines de dos etapas (detector + estimador por recorte).

La arquitectura combina un backbone CSPDarknet de estilo YOLOX con un cuello híbrido que aplica una capa transformer sobre el mapa de características más grueso, y una cabeza que emite por celda la puntuación, la caja y el vector de pose. Un clasificador dinámico de coordenadas convierte cada vector de pose en los 17 keypoints COCO sobre bins 1D que abarcan la caja de la persona. La imagen se procesa con letterbox a 640x640 (416x416 en la variante `rtmo-t`).

El repositorio aloja únicamente la model card y el código de integración; los pesos se descargan de los enlaces del autor y se verifican contra hashes SHA-256. Se ofrecen cuatro variantes (`rtmo-l`, `rtmo-m`, `rtmo-s`, `rtmo-t`) con licencia Apache-2.0 y uso comercial permitido, lo que lo hace relevante para despliegues de producción en visión por computador en tiempo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CSPDarknet (YOLOX-style) + cuello híbrido con una capa transformer + cabeza de pose con clasificador dinámico de coordenadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp32, fp16 (probado); TensorRT fp16; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y pesos; uso comercial permitido) |
| Formato de pesos | `.pth` (PyTorch); exportación a ONNX y TensorRT documentada |

## Arquitectura y entrenamiento

RTMO es un estimador de pose de una sola etapa. El backbone CSPDarknet, inicializado desde un checkpoint de detección YOLOX sobre COCO, extrae características de la imagen letterboxed. El cuello aplica una única capa transformer sobre el mapa de características de menor resolución para capturar contexto global, y la cabeza predice por celda de rejilla una puntuación de persona, una caja y un vector de pose. La decodificación usa un clasificador dinámico de coordenadas que proyecta cada vector de pose sobre bins 1D relativos a la caja de la persona, produciendo los 17 keypoints COCO con sus puntuaciones de confianza. La decodificación y el NMS se ejecutan fuera del módulo `module()`, que mapea la imagen letterboxed a las salidas por celda.

El entrenamiento emplea el conjunto body7, compuesto por anotaciones de instancia de COCO 2017, AI Challenger Human Keypoints (2017), CrowdPose, MPII Human Pose, sub-JHMDB (J-HMDB), Halpe-FullBody y PoseTrack 2018. Las variantes `rtmo-l`, `rtmo-m` y `rtmo-s` se entrenaron durante 600 épocas sobre 640x640 (16xb16 o 8xb32 según variante), mientras que `rtmo-t` se entrenó a 416x416. El backbone parte de un checkpoint de detección YOLOX COCO. No se documenta en la información disponible el uso de RLHF ni DPO (no aplica a un modelo de visión).

## Capacidades

- Estimación de pose humana 2D multi-persona en una sola pasada, sin detector de personas separado.
- Predicción de 17 keypoints COCO con puntuaciones de confianza por persona.
- Salidas de cajas delimitadoras y puntuaciones de persona además de los keypoints.
- Procesamiento de imágenes de cualquier resolución H x W >= 32 (padded a múltiplo de 32); probado hasta 3000x4000.
- Dos backends de inferencia: `portable` (PyTorch puro) y `kernels` (kernels optimizados).
- Exportación a ONNX y TensorRT para despliegue de baja latencia.
- Compatibilidad con `torch.compile` para aceleración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis deportivo en tiempo real: el modelo procesa fotogramas de vídeo a 1080x1920 en 3-10 ms según variante y backend, permitiendo estimar la pose de varios atletas simultáneamente sin detector previo en transmisiones o análisis de rendimiento.
- Videovigilancia y seguridad: al detectar personas y sus keypoints en una sola pasada, se puede integrar en pipelines de CCTV para detectar caídas, aglomeraciones o comportamientos anómalos con latencia mínima.
- Motion capture sin marcadores: las variantes `rtmo-l` y `rtmo-m` ofrecen la mayor precisión para captura de movimiento en producción de animación o videojuegos, procesando imágenes de alta resolución (hasta 3000x4000) con 0,5 GiB de memoria pico.
- Rehabilitación y fisioterapia: el modelo puede analizar la postura de pacientes en sesiones grabadas o en directo, comparando keypoints contra rangos de movimiento esperados, gracias a la salida de puntuaciones de confianza por keypoint.
- Robótica e interacción humano-robot: la inferencia de baja latencia (2,96 ms en `rtmo-t` con backend `kernels`) permite que un robot perceive la postura de personas en su entorno y adapte su comportamiento en tiempo real.
- Análisis de multitudes: la arquitectura de una sola etapa evita el cuello de botella de ejecutar un detector por persona, lo que la hace adecuada para estimar poses de muchas personas en escenas concurridas con una sola pasada del backbone.
- Integración en aplicaciones móviles o edge: la variante `rtmo-t` a 416x416 con 82 MiB de memoria pico (backend `kernels`) es adecuada para dispositivos con recursos limitados.

## Benchmarks y rendimiento

Rendimiento en pose sintética a 1080x1920 sobre RTX 5060 Ti 16 GB (sm_120):

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|
| `rtmo-l` | 17,1 | 21,4 | 10,0 | 8,30 | 2,1x | 800 / 824 | 211 / 242 | 208 / 228 |
| `rtmo-m` | 14,3 | 17,0 | 7,44 | 6,85 | 2,1x | 422 / 462 | 168 / 192 | 166 / 212 |
| `rtmo-s` | 11,4 | 15,5 | 6,72 | 3,93 | 2,9x | 228 / 252 | 142 / 176 | 105 / 166 |
| `rtmo-t` | 11,3 | 13,3 | 7,82 | 2,96 | 3,8x | 118 / 122 | 122 / 140 | 82 / 140 |

Rendimiento con `torch.compile` y TensorRT (1080x1920):

| Modelo | Portable (ms) | Compile (ms) | TensorRT fp16 (ms) | Kernels (ms) | Compile cold (s) | ONNX + engine build (s) |
|---|---|---|---|---|---|---|
| `rtmo-l` | 10,0 | 7,07 | 2,90 | 8,30 | 18,9 | 39,6 |
| `rtmo-m` | 7,44 | 4,99 | 2,03 | 6,85 | 18,0 | 39,4 |
| `rtmo-s` | 6,72 | 6,74 | 1,21 | 3,93 | 21,1 | 36,7 |
| `rtmo-t` | 7,82 | 6,68 | 0,886 | 2,96 | 20,7 | 36,8 |

Tiempos de carga y primera llamada:

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `rtmo-l` | 0,55 | 0,36 | 1,52 | 0,06 | 0,24 | 0,16 |
| `rtmo-m` | 0,37 | 0,22 | 1,43 | 0,08 | 0,43 | 0,24 |
| `rtmo-s` | 0,27 | 0,12 | 1,37 | 0,08 | 0,41 | 0,26 |
| `rtmo-t` | 0,26 | 0,11 | 1,38 | 0,32 | 0,41 | 0,28 |

No se han publicado resultados de benchmarks de precisión (AP, mAP) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 82 MiB (`rtmo-t`, kernels) a 208 MiB (`rtmo-l`, kernels) de memoria pico reservada en el benchmark; en portable, de 140 a 242 MiB.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia); cualquier GPU CUDA con al menos ~1 GiB libre es suficiente para las variantes pequeñas. Para TensorRT se recomienda una GPU con soporte de fp16.
- Cabe en GPU consumer: sí, todas las variantes caben holgadamente en cualquier GPU consumer moderna (GTX 1060 6 GB o superior).
- Opciones de despliegue: PyTorch nativo (backend `portable`), kernels optimizados (backend `kernels`), `torch.compile`, ONNX Runtime, TensorRT.
- Latencia y throughput: 2,96 ms (`rtmo-t`, kernels) a 8,30 ms (`rtmo-l`, kernels) por imagen 1080x1920; con TensorRT fp16 se alcanza 0,886 ms en `rtmo-t` y 2,90 ms en `rtmo-l` (red sobre recortes de persona). La carga del modelo oscila entre 0,11 s y 1,52 s según variante y backend.

## Comparativa con modelos similares

| Modelo | Enfoque | Etapas | Contexto de entrada | Licencia | Uso comercial |
|---|---|---|---|---|---|
| RTMO (este) | One-stage, YOLOX + transformer | 1 | Imagen completa, cualquier H x W >= 32 | Apache-2.0 | Sí |
| RTMPose (OpenMMLab) | Two-stage (detector + top-down) | 2 | Recorte por persona | Apache-2.0 | Sí |
| YOLOv8-pose (Ultralytics) | One-stage | 1 | Imagen completa, tamaño fijo | AGPL-3.0 | Restringido (AGPL) |
| MediaPipe Pose (Google) | One-stage ligero | 1 | Imagen completa | Apache-2.0 | Sí |

No se dispone de datos de precisión (AP) en la información proporcionada para comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces externos del autor y de la verificación de hashes SHA-256; si los enlaces cambian, la reproducibilidad se ve afectada.
- La decodificación y el NMS se ejecutan fuera del módulo `module()`, lo que requiere código adicional del usuario para obtener keypoints finales.
- El modelo está entrenado exclusivamente en datasets de pose humana (body7); no cubre pose de animales, manos ni rostro de forma nativa (aunque Halpe-FullBody incluye anotaciones de cuerpo completo, la salida documentada son 17 keypoints COCO).
- No se documentan sesgos específicos, pero al entrenarse con datasets de imágenes mayoritariamente de personas en entornos controlados (COCO, MPII, CrowdPose), puede degradarse en condiciones de iluminación extrema, oclusiones severas o resoluciones muy bajas.
- Riesgo de falsos positivos y negativos en escenas muy concurridas; el NMS externo debe ajustarse según el caso de uso.
- La licencia del código original se registra como Apache-2.0, pero la model card advierte que se trata de un paquete de uso en investigación y recomienda verificar las cadenas de licencia antes de cualquier otro uso.
- El rendimiento medido corresponde a una RTX 5060 Ti 16 GB (sm_120); en GPUs más antiguas los tiempos pueden variar.
- No soporta entrada de vídeo nativa: el usuario debe gestionar el bucle de fotogramas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/rtmo
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (mmpose, commit 5408bc76f5b8): https://github.com/open-mmlab/mmpose
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos `rtmo-l`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-l_16xb16-600e_body7-640x640-b37118ce_20231211.pth
- Pesos `rtmo-m`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-m_16xb16-600e_body7-640x640-39e78cc4_20231211.pth
- Pesos `rtmo-s`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-s_8xb32-600e_body7-640x640-dac2bf74_20231211.pth
- Pesos `rtmo-t`: https://download.openmmlab.com/mmpose/v1/projects/rtmo/rtmo-t_8xb32-600e_body7-416x416-f48f75cb_20231219.pth
- Evidencia de licencia: https://github.com/open-mmlab/mmpose/blob/5408bc76f5b848cf925a0d1857899011d8c5b497/README.md#license
