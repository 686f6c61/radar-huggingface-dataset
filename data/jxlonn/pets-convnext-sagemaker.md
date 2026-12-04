# jxlonn/pets-convnext-sagemaker

## Resumen

El modelo `jxlonn/pets-convnext-sagemaker` es un clasificador de imágenes de razas de perros y gatos (37 clases) obtenido mediante ajuste fino de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo publica el usuario jxlonn como demostración de un trabajo de entrenamiento en Amazon SageMaker para una asignatura de computación distribuida, no como un modelo de propósito general ni como un producto mantenido. La relevancia es, por tanto, acotada: sirve como ejemplo reproducible de un pipeline de fine-tuning en SageMaker y como clasificador especializado de razas con un rendimiento declarado del 93,2 % de accuracy en validación.

Arquitectónicamente es una ConvNeXt tiny, una red convolucional pura con diseño inspirado en los transformers (bloques con normalización LayerNorm, activación GELU y convoluciones depthwise de 7x7), con 27.848.581 parámetros totales y resolución de entrada de 224x224 píxeles. No es un modelo generativo ni multimodal: no procesa texto, no tiene ventana de contexto y no soporta tool calling. Su único cometido es asignar una de las 37 etiquetas de raza a una imagen.

El entrenamiento se realizó en 5 épocas sobre 1.480 imágenes de entrenamiento y 370 de validación (split estratificado 80/20 del dataset Oxford-IIIT Pet), con un trabajo de SageMaker de 214 segundos facturables en una instancia ml.g6.xlarge. El repositorio incluye pesos en safetensors y una exportación ONNX, y está etiquetado como compatible con endpoints y con transformers.js, lo que permite desplegarlo tanto en servidores como en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño inspirado en transformer), variante tiny a 224x224 |
| Parametros totales | 27.848.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors y ONNX |
| Tarea | image-classification (37 clases de raza) |
| Resolución de entrada | 224x224 |
| Modelo base | facebook/convnext-tiny-224 |
| Dataset de entrenamiento | timm/oxford-iiit-pet (1.480 train / 370 validación) |
| Épocas | 5 |
| Accuracy de validación | 93,2 % |
| Entorno de entrenamiento | SageMaker, instancia ml.g6.xlarge, 214 s facturables |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ConvNeXt-tiny es una red neuronal convolucional que moderniza el diseño de ResNet incorporando decisiones tomadas de los transformers de visión: parches de entrada tipo patchify con stride no solapado, convoluciones depthwise de kernel 7x7, LayerNorm en lugar de BatchNorm, GELU en lugar de ReLU y un ratio de expansión invertido de 4 en el bloque MLP. El modelo base `facebook/convnext-tiny-224` fue preentrenado en ImageNet y aquí se ha ajustado fino sobre el dataset Oxford-IIIT Pet, sustituyendo la cabeza de clasificación de 1.000 clases por una de 37.

El ajuste fino consistió en 5 épocas sobre 1.480 imágenes de entrenamiento, con un split estratificado 80/20 respecto al total de 1.850 imágenes del dataset. No se documenta en la model card el optimizador, el learning rate, el tamaño de batch ni si se aplicaron técnicas de aumento de datos o regularización; tampoco se menciona RLHF, DPO ni ningún proceso de alineación, algo que no aplica a un clasificador. La innovación técnica destacable es puramente operativa: el entrenamiento se ejecutó como un trabajo gestionado de SageMaker con 214 segundos facturables, y el resultado se publica también en ONNX para inferencia portable y en el navegador vía transformers.js.

## Capacidades

