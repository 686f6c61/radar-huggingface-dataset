# muhamedayman/vgg11-ft-civic-guard

## Resumen

vgg11-ft-civic-guard es un clasificador de imagenes basado en VGG11 con normalizacion por lotes (vgg11_bn) desarrollado por el usuario muhamedayman. El modelo ha sido reentrenado para detectar y clasificar cinco tipos de incidencias en el mobiliario urbano y la calzada: barreras, grietas, tapas de alcantarilla, baches y aceras. Sustituye la cabeza clasificadora original de VGG11 por una cabeza compacta con una capa oculta de 256 dimensiones, lo que reduce el total a 9,36 millones de parametros.

El modelo se ha entrenado sobre una particion mixta sin fuga de datos de dos conjuntos publicos: el Road Damage Dataset de Kaggle (baches, grietas y tapas de alcantarilla) y el Mendeley Saudi Arabia Public Roads Visual Pollution. Incorpora una calibracion de temperatura post-hoc (T = 1,0208) para mejorar la fiabilidad de las probabilidades de salida, un aspecto poco habitual en clasificadores de vision de este tamano.

Es relevante para proyectos de mantenimiento predictivo de infraestructuras urbanas y para pipelines de inspeccion automatizada con drones o vehiculos, donde se necesita un modelo ligero, desplegable en CPU o GPU de consumo, con probabilidades calibradas que permitan priorizar la revision humana. El repositorio no incluye informacion sobre licencia ni sobre idiomas, y el numero de descargas es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG11 con batch normalization (vgg11_bn) y cabeza clasificadora compacta |
| Parametros totales | 9,36 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no aplica a clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | model.pt (checkpoint PyTorch), modeling.py (helper de carga) |

## Arquitectura y entrenamiento

La arquitectura es una VGG11 con batch normalization en la que se conserva el extractor de caracteristicas convolucional original y se reemplaza el clasificador denso. La nueva cabeza consta de un adaptive average pooling a 1x1, una capa lineal de 512 a 256 dimensiones, batch normalization, activacion GELU, dropout de 0,3 y una capa lineal final de 256 a 5 clases. Se anade un buffer de temperatura para la calibracion post-hoc. El tamano de imagen de entrada y otros hiperparametros se leen del diccionario `config` del checkpoint, aunque la model card no detalla los valores concretos de `image_size`.

El entrenamiento combina dos conjuntos de datos con cinco clases unificadas (barreras, grietas, tapa de alcantarilla, bache y acera) sobre una particion disenada para evitar fugas de datos entre entrenamiento y test. La evaluacion se realiza sobre un conjunto de test retenido de 1.361 imagenes. No se especifica el numero de imagenes de entrenamiento, el numero de epocas, la funcion de perdida ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales. La calibracion de temperatura se aplica como paso posterior al entrenamiento con un valor ajustado de T = 1,0208.

## Capacidades

