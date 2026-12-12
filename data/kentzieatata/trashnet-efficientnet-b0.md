# kentzieatata/trashnet-efficientnet-b0

## Resumen

TrashNet Waste Classifier es un modelo de clasificación de imágenes basado en un *fine-tuning* de EfficientNet-B0, desarrollado por el usuario kentzieatata y publicado en Hugging Face. Su propósito es identificar seis categorías de residuos reciclables (cartón, vidrio, metal, papel, plástico y basura genérica) a partir de fotografías RGB de 224 x 224 píxeles, empleando el conocido dataset TrashNet como fuente de entrenamiento y evaluación.

El modelo resuelve un problema acotado pero práctico: la clasificación automática de residuos para aplicaciones de reciclaje, educación ambiental o prototipos de visión artificial. Se distribuye como un *checkpoint* de PyTorch (`.pth`) que debe cargarse sobre la arquitectura `efficientnet_b0` de torchvision, sustituyendo la cabeza clasificadora original por una capa lineal de seis salidas con *dropout* de 0,3.

La relevancia de esta ficha es limitada en el panorama actual de modelos fundacionales: se trata de un modelo pequeño, de nicho y con un único resultado de evaluación publicado (93,16 % de *accuracy* en test). No obstante, resulta útil como referencia para tareas de clasificación de residuos con requisitos de cómputo muy bajos y licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con *compound scaling*, torchvision) |
| Parametros totales | no disponible (EfficientNet-B0 base: ~5,3 M; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint `.pth` en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`trashnet_efficientnet_b0.pth`) |

## Arquitectura y entrenamiento

El modelo emplea EfficientNet-B0, una red neuronal convolucional que aplica *compound scaling* para equilibrar profundidad, anchura y resolución de entrada de forma conjunta. La entrada es una imagen RGB de 224 x 224 normalizada con las estadísticas estándar de ImageNet. El autor sustituye el clasificador original de 1000 clases por un bloque `Dropout(p=0.3)` seguido de una capa `Linear` con `num_classes` salidas (seis en este caso), y carga los pesos mediante un diccionario con las claves `model_state_dict` y `num_classes`.

