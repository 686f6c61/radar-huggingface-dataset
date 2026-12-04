# KapootXD/pets-convnext-sagemaker

## Resumen

pets-convnext-sagemaker es un modelo de clasificación de imágenes especializado en identificar 37 razas de perros y gatos, desarrollado por el usuario KapootXD como demostración para una clase de computación distribuida. Se trata de un ajuste fino (fine-tuning) del modelo base facebook/convnext-tiny-224, una red neuronal convolucional de la familia ConvNeXt, entrenada mediante un trabajo de SageMaker sobre el conjunto de datos Oxford-IIIT Pet.

El modelo resuelve una tarea acotada de visión por computador: la clasificación de raza animal a partir de una fotografía. No es un modelo generativo ni un modelo de lenguaje, sino un clasificador de imagen puro que devuelve etiquetas de raza con sus puntuaciones de confianza. Su relevancia es fundamentalmente didáctica y práctica para casos de uso muy concretos, dado que alcanza un 93,2 % de precisión en validación con un entrenamiento de solo 5 épocas y 214 segundos facturables en una instancia ml.g6.xlarge.

Con 27,8 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero y desplegable en entornos con recursos limitados. Su licencia cc-by-sa-4.0 permite uso comercial con atribución y compartir igual, y su compatibilidad con ONNX y transformers.js facilita su integración tanto en backends como en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red neuronal convolucional pura, variante tiny) |
| Parametros totales | 27.848.581 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (existe exportación ONNX, cuantización concreta no especificada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt-tiny, una arquitectura convolucional moderna que adopta decisiones de diseño inspiradas en los transformers (bloques con normalización LayerNorm, activación GELU, kernel de 7x7 en la etapa inicial y uso de depthwise convolution). La variante tiny de facebook/convnext-tiny-224 opera sobre imágenes de 224x224 píxeles y constituye el punto de partida del ajuste fino.

El entrenamiento se realizó como un trabajo de SageMaker sobre una instancia ml.g6.xlarge, durante 5 épocas, con una partición estratificada 80/20 del dataset Oxford-IIIT Pet: 1.480 imágenes de entrenamiento y 370 de validación. El tiempo facturable fue de 214 segundos. No se especifican en la información disponible detalles sobre la función de pérdida, el optimizador, la tasa de aprendizaje ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se indica si hubo RLHF/DPO, algo que no aplica a un clasificador de imagen.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perro y gato.
- Salida de etiquetas de raza con puntuaciones de confianza mediante el pipeline de image-classification de transformers.
- Inferencia en backend mediante transformers (PyTorch) y exportación a ONNX.
- Ejecución en navegador mediante transformers.js.
- Compatibilidad con endpoints de SageMaker.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación automática de fotos en refugios de animales: el modelo permite etiquetar por raza las imágenes subidas a un sistema de gestión, agilizando el registro y la publicación de animales en adopción.
- Organización de bibliotecas fotográficas: integrado en un pipeline de ingesta, clasifica imágenes de mascotas por raza para etiquetado y búsqueda posterior.
- Aplicaciones móviles o web de identificación de razas: gracias a la exportación ONNX y transformers.js, puede ejecutarse en el navegador del usuario sin enviar la imagen a un servidor.
- Filtrado y moderación de contenido en plataformas de mascotas: permite detectar y clasificar imágenes de perros y gatos en foros o marketplaces especializados.
- Demostraciones docentes de MLOps: sirve como ejemplo reproducible de entrenamiento en SageMaker, exportación a ONNX y despliegue en endpoint, con métricas acotadas y bajo coste de cómputo.
- Prototipado rápido de clasificadores de imagen: al ser un modelo ligero (27,8 M de parámetros, 0,2 GB), es adecuado como base para experimentos de fine-tuning en dominios similares.
- Automatización de inventario en tiendas de mascotas: clasificación de productos o imágenes de catálogo por raza para organización de estanterías o catálogos digitales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación (Oxford-IIIT Pet, split 80/20) | 93,2 % |
| Épocas de entrenamiento | 5 |
| Imágenes de entrenamiento | 1.480 |
| Imágenes de validación | 370 |
| Tiempo facturable de entrenamiento | 214 segundos (ml.g6.xlarge) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para el modelo de 27,8 M de parámetros; aún menor en FP16 o cuantizado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o superior funciona sin problemas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), endpoints de SageMaker, y potencialmente llama.cpp no aplica (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapootXD/pets-convnext-sagemaker | 27,8 M | Clasificación de 37 razas | Imagen 224x224 | cc-by-sa-4.0 | Hugging Face |
| facebook/convnext-tiny-224 | ~28 M | Clasificación ImageNet (1000 clases) | Imagen 224x224 | cc-by-nc-4.0 (uso no comercial) | Hugging Face |
| google/vit-base-patch16-224 | ~86 M | Clasificación ImageNet | Imagen 224x224 | Apache 2.0 | Hugging Face |
| timm/resnet50.a1_in1k | ~25 M | Clasificación ImageNet | Imagen 224x224 | Apache 2.0 | Hugging Face (timm) |

El modelo ajustado hereda la eficiencia de ConvNeXt-tiny pero se especializa en un dominio muy concreto (razas de mascotas) con solo 37 clases, lo que explica su alta precisión de validación en comparación con clasificadores genéricos de ImageNet. Frente a ViT-base, es más ligero y rápido, aunque menos versátil fuera de su dominio.

## Limitaciones y advertencias

- El modelo solo reconoce 37 razas concretas; cualquier raza fuera de esa lista se clasificará erróneamente en una de las clases conocidas.
- No es un modelo generativo: no produce texto, no razona y no responde preguntas.
- Riesgo de sesgo: el dataset Oxford-IIIT Pet tiene una distribución concreta de imágenes; el rendimiento puede degradarse con fotos de baja calidad, ángulos no habituales, oclusiones o razas mixtas.
- La precisión del 93,2 % corresponde al split de validación del autor; no hay garantía de que se mantenga en datos del mundo real.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obliga a compartir igual las obras derivadas; es necesario revisar las implicaciones para productos propietarios.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.
- El modelo se entrenó como demo de clase, sin validación externa ni pruebas de robustez documentadas; para producción se recomienda evaluar con un conjunto de datos propio.
- No hay información sobre calibración de confianza ni sobre el comportamiento ante imágenes que no contienen animales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KapootXD/pets-convnext-sagemaker
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper del dataset (Parkhi et al., CVPR 2012): https://www.robots.ox.ac.uk/~vgg/publications/2012/parkhi12a/parkhi12a.pdf
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Documentación de SageMaker: https://docs.aws.amazon.com/sagemaker/
