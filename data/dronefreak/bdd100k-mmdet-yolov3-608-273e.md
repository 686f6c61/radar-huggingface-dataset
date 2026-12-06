# dronefreak/bdd100k-mmdet-yolov3-608-273e

## Resumen

El modelo `dronefreak/bdd100k-mmdet-yolov3-608-273e` es un checkpoint de detección de objetos basado en YOLOv3 con backbone DarkNet-53, entrenado sobre el conjunto de datos BDD100K para detección de 10 clases de escenas de conducción. Lo publica el usuario dronefreak en Hugging Face como espejo de un baseline oficial de 2020 de BDD100K que no disponía de documentación en el servidor de Berkeley. El modelo original fue entrenado con mmdetection 2.4.0 y PyTorch 1.6.0, y este espejo lo reempaqueta con un entorno moderno (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script de inferencia `infer.py`.

Se trata de un modelo de visión por computador clásico, no de un modelo de lenguaje: no procesa texto ni tiene capacidades generativas. Su relevancia actual es la de ofrecer un baseline reproducible y documentado para detección en escenas de conducción autónoma, con métricas publicadas (mAP@50:95 de 24,6 en validación) y pesos verificables mediante SHA-256. El checkpoint tiene 61.624.807 parámetros y un tamaño de repositorio de 0,9 GB.

La entrada se ajusta a 608 x 608 manteniendo la relación de aspecto (una imagen de 1280 x 720 pasa a 608 x 342), y el modelo predice cajas para las clases person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train. La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv3 con backbone DarkNet-53, entrada 608 x 608 |
| Parametros totales | 61.624.807 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de detección de objetos, sin capacidades lingüísticas) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config.json, original_config.py |

## Arquitectura y entrenamiento

YOLOv3 es un detector de una sola etapa con backbone DarkNet-53 y tres cabezas de predicción a distintas escalas, que combina anchors predefinidos con regresión de cajas y clasificación multiclase. La entrada se redimensiona a 608 x 608 manteniendo la relación de aspecto. El backbone se inicializa con los pesos ImageNet DarkNet-53 de OpenMMLab, y el detector completo se entrena sobre el split de entrenamiento de BDD100K (70.000 imágenes) durante 273 épocas con SGD, learning rate 0,001, batch de 31 y 618.042 iteraciones, con decaimientos de learning rate en las iteraciones 218 y 246. El entrenamiento original data del 8 de octubre de 2020 y se ejecutó en GPUs TITAN Xp.

No se documenta el uso de RLHF, DPO ni técnicas de alineación, ya que no es un modelo generativo. La innovación técnica destacable de este espejo no está en la arquitectura, sino en la ingeniería de reproducibilidad: se fija un entorno moderno compatible con GPUs actuales (el stack original de 2020 no tiene kernels para GPUs recientes), se carga el checkpoint con `torch.load(weights_only=True)` y se verifica la integridad de los pesos con SHA-256 (`8c2596a1052bd938f7d1c8fb2134c3ada1c7bfb2e70ed90659d3540a45374ed0`). En inferencia se aplica un umbral de puntuación de 0,05 y un máximo de 100 cajas por imagen.

## Capacidades

