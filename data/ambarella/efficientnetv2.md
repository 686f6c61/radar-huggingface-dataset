# Ambarella/EfficientNetV2

## Resumen

EfficientNetV2 es una familia de redes neuronales convolucionales para clasificacion de imagenes propuesta en el paper *EfficientNetV2: Smaller Models and Faster Training* (Tan y Le, 2021, arXiv:2104.00298). Ambarella publica en Hugging Face una adaptacion de la variante EfficientNetV2-S, obtenida a partir de los pesos de referencia de torchvision (`efficientnet_v2_s`, pesos `IMAGENET1K_V1`) y entrenada sobre ImageNet. El modelo resuelve el problema de clasificacion de imagenes a 3x384x384 con un compromiso entre precision, latencia de inferencia y velocidad de convergencia.

El repositorio combina el modelo en formato PyTorch con binarios precompilados para el SDK Cooper de Ambarella (versiones 3.0.0 y 3.0), orientados a los SoC N1-655, X7, CV7, CV72 y CV75. Esta doble distribucion (pesos PyTorch y binarios de despliegue embebido) es relevante ahora para desarrolladores de vision por computador industrial y de borde que necesitan validar el modelo en escritorio y desplegarlo en hardware especifico sin reconvertir el grafo por su cuenta.

El repo ocupa aproximadamente 0,1 GB y no incluye informacion sobre licencia, idiomas ni pipeline en la metadata de Hugging Face. El modelo es un clasificador puro: no es un modelo generativo, no soporta texto, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNetV2-S (bloques fused-MBConv, convoluciones con factor de expansion y squeeze-and-excitation), implementacion de referencia `torchvision.models.efficientnet_v2_s` |
| Parametros totales | El modelo del paper EfficientNetV2-S tiene 21,5 M de parametros; el dato exacto de estos pesos no se indica en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; resolucion de entrada 3x384x384) |
| Tipos de cuantizacion | No se indica cuantizacion de pesos en la model card; los binarios de Ambarella usan compresion `Activation_fp16` (activaciones en fp16) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pth de origen torchvision) y binarios `.bin` especificos de Cooper SDK para N1-655, X7, CV7, CV72 y CV75 |

## Arquitectura y entrenamiento

EfficientNetV2-S es una red convolucional compuesta por bloques fused-MBConv. A diferencia de EfficientNetV1, el paper introduce reglas de escalado mejoradas y optimizaciones conscientes del entrenamiento: el uso de fused-MBConv reduce el coste de las etapas tempranas a cambio de menos operaciones no aceleradas, y el entrenamiento progresivo de la resolucion acelera la convergencia. La entrada es una imagen RGB de 384x384 píxeles (3x384x384) y la salida es una distribucion sobre las clases de ImageNet en la implementacion de referencia.

