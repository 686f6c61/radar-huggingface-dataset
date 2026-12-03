# DeKUT-DSAIL/cakd-coco-2d-pose

## Resumen

`cakd-coco-2d-pose` es una familia de modelos ligeros de estimación de pose humana 2D en imágenes, desarrollada por DeKUT-DSAIL. Combina un backbone convolucional propio (`CustomSmallCNN`, con bloques residuales invertidos y atención de canal Squeeze-and-Excitation) con una cabeza `RTMCCHead` que formula la localización de keypoints como una clasificación 1D mediante SimCC (Simulated Coordinate Classification). El resultado es un estimador top-down que recibe un recorte de persona de 192x256 píxeles y devuelve los 17 keypoints del esqueleto COCO.

El modelo se publica en tres variantes de capacidad (`small`, `medium` y `large`) que comparten la misma arquitectura PyTorch, con 2,30M, 4,15M y 6,69M de parámetros respectivamente y un coste computacional de entre 0,194 y 0,689 GFLOPs. La variante por defecto, `medium`, alcanza un 69,05% de AP en el split `val2017` de COCO con solo 0,402 GFLOPs, lo que la sitúa en un régimen de eficiencia muy agresivo para su precisión.

Su relevancia práctica reside en la ausencia de dependencias del ecosistema MMPose: la inferencia funciona con PyTorch, NumPy, OpenCV o Pillow y `safetensors`, sin necesidad de `mmpose`, `mmcv`, `mmengine` ni `transformers`. Esto simplifica el despliegue en entornos de producción y en hardware modesto. Los pesos se distribuyen en formato `safetensors` bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (backbone `CustomSmallCNN` con bloques residuales invertidos y SE) + cabeza `RTMCCHead` con SimCC |
| Parámetros totales | 2,30M (`small`) / 4,15M (`medium`) / 6,69M (`large`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 192x256 px) |
| Tipos de cuantización | no disponible (solo se publican pesos en `safetensors`, presumiblemente fp32/fp16) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |
| Tarea | Estimación de pose humana 2D top-down (17 keypoints COCO) |
| Entrada | Recorte RGB de 192x256 (ancho x alto), normalización ImageNet |
| GFLOPs | 0,194 (`small`) / 0,402 (`medium`) / 0,689 (`large`) |
| Tamaño de fichero | 8,85 MB / 15,93 MB / 25,65 MB |
| Dataset de evaluación | COCO `val2017` |

## Arquitectura y entrenamiento

El backbone `CustomSmallCNN` es una CNN de cuatro etapas con `depths=(2, 2, 3, 2)`, factor de expansión 3,0 y reducción de canales en los módulos SE de 4. Cada bloque es un residual invertido con atención de canal, un diseño heredado de MobileNetV2 pero con ajustes propios de capacidad. Sobre el backbone se sitúa un `RTMCCHead` con `hidden_dims=256` y `s=128`, que proyecta los mapas de características a dos clasificaciones 1D (eje X y eje Y) con un ratio de división SimCC de 2,0. No hay cuello (neck) intermedio: la cabeza consume directamente la salida del backbone.

La formulación SimCC convierte la regresión de coordenadas en una clasificación sobre bins discretos a lo largo de cada eje, lo que evita el sesgo de cuantización de los mapas de calor tradicionales y reduce el coste de la cabeza. El modelo es top-down: requiere un detector de personas externo que proporcione el recorte, o bien un `bbox` explícito pasado a `predict()`. La model card no detalla el número de tokens ni la composición exacta del dataset de entrenamiento más allá de indicar COCO; tampoco menciona RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión puro.

## Capacidades

- Detección de 17 keypoints del esqueleto COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos.
- Estimación de pose 2D top-down sobre recortes de persona de 192x256 píxeles.
- Salida de coordenadas y puntuaciones de confianza por keypoint, con opción de visualización superpuesta (`return_vis=True`).
- Inferencia standalone sin MMPose: solo PyTorch, NumPy, OpenCV/Pillow y `safetensors`.
- Tres variantes de capacidad intercambiables mediante el parámetro `variant`.
- Aceptación de un `bbox` externo para integración con detectores de persona de terceros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis deportivo automatizado: el modelo procesa recortes de atletas extraídos por un detector y devuelve la pose por fotograma para calcular ángulos articulares, simetría y trayectorias en vídeo. La variante `medium` ofrece un equilibrio adecuado entre precisión (69,05% AP) y coste (0,402 GFLOPs) para pipelines en tiempo casi real.
- Monitorización de ergonomía en puestos de trabajo: con una cámara fija y un detector de personas, el modelo estima la postura de los empleados y permite alertar sobre posiciones de riesgo (flexión de tronco, elevación de hombros) sin enviar vídeo a la nube, dado que la inferencia cabe en CPU.
- Control de calidad en gimnasios y entrenamiento personal: la variante `large` (71,51% AP) se usa para validar la ejecución de ejercicios (sentadillas, flexiones) comparando keypoints contra plantillas de referencia.
- Animación y captura de movimiento de bajo coste: el modelo alimenta rigs 2D en herramientas de animación o avatares en tiempo real a partir de webcam, gracias a los 15,93 MB de pesos de la variante por defecto y a la ausencia de dependencias pesadas.
- Robótica e interacción humano-robot: la pose estimada sirve para que un brazo robótico o un sistema de seguimiento ajuste su comportamiento respecto a la posición de las personas en el entorno, con latencia baja al ejecutarse en GPU de gama media o incluso en CPU.
- Investigación en visión por computador: las tres variantes con la misma arquitectura permiten estudiar el compromiso precisión/coste de forma controlada, y el código `pose.py` autocontenido facilita la experimentación y el fine-tuning sobre otros datasets de keypoints.
- Análisis de vídeo de vigilancia o aforo: combinado con un detector, el modelo extrae poses para estimar orientación, gestos o caídas en entornos controlados, con despliegue en edge gracias al reducido tamaño de los pesos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO `val2017` con entrada 256x192:

