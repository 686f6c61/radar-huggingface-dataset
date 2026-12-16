# mobilint/deeplabv3_resnet50_voc_vainf

## Resumen

`deeplabv3_resnet50_voc_vainf` es un modelo de segmentación semántica de imágenes publicado por Mobilint, derivado del repositorio DeepLabV3Plus-Pytorch de VainF. Implementa la arquitectura DeepLabV3 con backbone ResNet-50 y está entrenado para segmentación semántica sobre el conjunto de datos Pascal VOC 2012. El modelo se distribuye en formato ONNX y en el formato propietario MXQv7 de Mobilint, orientado a su acelerador Aries-RB.

A diferencia de los modelos generativos, esta ficha describe un modelo discriminativo de visión por computador cuya tarea es asignar una clase semántica a cada píxel de una imagen. Su relevancia actual reside en que sirve como referencia de validación para la cadena de herramientas de Mobilint: la model card documenta una comprobación de release (versión 1.5.1) con un mIoU de 0,76899 sobre 1449 muestras de Pascal VOC 2012, y una retención de precisión del 99,99 % respecto al modelo original.

El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3 con backbone ResNet-50 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 con modos single, multi, global4 y global8) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX y MXQv7 (formato propietario de Mobilint) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepLabV3, un codificador-decoder para segmentación semántica que emplea un backbone ResNet-50 para extraer características y módulos de convolución dilatada (atrous convolution) con agrupación de contexto multi-escala para capturar información a distintas resoluciones. La fuente del modelo es el repositorio `VainF/DeepLabV3Plus-Pytorch`, según indica la model card.

No se especifican en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino adicionales. La evaluación documentada se realizó sobre el conjunto de validación de Pascal VOC 2012 (1449 muestras) con el protocolo `voc2012-crop513-miou@1`, obteniendo un mIoU de 0,76899. El modelo se compiló para el acelerador Aries-RB con los modos de inferencia `single`, `multi`, `global4` y `global8`, y se reporta una retención de precisión del 99,99 % en mIoU respecto al modelo de referencia.

## Capacidades

- Segmentación semántica de imágenes: asigna una clase a cada píxel de la imagen de entrada.
- Clasificación de píxeles en las 20 clases de objetos más la clase de fondo propias de Pascal VOC 2012.
- Inferencia en el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Exportación a ONNX para despliegue en otros entornos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al tratarse de un modelo puramente visual y discriminativo.

## Casos de uso

- Segmentación de escenas en sistemas de visión embebida: el modelo puede procesarse en el acelerador Aries-RB con los modos de inferencia documentados para etiquetar píxeles en tiempo real en aplicaciones de robótica o automoción.
- Validación de la cadena de herramientas de Mobilint: sirve como modelo de referencia para comprobar que la compilación a MXQv7 mantiene la precisión (retención del 99,99 % en mIoU) tras el proceso de conversión.
- Preprocesado para pipelines de análisis de imágenes: la máscara semántica generada puede alimentar etapas posteriores de detección, seguimiento o medición de áreas en imágenes aéreas o de satélite.
- Segmentación de objetos en imágenes de interior para aplicaciones de realidad aumentada, donde la máscara por píxel permite superponer elementos virtuales respetando los límites de los objetos.
- Investigación y benchmarking de segmentación semántica: el mIoU de 0,76899 sobre Pascal VOC 2012 permite comparar variantes de cuantización o de compilación frente a la línea base.
- Integración en servicios de análisis documental o médico como módulo de segmentación previo, siempre que las clases de VOC sean suficientes para la tarea.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| Pascal VOC 2012 | mIoU | 0,76899 | 1449 muestras (val) |
| Retencion tras compilacion | mIoU | 99,99 % | respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el fichero MXQ pesa 59.814.426 bytes, por lo que la huella en memoria es reducida y compatible con GPUs de consumo.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; para ejecución en GPU convencional se puede usar la exportación ONNX en cualquier GPU con soporte CUDA, incluidas RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo (inferior a 100 MB).
- Opciones de despliegue: runtime de Mobilint para Aries-RB, ONNX Runtime para la variante ONNX, y cualquier framework que soporte el formato MXQv7.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deeplabv3_resnet50_voc_vainf | DeepLabV3 + ResNet-50 | no disponible | no aplica | mIoU 0,76899 en VOC 2012 | MIT | Hugging Face (Mobilint) |
| DeepLabV3Plus-Pytorch (VainF) | DeepLabV3+ + ResNet | no disponible | no aplica | no disponible en esta ficha | MIT | GitHub |
| Otras variantes DeepLabV3 | DeepLabV3 | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para las clases de Pascal VOC 2012; no generaliza a clases fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos específicos, pero al derivar de un dataset académico de imágenes puede heredar los sesgos de composición de VOC.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de segmentaciones erróneas en imágenes fuera de distribución.
- La licencia MIT permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- El formato MXQv7 es propietario de Mobilint y requiere su cadena de herramientas; para otros entornos debe usarse la exportación ONNX.
- No se especifican requisitos de resolución de entrada ni el protocolo de preprocesado más allá del crop 513 documentado en la evaluación.
- La model card no detalla el proceso de entrenamiento ni los hiperparámetros, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3_resnet50_voc_vainf
- Repositorio fuente (VainF/DeepLabV3Plus-Pytorch): https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3_resnet50_voc_vainf