- Detección de objetos en imágenes y vídeo para 10 clases de escenas de conducción: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opción `--json`.
- Ajuste de relación de aspecto en la entrada (redimensionado a 608 x 608 conservando proporciones).
- Umbral de puntuación configurable (`--score-thr`, por defecto 0,3) y límite de cajas por imagen.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Baseline de investigación en detección para conducción autónoma: sirve como punto de partida reproducible para comparar nuevos detectores sobre BDD100K, gracias a sus métricas publicadas y pesos verificados.
- Prototipado de sistemas ADAS: permite generar detecciones de vehículos, peatones y señales en vídeo de tráfico para validar pipelines de percepción antes de invertir en modelos más pesados.
- Análisis de escenas diurnas y nocturnas: el autor incluye una demo con clips de validación de día y de noche, útil para estudiar el comportamiento del detector en condiciones de iluminación variables.
- Anotación asistida de datasets: el modo `--json` con formato BDD100K permite preanotar imágenes y acelerar el etiquetado manual posterior.
- Monitorización de tráfico en vídeo: al procesar a 0,03 s/imagen en una RTX 4070 SUPER, puede integrarse en pipelines de análisis de flujo vehicular en tiempo casi real.
- Educación y docencia: ejemplo completo de despliegue de un detector clásico con mmdetection, entorno fijado y script de inferencia listo para ejecutar.
- Pruebas de integración en CI: el pequeño tamaño del repositorio (0,9 GB) y el entorno reproducible permiten usarlo como caso de prueba en pipelines de validación de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50:95 (val) | 24,6 |
| mAP@50 (val) | 49,8 |
| mAP@75 (val) | 21,1 |
| AP small | 8,6 |
| AP medium | 30,5 |
| AP large | 47,3 |

Desglose por clase (AP %):

| Clase | AP |
|---|---|
| person | 23,9 |
| rider | 18,7 |
| car | 41,1 |
| bus | 40,0 |
| truck | 38,2 |
| bike | 19,2 |
| motor | 18,3 |
| traffic light | 16,6 |
| traffic sign | 29,8 |
| train | 0,1 |

El autor advierte de que no dispone de una referencia utilizable: las predicciones de test publicadas por los autores originales no encajan con las imágenes bajo las que están archivadas, por lo que este espejo no se verificó caja por caja y las métricas de validación se reproducen tal como se publicaron.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada de forma explícita; con 61,6 M de parámetros en precisión de entrenamiento, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor reporta 0,03 s/imagen en una RTX 4070 SUPER; cualquier GPU NVIDIA moderna con soporte CUDA es suficiente. También hay requisitos para CPU (`env/requirements-cpu.txt`).
- CPU: 0,3 s/imagen con 8 hilos, según el autor.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 sobre Python 3.10, mediante el script `infer.py` incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia: 0,03 s/imagen en RTX 4070 SUPER y 0,3 s/imagen en CPU de 8 hilos. Throughput no documentado.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia contextual, el propio autor indica que este checkpoint es un baseline de 2020 de BDD100K; no se dispone de datos de otros detectores (por ejemplo, variantes más modernas de YOLO o Faster R-CNN sobre BDD100K) en la información proporcionada para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | mAP@50:95 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YOLOv3 608) | 61,6 M | no aplica | 24,6 | BDD100K (no comercial) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso restringido a fines educativos, de investigación y sin ánimo de lucro; el uso comercial no está permitido sin autorización.
- Métricas no verificadas: el autor no pudo validar las predicciones de test originales y las métricas de validación se reproducen tal como se publicaron, sin comprobación caja por caja.
- Rendimiento bajo en clases minoritarias: train obtiene AP de 0,1 y traffic light 16,6, lo que limita su uso en escenarios que dependan de estas clases.
- Bajo rendimiento en objetos pequeños (AP small de 8,6), relevante en escenas de tráfico con objetos lejanos.
- Sesgos del dataset: BDD100K está sesgado hacia escenas de conducción de determinadas regiones y condiciones; el modelo puede generalizar mal fuera de ese dominio.
- Sin capacidades lingüísticas ni generativas: no puede usarse para tareas de texto, razonamiento o agentes.
- Entorno original obsoleto: el stack de entrenamiento de 2020 no funciona en GPUs actuales; es necesario usar el entorno fijado por el espejo.
- Riesgo de falsos positivos y negativos inherente a un detector de una etapa con umbral bajo (0,05 en evaluación), que puede requerir ajuste del umbral en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-yolov3-608-273e
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmdet-yolov3-608-273e/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): no disponible como enlace directo en la información proporcionada
- Repositorio de mmdetection: no disponible como enlace directo en la información proporcionada
