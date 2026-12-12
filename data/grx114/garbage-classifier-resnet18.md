# grx114/garbage-classifier-resnet18

## Resumen

El modelo `grx114/garbage-classifier-resnet18` es un clasificador de imágenes basado en ResNet18, preentrenado en ImageNet y ajustado finamente (*fine-tuned*) para la clasificación de residuos en 10 categorías: batería, biológico, cartón, ropa, vidrio, metal, papel, plástico, zapatos y basura general. Lo desarrolla el usuario grx114 y se publica bajo licencia MIT, lo que permite su uso comercial sin restricciones adicionales.

El problema que resuelve es la clasificación automática de residuos para aplicaciones de reciclaje, gestión de residuos urbanos o sistemas de visión artificial embebidos. ResNet18 es una arquitectura convolucional ligera (11,7 millones de parámetros), lo que la hace adecuada para despliegue en dispositivos con recursos limitados.

La relevancia actual del modelo es limitada: se trata de un proyecto de tamaño reducido, con cero descargas y cero *likes* en el momento de la consulta, sin información sobre idiomas ni benchmarks comparativos publicados. El repositorio ocupa 0,0 GB y no incluye pesos visibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional residual) |
| Parámetros totales | 11,7 millones (arquitectura ResNet18 estándar) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería PyTorch, sin confirmación de safetensors ni GGUF) |

## Arquitectura y entrenamiento

ResNet18 es una red neuronal convolucional con conexiones residuales (*skip connections*) que permite entrenar redes profundas sin degradación del gradiente. La arquitectura consta de 18 capas con bloques residuales básicos y una capa de *pooling* global seguida de una capa totalmente conectada. En este caso, la capa de salida se ha adaptado a 10 clases.

El entrenamiento se realizó sobre el dataset Garbage Dataset v2 (sumn2u, Kaggle, licencia MIT), compuesto por 13.348 imágenes. Se aplicó una división estratificada del 70% para entrenamiento, 15% para validación y 15% para test. El tamaño de entrada es de 192×192 píxeles. No se proporciona información sobre el número de épocas, la función de pérdida, el optimizador, el uso de *data augmentation* ni si hubo ajuste fino de todas las capas o solo de la cabeza de clasificación.

## Capacidades

- Clasificación de imágenes en 10 categorías de residuos: batería, biológico, cartón, ropa, vidrio, metal, papel, plástico, zapatos y basura general.
- Inferencia sobre imágenes de entrada de 192×192 píxeles.
- Diseñado para tareas de visión por computador de propósito específico, no para generación de texto ni razonamiento.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo *thinking*, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación automática de residuos en plantas de reciclaje: el modelo puede etiquetar imágenes de residuos en las 10 categorías definidas para separar flujos de material en cintas transportadoras, gracias a su arquitectura ligera que permite inferencia en tiempo real en GPU de gama media.
- Aplicaciones móviles de reciclaje: al ser un modelo ResNet18 de 11,7 millones de parámetros, puede convertirse a formatos ligeros (por ejemplo, ONNX o TorchScript) y ejecutarse en dispositivos móviles para que el usuario fotografíe un residuo y reciba la categoría correcta.
- Sistemas de visión embebidos en contenedores inteligentes: el modelo puede integrarse en dispositivos con recursos limitados (Raspberry Pi con acelerador o Jetson Nano) para clasificar residuos en el punto de deposición y activar la compuerta correspondiente.
- Educación ambiental y concienciación: aplicación web o de escritorio que permita a los usuarios subir una imagen de un residuo y obtener su categoría, usando el modelo como motor de clasificación.
- Automatización de auditorías de residuos: procesamiento por lotes de imágenes de contenedores o vertederos para generar estadísticas de composición de residuos por categoría.
- Prototipado rápido en investigación: al ser un modelo pequeño y con licencia MIT, sirve como línea base para experimentos de clasificación de residuos o para comparar con arquitecturas más grandes.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión en test | 91,46% |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes. El único dato de rendimiento es la precisión en test del 91,46% sobre el split reservado del dataset Garbage Dataset v2.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (11,7 millones de parámetros, aproximadamente 47 MB de pesos, más activaciones para lotes pequeños).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100, H100 sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo, TorchScript, ONNX Runtime, TensorRT, OpenVINO. No se proporcionan pesos en formato GGUF ni instrucciones para llama.cpp u Ollama (no aplica a visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un ResNet18 a 192×192, se espera una latencia de pocos milisegundos en GPU moderna, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grx114/garbage-classifier-resnet18 | 11,7 M | no aplica | 91,46% (test) | MIT | Hugging Face |
| ResNet50 (ImageNet) | 25,6 M | no aplica | no disponible | BSD-3 | Amplia |
| MobileNetV3 (ImageNet) | 5,4 M | no aplica | no disponible | Apache 2.0 | Amplia |
| EfficientNet-B0 (ImageNet) | 5,3 M | no disponible | no disponible | Apache 2.0 | Amplia |

No se dispone de datos de benchmarks comparativos directos sobre el mismo dataset para estos modelos alternativos en la información proporcionada. La comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con el dataset Garbage Dataset v2; su rendimiento en dominios visuales distintos (iluminación, ángulos, residuos no representados) puede degradarse notablemente.
- No se han publicado análisis de sesgos ni de robustez frente a imágenes adversariales o fuera de distribución.
- Riesgo de alucinación: en clasificación de imágenes, el equivalente es la asignación confiada de una categoría incorrecta cuando la imagen no pertenece a ninguna de las 10 clases; no se proporcionan métricas de calibración.
- Limitación de idioma: no aplica, pero el modelo no procesa texto ni metadatos.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- El repositorio no muestra pesos visibles en la información proporcionada (tamaño 0,0 GB), lo que puede indicar que los archivos no están subidos o que la información está incompleta; conviene verificar antes de usarlo en producción.
- No se especifica el formato de pesos ni se incluyen instrucciones de uso, lo que dificulta la reproducibilidad.
- El modelo fue creado en diciembre de 2026 según los metadatos, fecha que puede ser errónea o indicar una publicación programada; no se ha validado su disponibilidad real.

## Enlaces

- Hugging Face: https://huggingface.co/grx114/garbage-classifier-resnet18
- Dataset: https://huggingface.co/datasets/sumn2u/garbage-classification-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