El entrenamiento se realizó sobre el subconjunto `dataset-resized` del dataset TrashNet (`garythung/trashnet`), compuesto por 2.527 imágenes repartidas en seis clases. El autor indica un *split* estratificado 70/15/15 (entrenamiento/validación/test). No se especifican en la model card el número de épocas, el *learning rate*, el optimizador, el tamaño de *batch*, si se congelaron capas del *backbone* ni si se aplicó *data augmentation* más allá de la normalización de ImageNet. Tampoco se documenta ningún proceso de RLHF/DPO (no aplica) ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de imágenes en seis categorías de residuos: `cardboard`, `glass`, `metal`, `paper`, `plastic` y `trash`.
- Entrada de imagen RGB de 224 x 224 píxeles con normalización ImageNet.
- Salida de logits sobre seis clases (requiere aplicar softmax para obtener probabilidades).
- Inferencia en CPU o GPU mediante PyTorch estándar.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación automática de residuos en prototipos de contenedores inteligentes: el modelo recibe una imagen de 224 x 224 del objeto depositado y devuelve una de las seis categorías, permitiendo activar la compuerta correspondiente. Su bajo coste computacional lo hace viable en dispositivos de borde con PyTorch.
- Educación ambiental interactiva: integrado en una aplicación móvil o web que muestra al usuario en qué contenedor debe depositar un objeto, usando la predicción del modelo como sugerencia y explicando la categoría detectada.
- Etiquetado asistido de datasets de residuos: el modelo puede pre-anotar imágenes nuevas con las seis clases de TrashNet y reducir el trabajo manual de revisión en proyectos de reciclaje.
- Investigación y docencia en visión artificial: sirve como *baseline* reproducible de *fine-tuning* de EfficientNet-B0 sobre un dataset pequeño (2.527 imágenes), útil para comparar técnicas de aumento de datos o regularización.
- Clasificación por lotes en plantas de triaje a pequeña escala: procesando imágenes capturadas por cámaras fijas, el modelo puede generar estadísticas de composición de residuos por categoría para informes de sostenibilidad.
- *Pipeline* de robótica de bajo coste: un brazo robótico con cámara puede usar las predicciones para separar residuos en estaciones de demostración, dado que la inferencia en CPU es rápida para una EfficientNet-B0 a 224 x 224.
- Filtrado previo en aplicaciones de reciclaje doméstico: el modelo descarta o deriva imágenes ambiguas a revisión humana cuando la confianza del softmax es baja, reduciendo falsos positivos en el flujo principal.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| TrashNet test accuracy (split 70/15/15 estratificado) | 93,16 % | Único dato publicado en la model card |
| MMLU | no disponible | No aplica (modelo de visión) |
| HumanEval | no disponible | No aplica |
| GSM8K | no disponible | No aplica |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para EfficientNet-B0 a 224 x 224 (el autor no publica cifras; estimación basada en el tamaño típico de la arquitectura).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en GTX 1650, RTX 3060, RTX 4090, A100 o H100, aunque estas últimas están sobredimensionadas para el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo (único formato publicado), exportación a TorchScript u ONNX no documentada por el autor; no se distribuyen pesos GGUF, por lo que llama.cpp/Ollama no aplican.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TrashNet EfficientNet-B0 (este) | EfficientNet-B0 | ~5,3 M (no confirmado por el autor) | 224 x 224 RGB | 93,16 % test accuracy en TrashNet | MIT | Hugging Face, `.pth` |
| EfficientNet-B0 ImageNet (torchvision) | EfficientNet-B0 | ~5,3 M | 224 x 224 RGB | 1000 clases ImageNet, no específico de residuos | BSD-3 (torchvision) | torchvision |
| ResNet-50 ImageNet (torchvision) | ResNet-50 | ~25,6 M | 224 x 224 RGB | 1000 clases ImageNet, no específico de residuos | BSD-3 (torchvision) | torchvision |
| MobileNetV3-Large ImageNet (torchvision) | MobileNetV3 | ~5,5 M | 224 x 224 RGB | 1000 clases ImageNet, no específico de residuos | BSD-3 (torchvision) | torchvision |

Los modelos comparables de torchvision no están entrenados para clasificación de residuos, por lo que la comparación directa de *accuracy* en TrashNet no es posible sin reentrenarlos. No se dispone de otros modelos públicos de clasificación de residuos en la información proporcionada para una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo solo reconoce seis categorías muy genéricas; no distingue subtipos (por ejemplo, tipos de plástico o de vidrio) ni objetos fuera de esas clases.
- El dataset TrashNet es pequeño (2.527 imágenes) y con fondos controlados; el rendimiento en imágenes reales de escenas no controladas puede degradarse notablemente respecto al 93,16 % reportado.
- No se documentan sesgos específicos, pero al entrenarse sobre un dataset limitado y probablemente con distribución geográfica concreta, puede fallar en residuos poco representados o con apariencia atípica.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificaciones erróneas con alta confianza; se recomienda calibrar el umbral de softmax antes de usarlo en producción.
- La model card está redactada en indonesio y no documenta hiperparámetros de entrenamiento, aumentos de datos ni detalles del *split*, lo que dificulta la reproducibilidad.
- El repositorio ocupa 0,0 GB según los metadatos, lo que sugiere que el *checkpoint* podría no estar realmente subido o ser de tamaño despreciable; conviene verificar la descarga antes de integrarlo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No se proporcionan pesos en formatos optimizados (ONNX, TorchScript, GGUF); el despliegue en producción requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/kentzieatata/trashnet-efficientnet-b0
- Dataset TrashNet (referenciado): https://huggingface.co/datasets/garythung/trashnet
- Repositorio original de TrashNet (referencia habitual): https://github.com/garythung/trashnet
- EfficientNet (paper original): https://arxiv.org/abs/1905.11946
- torchvision EfficientNet-B0: https://pytorch.org/vision/stable/models/generated/torchvision.models.efficientnet_b0.html
