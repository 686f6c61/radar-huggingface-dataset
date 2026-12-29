# harshawebuniversity6/dog-breed-identifier

## Resumen

Dog Breed Identifier es un modelo de clasificación de imágenes desarrollado por el usuario harshawebuniversity6 en el marco del curso "Machine Learning & Deep Learning Engineering Mega Course" (sección 26). Se trata de un ConvNeXt-Tiny de la librería `timm`, preentrenado en ImageNet y afinado sobre las fotografías de perro del conjunto de datos Oxford-IIIT Pet para distinguir entre 25 razas caninas.

El modelo resuelve una tarea acotada: asignar a una fotografía de un único perro claramente visible una de las 25 clases de raza con las que fue entrenado. Su relevancia es eminentemente formativa y demostrativa: muestra un flujo completo de fine-tuning con `timm`, con un rendimiento declarado del 94,65 % de precisión sobre las 2486 imágenes de test de esas 25 razas.

El tamaño del repositorio es de aproximadamente 0,1 GB y el modelo se distribuye bajo licencia CC BY-SA 4.0, heredada del conjunto de datos de entrenamiento. No dispone de soporte multilingüe ni de capacidades fuera de la clasificación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (timm), red convolucional moderna tipo ConvNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`) cargado con `torch.load` y `timm.create_model` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ConvNeXt-Tiny, una red convolucional pura inspirada en los diseños de Vision Transformer, disponible en la librería `timm` bajo el identificador `convnext_tiny.in12k_ft_in1k`. El punto de partida es un checkpoint preentrenado en ImageNet-12k y ajustado posteriormente en ImageNet-1k (Apache 2.0).

Sobre esa base se realizó un fine-tuning para 25 clases de raza usando las fotografías de perro del dataset Oxford-IIIT Pet (Parkhi, Vedaldi, Zisserman y Jawahar, 2012). El conjunto contiene aproximadamente 200 fotografías por raza; se conservó la partición de test oficial del dataset y el resto de imágenes se dividió en un 85 % para entrenamiento y un 15 % para validación, estratificado por raza. El checkpoint distribuido incluye el nombre del modelo, los pesos, la lista de clases y la configuración de preprocesado (`data_config`), de modo que el pipeline de inferencia es reproducible con `create_transform`. No se documenta el uso de RLHF, DPO ni técnicas de entrenamiento adicionales.

## Capacidades

- Clasificación de imágenes de perro en 25 razas del conjunto Oxford-IIIT Pet.
- Inferencia sobre una única imagen con un perro claramente visible.
- Salida de una etiqueta de raza entre las 25 clases entrenadas (siempre asigna una clase, sin opción de abstención).
- Preprocesado integrado en el checkpoint mediante `timm.data.create_transform`.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso.
- No tiene capacidades de generación de texto, visión generalista, audio ni matemáticas.

## Casos de uso

- Demostración educativa de fine-tuning: sirve para ilustrar un pipeline completo de transferencia de aprendizaje con `timm`, desde el preentrenamiento en ImageNet hasta la evaluación sobre Oxford-IIIT Pet.
- Clasificación rápida en prototipos de aplicaciones móviles o web: con un modelo de ~0,1 GB y arquitectura convolucional se puede integrar en una demo que reciba una foto y devuelva la raza sugerida.
- Etiquetado asistido de pequeños conjuntos de imágenes caninas: para preanotar fotografías de las 25 razas cubiertas y revisar manualmente los casos dudosos.
- Filtrado o agrupación de galerías fotográficas: organizar automáticamente un archivo de imágenes de perros por raza cuando todas pertenezcan al conjunto de 25 clases.
- Benchmark interno de referencia: comparar el rendimiento de otros clasificadores propios frente al 94,65 % declarado sobre la partición de test de Oxford-IIIT Pet.
- Pruebas de robustez y calibración: evaluar el comportamiento del modelo ante razas parecidas (American Pit Bull Terrier frente a Staffordshire Bull Terrier), cachorros o imágenes con varios perros, documentando sus fallos.
- Integración en pipelines de visión con `timm`: cargar el checkpoint en un servicio de inferencia basado en PyTorch y exponer la clasificación como endpoint HTTP.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (métrica no verificada):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Clasificación de imágenes | Oxford-IIIT Pet, 25 razas de perro (`timm/oxford-iiit-pet`) | test | Accuracy | 0,9465 (94,65 %) |

La evaluación se realizó una única vez sobre las 2486 imágenes de test de las 25 razas, tras seleccionar todas las decisiones con las imágenes de validación. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la arquitectura ConvNeXt-Tiny, el modelo es de pequeña escala y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: PyTorch con `timm` (`torch.load` + `timm.create_model`), exportación a TorchScript/ONNX no documentada, y despliegue mediante servicios propios de inferencia PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio checkpoint base `timm/convnext_tiny.in12k_ft_in1k` (Apache 2.0) cubre clasificación general en ImageNet y no está especializado en razas caninas; no obstante, no se dispone de métricas comparativas sobre Oxford-IIIT Pet para incluirlo en una tabla.

| Modelo | Parametros | Contexto | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dog-breed-identifier | no disponible | no aplica | 94,65 % accuracy (25 razas) | CC BY-SA 4.0 | Hugging Face |
| timm/convnext_tiny.in12k_ft_in1k | no disponible | no aplica | no disponible | Apache 2.0 | timm / Hugging Face |
| Otros clasificadores de razas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Confusión entre razas visualmente parecidas, como American Pit Bull Terrier y Staffordshire Bull Terrier, que son sus errores más frecuentes.
- Siempre devuelve una de sus 25 clases, incluso ante razas fuera del conjunto, imágenes con varios perros o cachorros de razas vistas mayoritariamente como adultos; la respuesta puede ser errónea pero confiada.
- No detecta razas mixtas.
- Proyecto de aprendizaje y demostración: no debe usarse para tomar decisiones sobre animales o sus propietarios (normativas de vivienda, seguros, etc.).
- Licencia CC BY-SA 4.0 heredada del dataset Oxford-IIIT Pet: el uso comercial está permitido, pero implica obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas.
- No se documentan sesgos específicos más allá de los derivados de la composición del dataset.
- No hay información sobre calibración de probabilidades ni sobre comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshawebuniversity6/dog-breed-identifier
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k
- Dataset Oxford-IIIT Pet (timm): https://huggingface.co/datasets/timm/oxford-iiit-pet
- Página oficial del dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper de referencia: O. M. Parkhi, A. Vedaldi, A. Zisserman y C. V. Jawahar, "Cats and Dogs", IEEE Conference on Computer Vision and Pattern Recognition, 2012.
