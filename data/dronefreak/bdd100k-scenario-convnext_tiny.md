# dronefreak/bdd100k-scenario-convnext_tiny

## Resumen

El modelo `dronefreak/bdd100k-scenario-convnext_tiny` es un clasificador de imágenes basado en ConvNeXt-Tiny, afinado por el usuario dronefreak para la tarea de clasificación de escenarios de conducción en siete clases (ciudad, autopista, zona residencial, aparcamiento, gasolinera, túnel y desconocido). Se trata de un fine-tuning del checkpoint `timm/convnext_tiny.in12k_ft_in1k`, publicado en Hugging Face bajo licencia Apache 2.0 y con un total de 27.825.511 parámetros.

La tarea es no oficial: deriva del campo `attributes.scene` de cada imagen del dataset BDD100K y sigue la estructura del dataset de Kaggle del mismo nombre. El modelo forma parte del ecosistema BDD100K-Toolkit, una herramienta que permite preparar el dataset, entrenar modelos y evaluarlos con las mismas métricas y particiones, lo que facilita la reproducibilidad de los resultados.

Con 32 descargas y 0 likes en el momento de la consulta, es un modelo de nicho orientado a investigación en visión por computador para conducción autónoma, no un modelo de propósito general. Su relevancia radica en ofrecer una línea base ligera (27,8 M de parámetros) para clasificación de escenarios viales, con métricas detalladas por clase y comparativas con otros modelos del zoo del toolkit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (red convolucional pura, familia ConvNeXt) |
| Parámetros totales | 27.825.511 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo con `best.pt` adicional en PyTorch) |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red neuronal convolucional pura que moderniza el diseño de ResNet incorporando elementos propios de los transformers (convoluciones depthwise de 7x7, normalización LayerNorm, activación GELU y estructura de bloques invertidos). El modelo base `timm/convnext_tiny.in12k_ft_in1k` fue preentrenado en ImageNet-12k y afinado en ImageNet-1k, y posteriormente el autor lo afinó sobre el dataset BDD100K Scenario Classification para la tarea de siete clases.

El entrenamiento se realizó como parte del toolkit BDD100K-Toolkit, que garantiza que la preparación de datos, el entrenamiento y la evaluación emplean las mismas particiones y métricas. El autor conserva el checkpoint original `best.pt` con pesos EMA y metadatos de entrenamiento. No se especifican en la información disponible el número de tokens (no aplica), la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de aumento de datos más allá de las estándar de la librería `timm`. La evaluación se realizó sobre la partición `test` de 10.000 imágenes.

## Capacidades

- Clasificación de imágenes en siete escenarios de conducción: ciudad, autopista, zona residencial, aparcamiento, gasolinera, túnel y desconocido.
- Inferencia directa mediante `timm.create_model` con el hub de Hugging Face, incluyendo configuración de preprocesado (tamaño de entrada, media y desviación típica) y nombres de etiquetas desde `config.json`.
- Integración con PyTorch y torchvision para pipelines de visión por computador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de imágenes).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión generativa ni audio.

## Casos de uso

- Etiquetado automático de escenarios viales en datasets de conducción: el modelo puede clasificar imágenes de BDD100K o de cámaras de vehículos en las siete categorías, facilitando la anotación previa de grandes volúmenes de datos con una precisión top-1 del 76,69 %.
- Filtrado y organización de datasets por escenario: útil para separar imágenes de autopista, ciudad o zona residencial antes de entrenar modelos de detección de objetos o segmentación, aprovechando la alta precisión en ciudad (81,82 % F1) y autopista (74,29 % F1).
- Sistemas de asistencia a la conducción de bajo coste: al tener solo 27,8 M de parámetros, puede desplegarse en dispositivos embebidos o GPUs de gama baja para clasificar el entorno y activar modos de conducción específicos.
- Análisis de vídeo para flotas de vehículos: clasificación por fotograma de clips de cámara para generar informes de distribución de escenarios recorridos, con la ventaja de que el modelo es ligero y rápido.
- Línea base para investigación en clasificación de escenas: el toolkit BDD100K-Toolkit permite reproducir el entrenamiento y comparar con otros modelos del zoo (EfficientViT, YOLO, MobileNetV4, etc.) bajo las mismas condiciones.
- Detección de túneles y gasolineras en sistemas de navegación: aunque las clases minoritarias tienen bajo rendimiento (F1 de 28,57 % en gasolineras y 72,13 % en túneles), el modelo puede servir como primer filtro en pipelines que requieran identificar estos escenarios con revisión posterior.
- Preentrenamiento para tareas relacionadas: los pesos afinados pueden servir como inicialización para tareas de clasificación de escenas más específicas o para fine-tuning con datasets propios de conducción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados) sobre la partición `test` de 10.000 imágenes del dataset BDD100K Scenario Classification:

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 76,69 % |
| Top-5 accuracy | 99,93 % |
| Macro F1 | 56,88 % |
| Balanced accuracy | 59,82 % |
| Macro precision | 54,60 % |
| Macro recall | 59,82 % |

