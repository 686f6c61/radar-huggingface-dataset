# fastforks/hgnetv2-b3-ssld-stage2-ft-in1k-fp16

## Resumen

hgnetv2-b3-ssld-stage2-ft-in1k-fp16 es una versión optimizada del modelo de clasificación de imágenes HGNetV2-B3, originalmente publicado por PaddlePaddle y reempaquetado por timm. El autor fastforks ha aplicado un proceso de plegado de capas BatchNorm sobre las convoluciones y lineales precedentes, seguido de una conversión selectiva a float16, sin reentrenamiento. El resultado reduce el tamaño del archivo de 65,4 MB a 32,6 MB manteniendo la equivalencia numérica con el original en CUDA.

El modelo base HGNetV2-B3 es una red neuronal convolucional diseñada para clasificación de imágenes a resolución 224x224, entrenada con la receta SSLD (Self-Supervised Learning Distillation) en dos etapas y ajustada finamente sobre ImageNet-1k. Forma parte de la familia PP-HGNetV2 de PaddlePaddle, pensada para ofrecer una relación precisión/latencia competitiva frente a arquitecturas como ResNet o EfficientNet en tareas de visión por computador.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: un checkpoint cuantizado que conserva la semántica del original y que está pensado para cargarse directamente en float16 sobre GPU, reduciendo el uso de memoria y el ancho de banda sin pérdida medible en las salidas. Es útil para pipelines de inferencia de clasificación de imágenes donde el espacio y la velocidad importan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (HGNetV2, familia PP-HGNetV2 de PaddlePaddle) |
| Parámetros totales | no disponible (el repo ocupa 0,1 GB; el safetensors pesa 32,6 MB en fp16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantización | float16 selectivo (72 de 239 tensores en fp16; el resto permanece en float32) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es una red convolucional HGNetV2 de escala B3, una arquitectura de la familia PP-HGNetV2 desarrollada por PaddlePaddle. Está entrenada con la receta SSLD en dos etapas (aprendizaje autosupervisado por destilación) seguida de un ajuste fino sobre ImageNet-1k. El checkpoint original es de tipo clasificación de imágenes con resolución de entrada típica de 224x224, aunque la model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica a un modelo de visión supervisado).

La intervención de fastforks consiste en plegar 70 capas BatchNorm dentro de la convolución o capa lineal precedente, en float32, aplicando la fórmula w' = w · gamma / sqrt(var + eps) y b' = (b − mean) · gamma / sqrt(var + eps) + beta. Posteriormente se convierte a float16 solo una parte de los tensores: se mantienen en float32 las estadísticas de normalización, los embeddings de posición y token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma perceptible (|x| > 65504 o error relativo > 1e-3). Los nombres de claves, formas y tensores enteros se conservan. La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comprobando que cada tensor retenido por el runner es byte-idéntico al del original cargado en float16.

## Capacidades

- Clasificación de imágenes a nivel de imagen (ImageNet-1k, 1000 clases) con resolución de entrada estándar de 224x224.
- Extracción de características visuales mediante el backbone convolucional HGNetV2-B3, reutilizable para tareas de detección o segmentación aguas abajo.
- Inferencia en float16 sobre CUDA con equivalencia numérica verificada respecto al original en float32.
- Carga directa como safetensors estándar (load_state_dict castea los tensores float16 al dtype del modelo).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente de visión.
- No tiene capacidades multilingües ni modo thinking.

## Casos de uso

