# Kitsori/pets-convnext-sagemaker

## Resumen

El modelo `Kitsori/pets-convnext-sagemaker` es un clasificador de imagenes de razas de perros y gatos, afinado a partir de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario Kitsori como demostracion practica para una asignatura de computacion distribuida, entrenandolo mediante un trabajo de SageMaker en una instancia `ml.g6.xlarge`. Resuelve una tarea acotada de vision por computador: asignar una de 37 etiquetas de raza (12 de gato y 25 de perro) a una fotografia.

Tecnicamente es una red convolucional ConvNeXt en su variante tiny, con 27.848.581 parametros totales y una entrada de 224x224 pixeles. El entrenamiento consistio en 5 epocas sobre 1.480 imagenes de entrenamiento y 370 de validacion (particion estratificada 80/20), con una precision de validacion reportada del 93,2%. El modelo se publica en formatos safetensors y ONNX, y esta etiquetado como compatible con endpoints de SageMaker y con transformers.js.

Su relevancia es limitada fuera del ambito educativo y de demostracion: es un modelo pequeno, con 21 descargas y sin likes, pensado para ilustrar un flujo de entrenamiento y despliegue gestionado mas que para produccion real. Aun asi, sirve como ejemplo reproducible de fine-tuning de ConvNeXt y de exportacion a ONNX para inferencia en el navegador o en endpoints gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, entrada 224x224), red convolucional pura |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante tiny, un diseño convolucional moderno que adopta decisiones de los transformers visuales (profundidad y anchura escalonadas, convoluciones depthwise de 7x7, normalizacion LayerNorm y activacion GELU) manteniendo el sesgo inductivo de la convolucion. El modelo base es `facebook/convnext-tiny-224`, preentrenado en ImageNet, y se ha afinado para clasificacion de 37 clases sobre Oxford-IIIT Pet.

El entrenamiento se realizo en un trabajo de SageMaker (`pets-pytorch-2026-12-02-05-33-38-659`) sobre una instancia `ml.g6.xlarge`, con 208 segundos facturables. Se ejecutaron 5 epocas con una particion estratificada 80/20: 1.480 imagenes de entrenamiento y 370 de validacion. No se documentan en la informacion disponible detalles sobre la funcion de perdida, el optimizador, la tasa de aprendizaje, el uso de aumento de datos ni si hubo ajuste fino completo o parcial de capas. Tampoco se indica si se aplicaron tecnicas de regularizacion adicionales.

## Capacidades

- Clasificacion de imagenes en 37 clases de raza: 12 de gato (Abyssinian, Bengal, Birman, Bombay, British Shorthair, Egyptian Mau, Maine Coon, Persian, Ragdoll, Russian Blue, Siamese, Sphynx) y 25 de perro (American Bulldog, American Pit Bull Terrier, Basset Hound, Beagle, Boxer, Chihuahua, English Cocker Spaniel, English Setter, German Shorthaired, Great Pyrenees, Havanese, Japanese Chin, Keeshond, Leonberger, Miniature Pinscher, Newfoundland, Pomeranian, Pug, Saint Bernard, Samoyed, Scottish Terrier, Shiba Inu, Staffordshire Bull Terrier, Wheaten Terrier, Yorkshire Terrier).
- Integracion directa con el pipeline `image-classification` de la libreria transformers.
- Exportacion a ONNX, lo que permite inferencia en entornos sin PyTorch y en el navegador mediante transformers.js.
- Compatibilidad declarada con endpoints de SageMaker.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador de imagenes.
- No tiene capacidades multilingues ni de vision general (deteccion, segmentacion, captioning); solo etiqueta la raza dominante en una imagen.

## Casos de uso

