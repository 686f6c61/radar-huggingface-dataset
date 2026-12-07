# dronefreak/bdd100k-syscv-fcos-r101-fpn-3x

## Resumen

FCOS R101-FPN 3x sobre BDD100K es un detector de objetos de una sola etapa (one-stage) específico para escenas de conducción, publicado como espejo del zoo de modelos de SysCV (ETH Zurich) para el dataset BDD100K. El modelo detecta diez clases de interés para conducción autónoma: peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico. El checkpoint original alojado en `dl.cv.ethz.ch` dejó de estar disponible, y este repositorio lo recupera desde la Wayback Machine (captura del 19 de febrero de 2025) con un entorno fijado y un script de inferencia reproducible.

La arquitectura es FCOS (Fully Convolutional One-Stage Object Detection, ICCV 2019) con backbone ResNet-101 inicializado con pesos ImageNet y cuello FPN. El entrenamiento sigue el calendario 3x (36 épocas) sobre las 70.000 imágenes de entrenamiento de BDD100K, con entrada nativa de 1280 x 720 píxeles y multi-escala entre 1280x600 y 1280x720. El modelo tiene 51.231.439 parámetros y pesa aproximadamente 0,9 GB en el repositorio.

Su relevancia actual es doble: por un lado, sirve como referencia reproducible para investigación en detección de objetos en escenas de conducción; por otro, documenta con rigor una peculiaridad de compatibilidad: las predicciones originales de SysCV se generaron con mmdetection anterior a 2.18, que seleccionaba candidatos antes de NMS con una regla distinta (top 1.000 anchors por nivel según score de clase, multiplicado por centerness en FCOS, umbral 0,05). El `infer.py` incluido restaura esa regla para que los resultados coincidan con los publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (one-stage, anchor-free) con backbone ResNet-101 y FPN |
| Parametros totales | 51.231.439 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1280 x 720 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); configuración de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original en `original/`, `config.json`, `original_config.py` |

## Arquitectura y entrenamiento

FCOS es un detector fully convolutional y anchor-free: en lugar de predecir offsets respecto a anchors predefinidos, asigna cada píxel del mapa de características a una caja mediante regresión de distancias a los cuatro bordes y una rama de centerness que pondera la calidad de las predicciones. El backbone es ResNet-101 inicializado con pesos ImageNet (`open-mmlab://detectron/resnet101_caffe`), y el cuello FPN combina niveles piramidales para detectar objetos de distintos tamaños. La entrada es la resolución nativa de BDD100K, 1280 x 720, sin redimensionado, con normalización ImageNet (media y desviación típica) en RGB.

El entrenamiento usa las 70.000 imágenes del split de entrenamiento de BDD100K durante 36 épocas (calendario 3x), con SGD de tasa de aprendizaje 0,01, weight decay 0,0001, decaimiento de la tasa en las épocas 24 y 33, batch de 32 (8 GPUs x 4, según el README de SysCV) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica umbral de score 0,05, NMS con IoU 0,5 y un máximo de 100 cajas por imagen. El autor verifica que los pesos cargan estrictamente en la configuración de SysCV y que el MD5 (`1820205a8a08ed14a6e26898cda13267`) coincide con el original. La verificación de inferencia reproduce exactamente las 1.966 cajas y scores de las predicciones de validación de SysCV sobre 20 imágenes aleatorias, tanto en GPU (RTX 4070 SUPER) como en CPU.

## Capacidades

