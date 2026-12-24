# acer78602018/document-instance-detector

## Resumen

`acer78602018/document-instance-detector` es un modelo de detección de objetos entrenado por el usuario acer78602018, orientado a Document AI y, en concreto, a la separación de instancias de documentos dentro de una imagen (document splitting). Está construido con torchvision y sigue la arquitectura Faster R-CNN, y se distribuye tanto en formato PyTorch como en ONNX, lo que facilita su integración en pipelines de inferencia tanto en entornos de investigación como en despliegues optimizados.

El modelo resuelve el problema de localizar documentos individuales dentro de una imagen que puede contener varios de ellos (por ejemplo, fotografías de escritorios, escaneos múltiples o lotes apilados), devolviendo las cajas delimitadoras correspondientes a cada instancia. Es relevante porque los pipelines de digitalización y OCR necesitan aislar cada documento antes de aplicar extracción de texto o clasificación, y este tipo de detector actúa como etapa previa de segmentación.

El repositorio ocupa aproximadamente 0,6 GB, no registra descargas ni likes en el momento de la consulta y está sujeto a acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para poder descargarlo. La licencia declarada es research-only (solo investigación), lo que condiciona de forma importante su uso en producción. No se proporcionan datos de arquitectura detallados, número de parámetros, longitud de contexto ni idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN (torchvision, object detection) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | research-only (research only) |
| Formato de pesos | PyTorch y ONNX; tamano del repositorio ~0,6 GB |
| Etiquetas adicionales | pytorch, onnx, document-ai, document-splitting, faster-rcnn, torchvision, object-detection, arxiv:2107.00396 |
| Pipeline de Hugging Face | object-detection |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un detector de objetos basado en Faster R-CNN implementado con torchvision, un detector de dos etapas que combina una red troncal de extracción de características, una red de propuestas de regiones (RPN) y cabezales de clasificación y regresión de cajas. Se publica en formato PyTorch y también convertido a ONNX, lo que sugiere la intención de desplegarlo en entornos de inferencia con motores de ejecución ONNX Runtime además de PyTorch.

El modelo está etiquetado con la referencia arXiv 2107.00396, asociada a Document AI, aunque la información disponible no detalla el conjunto de datos de entrenamiento, el número de tokens o imágenes procesadas, la resolución de las entradas, la función de pérdida, ni si se aplicaron técnicas de aumento de datos o ajuste fino. Tampoco se especifica si el entrenamiento partió de pesos preentrenados en COCO u otro dataset de detección general, ni el número de épocas, el tamaño del lote o el hardware utilizado. Todos estos datos deben considerarse no disponibles.

Una innovación destacable del artefacto es la doble exposición en PyTorch y ONNX, que permite exportar el modelo a formatos sin dependencia de PyTorch para producción. La tarea específica, document splitting, es una aplicación práctica de la detección de instancias que separa documentos individuales dentro de una imagen compuesta, algo crítico en flujos de digitalización.

## Capacidades

- Detección de instancias de documentos dentro de una imagen compuesta, devolviendo cajas delimitadoras por documento.
- Detección de objetos genérica basada en Faster R-CNN (torchvision), aplicable a tareas de localización de clases.
- Inferencia en PyTorch y exportación a ONNX para integración en runtimes optimizados.
- Etiquetado específico de Document AI y document splitting, orientado a pipelines de digitalización y OCR.
- Capacidad de procesar imágenes de entrada para localizar regiones de interés antes de etapas de OCR o clasificación.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento (etiquetas think): la información disponible no lo indica.

## Casos de uso

- Digitalización de lotes de documentos: el detector localiza cada documento dentro de una fotografía de escritorio o de una pila apilada y devuelve las cajas delimitadoras para recortar y pasar cada región a OCR. Es adecuado porque su tarea declarada es document splitting, precisamente la separación previa a la extracción de texto.
- Pré-procesado para pipelines de OCR: antes de aplicar un motor de reconocimiento de texto, el detector aísla cada documento para evitar que el OCR mezcle texto de varios documentos en un solo resultado, mejorando la calidad de la extracción.
- Indexación de archivos escaneados: en un archivo con fichas y documentos troquelados o fotografiados conjuntamente, el detector permite segmentar cada instancia y asignarle metadatos de forma automática.
- Automatización de clasificación documental: combinando el detector con un clasificador posterior, se puede segmentar cada documento y clasificarlo por tipo (factura, contrato, recibo) en un pipeline de gestión documental.
- Mejora de flujos de captura móvil: en aplicaciones de escaneo desde dispositivos móviles, el detector identifica los documentos presentes en la frame para guiar al usuario en el encuadre y recorte automático.
- Investigación en Document AI: al estar bajo licencia research-only y publicarse con referencia a arXiv 2107.00396, es un artefacto pensado para experimentación académica en tareas de segmentación y detección de documentos, no para uso comercial directo.
- Pruebas de integración de modelos ONNX: la disponibilidad de pesos ONNX permite validar pipelines de inferencia con ONNX Runtime en entornos de servidor sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay métricas de mAP, precisión, recall, IoU ni latencia reportadas en la ficha de Hugging Face ni en los metadatos consultados.