- Clasificación de imágenes en producción a gran escala: el checkpoint fp16 reduce el peso a la mitad (32,6 MB frente a 65,4 MB) y permite cargar el modelo en memoria de GPU con menor huella, adecuado para servicios de etiquetado automático de imágenes.
- Backbone para detección de objetos: HGNetV2-B3 se puede usar como extractor de características en pipelines tipo YOLO o PP-YOLOE, donde el plegado de BatchNorm elimina capas y simplifica el grafo de inferencia.
- Preprocesado en sistemas de moderación de contenido: clasificación rápida de imágenes en categorías genéricas antes de pasar a modelos más costosos, aprovechando la baja latencia de una CNN B3.
- Clasificación en dispositivos con GPU de gama media: al ocupar 32,6 MB en fp16, cabe holgadamente en GPUs consumer (RTX 3060, RTX 4060, RTX 5060 Ti) y permite lotes grandes sin agotar VRAM.
- Extracción de embeddings visuales para búsqueda por similitud: se puede truncar la cabeza de clasificación y usar las features del backbone para indexar imágenes en un motor vectorial.
- Evaluación comparativa de recetas de cuantización: sirve como caso de estudio reproducible de plegado BatchNorm + fp16 selectivo, con scripts deterministas y verificación byte a byte documentada.
- Fine-tuning sobre dominios específicos: al ser un checkpoint Apache-2.0 con pesos estándar, se puede reentrenar la cabeza de clasificación sobre un dataset propio partiendo de las features preentrenadas en ImageNet-1k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la verificación de equivalencia numérica frente al original:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Salida este archivo vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,00225 / 0,009151 (límite 0,008 / 0,033) | logits: 0,00225 / 0,009151 (límite 0,008 / 0,033) | idéntica | PASS |
| kernels | logits: 0,002486 / 0,009284 (límite 0,008 / 0,033) | logits: 0,002486 / 0,009284 (límite 0,008 / 0,033) | idéntica | PASS |

No se dispone de métricas de precisión top-1/top-5 en ImageNet-1k para este checkpoint en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo de pesos ocupa 32,6 MB en fp16. Con activaciones y lotes moderados, el consumo se mantiene por debajo de 1-2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y float16; la verificación se realizó en una RTX 5060 Ti. También funciona en A100, H100, RTX 4090, RTX 3090, RTX 4060 y similares.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: carga directa con safetensors y PyTorch; el autor indica que sin fastforks basta con sustituir cada BatchNorm listada en fastforks_folded_bn por torch.nn.Identity() antes de load_state_dict. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo; para serving se usaría TorchServe, Triton o un wrapper propio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hgnetv2-b3-ssld-stage2-ft-in1k-fp16 (este) | no disponible (32,6 MB fp16) | imagen 224x224 | Apache-2.0 | Hugging Face (fastforks) | Checkpoint cuantizado con BatchNorm plegado |
| timm/hgnetv2_b3.ssld_stage2_ft_in1k | no disponible (65,4 MB fp32) | imagen 224x224 | Apache-2.0 | Hugging Face (timm) | Original en float32, sin plegar |
| ResNet-50 (referencia) | ~25,6 M | imagen 224x224 | BSD-3 / Apache-2.0 según implementación | Amplia (torchvision, timm) | Arquitectura clásica, mayor huella |
| EfficientNet-B3 (referencia) | ~12 M | imagen 224x224 | Apache-2.0 (timm) | Amplia | Alternativa de eficiencia similar |

La comparación cuantitativa de precisión y latencia frente a ResNet-50 o EfficientNet-B3 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- El checkpoint ha sido modificado (plegado de BatchNorm y conversión parcial a fp16) sin reentrenamiento; cualquier uso que dependa de la estructura exacta de capas del original debe tener en cuenta el plegado.
- Sin fastforks, es necesario reemplazar las BatchNorm plegadas por torch.nn.Identity() antes de cargar el state dict; una BatchNorm por defecto no equivale a la identidad.
- La conversión a fp16 es selectiva: 72 de 239 tensores están en fp16, el resto en float32. No es un modelo completamente fp16.
- Sesgos conocidos: no documentados en la información disponible; al estar entrenado sobre ImageNet-1k, hereda los sesgos de dicha taxonomía y distribución.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de visión).
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión fp16 es de los mantenedores de fastforks.
- El autor declara no estar afiliado a los autores originales del modelo.
- No se han publicado métricas de precisión en ImageNet-1k para este checkpoint concreto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/hgnetv2-b3-ssld-stage2-ft-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/hgnetv2_b3.ssld_stage2_ft_in1k/tree/1aac877b3ea55ab0f06d57cad9889d1e601bd472
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia upstream (PaddleClas): https://github.com/PaddlePaddle/PaddleClas/blob/HEAD/LICENSE
