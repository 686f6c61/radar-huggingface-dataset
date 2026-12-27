# Ambarella/ResNet

## Resumen

Ambarella/ResNet es un repositorio de Hugging Face publicado por Ambarella que distribuye la variante ResNet-50 (implementación ResNet50_v1.5 de torchvision) adaptada y comprimida para el hardware de visión de Ambarella. ResNet es una familia de redes neuronales convolucionales profundas que introdujo las conexiones residuales (skip connections), lo que permitió entrenar de forma estable arquitecturas muy profundas. El repositorio actúa como catálogo de artefactos binarios optimizados para varios SoC de Ambarella (N1-655, X7, CV7, CV72, CV75) bajo su SDK Cooper.

El modelo base es una red convolucional de 50 capas entrenada sobre ImageNet a resolución 3x224x224, con los pesos originales de ResNet50_Weights.IMAGENET1K_V2. Se usa habitualmente como línea base de clasificación y como backbone para detección de objetos, segmentación y reidentificación. La relevancia de esta ficha radica en que los binarios permiten desplegar ResNet-50 en dispositivos de borde con aceleración específica, no en un nuevo modelo de propósito general.

No dispone de información de licencia, idiomas, pipeline de Hugging Face ni resultados de benchmarks propios en el repositorio; el uso está condicionado por la compatibilidad con el SDK Cooper y el hardware Ambarella.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con conexiones residuales (ResNet-50, ResNet50_v1.5 de torchvision) |
| Parametros totales | No disponible en la información proporcionada (ResNet-50 estándar ronda los 25,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 3x224x224) |
| Tipos de cuantizacion | Amba_optimized (optimización propietaria de Ambarella) y Activation_fp16 |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes) |
| Licencia | No disponible |
| Formato de pesos | Binarios propietarios por dispositivo (.bin); pesos de referencia torchvision en .pth |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional de 50 capas con bloques residuales de cuello de botella, diseñada para mitigar el problema de degradación en redes profundas mediante conexiones de identidad. Esta variante concreta sigue la implementación ResNet50_v1.5 de torchvision y parte de los pesos ResNet50_Weights.IMAGENET1K_V2, entrenados sobre ImageNet con la receta mejorada de torchvision. El modelo card no detalla el número de tokens ni la composición del dataset más allá de la referencia a ImageNet, ni indica fases de ajuste fino adicionales.

La innovación relevante en este repositorio no está en la arquitectura sino en la compilación y optimización de los pesos para el SDK Cooper (versión 3.0.0) y Cooper Foundry (versión 3.0) de Ambarella. Se ofrecen dos variantes de compresión por cada dispositivo: Amba_optimized y Activation_fp16. El modelo opera con entradas RGB de 3x224x224 y produce las salidas de clasificación de ImageNet (1000 clases en la configuración estándar; no explícito en el modelo card).

## Capacidades

- Clasificación de imágenes entrenada sobre ImageNet (3x224x224, salida estándar de 1000 clases según ImageNet).
- Extracción de características (backbone) para detección de objetos, segmentación y reidentificación, tal como indica el modelo card.
- Ejecución optimizada en dispositivos de borde de Ambarella: N1-655, X7, CV7, CV72 y CV75.
- Dos modos de compresión disponibles: Amba_optimized y Activation_fp16.
- Integración con Cooper SDK 3.0.0 y Cooper Foundry 3.0.
- No se documentan en el repositorio capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe ni visión generalista.

## Casos de uso

- Clasificación de objetos en cámaras de vigilancia: los binarios para CV7, CV72 y CV75 permiten desplegar ResNet-50 en el propio SoC de la cámara para clasificar escenas o alertas sin enviar imagen a la nube, aprovechando la optimización Amba_optimized.
- Backbone para detección en pipelines de borde: ResNet-50 se emplea como extractor de características en detectores como Faster R-CNN o RetinaNet; las variantes N1-655 o X7 sirven cuando el dispositivo requiere latencia baja sin GPU.
- Reidentificación de personas o vehículos: el modelo card indica uso como backbone en re-identification; el embedding de ResNet-50 puede alimentar un clasificador ligero adicional en borde.
- Segmentación semántica en dispositivos embebidos: combinado con una cabeza de segmentación ligera, encaja en hardware Ambarella con presupuesto de cómputo limitado.
- Clasificación en drones o dispositivos con restricciones de consumo: ResNet-50 frente a backbones más pesados ofrece una relación precisión-coste razonable, y los binarios Activation_fp16 pueden ser adecuados cuando se requiere mayor fidelidad numérica.
- Validación de pipelines de compilación: comparar las salidas de Amba_optimized y Activation_fp16 en el dispositivo frente a la referencia torchvision para verificar que la cuantización no degrade la precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de precisión top-1/top-5, latencia ni throughput para los distintos dispositivos y modos de compresión. La precisión de referencia habría que consultarla en la documentación de torchvision para ResNet50_Weights.IMAGENET1K_V2, que no se incluye aquí.

