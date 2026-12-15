# mlboydaisuke/ssdlite320-mobilenetv3-litert

## Resumen

SSDLite320-MobileNetV3-Large-LiteRT es una conversión del detector de objetos `ssdlite320_mobilenet_v3_large` de torchvision (entrenado sobre COCO) a formato LiteRT/TFLite, optimizada para ejecutarse mediante el delegado GPU CompiledModel (ML Drift) en dispositivos Android de gama media-alta. El modelo se distribuye en FP16 con un tamaño de 7,2 MB y un coste computacional de 0,59 GMACs, lo que lo convierte en un detector extremadamente ligero pensado para inferencia en tiempo real en el dispositivo.

La conversión se ha realizado sin parches internos al modelo ("patch-free") mediante litert-torch, manteniendo la entrada en formato NCHW y exponiendo las salidas crudas de las cabezas de detección (clasificación y regresión de cajas) para evitar operadores rechazados por la GPU como `GATHER_ND`, `TOPK` o tensores de más de 4 dimensiones. El postprocesado SSD (generación de cajas por defecto, decodificación y NMS) se ejecuta en el código de la aplicación.

El modelo está verificado en un Pixel 8a (Tensor G3), donde el delegado GPU asigna los 286 nodos del grafo a OpenCL sin fallback a CPU, alcanzando aproximadamente 30 FPS con la cámara en directo. Es relevante para desarrolladores que necesitan detección de objetos en tiempo real en Android con aceleración GPU y sin dependencias de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSD Lite con backbone MobileNetV3-Large (torchvision) |
| Parametros totales | no disponible (peso FP16 de 7,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP16 (distribuido); no se indican otras variantes |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | BSD-3-Clause (código y pesos de torchvision; términos del dataset COCO para los datos de entrenamiento) |
| Formato de pesos | LiteRT / TFLite (delegado GPU CompiledModel) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SSDLite, una variante ligera de Single Shot MultiBox Detector en la que las capas de detección se implementan con convoluciones separables en profundidad. El backbone es MobileNetV3-Large, que incluye bloques SqueezeExcitation (operaciones de pooling global que aparecen como `SUM` en el grafo). La entrada es un tensor `[1, 3, 320, 320]` en NCHW, RGB, normalizado con `pixel/127.5 - 1` (media y desviación 0,5, no normalización ImageNet) y redimensionado bilineal con estiramiento a 320×320.

La salida son 12 tensores crudos: por cada uno de los 6 niveles de características (H = W = 20, 10, 5, 3, 2, 1), un tensor de clasificación `[1, 546, H, W]` (6 anclas × 91 clases) y uno de regresión `[1, 24, H, W]` (6 anclas × 4 deltas de caja), con un total de 3234 anclas y 91 clases (90 de COCO más fondo en el índice 0). El postprocesado (reconstrucción de cajas por defecto con escalas 0,2–0,95 y relaciones de aspecto {1, 2, 3, ½, ⅓}, softmax, umbral de puntuación, decodificación con `BoxCoder(10,10,5,5)` y NMS por clase) se ejecuta en la app. No se dispone de información sobre el proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO), más allá de que los pesos provienen del modelo preentrenado de torchvision sobre COCO.

## Capacidades

- Detección de objetos en imágenes: 91 clases de COCO (90 objetos más fondo).
- Inferencia en dispositivo con aceleración GPU mediante el delegado LiteRT CompiledModel (ML Drift/OpenCL).
- Ejecución en tiempo real: aproximadamente 30 FPS en Pixel 8a (Tensor G3) con cámara en directo.
- Salidas crudas de las cabezas de detección para permitir postprocesado personalizado en la aplicación.
- Compatibilidad GPU verificada: 286/286 nodos en OpenCL, sin fallback a CPU, sin operadores prohibidos, sin Flex/Custom, dimensión máxima de tensor 4 y 0 dimensiones dinámicas.
- Fidelidad numérica FP16 respecto a PyTorch: correlación por salida ≥ 0,99999.
- Coincidencia con torchvision estándar: 298/300 cajas a IoU 0,99 en el TFLite FP16.
- No soporta tool calling, agentes, razonamiento multilingüe ni modalidades de texto o audio (es un modelo exclusivamente de visión).

## Casos de uso