Los pesos proceden de los checkpoints oficiales de torchvision (`EfficientNet_V2_S_Weights.IMAGENET1K_V1`) entrenados sobre ImageNet. La model card no describe datos de entrenamiento propios de Ambarella, ni numero de tokens, ni procesos de RLHF o DPO (no aplicables a un clasificador). La aportacion de Ambarella se limita a la conversion y empaquetado de los binarios para su SDK Cooper y sus SoC, con activaciones en fp16.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet a resolucion 3x384x384.
- Extraccion de caracteristicas visuales como backbone de pipelines de vision (deteccion, segmentacion, clasificacion de dominio especifico) mediante transferencia de aprendizaje.
- Ejecucion en hardware de borde Ambarella (N1-655, X7, CV7, CV72, CV75) mediante binarios del Cooper SDK.
- Inferencia en PyTorch en estaciones de trabajo y servidores.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Clasificacion de imagenes en produccion con PyTorch: cargar el modelo con `torchvision` y los pesos IMAGENET1K_V1, redimensionar las entradas a 384x384 y obtener etiquetas de 1000 clases de ImageNet en tiempo real en un servidor con GPU.
- Despliegue en camaras y dispositivos de borde Ambarella: usar los binarios `.bin` precompilados para N1-655, X7, CV7, CV72 o CV75 junto con Cooper SDK 3.0.0 y Cooper Foundry 3.0, evitando recompilar el grafo en el dispositivo.
- Backbone para clasificacion de dominio especifico: partir de los pesos ImageNet y aplicar transferencia de aprendizaje o fine-tuning sobre un dataset propio (defectos industriales, especies, productos) con un coste de entrenamiento menor que desde cero.
- Moderacion de contenido visual: clasificar imagenes recibidas por un servicio antes de su almacenamiento o publicacion, usando la salida de ImageNet como filtro de primera pasada.
- Automatizacion de inspeccion industrial: conectado a una camara en la linea de produccion, clasificar estado de piezas en tiempo real sobre el hardware Ambarella, con latencia determinada por el SoC elegido.
- Pipeline de etiquetado asistido: ejecutar el modelo en lote sobre un almacen de imagenes para generar etiquetas preliminares que despues revisa un anotador humano.
- Extraccion de embeddings para busqueda visual: usar las capas previas a la cabeza de clasificacion como vector de caracteristicas para indexar y recuperar imagenes similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de EfficientNetV2 (arXiv:2104.00298) reporta cifras para EfficientNetV2-S, pero la model card y la metadata del repositorio de Ambarella no incluyen tablas de resultados que puedan atribuirse a estos pesos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: unos 0,1 GB para pesos en fp32 (21,5 M de parametros) mas activaciones. Con entradas de 384x384 y lotes pequenos, el consumo tipico es de 1 a 2 GB, por lo que cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas (GTX 1650, RTX 3050, RTX 4090) es suficiente; para lotes grandes y alto throughput, A100/H100 o L40S escalan mejor.
- Cabe en GPU de consumo: si, en todas las NVIDIA modernas; tambien en CPU con latencias mayores.
- Opciones de despliegue: PyTorch y torchvision en servidor o escritorio; binarios Cooper SDK 3.0.0 / Cooper Foundry 3.0 en los SoC Ambarella N1-655, X7, CV7, CV72 y CV75. No se distribuyen pesos en GGUF, ONNX ni TensorRT en el repositorio.
- Latencia y throughput: no disponible en la model card; dependen del SoC o GPU, del lote y de la resolucion de entrada (3x384x384).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNetV2-S (Ambarella) | 21,5 M (segun el paper) | Imagen 3x384x384 | No disponible en el repo | No disponible | PyTorch + binarios Cooper |
| EfficientNetV2-S (torchvision / IMAGENET1K_V1) | 21,5 M | Imagen 3x384x384 | Metricas de ImageNet en documentacion de torchvision | BSD-3-Clause (torchvision) | PyTorch mediante `torchvision` |
| ResNet-50 | 25,6 M | Imagen 3x224x224 | Top-1 de ImageNet inferior a EfficientNetV2-S segun el paper | Pesos con licencia propia de NVIDIA/PyTorch | PyTorch, ONNX, TensorRT |
| ConvNeXt-T | 28,6 M | Imagen 3x224x224 | Top-1 de ImageNet comparable en el rango 80-83 % segun publicacion de ConvNeXt | MIT (pesos de meta) | PyTorch, ONNX |

Las metricas de rendimiento de los modelos comparados proceden de sus respectivas publicaciones y no se han verificado contra estos pesos concretos.

## Limitaciones y advertencias

- Sesgos conocidos: es un clasificador ImageNet; hereda los sesgos de las clases y la distribucion del dataset, y puede fallar en dominios muy distintos (imagenes medicas, industriales o nocturnas).
- Riesgo de alucinacion: no aplica como tal, pero puede asignar una de las 1000 clases con alta confianza a imagenes que no pertenecen a ninguna, por lo que conviene calibrar umbrales o entrenar una cabeza propia.
- Limitaciones de entrada: acepta imagenes de 3x384x384 fijas o redimensionadas; no soporta texto, audio ni video secuencial sin procesamiento externo.
- Licencia no disponible en la metadata de Hugging Face: antes de un uso comercial hay que verificar los terminos de los pesos originales de torchvision y las condiciones del Cooper SDK de Ambarella.
- Los binarios Cooper son especificos de las plataformas listadas (N1-655, X7, CV7, CV72, CV75); no son portables a otros SoC sin reconversion.
- El repo tiene 49 descargas y 0 likes, sin issues ni discusion documentada: el soporte comunitario es practicamente inexistente.
- La model card no documenta la precision real de estos pesos ni el proceso de conversion a los binarios embedded.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Ambarella/EfficientNetV2
- Paper original (arXiv:2104.00298): https://arxiv.org/abs/2104.00298
- Implementacion de referencia en torchvision: https://pytorch.org/vision/stable/models/generated/torchvision.models.efficientnet_v2_s.html
- Pesos originales IMAGENET1K_V1: https://download.pytorch.org/models/efficientnet_v2_s-dd5fe13b.pth
- Dataset ImageNet: https://image-net.org
- Binario N1-655: https://huggingface.co/Ambarella/EfficientNetV2/blob/main/n1-655_efficientnet_v2_s_act16.bin
- Binario X7: https://huggingface.co/Ambarella/EfficientNetV2/blob/main/x7_efficientnet_v2_s_act16.bin
- Binario CV7: https://huggingface.co/Ambarella/EfficientNetV2/blob/main/cv7_efficientnet_v2_s_act16.bin
- Binario CV72: https://huggingface.co/Ambarella/EfficientNetV2/blob/main/cv72_efficientnet_v2_s_act16.bin
- Binario CV75: https://huggingface.co/Ambarella/EfficientNetV2/blob/main/cv75_efficientnet_v2_s_act16.bin