- Clasificacion de imagenes en cinco categorias de incidencias viales y urbanas: barreras, grietas, tapas de alcantarilla, baches y aceras.
- Salida de probabilidades calibradas por clase gracias a la calibracion de temperatura, con un error de calibracion esperado (ECE) de 0,0279 en test.
- Distincion entre predicciones correctas e incorrectas mediante la confianza media: 85,1% en aciertos frente a 59,9% en errores.
- Inferencia en CPU o GPU sin dependencias de frameworks de inferencia especializados; solo requiere PyTorch y torchvision.
- Carga simplificada mediante un helper (`modeling.py`) o mediante checkpoint puro (`model.pt`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un clasificador discriminativo de una sola imagen.

## Casos de uso

- Inspeccion automatizada de calzadas con vehiculos equipados con camara: el modelo clasifica cada fotograma en una de las cinco categorias y permite generar un mapa de incidencias por tramo de via con confianza calibrada para priorizar revisiones.
- Mantenimiento predictivo municipal: integrado en un pipeline que procesa imagenes enviadas por ciudadanos o por operarios, el modelo etiqueta automaticamente baches y grietas y enruta las incidencias al departamento correspondiente.
- Procesamiento por lotes de imagenes de dron: al ser un modelo de 9,36 millones de parametros, puede ejecutarse en CPU sobre lotes grandes de imagenes de vuelo sin necesidad de GPU dedicada, lo que abarata el analisis de inventarios viales completos.
- Filtrado previo en sistemas de alerta temprana: la calibracion permite fijar un umbral de confianza (por ejemplo, 0,8) para derivar solo los casos dudosos a revision humana, reduciendo el coste de anotacion manual.
- Analisis de imagenes de trafico en tiempo real en dispositivos de borde: el modelo cabe en dispositivos con poca memoria y puede desplegarse en una Jetson o en una Raspberry Pi con PyTorch, clasificando tapas de alcantarilla y barreras en flujos de video.
- Investigacion en vision por computador aplicada a infraestructuras: sirve como linea base reproducible para comparar tecnicas de calibracion, cambios de cabeza clasificadora o mezclas de datasets en tareas de dano vial.
- Auditoria de calidad de obra publica: clasificacion de aceras y barreras para detectar deficiencias en inventarios de mobiliario urbano a partir de fotografias tomadas por inspectores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test retenido (n = 1.361):

| Metrica | Valor |
|---|---|
| Accuracy | 81,26% |
| Macro F1 | 0,7842 |
| Weighted F1 | 0,8115 |
| Expected Calibration Error (ECE) | 0,0279 |
| Confianza media en aciertos | 85,1% |
| Confianza media en errores | 59,9% |

No se han publicado resultados comparativos con otros modelos (ResNet, EfficientNet, ViT) en la informacion disponible, ni desglose por clase de precision y recall.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote pequeno, dado el tamano de 9,36 millones de parametros. En FP16 se reduce aproximadamente a la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100. El modelo no aprovecha la capacidad de GPU de gama alta por su tamano reducido.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecucion en CPU: viable para inferencia por lotes; el cuello de botella sera el preprocesado de imagenes y no el modelo.
- Opciones de despliegue: PyTorch nativo (recomendado por el autor), exportacion a TorchScript u ONNX para servir con ONNX Runtime, o conversion a TensorRT para despliegues de borde. No se mencionan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vgg11-ft-civic-guard | 9,36 M | Clasificacion de dano vial (5 clases) | 81,26% | no disponible | Hugging Face |
| VGG11-BN original (ImageNet) | 132,9 M | Clasificacion generica (1000 clases) | no aplica | BSD-3 (torchvision) | torchvision |
| ResNet-18 (ImageNet) | 11,7 M | Clasificacion generica (1000 clases) | no aplica | BSD-3 (torchvision) | torchvision |

La comparativa directa con otros clasificadores de dano vial no esta disponible en la informacion proporcionada. Frente a las arquitecturas genericas de torchvision, este modelo reduce drasticamente el numero de parametros (9,36 M frente a 132,9 M de VGG11 completo) gracias a la cabeza compacta, a costa de especializarse en cinco clases concretas.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se indica licencia en el repositorio, lo que impide asumir permisos de uso comercial o de redistribucion. Es imprescindible contactar con el autor antes de usarlo en produccion.
- Dataset limitado y sesgado geograficamente: los datos provienen de un conjunto de Kaggle y de imagenes de Arabia Saudi, por lo que el rendimiento puede degradarse en otras regiones, condiciones de iluminacion o tipos de firme.
- Accuracy del 81,26% y macro F1 de 0,7842: existe un margen de error significativo, especialmente en clases minoritarias; no se publica el desglose por clase, por lo que no se puede evaluar el rendimiento en barreras o aceras frente a baches.
- Riesgo de confusion entre clases visualmente similares: grietas y baches, o aceras y barreras, pueden solaparse en imagenes de baja resolucion o con oclusiones.
- Calibracion dependiente del dominio: el ECE de 0,0279 se ha medido en el test retenido; en imagenes fuera de distribucion la calibracion puede degradarse y las confianzas dejar de ser fiables.
- Modelo puramente discriminativo: no genera texto, no razona y no soporta ninguna tarea mas alla de la clasificacion de una imagen en cinco categorias.
- Sin informacion sobre el preprocesado exacto: el tamano de imagen de entrada se lee del checkpoint pero no se documenta en la model card, lo que puede provocar errores si se reutiliza el modelo sin cargar la configuracion.
- Repositorio con cero descargas y sin validacion externa: no hay evidencia de uso independiente ni de replicacion de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhamedayman/vgg11-ft-civic-guard
- Dataset Road Damage (Kaggle): https://www.kaggle.com/datasets/lorenzoarcioni/road-damage-dataset-potholes-cracks-and-manholes
- Dataset Mendeley Saudi Arabia Public Roads Visual Pollution: https://data.mendeley.com/datasets/bb7b8vtwry
- Documentacion de torchvision VGG: https://pytorch.org/vision/stable/models/vgg.html
- Documentacion de PyTorch: https://pytorch.org/docs/stable/index.html