## Requisitos de hardware

- Hardware objetivo: SoC Ambarella N1-655, X7, CV7, CV72 y CV75. Los binarios no están orientados a GPU convencional.
- GPU consumidora: no aplica para los artefactos distribuidos; los pesos de referencia torchvision pueden ejecutarse en RTX 4090 o inferiores, pero no es el propósito del repositorio.
- VRAM estimada: no disponible para los binarios Ambarella; para ResNet-50 en FP32 con torchvision, una GPU con 4-8 GB suele ser suficiente, pero es una estimación general no confirmada en el repositorio.
- Despliegue: Cooper SDK 3.0.0 / Cooper Foundry 3.0 para los binarios; PyTorch y torchvision para la implementación de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambarella/ResNet (ResNet-50) | No disponible (ResNet-50 estándar ~25,6 M) | Imagen 3x224x224 | No disponible | Hugging Face, binarios para hardware Ambarella |
| ResNet-50 torchvision (referencia) | ~25,6 M | Imagen 3x224x224 | BSD-3 (según torchvision) | PyTorch Hub / torchvision |
| ResNet-101 torchvision | ~44,5 M | Imagen 3x224x224 | BSD-3 (según torchvision) | PyTorch Hub / torchvision |
| EfficientNet-B0 | ~5,3 M | Imagen 3x224x224 | Licencia del proyecto EfficientNet (Apache/BSD según versión) | torchvision |

No se dispone de comparativas de rendimiento de los binarios Ambarella frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara licencia, por lo que el uso comercial debe consultarse con Ambarella antes de integrarlo.
- Los binarios (.bin) son propietarios y dependen del SDK Cooper 3.0.0/3.0 y de hardware Ambarella; no son portables a otras plataformas.
- El modelo está especializado en clasificación/backbone visual; no procesa texto, no admite contexto largo ni tool calling.
- Entrenado sobre ImageNet, lo que conlleva los sesgos habituales de ese dataset y un dominio limitado a clasificación cerrada.
- No se publican métricas de degradación de precisión tras la optimización Amba_optimized ni tras la conversión a Activation_fp16.
- Sesgos, riesgos de alucinación y limitaciones idiomáticas no son aplicables del mismo modo a un modelo de visión, pero la información publicada es escasa.
- Repositorio con 28 descargas y 0 likes en el momento de la consulta, con documentación mínima: verificar la versión del firmware y del SDK antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/ResNet
- Paper original ResNet: https://arxiv.org/abs/1512.03385
- Implementación de referencia torchvision ResNet-50: https://pytorch.org/vision/stable/models/generated/torchvision.models.resnet50.html
- Pesos ResNet50_Weights.IMAGENET1K_V2: https://download.pytorch.org/models/resnet50-11ad3fa6.pth
- Dataset ImageNet: https://image-net.org
- Binarios para N1-655 (Amba_optimized): https://huggingface.co/Ambarella/ResNet/blob/main/n1-655_resnet_v1.5_50_amba_optimized.bin
- Binarios para N1-655 (Activation_fp16): https://huggingface.co/Ambarella/ResNet/blob/main/n1-655_resnet_v1.5_50_act16.bin
- Binarios para X7 (Amba_optimized): https://huggingface.co/Ambarella/ResNet/blob/main/x7_resnet_v1.5_50_amba_optimized.bin
- Binarios para X7 (Activation_fp16): https://huggingface.co/Ambarella/ResNet/blob/main/x7_resnet_v1.5_50_act16.bin
- Binarios para CV7 (Amba_optimized): https://huggingface.co/Ambarella/ResNet/blob/main/cv7_resnet_v1.5_50_amba_optimized.bin
- Binarios para CV7 (Activation_fp16): https://huggingface.co/Ambarella/ResNet/blob/main/cv7_resnet_v1.5_50_act16.bin
- Binarios para CV72 (Amba_optimized): https://huggingface.co/Ambarella/ResNet/blob/main/cv72_resnet_v1.5_50_amba_optimized.bin
- Binarios para CV72 (Activation_fp16): https://huggingface.co/Ambarella/ResNet/blob/main/cv72_resnet_v1.5_50_act16.bin
- Binarios para CV75 (Amba_optimized): https://huggingface.co/Ambarella/ResNet/blob/main/cv75_resnet_v1.5_50_amba_optimized.bin
- Binarios para CV75 (Activation_fp16): https://huggingface.co/Ambarella/ResNet/blob/main/cv75_resnet_v1.5_50_act16.bin
