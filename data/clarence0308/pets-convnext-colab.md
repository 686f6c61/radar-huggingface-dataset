# Clarence0308/pets-convnext-colab

## Resumen

El modelo `Clarence0308/pets-convnext-colab` es un clasificador de imagenes de 37 razas de perros y gatos, obtenido mediante fine-tuning de `facebook/convnext-tiny-224` sobre el dataset Oxford-IIIT Pet. Lo desarrolla el usuario Clarence0308 como demostracion practica para una asignatura de computacion distribuida, con un entrenamiento realizado finalmente en una GPU T4 de Google Colab tras rechazarse la cuota de SageMaker.

Se trata de un modelo de vision puro basado en la arquitectura ConvNeXt en su variante "tiny", con 27.848.581 parametros totales y una resolucion de entrada de 224x224 pixeles. No es un modelo de lenguaje ni procesa texto: su unica tarea es asignar una de las 37 etiquetas de raza a una imagen dada.

Su relevancia es limitada en terminos de investigacion, pero resulta util como ejemplo didactico de pipeline completo de fine-tuning, exportacion a ONNX y despliegue con transformers.js. La validacion alcanza un 92,2% de accuracy sobre un split de 370 imagenes, un resultado razonable para un entrenamiento de solo 3 epocas con 1.480 imagenes de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante tiny, 224x224) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (existe exportacion ONNX; cuantizaciones no documentadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | image-classification (37 clases) |
| Dataset de entrenamiento | timm/oxford-iiit-pet |
| Modelo base | facebook/convnext-tiny-224 |
| Resolucion de entrada | 224x224 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea ConvNeXt, una red convolucional pura modernizada que incorpora ideas de los transformers (depthwise convolutions de 7x7, normalizacion LayerNorm, activaciones GELU y estructura de bloques invertidos). La variante tiny de ConvNeXt dispone de aproximadamente 28 millones de parametros, lo que la situa en el rango de modelos ligeros aptos para inferencia en CPU y GPU de consumo.

El fine-tuning se realizo durante 3 epocas sobre el split estratificado 80/20 del dataset Oxford-IIIT Pet, con 1.480 imagenes de entrenamiento y 370 de validacion. No se documenta el uso de aumento de datos, optimizador, learning rate ni tecnicas de regularizacion. Tampoco se menciona RLHF, DPO ni etapas de alineacion, algo esperable en un clasificador de imagenes. El entrenamiento se ejecuto en una GPU T4 de Colab, y el repositorio incluye exportaciones a ONNX y compatibilidad con transformers.js para despliegue en navegador o entornos serverless.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato (12 de gato y 25 de perro).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Exportacion ONNX para despliegue en entornos sin PyTorch.
- Compatibilidad con transformers.js para ejecucion en JavaScript/TypeScript (navegador o Node).
- Etiquetado compatible con SageMaker y endpoints gestionados.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo "thinking", vision multimodal ni audio.

## Casos de uso

- Demostracion docente de fine-tuning: sirve como ejemplo completo de pipeline de transfer learning sobre un modelo preentrenado, util en asignaturas de vision por computador o computacion distribuida.
- Clasificacion de fotos de mascotas en aplicaciones de consumo: una app movil o web puede etiquetar automaticamente la raza de una foto subida por el usuario, con la advertencia de que solo cubre 37 razas.
- Prototipado rapido de clasificadores de imagen: al estar exportado a ONNX y ser compatible con transformers.js, permite validar una idea de producto en el navegador sin infraestructura de servidor.
- Filtrado y organizacion de galerias fotograficas: un script puede recorrer un directorio de imagenes y agrupar por raza detectada, aprovechando el reducido tamano del modelo (0,2 GB).
- Ejemplo de despliegue en SageMaker: el tag `sagemaker` y `endpoints_compatible` indican que el modelo puede servirse como endpoint gestionado para pruebas de integracion.
- Base para experimentos de comparacion de arquitecturas: al ser ConvNeXt-tiny, permite contrastar frente a ResNet o ViT en tareas de clasificacion fina con pocos datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de validacion | 92,2% |
| Epocas de entrenamiento | 3 |
| Imagenes de entrenamiento | 1.480 |
| Imagenes de validacion | 370 |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es la accuracy de validacion del 92,2% sobre el split propio del autor, que no es directamente comparable con resultados publicados de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 110 MB para los pesos, mas activaciones; en la practica cabe en cualquier GPU con 1 GB o mas.
- VRAM estimada en FP16: alrededor de 55 MB para los pesos.
- GPU recomendadas: cualquier GPU moderna, incluidas T4, RTX 3060, RTX 4090, A100 o H100; el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU es viable para cargas moderadas.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, transformers.js (navegador), SageMaker endpoints, y potencialmente llama.cpp no aplica (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en el orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clarence0308/pets-convnext-colab | 27,8 M | 37 razas Oxford-IIIT Pet | 92,2% (validacion propia) | CC BY-SA 4.0 | Hugging Face |
| facebook/convnext-tiny-224 | 28,6 M | ImageNet-1k (1000 clases) | no disponible en esta ficha | CC BY-NC 4.0 (uso no comercial) | Hugging Face |
| ResNet-50 (torchvision) | 25,6 M | ImageNet-1k | no disponible en esta ficha | BSD-3-Clause | torchvision |
| ViT-base-patch16-224 | 86 M | ImageNet-1k | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa con los modelos base no es posible porque las tareas y los datasets difieren. El modelo aqui descrito esta especializado en razas de mascotas, mientras que los alternativos son clasificadores genericos de ImageNet. Para una comparacion justa habria que fine-tunear cada alternativa sobre el mismo split de Oxford-IIIT Pet, algo que no se ha hecho en la informacion disponible.

## Limitaciones y advertencias

- Solo reconoce 37 razas concretas; cualquier otra raza o animal sera forzado a una de las etiquetas disponibles, generando predicciones incorrectas con alta confianza.
- Entrenado con solo 1.480 imagenes y 3 epocas: riesgo elevado de sobreajuste y baja robustez ante variaciones de iluminacion, angulo, fondo u oclusion.
- El 92,2% de accuracy se mide sobre un split de validacion propio de 370 imagenes, no sobre un benchmark estandar; no es comparable con resultados publicados.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un dataset academico de imagenes de mascotas, la distribucion de razas y condiciones fotograficas puede estar sesgada.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y compartir igual, lo que obliga a licenciar las obras derivadas bajo la misma licencia.
- El modelo base `facebook/convnext-tiny-224` tiene licencia CC BY-NC 4.0 (no comercial); conviene verificar la compatibilidad de licencias antes de un uso comercial del modelo derivado.
- No apto para produccion critica sin validacion adicional: es una demostracion de clase, sin documentacion de robustez, calibracion ni evaluacion en dominios externos.
- No procesa texto ni imagenes medicas; no debe usarse para diagnostico veterinario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clarence0308/pets-convnext-colab
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Dataset en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Paper Oxford-IIIT Pet (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Paper ConvNeXt (Liu et al., 2022): https://arxiv.org/abs/2201.03545
