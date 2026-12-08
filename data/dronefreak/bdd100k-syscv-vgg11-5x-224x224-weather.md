# dronefreak/bdd100k-syscv-vgg11-5x-224x224-weather

## Resumen

El modelo `dronefreak/bdd100k-syscv-vgg11-5x-224x224-weather` es un clasificador de imágenes basado en VGG-11 que asigna a cada fotograma de conducción una etiqueta meteorológica entre siete posibles: `rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy` y `foggy`. Lo publica el usuario dronefreak como espejo del zoo de modelos de SysCV (ETH Zurich) para BDD100K, cuyo host original `dl.cv.ethz.ch` está caído; los pesos se recuperaron vía Wayback Machine (captura de 2025-01-29) y se verificaron contra los MD5 y predicciones originales de SysCV.

Se trata de un modelo convolucional clásico (VGG-11 con cabeza de clasificación `ClsHead`) entrenado sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (5x respecto a la receta base), con entrada de 224x224 píxeles y 128.795.015 parámetros totales. No es un modelo generativo ni un LLM: es una herramienta de etiquetado auxiliar para pipelines de conducción autónoma y análisis de escenas de tráfico.

Su relevancia actual es práctica: permite reproducir exactamente las predicciones del zoo oficial de SysCV (mismo tag para las 10.000 imágenes de validación, scores con diferencia máxima de 2e-06) cuando el repositorio original ya no está disponible, con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) y un script `infer.py` que procesa imágenes, vídeo o webcam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG-11 (red convolucional profunda) con cabeza de clasificación `ClsHead` de mmcls |
| Parametros totales | 128.795.015 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` original) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

VGG-11 es una red convolucional con 8 capas convolucionales de filtros 3x3 y 3 capas totalmente conectadas, con pooling max de 2x2 entre bloques. Sobre este backbone se añade una cabeza de clasificación de 7 clases (una por etiqueta meteorológica). El modelo se entrenó sobre el split train de BDD100K (70.000 imágenes) durante 60 épocas (receta 5x), con SGD (lr 0.01, momentum 0.9, weight decay 0.0001), decaimiento de learning rate en las épocas 30 y 45, batch de 128 (4 GPUs x 32 imágenes), recortes aleatorios redimensionados de 224x224 y flips horizontales. La configuración no especifica inicialización de backbone preentrenado.

En inferencia, la imagen se redimensiona por el lado corto a 256 (una imagen 1280x720 pasa a 455x256), se recorta un centro de 224x224 y se normaliza con media y desviación estándar de ImageNet en RGB. El checkpoint se verificó cargándolo estrictamente en la config de SysCV y comparando predicciones contra los ficheros de scores archivados. No hay RLHF, DPO ni innovaciones de decodificación: es una receta de clasificación supervisada convencional reproducida con fidelidad.

## Capacidades

- Clasificación de imágenes en 7 etiquetas meteorológicas: `rainy`, `snowy`, `clear`, `overcast`, `undefined`, `partly cloudy`, `foggy`.
- Procesamiento de imágenes sueltas o carpetas de imágenes (`infer.py image.jpg` o directorio).
- Procesamiento de vídeo fotograma a fotograma (`infer.py drive.mov`).
- Captura en tiempo real desde webcam (`infer.py 0 --show`).
- Salida JSON con el tag predicho y las puntuaciones de todas las clases (`--json out.json`).
- Reproducibilidad exacta respecto a las predicciones del zoo de SysCV en el split de validación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador puro.

## Casos de uso

- Etiquetado automático de datasets de conducción: clasificar los fotogramas de un corpus propio de vídeo de tráfico por meteorología para filtrar o estratificar el dataset antes de entrenar otros modelos (detección de objetos, segmentación).
- Preprocesado en pipelines de percepción: usar la etiqueta meteorológica como señal de enrutamiento para activar módulos especializados (por ejemplo, un detector entrenado con lluvia) o para ajustar umbrales de confianza según la condición climática.
- Análisis de flotas y telemetría: procesar grabaciones de cámaras de vehículos y agregar la distribución de condiciones meteorológicas por ruta, franja horaria o región.
- Validación de robustez de modelos de visión: construir subconjuntos de evaluación estratificados por clima (día/noche, lluvia, nieve) para medir la degradación de otros modelos en condiciones adversas.
- Monitorización en tiempo real desde webcam o cámara embarcada: con 0,005 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,05 s/imagen en 8 hilos de CPU, cabe en un bucle de captura a frecuencias de decenas de fotogramas por segundo.
- Reproducción de resultados académicos: replicar las cifras del zoo de SysCV para comparaciones justas cuando el host original no está disponible, gracias a los MD5 y predicciones archivados en el repo.
- Anotación asistida: preetiquetar grandes volúmenes de imágenes de tráfico y revisar manualmente solo los casos de baja confianza o etiqueta `undefined`.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de scores de SysCV; precisión, recall y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 80,92 | 64,39 | 61,28 | 62,59 |
| test | 80,62 | 63,94 | 60,33 | 61,85 |

Verificación independiente reportada: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre las 10.000 imágenes de validación, el mismo tag que las predicciones de SysCV para todas las imágenes y scores con diferencia máxima de 2e-06; en CPU sobre 20 imágenes, diferencia máxima de 1e-06. No se han publicado en la información disponible resultados comparativos con otros modelos de etiquetado meteorológico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128,8 M de parámetros en fp32 el peso ocupa aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,005 s/imagen incluyendo decodificación JPEG); cualquier GPU NVIDIA con CUDA 11.8 sirve. No se reportan cifras para A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- CPU: 0,05 s/imagen con 8 hilos, según el autor; existe entorno `requirements-cpu.txt`.
- Opciones de despliegue: el repo incluye `infer.py` con entorno fijado (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Los pesos cargan con `torch.load(weights_only=True)`.
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER y 0,05 s/imagen en 8 hilos de CPU (datos del autor).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de etiquetado meteorológico sobre BDD100K (por ejemplo, variantes ResNet del mismo zoo de SysCV) con métricas comparables. La comparación cuantitativa con alternativas queda como no disponible.

| Modelo | Parametros | Contexto | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGG-11 weather (este modelo) | 128,8 M | no aplica | 80,92 | BDD100K (uso no comercial) | Hugging Face (espejo) |
| Alternativas del zoo SysCV | no disponible | no aplica | no disponible | Apache-2.0 (config) | host original caído |
| Otros clasificadores meteorológicos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del `LICENSE.txt` del repositorio.
- Modelo de propósito muy específico: solo predice una etiqueta meteorológica entre 7 clases; no detecta objetos, no segmenta, no genera texto y no razona.
- La clase `undefined` forma parte del conjunto de clases y afecta a las métricas macro (precisión 64,39 y recall 61,28 en val, muy por debajo del top-1), lo que indica confusión relevante entre clases en condiciones ambiguas.
- Riesgo de error en condiciones visualmente similares (por ejemplo, `overcast` frente a `partly cloudy`, o `foggy` frente a `rainy`); conviene usar las puntuaciones por clase del JSON y umbrales de confianza.
- Entrenado exclusivamente con BDD100K (escenas de conducción de ciertas regiones y cámaras); puede degradarse en dominios visuales distintos (otras resoluciones, cámaras, países o condiciones de iluminación no representadas).
- El backbone no tiene inicialización preentrenada declarada en la config, lo que limita la calidad frente a alternativas con transferencia desde ImageNet.
- Dependencia de un entorno antiguo y fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0); la instalación en versiones modernas de PyTorch/mmcv puede requerir ajustes.
- El modelo original procede de un host caído; la trazabilidad depende de la captura de Wayback Machine y de la verificación MD5 incluida en el repo (MD5 `7da26bebf07334a9a9049ef61932ea8c`).
- No se han publicado análisis de sesgos demográficos o geográficos más allá de la composición del dataset BDD100K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg11-5x-224x224-weather
- Repositorio de modelos de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/vgg11_5x_224x224_weather_tag_bdd100k.py
- Paper de VGG (Very Deep Convolutional Networks for Large-Scale Image Recognition, ICLR 2015): https://arxiv.org/abs/1409.1556
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-vgg11-5x-224x224-weather/blob/main/LICENSE.txt
