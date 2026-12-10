# dronefreak/bdd100k-period-efficientvit_b3

## Resumen

EfficientViT-B3 finetuneado sobre BDD100K Period es un clasificador de imagen que predice el momento del día (daytime, night, dawn or dusk, unknown) a partir de una escena de conducción. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de utilidades para preparar el dataset BDD100K, entrenar modelos sobre él y evaluarlos con métricas homogéneas sobre los mismos splits. El modelo parte del checkpoint preentrenado `timm/efficientvit_b3.r224_in1k`, disponible en la librería timm.

Se trata de una tarea de clasificación de cuatro clases derivada del campo `attributes.timeofday` de BDD100K, no una tarea oficial del benchmark. El modelo tiene 46,1 millones de parámetros, entrada de 224x224 píxeles y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en la franja de modelos ligeros aptos para inferencia en tiempo real sobre hardware modesto.

Su relevancia práctica está en que la clasificación del momento del día es una señal auxiliar útil en pipelines de conducción autónoma (ajuste de exposición, activación de faros, selección de modelos de detección específicos por condición de iluminación). El modelo alcanza un 93,77 % de top-1 en el split de test, aunque con un macro F1 de 81,04 % que refleja un rendimiento notablemente inferior en la clase minoritaria dawn or dusk.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT-B3 (transformer eficiente con atención lineal, familia EfficientViT) |
| Parámetros totales | 46.143.108 (~46,1 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16 según el checkpoint de timm; cuantización INT8 posible vía herramientas externas, no documentada) |
| Idiomas soportados | no disponible (modelo de visión, no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal) y `best.pt` (checkpoint de entrenamiento con pesos EMA) |

## Arquitectura y entrenamiento

El modelo es un EfficientViT-B3, una variante de la familia EfficientViT que sustituye la atención softmax cuadrática por atención lineal con funciones de similitud ReLU, lo que reduce el coste computacional y permite despliegues con latencia baja. El backbone se inicializa desde `timm/efficientvit_b3.r224_in1k`, preentrenado en ImageNet-1k, y se finetunea para una cabeza de clasificación de cuatro clases.

El entrenamiento se realizó sobre el dataset `dronefreak/BDD100K-Period-Classification`, derivado de las anotaciones de tiempo del día de BDD100K, y se evaluó sobre un split de test de 10.000 imágenes. La model card no detalla el número de tokens de entrenamiento (no aplica), la composición exacta del dataset, hiperparámetros, ni si se emplearon técnicas como EMA (aunque el checkpoint `best.pt` incluye pesos EMA) o data augmentation específica. El autor indica que el flujo de entrenamiento y evaluación forma parte de BDD100K-Toolkit, con métricas y splits idénticos entre todos los modelos del model zoo.

## Capacidades

- Clasificación de imagen en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia sobre imágenes RGB individuales redimensionadas a 224x224 con normalización estándar de ImageNet.
- Integración nativa con timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-efficientvit_b3", pretrained=True)`.
- Extracción de características del backbone para tareas auxiliares (detección, segmentación, embeddings) mediante fine-tuning posterior.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión multimodal ni audio.

## Casos de uso

- Clasificación previa en pipelines de conducción autónoma: etiquetar cada frame de una grabación con el momento del día para enrutar el frame al modelo de detección u ocupación de carril entrenado para esa condición de iluminación.
- Ajuste automático de exposición y balance de blancos en cámaras de vehículo: usar la predicción de daytime/night/dawn or dusk para seleccionar presets de procesado de imagen en tiempo real.
- Activación automática de faros y señalización: integrar el clasificador en el sistema de iluminación del vehículo para conmutar entre modo diurno y nocturno según la escena.
- Filtrado y curado de datasets: clasificar grandes volúmenes de imágenes de conducción para construir subconjuntos balanceados por condición de iluminación antes de entrenar modelos mayores.
- Monitorización de flotas y análisis de siniestralidad: etiquetar automáticamente clips de dashcam para estudiar la distribución de condiciones de iluminación en incidentes.
- Preprocesado en sistemas embebidos: al ser un modelo de 46 M de parámetros, puede ejecutarse en GPUs de consumo o aceleradores de borde para clasificar frames a alta frecuencia sin depender de la nube.
- Señal auxiliar en modelos de predicción de trayectorias: aportar el contexto de iluminación como feature adicional a un modelo de planificación.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10.000 imágenes) del dataset BDD100K Period. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,77 % |
| Macro F1 | 81,04 % |
| Balanced accuracy | 76,29 % |
| Macro precision | 88,43 % |
| Macro recall | 76,29 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 71,48 % | 49,61 % | 58,57 % | 778 |
| daytime | 92,92 % | 96,86 % | 94,85 % | 5.258 |
| night | 98,00 % | 98,68 % | 98,34 % | 3.929 |
| unknown | 91,30 % | 60,00 % | 72,41 % | 35 (pocas) |

