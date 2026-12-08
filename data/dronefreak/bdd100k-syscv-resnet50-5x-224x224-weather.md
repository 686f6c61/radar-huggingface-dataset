# dronefreak/bdd100k-syscv-resnet50-5x-224x224-weather

## Resumen

Este modelo es un clasificador de imágenes basado en ResNet-50 que asigna a cada fotograma de conducción una única etiqueta meteorológica entre siete clases: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy. Lo desarrolla el grupo SysCV de ETH Zúrich dentro del zoo de modelos de BDD100K, y este repositorio de Hugging Face es un espejo publicado por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, ya que el host oficial `dl.cv.ethz.ch` está fuera de servicio.

No es un modelo generativo ni un LLM: es una red convolucional de 23,6 millones de parámetros entrenada para clasificación de imágenes (pipeline `image-classification`, librería `mmcls`). Su relevancia práctica está en que permite etiquetar automáticamente condiciones meteorológicas en grandes volúmenes de vídeo o imagen de conducción, una tarea auxiliar habitual en pipelines de percepción para vehículos autónomos y en la curación de datasets.

El espejo incluye verificación reproducible: los pesos cargan con MD5 idéntico al original de SysCV, y el autor confirma coincidencia de predicciones con las de referencia en las 10.000 imágenes de validación. La licencia es la de BDD100K, restringida a uso educativo, de investigación y sin ánimo de lucro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN, Deep Residual Learning) con LinearClsHead |
| Parámetros totales | 23.575.495 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada 224x224) |
| Tipos de cuantización | no disponible (pesos en safetensors y `.pth` original) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mismos tensores que el `.pth` original |

## Arquitectura y entrenamiento

ResNet-50 clásica de 50 capas con conexiones residuales, publicada originalmente en "Deep Residual Learning for Image Recognition" (CVPR 2016), adaptada aquí como clasificador de 7 clases con una cabeza lineal (`LinearClsHead`). La entrada se preprocesa redimensionando el lado corto a 256 píxeles (una imagen 1280x720 pasa a 455x256) y recortando un centro de 224x224, con normalización media y desviación estándar de ImageNet en RGB.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas (régimen "5x"), con SGD de learning rate 0.1, momentum 0.9, weight decay 0.0001, batch de 128 (4 GPUs x 32 imágenes), decaimiento del learning rate en las épocas 30 y 45, y aumentación con recortes aleatorios redimensionados a 224x224 y volteos horizontales. La configuración no fija inicialización explícita del backbone. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación de imagen en 7 clases meteorológicas: rainy, snowy, clear, overcast, undefined, partly cloudy y foggy.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y webcam mediante el script `infer.py` incluido.
- Salida de la etiqueta ganadora y de las puntuaciones de todas las clases, exportable a JSON con `--json`.
- Funciona en GPU (CUDA 11.8) y en CPU, con resultados equivalentes en precisión.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas ni visión general más allá de la clasificación meteorológica.
- No tiene capacidades multilingües ni modo de razonamiento: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Etiquetado automático de datasets de conducción: dado un conjunto de imágenes de BDD100K o similar, el modelo asigna la etiqueta meteorológica a cada una para construir metadatos o subconjuntos estratificados por clima; su velocidad de 0,006 s/imagen en RTX 4070 SUPER lo hace viable sobre decenas de miles de imágenes.
- Filtrado y curación de vídeo de flotas: procesar grabaciones de cámaras de vehículos para separar clips diurnos, nocturnos, con lluvia o niebla, útil para seleccionar escenarios difíciles en el entrenamiento de modelos de percepción.
- Enriquecimiento de pipelines de percepción: usar la etiqueta meteorológica como señal auxiliar o variable de contexto que module el comportamiento de detectores o segmentadores aguas abajo.
- Monitorización de condiciones en tiempo real: con `infer.py 0 --show` se puede ejecutar sobre webcam o stream y obtener la etiqueta por fotograma, adecuado para prototipos de sistemas de alerta meteorológica en carretera.
- Investigación en robustez: evaluar cómo varía el rendimiento de otros modelos de visión bajo distintas condiciones meteorológicas etiquetadas automáticamente con este clasificador.
- Reproducción de experimentos de BDD100K: al ser un espejo verificado con predicciones de referencia incluidas, sirve para replicar los resultados del zoo de SysCV y comparar implementaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuación de SysCV), con precisión, exhaustividad y F1 como medias macro sobre las 7 clases, incluida `undefined`:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 81,78 | 70,51 | 63,05 | 65,33 |
| test | 81,24 | 73,77 | 62,84 | 65,73 |

El autor verifica además que, en las 10.000 imágenes de validación con GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado), la etiqueta coincide con las predicciones de SysCV para todas las imágenes y las puntuaciones difieren menos de 1e-06; en CPU, sobre 20 imágenes, las puntuaciones difieren menos de 4e-07.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,6 millones de parámetros en FP32 los pesos ocupan unos 90 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor reporta 0,006 s/imagen en una RTX 4070 SUPER incluyendo decodificación JPEG. Funciona igualmente en CPU (0,03 s/imagen con 8 hilos).
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM libre (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el repositorio incluye `infer.py` con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y requisitos separados para CUDA 11.8 y CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,006 s/imagen en RTX 4070 SUPER y 0,03 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Tarea | Top-1 (BDD100K val) | Licencia |
|---|---|---|---|---|---|
| Este modelo (ResNet-50 5x 224, weather) | ResNet-50 | 23,6 M | Etiquetado meteorológico (7 clases) | 81,78 | bdd100k (no comercial) |
| Otros modelos del zoo SysCV BDD100K | no disponible en la información | no disponible | Etiquetado (weather, scene, timeofday) | no disponible | Apache-2.0 / bdd100k según modelo |
| ResNet-50 ImageNet estándar | ResNet-50 | ~25,6 M | Clasificación 1000 clases | no aplica | variable |

No se dispone en la información proporcionada de resultados comparables de otros clasificadores meteorológicos sobre BDD100K, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del `LICENSE.txt` y probablemente no está permitido.
- Modelo de una sola tarea: solo predice clima; no detecta objetos, no segmenta y no genera texto.
- La clase `undefined` está incluida en las métricas macro, lo que rebaja precision, recall y F1 (65,33 de F1 en validación) pese a la accuracy del 81,78 %; conviene interpretar ambas métricas juntas.
- Riesgo de confusión entre clases visualmente próximas (overcast, partly cloudy, foggy) y de degradación en condiciones nocturnas o de baja visibilidad no representadas en el entrenamiento.
- Entrenado exclusivamente con BDD100K (conducción en entornos predominantemente urbanos y de EE. UU.); puede no generalizar a otras geografías, cámaras o dominios.
- No hay información sobre sesgos demográficos o geográficos más allá del dataset de origen.
- Dependencia de un stack antiguo (mmcls 0.25.0, mmcv-full 1.7.2, torch 2.0.1); la instalación en entornos modernos puede requerir ajustes.
- El host original de SysCV está caído; este espejo depende de la Wayback Machine para la procedencia de los pesos, aunque el autor verifica MD5 y equivalencia de predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-224x224-weather
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/weather/resnet50_5x_224x224_weather_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-resnet50-5x-224x224-weather/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