- Detección de objetos en tiempo real en Android: integrar el modelo en una app de cámara usando el delegado GPU CompiledModel para procesar fotogramas a ~30 FPS en dispositivos con Tensor G3, con el postprocesado SSD ejecutado en código de la app.
- Escaneo de productos en comercio minorista: usar las 90 clases de COCO para localizar y clasificar objetos en la cámara del móvil, aprovechando el tamaño de 7,2 MB para no penalizar el APK.
- Asistencia a personas con discapacidad visual: detectar obstáculos y objetos cercanos en tiempo real en el dispositivo, sin conexión a red, gracias a la inferencia local y la baja latencia.
- Automatización de inventario o control de stock: procesar imágenes capturadas con el móvil para contar y localizar artículos, con el modelo ejecutándose en el propio terminal.
- Filtrado y moderación de imágenes en el dispositivo: detectar contenido relevante antes de subirlo a un servidor, reduciendo costes de ancho de banda y mejorando la privacidad.
- Robótica educativa y prototipado: emplear el modelo en placas o dispositivos Android para tareas de navegación básica y evitación de obstáculos, dado su bajo coste de 0,59 GMACs.
- Análisis de escenas en aplicaciones de realidad aumentada: localizar objetos reales para anclar elementos virtuales, con la ventaja de que el modelo cabe en memoria y se ejecuta en la GPU del móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son las mediciones en dispositivo: ~30 FPS en Pixel 8a (Tensor G3) con cámara en directo, 286/286 nodos delegados a OpenCL sin fallback a CPU, y coincidencia de 298/300 cajas a IoU 0,99 frente a torchvision estándar en el TFLite FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el peso FP16 ocupa 7,2 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: GPU integrada de Android compatible con el delegado LiteRT CompiledModel (ML Drift/OpenCL); verificado en Tensor G3 (Pixel 8a).
- Cabe en GPU consumer: sí, al ser un modelo de 7,2 MB y 0,59 GMACs, es apto para dispositivos móviles y GPUs de gama baja; no se especifican GPUs de escritorio concretas.
- Opciones de despliegue: LiteRT / TFLite con delegado GPU CompiledModel (ML Drift) en Android; la app de ejemplo y los scripts de conversión y validación están en el repositorio de GitHub indicado.
- Latencia y throughput estimados: ~30 FPS en Pixel 8a (Tensor G3) con cámara en directo; no se proporcionan otras cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSDLite320-MobileNetV3-Large-LiteRT (este) | no disponible (7,2 MB FP16) | no aplica | ~30 FPS en Pixel 8a; 0,59 GMACs | BSD-3-Clause | Hugging Face (LiteRT/TFLite) |
| ssdlite320_mobilenet_v3_large (torchvision original) | no disponible | no aplica | Referencia; 298/300 cajas @ IoU 0,99 frente a la versión LiteRT | BSD-3-Clause | PyTorch/torchvision |
| Otros detectores LiteRT/TFLite (p. ej. SSD MobileNet v2) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas más allá del modelo original de torchvision.

## Limitaciones y advertencias

- El modelo solo detecta las 90 clases de COCO más fondo; no cubre clases personalizadas sin reentrenamiento.
- Las salidas son crudas: es obligatorio implementar el postprocesado SSD (cajas por defecto, decodificación y NMS) en la aplicación; no se incluye en el grafo.
- La entrada debe seguir exactamente el preprocesado indicado (NCHW, RGB, normalización `pixel/127.5 - 1`, redimensionado bilineal con estiramiento a 320×320); desviarse de esto degrada la precisión.
- La normalización no es la de ImageNet (media y desviación 0,5); usar la de ImageNet produciría resultados incorrectos.
- La licencia BSD-3-Clause cubre el código y los pesos de torchvision, pero los términos del dataset COCO aplican a los datos de entrenamiento; revisar su uso comercial.
- El rendimiento de ~30 FPS está verificado en un dispositivo concreto (Pixel 8a, Tensor G3); en GPUs menos capaces o sin delegado OpenCL la latencia puede aumentar o producirse fallback a CPU.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica a un detector) ni evaluación detallada por clase.
- No hay información sobre cuantizaciones distintas de FP16 ni sobre soporte en plataformas que no sean Android/LiteRT.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/ssdlite320-mobilenetv3-litert
- Repositorio con app de ejemplo Android y scripts de conversión/validación: https://github.com/john-rocky/LiteRT-Models/tree/main/ssdlite
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
- Documentación del modelo original en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html