- Detección de objetos en imágenes de escenas de conducción en las diez clases de BDD100K: peatón, rider, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico.
- Inferencia sobre imágenes individuales, carpetas de imágenes, vídeos y webcam en directo mediante `infer.py`.
- Salida en formato BDD100K mediante la opción `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- Ejecución en GPU (CUDA 11.8) o CPU, con entornos de requisitos separados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por computador.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad de lenguaje.

## Casos de uso

- Investigación en detección de objetos para conducción: el modelo sirve como baseline reproducible de FCOS sobre BDD100K, con pesos verificados por MD5 y predicciones de validación archivadas, lo que facilita comparaciones justas en publicaciones.
- Análisis offline de grabaciones de tráfico: procesar vídeos de dashcam o de tráfico urbano para extraer conteos y posiciones de vehículos, peatones y señales, usando `infer.py` con entrada de vídeo y salida JSON en formato BDD100K.
- Auditoría de datasets y pipelines de etiquetado: generar detecciones automáticas sobre imágenes nuevas y compararlas con anotaciones humanas para detectar clases infrarrepresentadas o errores sistemáticos.
- Prototipado de sistemas ADAS en laboratorio: validar la viabilidad de un detector one-stage con backbone ResNet-101 antes de invertir en modelos más pesados, aprovechando su latencia de 0,05 s/imagen en una RTX 4070 SUPER.
- Reproducción de resultados de SysCV: el script `infer.py` restaura la selección de candidatos previa a NMS de mmdetection < 2.18, lo que permite replicar exactamente las cifras publicadas por SysCV en lugar de obtener variaciones de unos pocos puntos porcentuales.
- Docencia y formación en visión por computador: el repositorio incluye configuración original, entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y demo con clips diurnos y nocturnos, lo que lo convierte en un ejemplo completo de despliegue de un detector clásico.
- Evaluación comparativa de detectores anchor-free frente a anchor-based en condiciones nocturnas y de tráfico denso, usando los clips de validación incluidos en la demo.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K, según los ficheros de score de SysCV (datos declarados por el autor, no verificados de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,1 | 55,8 | 29,3 | 13,8 | 36,0 | 53,4 |
| test | 29,6 | 52,3 | 28,6 | 13,5 | 35,9 | 47,7 |

AP por clase en validación:

| Clase | AP |
|---|---|
| pedestrian | 33,6 |
| rider | 22,7 |
| car | 50,6 |
| truck | 45,9 |
| bus | 48,5 |
| train | 0,0 |
| motorcycle | 21,9 |
| bicycle | 22,5 |
| traffic light | 26,5 |
| traffic sign | 39,3 |

Rendimiento de inferencia declarado: 0,05 s/imagen en una RTX 4070 SUPER y 1,4 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,2 millones de parámetros y entrada de 1280 x 720, el modelo cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,05 s/imagen); cualquier GPU NVIDIA con al menos 8 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, con toda probabilidad en tarjetas de gama media-alta con 8 GB o más.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, torch 2.0.1, Python 3.10, mediante el script `infer.py` incluido; entornos de requisitos separados para CUDA 11.8 y CPU.
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (aproximadamente 20 imágenes por segundo); 1,4 s/imagen en 8 hilos de CPU.
- Carga de pesos con `torch.load(weights_only=True)`.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros detectores sobre BDD100K. Como referencia contextual, el zoo de SysCV incluye otros detectores (Faster R-CNN, RetinaNet, entre otros) entrenados sobre el mismo dataset, pero no se dispone de sus cifras en esta ficha. Cualquier comparación numérica requeriría consultar el repositorio de SysCV.

| Modelo | Parámetros | Contexto/entrada | AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCOS R101-FPN 3x (este) | 51,2 M | 1280 x 720 px | 31,1 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | GitHub SysCV |

## Limitaciones y advertencias

- La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro; no está permitido el uso comercial sin autorización adicional.
- La clase `train` obtiene AP 0,0 en validación, lo que indica que el modelo no detecta trenes de forma fiable (probablemente por escasez de ejemplos en el dataset).
- Rendimiento bajo en objetos pequeños (APs 13,8 en validación) y en clases minoritarias como rider, motorcycle y bicycle (AP entre 21,9 y 22,7).
- Riesgo de falsos negativos y positivos en escenas nocturnas, con lluvia o con oclusión intensa; la demo incluye clips nocturnos, pero no se aportan métricas desagregadas por condición.
- El modelo no incluye ninguna salvaguarda frente a sesgos del dataset BDD100K (por ejemplo, sobrerrepresentación de escenas diurnas o de determinadas ciudades).
- Las predicciones pueden diferir unos pocos puntos porcentuales si se usa mmdetection 2.28 con la selección de candidatos por defecto en lugar de la regla restaurada en `infer.py`.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling.
- El repositorio depende de la Wayback Machine para los pesos originales; la disponibilidad futura del espejo no está garantizada más allá de lo publicado.
- La fecha de creación del repositorio (2026-11-27) es posterior a la fecha actual conocida, lo que sugiere que los metadatos pueden contener errores; conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r101-fpn-3x
- Repositorio de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/fcos_r101_fpn_3x_det_bdd100k.py
- Paper de FCOS (ICCV 2019): https://arxiv.org/abs/1904.01355
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r101-fpn-3x/blob/main/LICENSE.txt
- Demo en vídeo (clips diurno y nocturno): https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r101-fpn-3x/resolve/main/assets/demo_banner.mp4
