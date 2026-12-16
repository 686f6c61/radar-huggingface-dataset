# arthuryeti/advnt-screen-parser

## Resumen

Advnt Screen Parser v5 es un detector de objetos basado en YOLOv11m, desarrollado por el usuario arthuryeti, especializado en la localización de iconos de interfaz de usuario en capturas de pantalla de iOS. El modelo resuelve el problema de parsear pantallas de aplicaciones sociales (Instagram, TikTok, X/Twitter y YouTube) para identificar 99 clases de iconos y elementos de navegación, algo útil para agentes móviles automatizados, scraping visual y pipelines de automatización.

Se distribuye en formato ONNX (opset 17) con una entrada fija de 1×3×960×480, lo que permite inferencia en CPU sin necesidad de GPU, y también como checkpoint de PyTorch (`best.pt`). El modelo está entrenado sobre 7.357 capturas reales de iPhone verificadas, con 53.983 cajas ajustadas y 643 negativos duros, y reporta un mAP@50 ponderado del 95,3% y un recall end-to-end del 94,9% sobre un conjunto de validación reservado de 834 frames.

Su relevancia actual radica en que combina detección de iconos con umbrales de confianza calibrados por clase y recuperación de la barra de pestañas inferior, lo que lo hace directamente utilizable en pipelines de automatización móvil sin post-procesado complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11m (Ultralytics), exportado a ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch sin cuantizar) |
| Idiomas soportados | en (etiquetas de clases en inglés) |
| Licencia | agpl-3.0 |
| Formato de pesos | ONNX (`icons.onnx`, 80,7 MB) y PyTorch (`best.pt`, 38,8 MB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura YOLOv11m de Ultralytics, un detector de objetos de una etapa con backbone y neck convolucionales y cabeza de detección anclada. La entrada es una imagen en orientación vertical de 960×480 píxeles, pensada para capturas de pantalla de iPhone. El entrenamiento se realizó en dos etapas, con un ajuste fino específico para orientación vertical en la segunda etapa, y se exportó a ONNX opset 17 para inferencia en CPU.

El conjunto de entrenamiento comprende 6.523 imágenes y el de validación 834, con un total de 7.357 capturas reales de iPhone verificadas por aplicación. El dataset incluye 53.983 cajas ajustadas y 643 negativos duros no sociales. La versión v5 incorpora mejoras de inferencia: 37 umbrales de confianza calibrados por clase mediante F1 (`class_conf`), votación de consistencia entre aplicaciones y recuperación de la barra de pestañas inferior de 5 posiciones. No se especifica en la información disponible si se empleó RLHF, DPO ni aumentación de datos concreta.

## Capacidades

- Detección de 99 clases de iconos de interfaz en capturas de pantalla de iOS, distribuidas entre Instagram (25), TikTok (27), X/Twitter (22), YouTube (19) y chrome de iOS (6).
- Funciona tanto con capturas de pantalla limpias como con fotografías de pantallas de iPhone (con reflejos, inclinación y chevrones blancos finos sobre vídeo).
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU.
- Incluye umbrales de confianza calibrados por clase y recuperación de la barra de pestañas inferior.
- Integración con un pipeline completo de parseo de pantalla que combina RapidOCR, el detector de iconos y un árbol geométrico de UI.
- No soporta tool calling, agentes multi-paso ni capacidades multilingües más allá de las etiquetas en inglés.

## Casos de uso

- Automatización de interacciones en Instagram: el modelo localiza iconos como `ig_like`, `ig_comment`, `ig_share` o `ig_save` en capturas de pantalla, permitiendo a un agente móvil identificar qué elemento pulsar sin depender de coordenadas fijas.
- Scraping visual de TikTok: con 27 clases específicas de TikTok (`tt_like`, `tt_comment`, `tt_share`, `tt_follow`, etc.), se puede construir un pipeline que extraiga métricas de engagement a partir de capturas de la app.
- Monitorización de perfiles en X/Twitter: la detección de `x_like`, `x_repost`, `x_views`, `x_grok` y las pestañas de navegación permite automatizar la lectura de timelines y notificaciones.
- Análisis de interfaz de YouTube: las 19 clases de YouTube (`yt_like`, `yt_dislike`, `yt_comment`, `yt_subscriptions_tab`, etc.) facilitan la extracción de métricas de vídeo y la navegación automatizada.
- Agentes móviles basados en visión: el modelo actúa como capa de percepción que traduce una captura de pantalla en una lista de elementos interactivos con coordenadas, habilitando agentes que deciden la siguiente acción.
- Control de calidad de aplicaciones: detección de iconos ausentes o mal renderizados en capturas de prueba de regresión visual de apps iOS.
- Pipelines de OCR y árbol de UI: combinado con RapidOCR y el árbol geométrico incluido en el repositorio, se puede reconstruir la jerarquía de la pantalla para tareas de accesibilidad o documentación automática.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación reservado de 834 frames de iPhone con 6.377 cajas:

| Metrica | Valor |
|---|---|
| Weighted mAP@50 (ONNX 960×480) | 0,9532 |
| Macro mAP@50 (ONNX 960×480) | 0,9273 |
| mAP@50-95 (ONNX 960×480) | 0,7206 |
| Precision end-to-end (calibrada) | 0,9247 |
| Recall end-to-end (calibrada) | 0,9493 |

Desglose por plataforma (ONNX sobre 834 frames):

| Plataforma | Clases | Cajas val | Macro mAP@50 | Weighted mAP@50 | Precision | Recall |
|---|---|---|---|---|---|---|
| iOS Chrome y App Icons | 6 | 232 | 98,8% | 96,8% | 91,2% | 98,3% |
| Instagram | 25 | 1.745 | 97,2% | 97,1% | 94,7% | 97,0% |
| TikTok | 27 | 2.075 | 92,6% | 98,2% | 95,3% | 98,1% |
| YouTube | 19 | 970 | 89,5% | 96,3% | 95,3% | 92,0% |
| X / Twitter | 22 | 1.355 | 89,0% | 87,7% | 83,9% | 89,0% |
| Overall | 99 | 6.377 | 92,7% | 95,3% | 92,5% | 94,9% |

Progresión de versiones (v1 a v5):

| Version | Backbone | Input | Clases | Dataset (train/val) | Macro mAP@50 | Weighted mAP@50 | Recall |
|---|---|---|---|---|---|---|---|
| v1 | YOLOv11n | 640×640 | 15 | 1.651 (1.438/213) | 81,8% | — | 80,9% |
| v2 | YOLOv11s | 640×640 | 46 | 3.828 (3.338/490) | 77,0% | — | 79,3% |
| v3 | YOLOv11s | 640×640 | 47 | 4.574 (4.006/568) | 77,8% | ~78,1% | 75,9% |
| v4 | YOLOv11s | 800×416 | 99 | 5.268 (4.672/596) | 89,9% | 93,8% | 93,0% |
| v5 | YOLOv11m | 960×480 | 99 | 7.357 (6.523/834) | 92,7% | 95,3% | 94,9% |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El modelo está diseñado para inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un YOLOv11m de ~80 MB en ONNX, cualquier GPU consumer moderna (RTX 3060 o superior) podría ejecutarlo, aunque no hay datos confirmados en la información disponible.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo (80,7 MB en ONNX), aunque no se aportan mediciones concretas.
- Opciones de despliegue: ONNX Runtime (vía `onnxruntime`), PyTorch (`best.pt`), el paquete Python `advnt-screen-parser` con CLI, servidor FastAPI y Docker incluidos en el repositorio de GitHub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El modelo pertenece a la categoría de detectores de objetos YOLO aplicados a UI móvil, pero no se dispone de métricas de alternativas como ScreenAI, Ferret-UI o detectores de iconos genéricos para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para interfaces de iOS de cuatro aplicaciones sociales (Instagram, TikTok, X/Twitter y YouTube); no cubre otras apps ni Android.
- Las métricas declaradas no están verificadas (`verified: false` en el model-index) y provienen del propio autor.
- El rendimiento en X/Twitter es el más bajo del conjunto (macro mAP@50 del 89,0%, precision del 83,9%), por lo que puede requerir revisión adicional en ese dominio.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir liberar el código fuente derivado.
- Riesgo de alucinación de detecciones en pantallas con reflejos, inclinación o elementos visuales atípicos, aunque el modelo se entrenó con negativos duros y fotografías de pantalla.
- El modelo no realiza OCR ni comprensión semántica del texto; para eso depende del pipeline complementario con RapidOCR.
- No se especifican parámetros totales ni detalles de cuantización, lo que limita la estimación precisa de requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthuryeti/advnt-screen-parser
- Repositorio GitHub (parser paralelo, CLI, FastAPI, Docker): https://github.com/arthuryeti/advnt-screen-parser
- Modelo base: Ultralytics/YOLO11 (https://huggingface.co/Ultralytics/YOLO11)