| Variante | Params | GFLOPs | AP | AP50 | AP75 | AP (M) | AP (L) | AR |
|---|---|---|---|---|---|---|---|---|
| `small` | 2,30M | 0,194 | 63,62% | 88,47% | 71,17% | 60,80% | 67,90% | 66,62% |
| `medium` (por defecto) | 4,15M | 0,402 | 69,05% | 90,62% | 76,57% | 65,96% | 73,99% | 71,96% |
| `large` | 6,69M | 0,689 | 71,51% | 91,58% | 78,58% | 68,23% | 76,65% | 74,27% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros datasets como MPII o CrowdPose) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para cualquiera de las tres variantes, dado el reducido número de parámetros (máximo 6,69M) y la entrada de 192x256. En la práctica, el cuello de botella es el detector de personas externo, no este modelo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Para lotes grandes, una GPU de gama media ya satura el rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y en CPU, gracias al bajo coste computacional (0,194-0,689 GFLOPs por recorte).
- Opciones de despliegue: PyTorch nativo (recomendado por el autor), exportación a ONNX o TorchScript para servir con ONNX Runtime o TensorRT, y ejecución en CPU con OpenCV DNN si se exporta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras concretas. Por el orden de GFLOPs, se espera un throughput de miles de recortes por segundo en GPU moderna y de decenas a centenares por segundo en CPU, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

| Modelo | Params | Entrada | AP COCO val2017 | Licencia | Dependencias |
|---|---|---|---|---|---|
| `cakd-coco-2d-pose` medium | 4,15M | 192x256 | 69,05% | Apache 2.0 | PyTorch + safetensors |
| `cakd-coco-2d-pose` large | 6,69M | 192x256 | 71,51% | Apache 2.0 | PyTorch + safetensors |
| RTMPose-m (referencia MMPose) | ~13,6M | 256x192 | ~75,8% | Apache 2.0 | MMPose/mmcv/mmengine |
| RTMPose-s (referencia MMPose) | ~5,5M | 256x192 | ~72,2% | Apache 2.0 | MMPose/mmcv/mmengine |

Los datos de RTMPose provienen de la documentación pública de MMPose y se incluyen como referencia de categoría; no forman parte de la información proporcionada por el autor de este modelo. La comparativa directa no está disponible en la model card.

## Limitaciones y advertencias

- Modelo top-down: requiere un detector de personas externo o un `bbox` explícito; no detecta personas por sí mismo.
- Solo reconoce las 17 articulaciones del esqueleto COCO; no cubre keypoints de manos, cara detallada ni cuerpo completo con mayor granularidad.
- Rendimiento dependiente de la calidad del recorte: oclusiones, personas truncadas o recortes mal ajustados degradan la precisión de forma notable.
- Entrenado y evaluado únicamente en COCO; el rendimiento en dominios distintos (vigilancia aérea, deportes extremos, imágenes térmicas) no está documentado y puede ser inferior.
- No se han publicado análisis de sesgos por género, tono de piel, edad o complexión; es un riesgo conocido en modelos de pose entrenados con COCO.
- Riesgo de falsos positivos en keypoints ocluidos: la formulación SimCC siempre devuelve una posición por articulación, por lo que conviene filtrar por la puntuación de confianza.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se documentan garantías ni soporte del autor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria ni issues públicos conocidos.
- Fecha de creación indicada como 2026-12-03: conviene verificar la integridad y procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeKUT-DSAIL/cakd-coco-2d-pose
- Código de inferencia (`pose.py`): https://huggingface.co/DeKUT-DSAIL/cakd-coco-2d-pose/blob/main/pose.py
- Pesos: https://huggingface.co/DeKUT-DSAIL/cakd-coco-2d-pose/tree/main/models
- Dataset COCO: https://cocodataset.org
- Repositorio de referencia RTMPose (MMPose): https://github.com/open-mmlab/mmpose