Rendimiento por clase:

| Clase | Precisión | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| city street | 85,73 % | 78,26 % | 81,82 % | 6112 |
| gas stations | 28,57 % | 28,57 % | 28,57 % | 7 (pocas) |
| highway | 71,95 % | 76,79 % | 74,29 % | 2499 |
| parking lot | 53,85 % | 57,14 % | 55,45 % | 49 (pocas) |
| residential | 56,41 % | 71,99 % | 63,25 % | 1253 |
| tunnel | 64,71 % | 81,48 % | 72,13 % | 27 (pocas) |
| unknown | 20,97 % | 24,53 % | 22,61 % | 53 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 110 MB en FP32 (27,8 M de parámetros × 4 bytes), más el espacio para activaciones y el lote de imágenes; en la práctica, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en NVIDIA GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100, etc.
- Cabe en GPUs de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia individual (aunque más lenta).
- Opciones de despliegue: PyTorch nativo con `timm`, exportación a ONNX, TorchScript, o integración en pipelines de torchvision. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido, se espera una latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparativa con otros modelos del zoo del BDD100K-Toolkit, evaluados en la misma partición `test` (datos de la model card):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| EfficientViT-B3 | 79,32 % | 57,70 % | 53,59 % | 71,54 % |
| YOLO11n | 78,58 % | 49,47 % | 46,05 % | 60,98 % |
| MobileNetV4-Conv-Small | 78,20 % | 52,89 % | 48,69 % | 61,41 % |
| TinyViT-21M | 77,99 % | 62,52 % | 66,21 % | 59,66 % |
| ConvNeXt-Atto | 77,44 % | 61,06 % | 60,34 % | 67,92 % |
| ResNet-18 | 77,14 % | 47,29 % | 44,83 % | 54,25 % |
| **ConvNeXt-Tiny (este modelo)** | **76,69 %** | **56,88 %** | **59,82 %** | **54,60 %** |

El modelo se sitúa en la parte media-baja en top-1 accuracy, pero destaca en macro F1 frente a ResNet-18 y YOLO11, aunque queda por debajo de TinyViT-21M y ConvNeXt-Atto en macro F1 y balanced accuracy. La comparativa con modelos de propósito general (ResNet-50, ViT-Base) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para siete clases de escenarios viales; no es un modelo de propósito general y no debe usarse para otras tareas de clasificación sin fine-tuning.
- Rendimiento muy bajo en clases minoritarias: gasolineras (F1 28,57 % con solo 7 imágenes de test), desconocido (F1 22,61 %) y aparcamiento (F1 55,45 % con 49 imágenes), lo que refleja un fuerte desbalanceo de clases y limita su uso en producción para esas categorías.
- Riesgo de sesgo hacia las clases mayoritarias (ciudad y autopista), que dominan el dataset; las predicciones en escenarios poco representados pueden ser poco fiables.
- No se han publicado análisis de sesgos demográficos, geográficos o de condiciones meteorológicas; el dataset BDD100K tiene una distribución geográfica concreta que puede no representar otras regiones.
- La licencia Apache 2.0 permite uso comercial, pero el dataset BDD100K subyacente tiene sus propias condiciones de uso que deben verificarse por separado.
- El modelo no procesa texto ni lenguaje, por lo que no aplican consideraciones de alucinación lingüística, pero sí puede producir clasificaciones erróneas en imágenes ambiguas o con condiciones de iluminación adversas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- No se especifican los detalles del preprocesado más allá de lo que indica `config.json`; es recomendable usar la configuración de `timm` para garantizar la coherencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-scenario-convnext_tiny
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Scenario Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Scenario-Classification
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
