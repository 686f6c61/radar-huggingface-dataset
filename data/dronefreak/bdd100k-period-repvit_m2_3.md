# dronefreak/bdd100k-period-repvit_m2_3

## Resumen

RepViT-M2.3 finetuneado para clasificación de periodo del día (time-of-day) sobre el conjunto de datos BDD100K. Es un clasificador de imágenes de 4 clases (daytime, night, dawn or dusk, unknown) derivado del campo `attributes.timeofday` de BDD100K. Lo desarrolla el autor `dronefreak` como parte de BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos y evaluarlos con las mismas métricas y particiones.

El modelo parte de `timm/repvit_m2_3.dist_300e_in1k`, un backbone RepViT preentrenado en ImageNet-1k, y se afina para una tarea de clasificación auxiliar útil en pipelines de conducción autónoma: estimar las condiciones de iluminación de la escena para adaptar el comportamiento de percepción (detección, segmentación) o de planificación. Con 22,5 millones de parámetros y un repositorio de 0,2 GB, es un modelo ligero pensado para inferencia en tiempo real.

La relevancia actual radica en su tamaño reducido y su licencia Apache 2.0, que permiten integrarlo en sistemas embebidos o en etapas de preprocesado de datasets de conducción sin coste de licencia. No es un modelo de lenguaje, sino un clasificador de visión puro, por lo que su ficha se centra en capacidades de clasificación de imágenes y no en generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (Vision Transformer con bloques de convolución y atención, backbone `repvit_m2_3`) |
| Parametros totales | 22.566.400 (22,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo timm); checkpoint original `best.pt` disponible |

## Arquitectura y entrenamiento

El modelo es un RepViT-M2.3, una arquitectura de visión que combina bloques convolucionales con mecanismos de atención para lograr un buen equilibrio entre precisión y eficiencia computacional en dispositivos móviles. El backbone base fue preentrenado en ImageNet-1k con destilación (`dist_300e_in1k`) y posteriormente afinado para la tarea de clasificación de periodo del día sobre BDD100K.

El finetuning se realizó sobre el dataset `dronefreak/BDD100K-Period-Classification`, derivado de las anotaciones de BDD100K. La model card no especifica el número de tokens, la composición exacta del dataset de entrenamiento ni si se usaron técnicas de aumento de datos o regularización específicas. El checkpoint original `best.pt` incluye pesos EMA y metadatos de entrenamiento. La evaluación se realizó sobre la partición `test` de 10.000 imágenes.

## Capacidades

- Clasificación de imágenes en 4 clases de periodo del día: daytime, night, dawn or dusk, unknown.
- Inferencia ligera (22,4 M de parámetros) apta para tiempo real en GPU de consumo y dispositivos embebidos.
- Integración nativa con `timm` mediante `timm.create_model("hf-hub:...")`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Preprocesado de datasets de conducción: clasificar automáticamente las imágenes de BDD100K por periodo del día para balancear o filtrar subconjuntos de entrenamiento y evaluación.
- Adaptación de percepción en vehículos autónomos: usar la predicción de periodo para conmutar entre modelos de detección o segmentación especializados en condiciones diurnas o nocturnas.
- Control de calidad de anotaciones: detectar discrepancias entre la etiqueta `attributes.timeofday` original y la predicción del modelo para revisar muestras mal etiquetadas.
- Sistemas de alerta en flotas: clasificar frames de cámaras de vehículos para activar avisos de conducción nocturna o al amanecer/atardecer, donde la visibilidad es reducida.
- Etiquetado semiautomático en pipelines de datos: predecir el periodo del día en imágenes nuevas sin anotar y priorizar la revisión humana solo en las clases minoritarias (dawn or dusk, unknown).
- Módulo auxiliar en sistemas de planificación: aportar una señal de contexto de iluminación a bajo coste computacional para ajustar parámetros de seguridad o de exposición de cámara.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la partición `test` de 10.000 imágenes:

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,89% |
| Macro F1 | 82,35% |
| Balanced accuracy | 78,49% |
| Macro precision | 87,72% |
| Macro recall | 78,49% |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 71,16% | 52,96% | 60,72% | 778 |
| daytime | 93,51% | 96,41% | 94,93% | 5.258 |
| night | 97,76% | 98,88% | 98,32% | 3.929 |
| unknown | 88,46% | 65,71% | 75,41% | 35 (pocas) |

Comparativa del model zoo del autor (misma partición `test`, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01% | 83,19% | 79,63% | 87,95% |
| EfficientViT-L1 | 93,98% | 82,68% | 78,45% | 88,75% |
| ConvNeXt-Atto | 93,95% | 80,75% | 76,82% | 86,39% |
| EfficientViT-B2 | 93,92% | 82,53% | 78,88% | 87,49% |
| RepViT-M2.3 (este modelo) | 93,89% | 82,35% | 78,49% | 87,72% |
| YOLO11n | 93,79% | 80,13% | 75,19% | 88,20% |
| EfficientViT-B1 | 93,77% | 82,63% | 78,93% | 88,38% |
| EfficientViT-B3 | 93,77% | 81,04% | 76,29% | 88,43% |
| YOLO11s | 93,73% | 81,22% | 77,49% | 86,42% |
| EfficientViT-B0 | 93,71% | 80,98% | 77,14% | 86,44% |
| YOLO26n | 93,61% | 80,41% | 77,72% | 83,88% |
| MobileNetV4-Conv-Small | 93,57% | 80,22% | 76,22% | 86,06% |
| YOLOv8n | 93,56% | 80,85% | 76,26% | 87,87% |
| MobileNetV4-Conv-Large | 93,46% | 80,21% | 74,88% | 89,57% |
| YOLOv8s | 93,46% | 79,94% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un único lote; en FP16 aproximadamente 45 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100, H100 o T4 son suficientes.
- Cabe en GPU de consumo y en dispositivos embebidos (Jetson Nano, Raspberry Pi con acelerador) dado su tamaño de 22,4 M de parámetros.
- Opciones de despliegue: `timm` + PyTorch, exportación a TorchScript, ONNX Runtime, TensorRT o integración en pipelines de inferencia personalizados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (test) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT-M2.3 (este) | 22,4 M | 93,89% | 82,35% | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M | ~21 M | 94,01% | 83,19% | no disponible en la informacion | Hugging Face (timm) |
| EfficientViT-L1 | no disponible | 93,98% | 82,68% | no disponible en la informacion | Hugging Face (timm) |
| ConvNeXt-Atto | no disponible | 93,95% | 80,75% | no disponible en la informacion | Hugging Face (timm) |

## Limitaciones y advertencias

- El modelo distingue mal la clase `dawn or dusk` (F1 60,72%, recall 52,96%), lo que puede provocar confusiones con daytime o night en condiciones de luz crepuscular.
- La clase `unknown` tiene solo 35 imágenes en test, por lo que sus métricas son poco fiables y el modelo puede no generalizar bien en esa categoría.
- Es un clasificador de visión puro: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Riesgo de sesgo geográfico y de condiciones meteorológicas: BDD100K está capturado principalmente en entornos urbanos de determinadas regiones; el rendimiento puede degradarse en otros dominios.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de clasificaciones erróneas con alta confianza en escenas ambiguas.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del dataset BDD100K original y de las anotaciones derivadas.
- No se documentan cuantizaciones oficiales ni latencias medidas, lo que limita la planificación de despliegues en producción sin una evaluación propia.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-repvit_m2_3
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base: https://huggingface.co/timm/repvit_m2_3.dist_300e_in1k
- Paper RepViT (arXiv:2307.09283): https://arxiv.org/abs/2307.09283
- Paper BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
