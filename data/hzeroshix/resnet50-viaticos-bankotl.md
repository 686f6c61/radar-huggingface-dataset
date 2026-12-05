# hzeroshix/resnet50-viaticos-bankotl

## Resumen

`hzeroshix/resnet50-viaticos-bankotl` es un modelo publicado en Hugging Face por el usuario hzeroshix bajo licencia MIT. El nombre indica que se trata de una ResNet-50, una arquitectura de red neuronal convolucional (CNN) ampliamente conocida para clasificación de imágenes, adaptada presumiblemente a una tarea concreta de clasificación de documentos o tickets de viáticos en el contexto de un banco (Bankotl). El tamaño del repositorio, 0,1 GB, es coherente con los pesos de una ResNet-50 estándar (aproximadamente 25,5 millones de parámetros en FP32).

La model card publicada es prácticamente vacía: solo declara la licencia MIT y no incluye información sobre la arquitectura, los datos de entrenamiento, las clases de salida, el preprocesado esperado ni los resultados obtenidos. El modelo no registra descargas ni likes, y no tiene pipeline declarado en Hugging Face, lo que impide confirmar desde la plataforma la tarea exacta para la que fue entrenado.

Por tanto, esta ficha se limita a documentar lo que se puede inferir de forma razonable a partir del identificador y del tamaño del repositorio, marcando explícitamente como "no disponible" todo aquello que no aparece en la información proporcionada. No se han publicado benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (inferida del nombre del modelo; no confirmada en la model card) |
| Parametros totales | no disponible (una ResNet-50 estándar tiene ~25,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card más allá de lo que sugiere el nombre del repositorio, que apunta a una ResNet-50. Esta es una CNN con bloques residuales y cuello de botella, habitualmente usada para clasificación de imágenes con entrada de 224x224 píxeles y 1000 clases en su versión ImageNet. Se desconoce si el modelo parte de pesos preentrenados en ImageNet y se ha afinado para la tarea de viáticos, o si se ha entrenado desde cero.

Tampoco hay datos sobre el conjunto de entrenamiento: número de imágenes, composición del dataset, clases de salida, técnicas de aumento de datos, función de pérdida, hiperparámetros o si se aplicó algún tipo de ajuste fino selectivo (por ejemplo, congelar el backbone y reentrenar la cabeza). No se dispone de información sobre validación, métricas de entrenamiento ni proceso de evaluación.

## Capacidades

- Clasificación de imágenes: por la arquitectura inferida, el modelo estaría orientado a clasificar imágenes de entrada en un conjunto cerrado de clases, presumiblemente relacionadas con documentos de viáticos bancarios.
- Procesamiento de documentos escaneados o fotografiados: si el entrenamiento se hizo sobre tickets o justificantes, podría reconocer categorías de gasto o tipos de documento.
- No se ha confirmado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, ya que no es un modelo generativo de texto.
- No se ha confirmado soporte de visión más lenguaje (VLM): el nombre sugiere una CNN de clasificación pura, no un modelo multimodal generativo.
- No se dispone de información sobre modos especiales (thinking, visión, audio) más allá de la clasificación de imagen implícita.

## Casos de uso

- Clasificación automática de justificantes de gasto: el modelo podría recibir la imagen de un ticket o factura y asignarle una categoría de gasto (transporte, alojamiento, manutención) dentro de un flujo de gestión de viáticos. Es adecuado por su naturaleza de clasificador de imagen, aunque se desconoce el etiquetado real.
- Triaje documental en banca: en un pipeline de digitalización, el modelo podría separar imágenes que contienen documentación de viáticos del resto de documentos recibidos, siempre que las clases de salida estén definidas para esa tarea.
- Preprocesado en sistemas de OCR: actuaría como primer filtro para decidir qué imágenes enviar a un motor de OCR o a un sistema de extracción de campos, reduciendo coste computacional en documentos irrelevantes.
- Control de calidad en aplicaciones móviles de gastos: integrado en la app del empleado, podría validar que la foto subida corresponde a un justificante válido antes de permitir el envío.
- Automatización de auditoría interna: clasificación masiva de imágenes archivadas para detectar duplicados o categorías mal etiquetadas en el histórico de viáticos.
- Prototipado rápido en entornos de investigación: al ser un modelo pequeño (0,1 GB) con licencia MIT, sirve como base para experimentos de clasificación de documentos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Una ResNet-50 en FP32 ocupa en torno a 100 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más; en FP16 o INT8 el consumo es aún menor.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o L4. Para desarrollo y despliegue ligero, RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de visión, los runners habituales son PyTorch/TorchScript, ONNX Runtime, TensorRT, OpenVINO o TorchServe. No aplican vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerían del hardware, del tamaño de lote y de si se usa TensorRT u ONNX. Como referencia general de la arquitectura, una ResNet-50 en una GPU moderna procesa cientos o miles de imágenes por segundo, pero no se ha medido para este modelo concreto.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma tarea (clasificación de viáticos) ni se dispone de métricas de este modelo para compararlo con otras ResNet-50 afinadas. Como referencia arquitectónica, una ResNet-50 estándar de torchvision tiene ~25,5 M de parámetros y licencia BSD-3, pero no es directamente comparable sin conocer el dominio de entrenamiento de este modelo.

## Limitaciones y advertencias

- Model card prácticamente vacía: no se documentan clases de salida, preprocesado, resolución de entrada ni datos de entrenamiento, lo que impide un uso fiable en producción sin ingeniería inversa.
- Riesgo de sesgo: al desconocerse el dataset, no se puede evaluar el sesgo respecto a tipos de documento, idiomas, calidades de imagen o países de origen de los justificantes.
- Riesgo de alucinación en sentido amplio: un clasificador puede asignar con alta confianza una clase incorrecta ante imágenes fuera de distribución; sin métricas publicadas no se puede acotar este riesgo.
- Limitaciones de idioma y contexto: no aplica como modelo de lenguaje, pero sí limita que no se conozca si el modelo fue entrenado con documentos en español, en otro idioma o en varios.
- Licencia MIT: permite uso comercial y modificación, pero no exime de la responsabilidad sobre el rendimiento real del modelo ni sobre el tratamiento de datos personales en las imágenes procesadas.
- Caveat para producción: sin métricas de validación ni ejemplos de inferencia, no se recomienda desplegarlo en un flujo bancario real sin una evaluación previa sobre un conjunto de datos propio y representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hzeroshix/resnet50-viaticos-bankotl
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
