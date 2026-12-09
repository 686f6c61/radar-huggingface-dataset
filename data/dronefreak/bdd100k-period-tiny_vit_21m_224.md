# dronefreak/bdd100k-period-tiny_vit_21m_224

## Resumen

El modelo `dronefreak/bdd100k-period-tiny_vit_21m_224` es un clasificador de imágenes basado en TinyViT-21M, afinado para la tarea de clasificación del momento del día (time-of-day) a partir de imágenes de escenas de conducción del dataset BDD100K. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, una herramienta para preparar, entrenar y evaluar modelos sobre BDD100K con métricas y particiones consistentes. Clasifica cada imagen en cuatro categorías: daytime, night, dawn or dusk y unknown, derivadas del campo `attributes.timeofday` de BDD100K.

La relevancia práctica del modelo está en su tamaño reducido: 20,6 millones de parámetros, lo que lo hace apto para inferencia en tiempo real sobre hardware modesto dentro de pipelines de conducción autónoma o análisis de vídeo. La tarea es no oficial (sigue el dataset de Kaggle del mismo nombre) y el modelo se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

Arquitectónicamente es un transformer jerárquico TinyViT preentrenado en ImageNet-22k (dist_in22k) y afinado sobre la partición de entrenamiento de BDD100K Period. El autor reporta un 94,01% de top-1 accuracy y un macro F1 de 83,19% en el split de test de 10.000 imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyViT (transformer jerárquico con atención por ventanas), variante 21M a 224x224 |
| Parámetros totales | 20.642.212 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada 224x224 px) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; admite cuantización estándar de PyTorch/timm, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de visión; etiquetas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB); también `best.pt` con pesos EMA y metadatos de entrenamiento |

## Arquitectura y entrenamiento

TinyViT es un transformer de visión jerárquico que combina atención por ventanas con bloques convolucionales en las etapas iniciales, diseñado para reducir el coste computacional manteniendo una capacidad representacional alta. El checkpoint base `timm/tiny_vit_21m_224.dist_in22k` fue preentrenado con destilación en ImageNet-22k; sobre él se realizó un fine-tuning supervisado para la clasificación de cuatro clases del momento del día.

El entrenamiento se llevó a cabo con el toolkit BDD100K-Toolkit, que unifica la preparación del dataset, el entrenamiento y la evaluación con las mismas métricas y particiones. El autor conserva el checkpoint `best.pt` con pesos EMA y metadatos de entrenamiento. No se especifican en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de aumento de datos más allá del pipeline estándar de timm.

## Capacidades

- Clasificación de imágenes de escenas de conducción en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia rápida gracias a su tamaño reducido (20,6 M de parámetros) y entrada de 224x224.
- Integración directa con `timm` mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-tiny_vit_21m_224", pretrained=True)`.
- Configuración de preprocesado (tamaño de entrada, media, desviación típica y nombres de etiquetas) incluida en `config.json`.
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades multilingües: es un clasificador de imagen cerrado.
- No dispone de modo thinking ni de razonamiento multi-paso.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo puede clasificar grandes volúmenes de imágenes de BDD100K u otros datasets de tráfico por momento del día, reduciendo el trabajo manual de anotación.
- Preprocesado en pipelines de percepción: usar la predicción de daytime/night/dawn or dusk para seleccionar o ajustar módulos posteriores (detección de objetos, segmentación) que rindan de forma distinta según la iluminación.
- Análisis de vídeo de dashcam: clasificar fotogramas o clips para resúmenes, búsqueda o indexación por condición lumínica.
- Control de calidad de datasets: detectar imágenes mal etiquetadas o con atributos de tiempo inconsistentes comparando la predicción con la etiqueta original.
- Monitorización de flotas o sistemas ADAS: inferir la condición de iluminación en tiempo real para activar avisos o modos de conducción específicos.
- Investigación en visión para conducción autónoma: servir como baseline ligero en experimentos de clasificación de escenas, con métricas reproducibles sobre el split de test del toolkit.
- Despliegue en dispositivos de borde: su tamaño permite ejecución en GPUs de gama baja o incluso CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10.000 imágenes) del dataset BDD100K Period (Time-of-Day) Classification. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 94,01% |
| Macro F1 | 83,19% |
| Balanced accuracy | 79,63% |
| Macro precision | 87,95% |
| Macro recall | 79,63% |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 71,24% | 54,76% | 61,92% | 778 |
| daytime | 93,56% | 96,44% | 94,98% | 5258 |
| night | 98,10% | 98,75% | 98,43% | 3929 |
| unknown | 88,89% | 68,57% | 77,42% | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequeños; en la práctica el modelo ocupa unos 80 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU para inferencia por lotes.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde con poca memoria.
- Opciones de despliegue: PyTorch + timm (recomendado por el autor), exportación a ONNX o TorchScript para producción, y cuantización estándar de PyTorch. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El autor publica un model zoo con todos los runs evaluados sobre el mismo split de test. Los modelos comparables más cercanos en rendimiento son:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M (este modelo) | 94,01% | 83,19% | 79,63% | 87,95% |
| EfficientViT-L1 | 93,98% | 82,68% | 78,45% | 88,75% |
| EfficientViT-B2 | 93,92% | 82,53% | 78,88% | 87,49% |
| ConvNeXt-Atto | 93,95% | 80,75% | 76,82% | 86,39% |
| RepViT-M2.3 | 93,89% | 82,35% | 78,49% | 87,72% |
| YOLO11n | 93,79% | 80,13% | 75,19% | 88,20% |

TinyViT-21M lidera el model zoo en top-1 accuracy y macro F1, con una diferencia pequeña respecto a EfficientViT-L1 y EfficientViT-B2. No se dispone de comparación con modelos de mayor tamaño ni con otros clasificadores de momento del día fuera de este zoo.

## Limitaciones y advertencias

- La clase "dawn or dusk" es la más débil: recall del 54,76% y F1 del 61,92%, con confusión probable con daytime o night en condiciones de iluminación ambigua.
- La clase "unknown" tiene solo 35 imágenes de test, por lo que sus métricas son poco fiables estadísticamente.
- El modelo está entrenado exclusivamente con imágenes de BDD100K (escenas de conducción en entornos urbanos y de carretera); su generalización a otros dominios (interiores, imágenes aéreas, otras cámaras) no está validada.
- Riesgo de sesgo geográfico y de condiciones meteorológicas: BDD100K se recoge principalmente en EE. UU., por lo que el rendimiento puede degradarse en otras regiones o condiciones de iluminación atípicas.
- No es un modelo generativo: no alucina texto, pero puede asignar etiquetas erróneas con alta confianza en imágenes fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; las métricas no están verificadas de forma independiente.
- La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre; no debe confundirse con una tarea oficial de BDD100K.
- El modelo no procesa texto ni audio; cualquier uso fuera de clasificación de imagen requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-tiny_vit_21m_224
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base TinyViT-21M: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k
- Paper de TinyViT: https://arxiv.org/abs/2207.10666
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Demo (vídeo): https://huggingface.co/dronefreak/bdd100k-period-tiny_vit_21m_224/resolve/main/assets/demo_banner.mp4