- Demostracion docente de fine-tuning y despliegue: sirve para ilustrar un flujo completo de entrenamiento en SageMaker, publicacion en Hugging Face y consumo via pipeline, con tiempos y costes concretos (208 segundos facturables en `ml.g6.xlarge`).
- Clasificacion de fotos en una aplicacion de refugio de animales: dado un directorio de imagenes de adopcion, el modelo asigna una raza probable para etiquetar fichas automaticamente, con la salvedad de que solo cubre 37 razas.
- Prototipo de buscador o filtro por raza en una galeria: al ser un modelo de 27,8 M de parametros, puede ejecutarse en el navegador con transformers.js y ONNX para filtrar imagenes del lado del cliente sin enviar datos a un servidor.
- Validacion de pipelines de datos en MLOps: util como modelo de referencia para probar integraciones con SageMaker endpoints, ONNX Runtime o transformers.js antes de sustituirlo por un clasificador de produccion.
- Ejercicio de evaluacion de modelos pequenos: permite medir precision, latencia y consumo en CPU/GPU con un modelo de menos de 30 M de parametros, como base para comparar estrategias de cuantizacion o exportacion.
- Clasificacion rapida en dispositivos de borde: por su tamano reducido, es viable en Raspberry Pi o moviles mediante ONNX Runtime, para tareas de etiquetado offline de fotos de mascotas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Precision de validacion | 93,2% | Sobre 370 imagenes de validacion (particion 80/20 de Oxford-IIIT Pet) |
| Epocas | 5 | Entrenamiento en SageMaker |
| Tiempo facturable | 208 segundos | Instancia ml.g6.xlarge |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de imagenes. Tampoco se aportan metricas por clase, matriz de confusion ni comparacion con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 27,8 M de parametros (unos 111 MB de pesos), mas el espacio de activaciones para lotes pequenos; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o baja latencia, cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y dispositivos de borde.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js en navegador, SageMaker endpoints (compatibilidad declarada), y servidores de inferencia que acepten ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por imagen en CPU moderna y aun menor en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitsori/pets-convnext-sagemaker | 27,8 M | Clasificacion 37 razas | 93,2% (validacion propia) | CC BY-SA 4.0 | Hugging Face, ONNX, SageMaker |
| facebook/convnext-tiny-224 | ~28 M | Clasificacion ImageNet-1k (1000 clases) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Modelos timm ConvNeXt tiny preentrenados | ~28 M | Clasificacion ImageNet | no disponible en esta ficha | no disponible en esta ficha | Hugging Face / timm |

La comparacion con alternativas especificas de clasificacion de razas de Oxford-IIIT Pet no esta disponible en la informacion proporcionada. El modelo base `facebook/convnext-tiny-224` es el referente natural, pero no se han publicado en esta ficha sus metricas ni su licencia.

## Limitaciones y advertencias

- El modelo solo reconoce 37 razas concretas; cualquier otra raza o animal sera forzado a una de esas clases, con alta probabilidad de error.
- Entrenado con solo 1.480 imagenes y 5 epocas; la precision del 93,2% procede de una unica particion de validacion de 370 imagenes, sin validacion cruzada ni metricas por clase, por lo que puede no generalizar bien a dominios distintos (iluminacion, angulos, fondos, razas mezcladas).
- No se documentan sesgos especificos, pero el dataset Oxford-IIIT Pet tiene una distribucion limitada de razas y procedencias, lo que puede introducir sesgos hacia las clases mejor representadas.
- Riesgo de alucinacion en el sentido de asignar una etiqueta con alta confianza a imagenes que no contienen perros ni gatos; no hay clase "desconocido".
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones antes de uso comercial.
- No hay informacion sobre cuantizaciones, latencia, throughput ni soporte de idiomas; el modelo no procesa texto.
- El autor lo publica como demostracion de clase, no como modelo de produccion; no hay garantias de mantenimiento ni de calidad.
- El dataset original (Parkhi et al., CVPR 2012) esta bajo CC BY-SA 4.0, lo que condiciona tambien el uso de los pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kitsori/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Referencia del dataset (Parkhi et al., "Cats and Dogs", CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentacion de transformers (pipeline image-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.ImageClassificationPipeline
- transformers.js: https://huggingface.co/docs/transformers.js
