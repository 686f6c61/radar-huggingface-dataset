# dronefreak/bdd100k-period-efficientvit_b2

## Resumen

EfficientViT-B2 finetuneado sobre BDD100K Period es un clasificador de imágenes especializado en determinar el momento del día (daytime, night, dawn or dusk, unknown) a partir de escenas de conducción del dataset BDD100K. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, una herramienta que cubre la preparación del dataset, el entrenamiento y la evaluación con métricas consistentes sobre splits idénticos. El modelo parte del checkpoint EfficientViT-B2 preentrenado en ImageNet-1k de la librería timm y se ajusta fino para una tarea de cuatro clases derivada del campo `attributes.timeofday` de BDD100K.

La relevancia práctica está en su tamaño: 21,8 millones de parámetros y un repositorio de 0,2 GB, lo que lo hace viable para inferencia en tiempo real en hardware modesto, incluidos dispositivos embebidos o GPUs de consumo. La tarea de clasificación del momento del día es un componente habitual en pipelines de conducción autónoma, donde sirve para conmutar entre modos de percepción, ajustar parámetros de exposición o activar subsistemas específicos para condiciones nocturnas.

El modelo se publica bajo licencia Apache 2.0 y se integra directamente con timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-efficientvit_b2", pretrained=True)`. El autor declara métricas de 93,92 % de top-1 accuracy y 82,53 % de macro F1 sobre el split de test de 10.000 imágenes, aunque estas cifras no están verificadas de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT-B2 (vision transformer híbrido con atención eficiente) |
| Parámetros totales | 21.806.500 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 px) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal) y `best.pt` (checkpoint PyTorch con pesos EMA) |

## Arquitectura y entrenamiento

EfficientViT es una familia de vision transformers diseñada para eficiencia computacional, con atención lineal por bloques y una estructura que reduce el coste cuadrático de la atención estándar. La variante B2 parte del checkpoint `timm/efficientvit_b2.r224_in1k`, preentrenado en ImageNet-1k con resolución de 224x224 píxeles, y se ajusta fino sobre el dataset BDD100K-Period-Classification.

El dataset de ajuste se deriva de BDD100K, un corpus de imágenes de conducción capturadas en condiciones reales. La tarea consiste en clasificar cada imagen en una de cuatro categorías (daytime, night, dawn or dusk, unknown) a partir del atributo `attributes.timeofday`. El split de test contiene 10.000 imágenes con una distribución muy desbalanceada: 5.258 de día, 3.929 de noche, 778 de amanecer/atardecer y solo 35 marcadas como unknown. El autor no documenta en la información disponible el número de épocas, la estrategia de aumento de datos, la función de pérdida ni si se aplicaron técnicas de reequilibrado de clases, aunque el uso de pesos EMA en el checkpoint sugiere un entrenamiento con media móvil exponencial.

## Capacidades

- Clasificación de imágenes de escenas de conducción en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia directa mediante timm con una única llamada a `create_model` y preprocesado estándar (resize a 224x224, normalización con media y desviación típica de ImageNet).
- Exposición de `label_names` y de la configuración de preprocesado a través de `pretrained_cfg`, lo que facilita la integración sin definir manualmente el mapeo de etiquetas.
- Compatible con el ecosistema PyTorch y con exportación a otros formatos mediante herramientas estándar (no documentada explícitamente).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Conmutación de modos de percepción en conducción autónoma: el clasificador determina si la escena es nocturna o diurna y el sistema puede activar detectores especializados para baja luminosidad, ajustar umbrales de confianza o priorizar faros y señales reflectantes.
- Preprocesado de datasets de visión: al etiquetar automáticamente grandes volúmenes de imágenes de dashcam por momento del día, se pueden construir subconjuntos estratificados para entrenar o evaluar otros modelos con cobertura equilibrada de condiciones.
- Control de exposición en cámaras de vigilancia o tráfico: el modelo permite ajustar parámetros de captura (ISO, tiempo de exposición) en función de la clase predicha, con latencia baja gracias a sus 21,8 M de parámetros.
- Filtrado y curación de datos para robótica móvil: en la ingesta de datos de flotas, el clasificador descarta o etiqueta imágenes según la condición lumínica, lo que simplifica la selección de muestras para anotación manual.
- Análisis de flotas y logística: agregación de la distribución horaria de las imágenes capturadas por vehículos para informes operativos o para detectar turnos con mayor proporción de conducción nocturna.
- Componente de un pipeline de seguridad en ADAS: la señal de momento del día puede alimentar lógicas de advertencia o de degradación controlada cuando la confianza del clasificador cae por debajo de un umbral en condiciones ambiguas (por ejemplo, amanecer o atardecer).
- Demos y prototipos educativos: por su tamaño reducido y su licencia permisiva, sirve para ilustrar el flujo completo de finetuning y despliegue de un clasificador con timm en un curso o taller.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10.000 imágenes). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,92 % |
| Macro F1 | 82,53 % |
| Balanced accuracy | 78,88 % |
| Macro precision | 87,49 % |
| Macro recall | 78,88 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 69,84 % | 54,76 % | 61,38 % | 778 |
| daytime | 93,71 % | 96,27 % | 94,97 % | 5.258 |
| night | 97,96 % | 98,78 % | 98,37 % | 3.929 |
| unknown | 88,46 % | 65,71 % | 75,41 % | 35 |