## Requisitos de hardware

- El tamaño del repositorio es de aproximadamente 0,6 GB, lo que sugiere pesos de tamaño medio dentro de la familia Faster R-CNN (ResNet-50 o similar como troncal), aunque no se especifica la troncal exacta.
- VRAM estimada para inferencia: no disponible de forma oficial; para un detector Faster R-CNN de tamaño medio con troncal ResNet-50 se suele requerir entre 2 y 4 GB de VRAM en FP32 con tamaño de lote pequeño, pero este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible; por el tamaño, cabe razonablemente en GPU de consumo como RTX 3060, RTX 3070, RTX 4090 o superiores, y en GPUs de datacenter como A100, H100 o L4. Esta afirmación es una estimación basada en el tamaño del repositorio y no en requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del artefacto (0,6 GB), pero no hay confirmación oficial.
- Opciones de despliegue: PyTorch (torchvision) y ONNX Runtime, dado que el repositorio incluye pesos en ambos formatos. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de detección de objetos de visión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acer78602018/document-instance-detector | Faster R-CNN (torchvision) | Detección de instancias de documentos | no disponible | research-only | Gated en Hugging Face |
| Detectron2 (Facebook AI) Faster R-CNN | Faster R-CNN | Detección de objetos general | Depende de la troncal | Apache 2.0 / MIT (según componente) | Público en GitHub |
| torchvision Faster R-CNN preentrenado en COCO | Faster R-CNN | Detección de objetos general | ~41,8 M (ResNet-50 FPN) | BSD-3-Clause | Público en PyTorch Hub |
| LayoutLMv3 (Microsoft) | Transformer multimodal | Comprensión de documentos (detección de layout) | ~125 M | MIT | Público en Hugging Face |

Los modelos comparables son detectores genéricos o específicos de Document AI. La ventaja de este artefacto es su especialización declarada en document splitting y su formato ONNX listo para producción, mientras que su desventaja principal frente a alternativas como Detectron2 o los modelos de torchvision es la licencia research-only y el acceso restringido, que impiden su uso comercial sin autorización expresa. No se dispone de una comparativa de rendimiento numérica porque no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- Licencia research-only: el uso comercial está restringido y requiere autorización del autor; no es apto para producción sin acuerdo explícito.
- Acceso gated: es necesario aceptar las condiciones en Hugging Face para descargar los pesos, lo que añade una dependencia de aprobación por parte del autor.
- Sin benchmarks publicados: no hay evidencia objetiva de mAP ni de latencia que permita estimar su rendimiento real.
- Sin datos de entrenamiento: se desconocen la composición del dataset, la resolución de entrada y el dominio de aplicación, lo que dificulta prever su comportamiento fuera de las condiciones para las que se entrenó.
- No se especifican idiomas soportados ni capacidad de reconocimiento de texto; el modelo detecta instancias de documentos, no lee su contenido.
- Riesgo de falsos positivos y negativos propio de los detectores de dos etapas, especialmente con documentos parcialmente ocluidos, inclinados o con bajo contraste; no hay métricas que lo cuantifiquen.
- No hay información sobre sesgos conocidos, robustez frente a dominios no vistos ni rendimiento en imágenes de baja resolución o con iluminación adversa.
- El repositorio no tiene descargas ni likes, lo que sugiere un proyecto personal sin validación comunitaria extensa; conviene desconfiar de su robustez en producción sin evaluación propia.
- La referencia arXiv 2107.00396 aparece en las etiquetas, pero no se detalla si el modelo implementa exactamente el método del artículo o si solo está inspirado en él.

## Enlaces

- Hugging Face: https://huggingface.co/acer78602018/document-instance-detector
- Referencia arXiv (etiqueta del modelo): https://arxiv.org/abs/2107.00396
- Documentación de torchvision (Faster R-CNN): https://pytorch.org/vision/stable/models.html#object-detection
- Documentación de ONNX Runtime: https://onnxruntime.ai/
