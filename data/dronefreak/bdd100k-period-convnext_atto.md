# dronefreak/bdd100k-period-convnext_atto

## Resumen

El modelo `dronefreak/bdd100k-period-convnext_atto` es un clasificador de imágenes basado en ConvNeXt-Atto, afinado por el usuario dronefreak para la tarea de clasificación del momento del día (time-of-day) en escenas de conducción del dataset BDD100K. Distingue cuatro clases: daytime, night, dawn or dusk y unknown. Con apenas 3,4 millones de parámetros, es un modelo extremadamente ligero pensado para integrarse en pipelines de visión por computador en vehículos autónomos o sistemas de asistencia a la conducción.

Se trata de un fine-tuning del checkpoint preentrenado `timm/convnext_atto.d2_in1k`, parte de la familia ConvNeXt en su variante más pequeña ("atto"). El modelo se ha entrenado y evaluado dentro del proyecto BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre.

Su relevancia radica en el equilibrio entre tamaño mínimo (apto para despliegue en dispositivos embebidos) y rendimiento competitivo: alcanza un 93,95 % de top-1 accuracy en el split de test de 10 000 imágenes, con un macro F1 del 80,75 %. Es un ejemplo de cómo un modelo de 3,4 M de parámetros puede resolver una tarea auxiliar de percepción con precisión suficiente para producción en entornos de automoción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Atto (CNN pura, familia ConvNeXt) |
| Parámetros totales | 3.375.804 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo en timm); `best.pt` disponible para descarga |

## Arquitectura y entrenamiento

ConvNeXt-Atto es una red convolucional pura de la familia ConvNeXt, diseñada con bloques residuales y capas de convolución depthwise de gran kernel, siguiendo las innovaciones de arquitectura introducidas en el paper ConvNeXt (arXiv:2201.03545). La variante "atto" es la más pequeña de la familia, con 3,4 M de parámetros, lo que la hace adecuada para inferencia en tiempo real en hardware limitado. El modelo parte del checkpoint preentrenado en ImageNet-1k (`timm/convnext_atto.d2_in1k`) y se afina sobre el dataset de clasificación de periodo de BDD100K.

El entrenamiento se realizó dentro del BDD100K-Toolkit, que documenta el pipeline completo de preparación de datos, entrenamiento y evaluación con métricas consistentes. La model card menciona que el checkpoint original (`best.pt`) conserva pesos EMA y metadatos de entrenamiento. No se especifican en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de aumento de datos o regularización más allá de las estándar de timm. La tarea se deriva del campo `attributes.timeofday` de BDD100K y sigue la partición del dataset de Kaggle del mismo nombre.

## Capacidades

- Clasificación de imágenes en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia sobre imágenes RGB individuales de escenas de conducción.
- Integración nativa con la librería `timm` mediante `timm.create_model("hf-hub:...")`.
- Configuración de preprocesado (tamaño de entrada, media y desviación típica) y nombres de etiquetas accesibles desde `pretrained_cfg` (cargados desde `config.json`).
- Modelo extremadamente ligero (3,4 M de parámetros), apto para despliegue en dispositivos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking ni capacidades de visión generativa; solo clasificación.

## Casos de uso

- **Preprocesado en pipelines de conducción autónoma**: el modelo clasifica el momento del día de cada fotograma para que módulos posteriores (detección de objetos, segmentación) ajusten sus umbrales o parámetros según las condiciones de iluminación. Su tamaño de 3,4 M permite ejecutarlo en paralelo con el resto del pipeline sin cuello de botella.
- **Filtrado y curación de datasets**: al procesar grandes volúmenes de imágenes de BDD100K o de cámaras de flota, el modelo permite etiquetar automáticamente el momento del día y equilibrar la distribución de clases en conjuntos de entrenamiento.
- **Sistemas de asistencia a la conducción (ADAS) en vehículos embebidos**: con 3,4 M de parámetros, cabe en SoCs de automoción y puede ejecutarse en tiempo real para conmutar entre modos de visión nocturna y diurna en sistemas de cámara.
- **Monitorización de flotas y análisis de vídeo**: clasificación automática de clips de vídeo de cámaras de vehículos para indexar por franja horaria y facilitar búsquedas o auditorías posteriores.
- **Control de calidad de datos de sensores**: detectar imágenes mal etiquetadas o con condiciones de iluminación atípicas (por ejemplo, "unknown") para revisión manual antes de entrenar modelos mayores.
- **Prototipado rápido en investigación**: al ser un modelo timm con API estándar, sirve como baseline ligero para experimentos de clasificación de escenas de conducción y para comparar con arquitecturas como EfficientViT o YOLO en la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, evaluados sobre el split `test` (10 000 imágenes). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,95 % |
| Macro F1 | 80,75 % |
| Balanced accuracy | 76,82 % |
| Macro precision | 86,39 % |
| Macro recall | 76,82 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 70,63 % | 55,01 % | 61,85 % | 778 |
| daytime | 93,75 % | 96,35 % | 95,03 % | 5258 |
| night | 97,86 % | 98,78 % | 98,32 % | 3929 |
| unknown | 83,33 % | 57,14 % | 67,80 % | 35 (pocas) |