- Clasificación de imágenes en 37 razas de perro y gato: 12 razas felinas (Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx) y 25 razas caninas.
- Salida de probabilidades por clase mediante el pipeline `image-classification` de transformers.
- Inferencia en servidor con PyTorch/transformers y en navegador con transformers.js gracias a la exportación ONNX.
- Compatible con endpoints gestionados (etiqueta `endpoints_compatible`) y con despliegue en SageMaker.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Demo docente de fine-tuning en SageMaker: el modelo sirve como artefacto final de una práctica de computación distribuida, mostrando el ciclo completo desde el dataset hasta el endpoint desplegado.
- Clasificación de razas en una app web del navegador: la exportación ONNX y la compatibilidad con transformers.js permiten ejecutar la inferencia en el cliente sin backend, útil para demos interactivas de subida de fotos.
- Prototipo de etiquetado asistido en refugios o clínicas veterinarias: dado el 93,2 % de accuracy en validación, puede preetiquetar fotos de animales para que un humano confirme la raza, reduciendo el trabajo manual en catálogos pequeños.
- Filtrado y organización de galerías fotográficas: clasificar automáticamente imágenes de mascotas por raza para ordenar colecciones o entrenar buscadores internos.
- Prueba de concepto de endpoint de clasificación de imágenes en AWS: desplegar el modelo en un endpoint de SageMaker para medir latencia y coste antes de invertir en un modelo mayor.
- Benchmark de referencia para comparar backbones en visión: usar ConvNeXt-tiny como línea base frente a ViT o ResNet en tareas de clasificación fina con datasets pequeños.
- Componente de un pipeline de moderación o curación de contenido de mascotas: descartar o etiquetar imágenes que no correspondan a perros o gatos según las 37 clases aprendidas.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Accuracy de validación | 93,2 % | Split de validación de 370 imágenes del dataset Oxford-IIIT Pet |
| Épocas de entrenamiento | 5 | Fine-tuning sobre el modelo base |
| Tiempo de entrenamiento | 214 s facturables | SageMaker ml.g6.xlarge |

No se han publicado resultados de benchmarks en la informacion disponible más allá de la accuracy de validación declarada por el autor. No hay datos de MMLU, HumanEval, GSM8K ni de comparación con otros clasificadores de razas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 27,85 M de parámetros ocupan aproximadamente 111 MB de pesos; con activaciones y overhead de runtime, el consumo se mantiene por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para este modelo y solo se justifica por concurrencia o batch grande.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers en Python, ONNX Runtime, transformers.js en navegador, SageMaker endpoints, y servidores de inferencia compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jxlonn/pets-convnext-sagemaker | 27,85 M | Imagen 224x224 | 93,2 % accuracy en validación (Oxford-IIIT Pet) | cc-by-sa-4.0 | Hugging Face, ONNX, transformers.js |
| facebook/convnext-tiny-224 | 28,59 M | Imagen 224x224 | Preentrenado en ImageNet (1.000 clases); sin fine-tuning en Oxford-IIIT Pet | cc-by-nc-4.0 (según model card original) | Hugging Face |
| google/vit-base-patch16-224 | 86 M | Imagen 224x224 | Preentrenado en ImageNet; requiere fine-tuning para razas | apache-2.0 | Hugging Face |
| microsoft/resnet-50 | 25,6 M | Imagen 224x224 | Preentrenado en ImageNet; línea base clásica de clasificación | apache-2.0 | Hugging Face |

La comparación directa con alternativas ajustadas específicamente en Oxford-IIIT Pet no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la cabeza de 37 clases y el ajuste fino; frente a ViT-base, ConvNeXt-tiny ofrece menos parámetros y un coste de inferencia menor a cambio de una arquitectura convolucional.

## Limitaciones y advertencias

- Sesgos del dataset: Oxford-IIIT Pet contiene imágenes de razas concretas en contextos mayoritariamente controlados; el modelo puede fallar con razas no incluidas en las 37 clases o con animales mestizos, que no tienen etiqueta válida.
- Riesgo de alucinación en sentido clasificatorio: al ser un clasificador cerrado, siempre devuelve una de las 37 clases con una probabilidad, incluso ante imágenes que no son perros ni gatos; no existe una clase "desconocido".
- Limitaciones de contexto e idioma: no procesa texto ni mantiene contexto conversacional; no es un modelo multilingüe ni generativo.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su uso comercial cerrado; conviene revisar también la licencia del modelo base y del dataset.
- Caveat de producción: el modelo se publica como demo de clase, con 5 épocas y sin documentación de hiperparámetros, evaluación por clase ni matriz de confusión; no se recomienda como componente crítico sin una validación adicional sobre datos propios.
- Robustez: no se documentan pruebas frente a oclusión, cambios de iluminación, imágenes de baja resolución o dominios distintos al de Oxford-IIIT Pet.
- Mantenimiento: el repositorio tiene 23 descargas y 0 likes, sin señales de mantenimiento activo ni issues resueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jxlonn/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Paper de Oxford-IIIT Pet (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Documentación de Amazon SageMaker: https://docs.aws.amazon.com/sagemaker/
