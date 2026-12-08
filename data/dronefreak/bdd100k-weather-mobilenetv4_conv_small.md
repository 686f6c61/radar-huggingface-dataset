# dronefreak/bdd100k-weather-mobilenetv4_conv_small

## Resumen

El modelo `dronefreak/bdd100k-weather-mobilenetv4_conv_small` es un clasificador de imágenes especializado en la detección de condiciones meteorológicas en escenas de conducción. Se trata de un ajuste fino (fine-tuning) del backbone MobileNetV4-Conv-Small de Google, disponible en la librería `timm`, sobre el conjunto de datos BDD100K Weather Classification. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, un conjunto de herramientas de código abierto para preparar, entrenar y evaluar modelos sobre el dataset BDD100K de conducción autónoma.

El modelo resuelve una tarea de clasificación de 7 clases (clear, partly cloudy, overcast, rainy, snowy, foggy y unknown) derivada del campo de atributos meteorológicos de BDD100K. Es relevante porque ofrece un clasificador extremadamente ligero (2,5 millones de parámetros) con una precisión top-1 del 82,16% en el split de test de 10.000 imágenes, lo que lo hace adecuado para sistemas embebidos y pipelines de percepción en vehículos con recursos computacionales limitados.

La arquitectura es una CNN pura (MobileNetV4 en su variante convolucional), no un transformer, y el modelo se distribuye con licencia Apache 2.0. Su principal valor reside en el equilibrio entre tamaño reducido, velocidad de inferencia y rendimiento aceptable para una tarea auxiliar de percepción, aunque con limitaciones notables en clases minoritarias como foggy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Small (CNN convolucional, familia MobileNetV4) |
| Parametros totales | 2.527.079 (aprox. 2,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen fija 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | No aplica (modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); best.pt disponible vía `hf_hub_download` |

## Arquitectura y entrenamiento

El modelo se basa en MobileNetV4-Conv-Small, una red neuronal convolucional diseñada por Google Research para eficiencia en dispositivos móviles. La variante "Conv" emplea únicamente capas convolucionales (sin atención), con bloques de convolución separable en profundidad y un diseño optimizado para latencia en hardware móvil. El checkpoint base es `timm/mobilenetv4_conv_small.e2400_r224_in1k`, preentrenado en ImageNet-1k con resolución de 224x224 y 2400 épocas de entrenamiento.

El ajuste fino se realizó sobre el dataset BDD100K Weather Classification, derivado de las anotaciones de atributos meteorológicos de BDD100K. El conjunto de test consta de 10.000 imágenes. No se dispone de información detallada sobre el número exacto de imágenes de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento de datos o balanceo de clases. El modelo se entrenó y evaluó dentro del toolkit BDD100K-Toolkit, que garantiza métricas consistentes sobre los mismos splits. No se menciona el uso de RLHF ni de técnicas de alineación, algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Diseñado específicamente para escenas de conducción (imágenes de dashcam y tráfico urbano).
- Inferencia extremadamente rápida gracias a su reducido tamaño (2,5 M de parámetros) y arquitectura convolucional.
- Integración sencilla con `timm` y `torchvision` para preprocesamiento estándar (resize, normalización con media y desviación típica de ImageNet).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- Capacidad de clasificación con probabilidades por clase (softmax), útil para umbrales de confianza y detección de casos ambiguos.

## Casos de uso

- **Percepción auxiliar en vehículos autónomos**: el modelo puede clasificar la condición meteorológica en tiempo real a partir de la cámara frontal, permitiendo al sistema de conducción ajustar parámetros de otros módulos (por ejemplo, detección de carril o frenado) según si llueve, nieva o hay niebla. Su tamaño de 2,5 M lo hace viable en unidades de control embebidas.

- **Sistemas de alerta meteorológica para flotas**: integrado en el pipeline de telemetría de una flota de vehículos, el clasificador puede etiquetar automáticamente las imágenes capturadas y generar alertas cuando se detecten condiciones adversas (rainy, snowy, foggy) para recomendar rutas alternativas o reducir velocidades.

- **Etiquetado automático de datasets de conducción**: el modelo puede preetiquetar grandes volúmenes de imágenes de dashcam con la condición meteorológica, acelerando la anotación manual y reduciendo costes en la construcción de datasets para entrenar modelos más grandes.

- **Monitorización de condiciones de carretera en infraestructuras**: instalado en cámaras de tráfico fijas, el clasificador puede alimentar paneles de control urbanos con el estado meteorológico en tiempo real, ayudando a la gestión de incidencias y al mantenimiento preventivo.

- **Preprocesamiento selectivo en pipelines de visión**: en un sistema de visión por computador para vehículos, el modelo puede actuar como filtro previo para decidir qué imágenes requieren procesamiento más costoso (por ejemplo, activar un modelo de detección de objetos más pesado solo en condiciones de baja visibilidad).

- **Investigación y docencia en visión por computador**: por su ligereza y licencia permisiva, es un candidato ideal para experimentos académicos sobre clasificación de escenas, ajuste fino con recursos limitados y comparación de arquitecturas eficientes en el benchmark BDD100K.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 82,16% |
| Top-5 accuracy | 99,79% |
| Macro F1 | 66,51% |
| Balanced accuracy | 64,37% |
| Macro precision | 80,44% |
| Macro recall | 64,37% |

Rendimiento por clase:

| Clase | Precisión | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 89,98% | 92,37% | 91,16% | 5346 |
| foggy | 100,00% | 7,69% | 14,29% | 13 (pocas) |
| overcast | 66,02% | 68,52% | 67,25% | 1239 |
| partly cloudy | 66,95% | 64,50% | 65,70% | 738 |
| rainy | 86,26% | 67,21% | 75,55% | 738 |
| snowy | 82,99% | 72,95% | 77,65% | 769 |
| unknown | 70,86% | 77,36% | 73,97% | 1157 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: menos de 1 GB en FP32 (2,5 M de parámetros, aproximadamente 10 MB de pesos). Cabe holgadamente en cualquier GPU consumer, e incluso en CPU con latencia aceptable.
- **GPU recomendadas**: cualquier GPU moderna, incluidas NVIDIA GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100 o H100. No requiere hardware de gama alta.
- **Compatibilidad con GPU consumer**: sí, en todas las GPU consumer actuales e incluso en dispositivos embebidos (Jetson Nano, Raspberry Pi con aceleración).
- **Opciones de despliegue**: `timm` + PyTorch (nativo), exportación a ONNX, TensorRT, TorchScript, o integración en pipelines de inferencia con `torchvision`. No se proporcionan pesos GGUF ni cuantizaciones específicas.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera una latencia inferior a 10 ms por imagen en GPU moderna y throughput de miles de imágenes por segundo en lotes, aunque no hay datos oficiales.

## Comparativa con modelos similares

El autor proporciona un "Model Zoo" con otros modelos evaluados en el mismo split de test. Se seleccionan los más relevantes para comparar:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision | Parámetros (aprox.) |
|---|---|---|---|---|---|
| TinyViT-21M | 83,90% | 68,65% | 67,15% | 74,81% | 21 M |
| EfficientViT-B3 | 83,51% | 68,17% | 66,34% | 81,75% | no disponible |
| EfficientViT-B2 | 83,46% | 66,07% | 65,04% | 67,54% | no disponible |
| EfficientFormerV2-L | 83,27% | 65,93% | 65,03% | 67,12% | no disponible |
| RepViT-M1.5 | 83,19% | 67,78% | 65,71% | 81,56% | no disponible |
| **MobileNetV4-Conv-Small (este modelo)** | **82,16%** | **66,51%** | **64,37%** | **80,44%** | **2,5 M** |
| ConvNeXt-Atto | 83,00% | 67,44% | 65,25% | 81,38% | no disponible |

El modelo se sitúa en la parte media-baja de la tabla en precisión top-1, pero destaca por su tamaño extremadamente reducido (2,5 M de parámetros), muy inferior al de TinyViT-21M (21 M) y probablemente al de la mayoría de alternativas. Su macro precisión (80,44%) es competitiva, aunque su macro F1 y balanced accuracy son ligeramente inferiores a las de los mejores modelos del zoo. La licencia Apache 2.0 es común en todos los modelos del ecosistema `timm`, lo que facilita su uso comercial.

## Limitaciones y advertencias

- **Clase foggy prácticamente no detectada**: con solo 13 imágenes de test y un recall del 7,69%, el modelo es incapaz de reconocer la niebla de forma fiable. No debe usarse para sistemas de seguridad que dependan de la detección de niebla.
- **Desbalanceo de clases**: la clase clear domina el dataset (5346 de 10.000 imágenes), lo que sesga al modelo hacia condiciones despejadas y penaliza el rendimiento en clases minoritarias.
- **Riesgo de alucinación en clasificación**: como todo clasificador, puede asignar una clase con alta confianza a imágenes ambiguas o fuera de distribución (por ejemplo, imágenes nocturnas o de interiores), sin mecanismo de abstención explícito.
- **Limitaciones de contexto visual**: entrenado con imágenes de 224x224, puede perder detalles relevantes en escenas con condiciones meteorológicas sutiles o de baja resolución.
- **Licencia Apache 2.0**: permite uso comercial, modificación y redistribución, pero requiere mantener el aviso de licencia y no ofrece garantías. Es responsabilidad del usuario verificar el cumplimiento en su jurisdicción.
- **Sin verificación independiente**: las métricas son declaradas por el autor y no han sido replicadas por terceros. El model-index marca las métricas como no verificadas.
- **Sesgo geográfico y de dominio**: el dataset BDD100K proviene de grabaciones en varias ciudades (principalmente en Estados Unidos), por lo que el rendimiento puede degradarse en otros entornos geográficos o tipos de cámara.
- **No apto para producción crítica sin validación**: para sistemas de conducción autónoma de nivel 3 o superior, este modelo debe considerarse únicamente como un componente auxiliar y validarse exhaustivamente en el dominio de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-mobilenetv4_conv_small
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Paper de MobileNetV4 (arXiv:2404.10518): https://arxiv.org/abs/2404.10518
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
