# dronefreak/bdd100k-mmseg-fpn-r50-512x1024-40k

## Resumen

El modelo `dronefreak/bdd100k-mmseg-fpn-r50-512x1024-40k` es un checkpoint de segmentación semántica para escenas de conducción, publicado por el usuario dronefreak como espejo fiel del modelo original entrenado por Berkeley en 2021 sobre el conjunto de datos BDD100K. Se trata de una Semantic FPN (Feature Pyramid Network) con backbone ResNet-50, implementada sobre mmsegmentation 0.14.1, que resuelve la tarea de asignar una de 19 clases semánticas (carretera, acera, coche, peatón, cielo, etc.) a cada píxel de una imagen de tráfico.

El modelo no es un LLM ni un modelo generativo: es una red convolucional de visión por computador pensada para percepción en conducción autónoma. Su relevancia actual radica en que conserva un checkpoint histórico cuyos pesos originales se habían perdido en el zoo de SysCV, y lo publica con verificación pixel a pixel contra las predicciones originales de Berkeley, un entorno reproducible fijado (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0) y un script de inferencia listo para imagen, vídeo y webcam.

El checkpoint tiene 28.552.947 parámetros y un tamaño de repositorio de 0,4 GB. Fue entrenado durante 40.000 iteraciones sobre las 7.000 imágenes del split `sem_seg train` de BDD100K, con recortes de 512x1024 y evaluación sobre imágenes completas de 1280x720. Alcanza un mIoU de 59,00 en validación según el autor original (59,10 al recomputar), y de 52,60 en test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Semantic FPN (Feature Pyramid Network) con backbone ResNet-50; paper Panoptic FPN (CVPR 2019) |
| Parámetros totales | 28.552.947 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280x720, recortes de entrenamiento 512x1024) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | bdd100k (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original |
| Número de clases | 19 |
| Dataset de entrenamiento | BDD100K sem_seg train (7.000 imágenes) |
| Framework | mmsegmentation 0.30.0, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |
| MD5 de pesos | 99ebdfda2bffc4c3064ae62398748cdf |

## Arquitectura y entrenamiento

La arquitectura es una Semantic FPN: un backbone ResNet-50 (inicializado desde `open-mmlab://resnet50_v1c`) que extrae características multiescala, seguido de un módulo FPN que fusiona los mapas de distintas resoluciones y una cabeza de segmentación que produce un mapa denso de 19 clases por píxel. Es una red puramente convolucional, sin mecanismos de atención ni componentes generativos.

El entrenamiento se realizó durante 40.000 iteraciones con SGD (learning rate 0,01, momentum 0,9, weight decay 0,0005, schedule polinomial) y 2 imágenes por GPU. El pipeline de datos redimensiona a 1280x720 con ratio entre 0,5 y 2,0, aplica recortes de 512x1024 y volteos horizontales. La inferencia se hace sobre la imagen completa de 1280x720 con normalización ImageNet (media y desviación estándar). No se reporta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de segmentación.

La innovación principal de esta publicación no es arquitectónica, sino de preservación y verificación: el autor comprueba que 965 de las 1.000 imágenes de validación producen mapas de clase idénticos píxel a píxel a las predicciones originales de Berkeley (35 píxeles de diferencia en total), y documenta una discrepancia conocida en los ficheros de puntuaciones de Berkeley, donde los valores por clase aparecen bajo nombres de clase desordenados.

## Capacidades

- Segmentación semántica densa de escenas de conducción en 19 clases (carretera, acera, edificio, muro, valla, poste, semáforo, señal de tráfico, vegetación, terreno, cielo, persona, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta).
- Procesamiento de imágenes individuales, carpetas de imágenes, ficheros de vídeo y flujo de webcam mediante `infer.py`.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante el flag `--masks`.
- Visualización con superposición al 50 % sobre la imagen original.
- Ejecución en GPU (CUDA 11.8) y en CPU (requisitos separados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad de lenguaje.

## Casos de uso

- Percepción offline para conducción autónoma: el modelo etiqueta cada píxel de fotogramas de tráfico con una de 19 clases, lo que permite construir mapas de ocupación de carretera y carril para sistemas de planificación de trayectorias en entornos de investigación.
- Análisis de vídeo de dashcam a posteriori: procesando un fichero `.mov` con `infer.py`, se obtienen máscaras por fotograma que permiten medir la proporción de cielo, vegetación o superficie de carretera a lo largo de una ruta, útil para auditorías de escenarios.
- Generación de datasets sintéticos o etiquetados: las máscaras PNG de clase (0-18) sirven como pseudoetiquetas para preentrenar o aumentar otros modelos de segmentación en dominios de conducción.
- Validación de pipelines de percepción: al ser un checkpoint de referencia con mIoU reproducido (59,10 en val), se puede usar como baseline contra el que comparar nuevos modelos o cambios de preprocesado.
- Demostración en webcam o tiempo real: con 0,041 s por imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG), es viable para prototipos interactivos de segmentación en directo sobre escenas urbanas.
- Investigación académica sobre BDD100K: permite reproducir resultados publicados y comparar variantes de backbone o de cabeza FPN sin necesidad de reentrenar desde cero.
- Análisis de escenas nocturnas y diurnas: la model card incluye demostraciones sobre clips de día y de noche, lo que facilita estudiar el comportamiento del modelo bajo condiciones de iluminación distintas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (mIoU en %, sobre 19 clases; BDD100K val tiene 1.000 imágenes y test 2.000):

| Fuente | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 59,00 | 52,60 |
| Predicciones de val de Berkeley, recomputadas aquí | 59,10 | — |
| Esta copia (GPU) | 59,10 | — |
| SysCV zoo, misma configuración (ejecución distinta) | 59,24 | 52,89 |

Rendimiento de inferencia declarado: 0,041 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 1,13 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,5 M de parámetros y entrada de 1280x720, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,041 s/imagen); cualquier GPU con CUDA 11.8 y suficiente memoria para el grafo de mmsegmentation debería funcionar.
- Cabe en GPU consumer: sí, con amplio margen; también se ha verificado ejecución en CPU (1,13 s/imagen con 8 hilos).
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); script `infer.py` para imagen, carpeta, vídeo y webcam. No se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplicables a este tipo de modelo).
- Latencia y throughput: 0,041 s/imagen en RTX 4070 SUPER (≈24 imágenes/s); 1,13 s/imagen en CPU de 8 hilos (≈0,9 imágenes/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | mIoU val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Semantic FPN R50) | 28,5 M | 1280x720 | 59,00 (reportado) / 59,10 (recomputado) | bdd100k (solo investigación) | Hugging Face |
| SysCV zoo, misma configuración | no disponible | 1280x720 | 59,24 | bdd100k | Zoo SysCV (pesos originales perdidos según la model card) |
| Otras variantes de segmentación sobre BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con otras arquitecturas (DeepLabV3+, SegFormer, etc.) sobre BDD100K, por lo que la comparativa se limita a las ejecuciones de la misma configuración.