Comparativa del model zoo del autor sobre el mismo split de test:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| **EfficientViT-B2** | **93,92 %** | **82,53 %** | **78,88 %** | **87,49 %** |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| EfficientViT-B3 | 93,77 % | 81,04 % | 76,29 % | 88,43 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientViT-B0 | 93,71 % | 80,98 % | 77,14 % | 86,44 % |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| MobileNetV4-Conv-Large | 93,46 % | 80,21 % | 74,88 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 (21,8 M de parámetros equivalen a unos 87 MB de pesos, más activaciones y buffers); en FP16 o bfloat16, alrededor de 45-50 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100 sin problemas; también en GPUs integradas y en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos tipo Jetson Nano o Raspberry Pi con aceleración adecuada, dado el reducido número de parámetros.
- Opciones de despliegue: timm + PyTorch como vía principal; exportación a ONNX, TorchScript o TensorRT no documentada pero viable por ser un modelo estándar de timm. No se proporcionan artefactos precompilados para llama.cpp, Ollama, vLLM ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Top-1 (test BDD100K Period) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EfficientViT-B2 (este) | 21,8 M | Clasificación momento del día | 93,92 % | 82,53 % | Apache 2.0 | Hugging Face, timm |
| TinyViT-21M | ~21 M | Clasificación momento del día | 94,01 % | 83,19 % | no disponible en la información | Model zoo del autor |
| EfficientViT-L1 | no disponible | Clasificación momento del día | 93,98 % | 82,68 % | no disponible en la información | Model zoo del autor |
| ConvNeXt-Atto | no disponible | Clasificación momento del día | 93,95 % | 80,75 % | no disponible en la información | Model zoo del autor |

Las diferencias de top-1 entre los cuatro primeros modelos del model zoo son inferiores a 0,1 puntos porcentuales, dentro del margen de variación esperable. TinyViT-21M lidera ligeramente en top-1 y macro F1, mientras que EfficientViT-B2 destaca en balanced accuracy frente a ConvNeXt-Atto. La elección entre ellos dependerá más de la latencia, el soporte de despliegue y la licencia que de la precisión bruta.

## Limitaciones y advertencias

- El rendimiento en la clase `dawn or dusk` es notablemente inferior (F1 de 61,38 %, recall de 54,76 %), lo que indica confusión frecuente con daytime o night en condiciones de iluminación ambigua.
- La clase `unknown` tiene solo 35 imágenes de test, por lo que sus métricas (F1 de 75,41 %) tienen alta varianza y no son fiables.
- El dataset está fuertemente desbalanceado hacia daytime y night; el modelo puede estar sesgado hacia esas dos clases y degradarse en escenas crepusculares.
- Riesgo de sobreajuste al dominio BDD100K: son imágenes de dashcam en entornos urbanos y de carretera; el rendimiento puede caer en otros dominios (cámaras fijas, interiores, condiciones meteorológicas extremas no representadas).
- Las métricas son declaradas por el autor y no están verificadas de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos geográficos, demográficos ni de otro tipo; el dataset BDD100K tiene una distribución geográfica concreta que puede no representar otras regiones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se publica como parte de un toolkit y no como producto.
- No es un modelo generativo: no produce texto, no razona y no soporta instrucciones; cualquier expectativa de uso como LLM es incorrecta.
- La fecha de creación del repositorio (2026-10-05) y la de actualización (2026-11-21) son posteriores a la fecha actual de referencia habitual; conviene verificar la vigencia del checkpoint antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientvit_b2
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de la tarea: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b2.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
- Checkpoint de entrenamiento (`best.pt`): https://huggingface.co/dronefreak/bdd100k-period-efficientvit_b2/resolve/main/best.pt