Comparativa con otros modelos del model zoo del autor (mismo split de test, ordenados por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| **ConvNeXt-Atto** | **93,95 %** | **80,75 %** | **76,82 %** | **86,39 %** |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| EfficientViT-B3 | 93,77 % | 81,04 % | 76,29 % | 88,43 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientViT-B0 | 93,71 % | 80,98 % | 77,14 % | 86,44 % |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| MobileNetV4-Conv-Large | 93,46 % | 80,21 % | 74,88 % | 89,57 % |

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un modelo de 3,4 M de parámetros, la inferencia requiere menos de 1 GB de VRAM en cualquier precisión estándar (FP32 incluido). Con cuantización INT8 o FP16, el consumo es mínimo.
- **GPU recomendadas**: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4, e incluso en GPUs integradas o aceleradores de borde (Jetson Nano, Coral, NPUs de automoción).
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo, incluidas las de gama baja y las integradas.
- **Opciones de despliegue**: `timm` con PyTorch (nativo), exportación a ONNX, TorchScript o TensorRT para producción; también es posible convertirlo a formatos de borde (TFLite, CoreML) mediante herramientas estándar.
- **Latencia y throughput**: no se han publicado datos específicos de latencia o throughput en la información disponible. Por su tamaño, se espera latencia de milisegundos en GPU y de pocos milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo evaluadas en el mismo split de test:

| Modelo | Parámetros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Atto (este) | 3,4 M | 93,95 % | 80,75 % | Apache-2.0 | Hugging Face (timm) |
| TinyViT-21M | ~21 M | 94,01 % | 83,19 % | no disponible en la información | Hugging Face (timm) |
| EfficientViT-L1 | no disponible | 93,98 % | 82,68 % | no disponible en la información | Hugging Face (timm) |
| YOLO11n | no disponible | 93,79 % | 80,13 % | no disponible en la información | Ultralytics / Hugging Face |

TinyViT-21M y EfficientViT-L1 superan ligeramente a ConvNeXt-Atto en top-1 y macro F1, pero con un coste computacional mayor. ConvNeXt-Atto ofrece el mejor equilibrio entre tamaño mínimo y rendimiento en esta tarea concreta, siendo la opción más ligera de la comparativa.

## Limitaciones y advertencias

- **Clase minoritaria "dawn or dusk"**: el recall es solo del 55,01 % y el F1 del 61,85 %, lo que indica dificultades para distinguir amanecer/atardecer de otras clases. En producción, esto puede provocar confusiones en condiciones de iluminación límite.
- **Clase "unknown"**: con solo 35 imágenes de test, las métricas para esta clase (F1 67,80 %) son poco fiables estadísticamente.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en escenas ambiguas (túneles, iluminación artificial, imágenes nocturnas con faros).
- **Sesgos del dataset**: BDD100K está sesgado hacia escenas de conducción en Estados Unidos y otras regiones concretas; el rendimiento puede degradarse en condiciones de iluminación o geografía no representadas.
- **Licencia Apache-2.0**: permite uso comercial, pero el dataset BDD100K tiene sus propias condiciones de uso que deben respetarse al reentrenar o redistribuir.
- **Tarea no oficial**: la clasificación de periodo sigue el dataset de Kaggle del mismo nombre, no una tarea oficial de BDD100K; la comparabilidad con otros trabajos puede ser limitada.
- **Métricas no verificadas**: los resultados del model-index están marcados como `verified: false`; no han sido validados de forma independiente.
- **Sin soporte de texto ni multilingüe**: es exclusivamente un clasificador de imágenes; no debe usarse para tareas de generación o razonamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dronefreak/bdd100k-period-convnext_atto)
- [Repositorio BDD100K-Toolkit](https://github.com/dronefreak/bdd100k-toolkit)
- [Dataset BDD100K-Period-Classification](https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification)
- [Modelo base timm/convnext_atto.d2_in1k](https://huggingface.co/timm/convnext_atto.d2_in1k)
- [Paper ConvNeXt (arXiv:2201.03545)](https://arxiv.org/abs/2201.03545)
- [Paper BDD100K (arXiv:1805.04687)](https://arxiv.org/abs/1805.04687)
- [Checkpoint original best.pt](https://huggingface.co/dronefreak/bdd100k-period-convnext_atto/resolve/main/best.pt)