## Limitaciones y advertencias

- Licencia restrictiva: BDD100K permite únicamente uso educativo, de investigación y sin ánimo de lucro; no está permitido el uso comercial sin autorización adicional.
- Modelo puramente perceptivo: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa de LLM es incorrecta.
- Sesgos del dataset: BDD100K está capturado principalmente en entornos urbanos de Estados Unidos; el rendimiento puede degradarse en escenas rurales, otros países, condiciones meteorológicas extremas o iluminación no representada.
- Riesgo de error en clases minoritarias: con 19 clases y un mIoU global de 59, algunas clases poco frecuentes (tren, motocicleta, ciclista) presentan IoU bajos que no se detallan en la información disponible.
- Discrepancia documentada en los ficheros de puntuaciones originales de Berkeley: los valores por clase aparecen bajo nombres desordenados, lo que puede confundir si se reutilizan directamente.
- Diferencias mínimas no explicadas: 35 píxeles distintos en 1.000 imágenes de validación respecto a las predicciones originales, de causa desconocida.
- Entorno fijado y frágil: requiere versiones concretas (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10); otras combinaciones pueden romper la carga o la inferencia.
- Sin cuantizaciones publicadas: no hay variantes GGUF, ONNX ni TensorRT, lo que limita el despliegue en entornos sin PyTorch.
- Idiomas: las etiquetas de clase están en inglés y no hay soporte multilingüe, algo irrelevante para la tarea pero relevante si se integra en interfaces en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-fpn-r50-512x1024-40k
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmseg-fpn-r50-512x1024-40k/blob/main/LICENSE.txt
- Dataset espejo: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Paper del método (Panoptic FPN, CVPR 2019): https://arxiv.org/abs/1901.02446
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Checkpoint original de Berkeley: http://128.32.162.150/bdd100k/models/mmseg/
- Repositorio mmsegmentation: https://github.com/open-mmlab/mmsegmentation
- Zoo SysCV: no disponible en la información proporcionada