Comparativa dentro del model zoo del autor (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| **EfficientViT-B3** | **93,77 %** | **81,04 %** | **76,29 %** | **88,43 %** |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientViT-B0 | 93,71 % | 80,98 % | 77,14 % | 86,44 % |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| MobileNetV4-Conv-Large | 93,46 % | 80,21 % | 74,88 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 185 MB para los pesos (46,1 M de parámetros × 4 bytes), más activaciones de una sola imagen de 224x224, que son pequeñas; en la práctica cabe en cualquier GPU con más de 1 GB de memoria.
- VRAM estimada en fp16: aproximadamente 92 MB para los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o RTX 4090. Para despliegue en borde, Jetson Orin, Jetson Nano o iGPU con soporte de PyTorch.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo vía timm, exportación a ONNX Runtime, TensorRT, TorchScript o integración en servicios con FastAPI + PyTorch. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo y la atención lineal de EfficientViT, se espera una latencia de pocos milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Top-1 (BDD100K Period) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EfficientViT-B3 (este) | 46,1 M | imagen 224x224 | 93,77 % | 81,04 % | Apache 2.0 | Hugging Face |
| EfficientViT-B1 | no disponible | imagen 224x224 | 93,77 % | 82,63 % | Apache 2.0 | Hugging Face (mismo autor) |
| TinyViT-21M | no disponible | imagen 224x224 | 94,01 % | 83,19 % | Apache 2.0 | Hugging Face (mismo autor) |
| EfficientViT-L1 | no disponible | imagen 224x224 | 93,98 % | 82,68 % | Apache 2.0 | Hugging Face (mismo autor) |
| YOLO11n | no disponible | imagen variable | 93,79 % | 80,13 % | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

Dentro del model zoo del autor, TinyViT-21M y EfficientViT-L1 superan ligeramente a EfficientViT-B3 tanto en top-1 como en macro F1. EfficientViT-B1, con menos parámetros, obtiene el mismo top-1 y mejor macro F1, lo que sugiere que el salto de tamaño a B3 no aporta ventaja en esta tarea concreta.

## Limitaciones y advertencias

- Rendimiento desequilibrado entre clases: el recall de dawn or dusk es solo del 49,61 %, por lo que el modelo falla en la mitad de los casos de amanecer/atardecer, la clase visualmente más ambigua.
- La clase unknown tiene solo 35 imágenes en test, por lo que sus métricas (F1 72,41 %) no son estadísticamente fiables.
- El macro F1 (81,04 %) está muy por debajo del top-1 (93,77 %), lo que indica que la accuracy global está dominada por las clases mayoritarias (daytime y night).
- Riesgo de sesgo geográfico y de dominio: BDD100K se recopiló en entornos urbanos y de carretera de determinadas regiones; el modelo puede degradarse en escenas con condiciones de iluminación atípicas (niebla, lluvia intensa, túneles, iluminación artificial mixta).
- No es una tarea oficial de BDD100K; el etiquetado se deriva del campo `attributes.timeofday` y sigue la convención de un dataset de Kaggle, lo que puede introducir discrepancias con otras particiones.
- No procesa texto ni tiene capacidades generativas; cualquier uso fuera de clasificación de imagen requiere reentrenamiento de la cabeza.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los resultados no están verificados de forma independiente.
- El checkpoint `best.pt` incluye pesos EMA y metadatos de entrenamiento, pero no se documentan hiperparámetros ni receta de entrenamiento, lo que dificulta la reproducibilidad exacta.
- No se han publicado curvas de calibración ni análisis de incertidumbre; en producción conviene añadir un umbral de confianza y una clase de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientvit_b3
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b3.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
