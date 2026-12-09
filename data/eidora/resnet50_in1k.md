# EIDORA/ResNet50_IN1k

## Resumen

ResNet50_IN1k es un paquete ONNX publicado por EIDORA que expone el conocido modelo convolucional ResNet-50 de TorchVision (pesos `IMAGENET1K_V2`) como extractor de características de imagen. En lugar de devolver las 1.000 puntuaciones de clase de ImageNet, el paquete entrega un vector de embedding de 2.048 dimensiones por imagen, obtenido tras el pooling global promedio y normalizado con L2. El modelo subyacente es una red convolucional residual de 50 capas descrita en el artículo "Deep Residual Learning for Image Recognition" (He et al., CVPR 2016).

El interés de este artefacto es práctico: permite usar un backbone visual sobradamente conocido para tareas de comparación y agrupamiento visual sin necesidad de reentrenar ni de gestionar el pipeline de preprocesado a mano. EIDORA integra en el paquete la preparación de la imagen (redimensionado del lado corto a 232 píxeles, recorte central a 224 × 224, interpolación bilineal, formato NCHW y normalización con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`).

El paquete está pensado como línea base de comparación frente a otros extractores visuales como AlexNet, DINO o CLIP, y se distribuye en formato ONNX (opset 17) con ejecución declarada sobre CUDA, CoreML y CPU. No es un modelo generativo ni un clasificador listo para producción: es un extractor de embeddings para similitud coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con conexiones residuales (ResNet-50) |
| Parametros totales | no disponible en la informacion proporcionada (ResNet-50 estándar: ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible; el paquete se publica en float32 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | `other` según la configuración de EIDORA; el software TorchVision es BSD-3-Clause, pero la model card no establece una licencia global para los pesos preentrenados |
| Formato de pesos | ONNX (opset 17), float32 |
| Dimension de embedding | 2.048 |
| Tamano de entrada | `[batch, 3, 224, 224]` |
| Tensor de entrada | `pixel_values` (float32) |
| Tensor de salida | `embedding` (float32, `[batch, 2048]`) |
| Pooling | `global_average_pool` |
| Normalizacion y comparacion | Normalización L2; similitud coseno |
| Execution providers declarados | CUDA, CoreML, CPU |
| Version del paquete | 0.2.0 |
| Version mínima de EIDORA | 0.1.0 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clásica: un tronco convolucional profundo organizado en bloques residuales con atajos de identidad, que permite entrenar redes muy profundas mitigando el problema del desvanecimiento del gradiente. El paquete EIDORA toma las activaciones tras el pooling global promedio, es decir, la representación de 2.048 dimensiones previa a la capa de clasificación, y las normaliza con L2. No se añade una nueva cabeza de clasificación ni se reentrena el modelo.

Los pesos corresponden exactamente a `ResNet50_Weights.IMAGENET1K_V2` de TorchVision, entrenados con la receta mejorada de TorchVision sobre ImageNet-1K para clasificación supervisada en 1.000 categorías. La model card advierte explícitamente de que los detalles de entrenamiento de los pesos V1 no describen este artefacto. No se documenta en la información disponible ningún proceso de RLHF, ajuste fino adicional ni innovación técnica más allá del propio diseño residual.

## Capacidades

- Extracción de embeddings visuales: genera un vector de 2.048 dimensiones por imagen, normalizado con L2.
- Comparación de imágenes mediante similitud coseno sobre los embeddings resultantes.
- Agrupamiento y exploración visual: útil para descubrir agrupaciones amplias en colecciones de fotografías, imágenes de objetos e ilustraciones digitalizadas.
- Línea base de comparación frente a otros extractores (AlexNet, DINO, CLIP) en experimentos de representación visual.
- Preprocesado integrado: gestiona orientación EXIF, conversión a RGB, fondo negro para transparencias, redimensionado y normalización.
- Ejecución en varios backends mediante ONNX Runtime: CUDA, CoreML y CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un extractor de características de imagen.

## Casos de uso

- Búsqueda visual por similitud: indexar una colección de imágenes calculando sus embeddings de 2.048 dimensiones y recuperar las más parecidas mediante similitud coseno, aprovechando que el modelo ya entrega vectores normalizados listos para comparar.
- Deduplicación y control de calidad de catálogos: detectar imágenes repetidas o casi idénticas en un repositorio de fotografías de producto comparando distancias coseno entre embeddings.
- Organización de archivos fotográficos: agrupar automáticamente colecciones personales o de archivo en clústeres visuales amplios para facilitar la revisión manual, sin depender de metadatos.
- Línea base en experimentos de visión: comparar la calidad de las representaciones de ResNet-50 frente a DINO o CLIP antes de invertir en un modelo más costoso, usando el mismo pipeline de preprocesado.
- Detección de duplicados en digitalización de ilustraciones: procesar lotes de imágenes escaneadas (TIFF, PNG) y señalar posibles duplicados o variantes de una misma ilustración.
- Prototipado rápido en aplicaciones de escritorio o móvil: al ejecutarse sobre CoreML y CPU vía ONNX Runtime, permite integrar búsqueda visual en aplicaciones locales sin infraestructura GPU dedicada.
- Filtrado previo en pipelines de anotación: preagrupar imágenes visualmente similares para que los anotadores revisen lotes homogéneos, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, precisión de clasificación ni comparativas numéricas con otros extractores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una ResNet-50 en float32 se puede estimar en torno a 1-2 GB con lotes pequeños, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no se especifican; los execution providers declarados son CUDA, CoreML y CPU, por lo que cualquier GPU compatible con CUDA o con CoreML en Apple Silicon es apta en principio.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo (repo de 0,1 GB), aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime con los execution providers CUDA, CoreML y CPU; integración a través de la aplicación EIDORA (versión mínima 0.1.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50_IN1k (EIDORA) | no disponible (~25,6 M en ResNet-50 estándar) | 224 × 224 | 2.048 | `other` (sin licencia global clara para pesos) | ONNX en Hugging Face |
| AlexNet | no disponible en la informacion | no disponible | no disponible | no disponible | mencionado como comparador en la model card |
| DINO | no disponible en la informacion | no disponible | no disponible | no disponible | mencionado como comparador en la model card |
| CLIP | no disponible en la informacion | no disponible | no disponible | no disponible | mencionado como comparador en la model card |

La model card cita AlexNet, DINO y CLIP como referencias de comparación, pero no aporta especificaciones ni métricas de estos modelos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo fue entrenado para las categorías de ImageNet y puede pasar por alto detalles pequeños pero importantes en colecciones especializadas.
- Las agrupaciones en una proyección no establecen por sí mismas sujeto, autoría, fecha ni procedencia compartidos; hay que inspeccionar las imágenes originales para interpretar las similitudes.
- Los bordes, fondos, daños y la calidad de reproducción pueden afectar a las similitudes calculadas.
- Solo se lee el primer fotograma de imágenes animadas y la primera página de imágenes multipágina (GIF, TIFF); el resto debe exportarse como archivos separados.
- El recorte central de 224 × 224 puede excluir la zona de interés si esta queda fuera del centro; conviene revisar el encuadre o ajustar los controles avanzados.
- La licencia es `other`: el software TorchVision es BSD-3-Clause, pero la información del checkpoint no establece una licencia global para los pesos preentrenados. Hay que verificar los términos upstream y de los datos antes de reutilizar o redistribuir.
- No es un clasificador ni un modelo generativo: no produce etiquetas ni texto, solo embeddings.
- No se documentan sesgos específicos ni tasas de error en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/ResNet50_IN1k
- Configuración del paquete: https://huggingface.co/EIDORA/ResNet50_IN1k/blob/main/config.yaml
- Artículo de referencia (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
- Documentación de ResNet-50 en TorchVision: https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet50.html
- Pesos preentrenados IMAGENET1K_V2: https://download.pytorch.org/models/resnet50-11ad3fa6.pth
- Sitio web de EIDORA: https://www.eidora.org/
