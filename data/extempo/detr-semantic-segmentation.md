# Extempo/detr-semantic-segmentation

## Resumen

Extempo/detr-semantic-segmentation es una copia sin modificaciones del export a Core ML que Apple publicó de DETR ResNet-50 de Facebook AI Research, un modelo de segmentación semántica y panóptica entrenado sobre el conjunto de datos COCO. El modelo original (facebook/detr-resnet-50-panoptic) emplea una arquitectura transformer sobre un backbone ResNet-50 y produce máscaras de segmentación para 182 categorías de "cosas" (objetos contables como personas, perros, tazas o sillas) y "cosas de fondo" (stuff, como pared, suelo, cielo o ventana).

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un desarrollo propio de Extempo, sino de un espejo byte a byte del artefacto de Apple, publicado para que la aplicación de escritorio Extempo en macOS pueda descargarlo desde Ajustes ▸ Modelos. El interés técnico reside en que permite ejecutar segmentación semántica DETR de forma local en Apple Silicon mediante Core ML, sin necesidad de infraestructura de servidor ni de GPU dedicada.

El repositorio ocupa 0,1 GB, la licencia es Apache 2.0 y la librería declarada es coreml. No se han publicado datos de idiomas, benchmarks ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (transformer encoder-decoder) con backbone ResNet-50, exportado a Core ML |
| Parametros totales | no disponible (el fichero de pesos ocupa 85.158.176 bytes en precisión F16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | F16 (pesos en precisión de 16 bits según el nombre del paquete .mlpackage) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage con weight.bin y model.mlmodel) |

## Arquitectura y entrenamiento

El modelo subyacente es DETR (Detection Transformer) con backbone ResNet-50, en su variante panóptica entrenada sobre COCO. DETR sustituye los componentes clásicos de detección (anchors, NMS) por un transformer encoder-decoder que predice un conjunto fijo de objetos mediante matching bipartito contra las anotaciones ground truth. La variante panóptica unifica segmentación de instancias y segmentación semántica en una única salida de 182 categorías.

El export a Core ML lo realizó Apple a partir de facebook/detr-resnet-50-panoptic. Esta copia de Extempo es byte-idéntica al commit `7c771f8867a479d1441ac5fb0a8de31feea76bb6` de apple/coreml-detr-semantic-segmentation, verificado mediante SHA-256. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO), más allá de que se entrenó sobre COCO. No se documentan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Segmentación semántica y panóptica de imágenes: genera máscaras para 182 categorías de cosas y stuff (pared, suelo, cielo, ventana, taza, perro, etc.).
- Detección de objetos integrada en la salida panóptica (cada instancia con su máscara y categoría).
- Ejecución local en macOS mediante Core ML, aprovechando Apple Silicon (Neural Engine / GPU) sin servidor.
- No soporta tool calling, function calling ni agentes.
- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades multilingües.
- No dispone de modo thinking, visión multimodal generativa ni audio.

## Casos de uso

- Etiquetado automático de imágenes en una app de escritorio macOS: el modelo se carga desde Ajustes ▸ Modelos y clasifica el contenido de una foto (pared, suelo, cielo, ventana, taza, perro) para organizar o buscar en una biblioteca local sin enviar datos a la nube.
- Segmentación para edición fotográfica local: generar máscaras por categoría (cielo, suelo, persona) que el usuario pueda usar para reemplazar fondos o aplicar ajustes selectivos en una app de retoque.
- Indexación y búsqueda semántica de un archivo fotográfico personal: extraer las categorías presentes en cada imagen para construir un índice consultable por texto ("fotos con perro y ventana") en local.
- Prototipado de pipelines de visión en macOS: servir como modelo base para experimentar con segmentación panóptica antes de pasar a un modelo mayor o a un servidor, aprovechando que es Apache 2.0 y ejecutable en Core ML.
- Aplicaciones de accesibilidad: describir el contenido de una imagen en términos de categorías detectadas (objetos y superficies) para asistir a usuarios con discapacidad visual en un entorno de escritorio.
- Automatización de flujos de trabajo en macOS: integrar el modelo en atajos o scripts que segmenten capturas de pantalla o documentos escaneados para separar regiones (texto, fondo, objetos) antes de un OCR o de un recorte.
- Evaluación comparativa de exportaciones Core ML: al ser byte-idéntico al original de Apple, sirve como referencia para verificar que un pipeline de descarga e inferencia en Core ML produce resultados consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos F16 ocupa aproximadamente 85 MB, por lo que el modelo es muy ligero y cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: no se especifican; al ser un paquete Core ML, está pensado para ejecutarse en Apple Silicon (Neural Engine y/o GPU integrada). No está orientado a GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon (M1 y posteriores) y previsiblemente en Mac Intel compatibles con Core ML.
- Opciones de despliegue: Core ML (framework nativo de Apple), a través de Xcode o de la app Extempo en macOS. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/detr-semantic-segmentation | no disponible (pesos F16 de ~85 MB) | no aplica | Segmentación semántica/panóptica (COCO, 182 categorías) | Apache 2.0 | Core ML, copia de Apple |
| apple/coreml-detr-semantic-segmentation | no disponible (idéntico) | no aplica | Segmentación semántica/panóptica | Apache 2.0 | Core ML, original de Apple |
| facebook/detr-resnet-50-panoptic | no disponible | no aplica | Segmentación panóptica | Apache 2.0 | PyTorch (Hugging Face) |
| Mask R-CNN (referencia clásica) | no disponible | no aplica | Segmentación de instancias | variable según implementación | múltiples frameworks |

La diferencia principal entre las tres variantes de DETR listadas es el formato de pesos: Core ML para ejecución local en Apple frente a PyTorch para entrenamiento e inferencia en servidor. Esta copia de Extempo no aporta cambios funcionales respecto al original de Apple.

## Limitaciones y advertencias

- Es una copia sin modificaciones: cualquier limitación del DETR original se hereda íntegramente (sesgos del dataset COCO, errores en categorías poco representadas, dificultad con objetos pequeños o solapados).
- Riesgo de alucinación en el sentido de falsos positivos de segmentación: DETR puede asignar categorías incorrectas o máscaras imprecisas en escenas complejas; no debe usarse como única fuente de verdad en aplicaciones críticas.
- Limitación de dominio: entrenado sobre COCO; el rendimiento fuera de las 182 categorías cubiertas (por ejemplo, dominios médicos, industriales o satelitales) no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución a Facebook AI Research (DETR) y a Apple (export Core ML).
- Dependencia de plataforma: el formato Core ML limita el despliegue a ecosistema Apple; no es directamente utilizable en Linux o Windows sin conversión.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; su mantenimiento y soporte no están garantizados.
- No se proporcionan métricas de precisión (mAP, mIoU) en la información disponible, por lo que no es posible verificar el rendimiento real de esta exportación frente al modelo original.

## Enlaces

- Hugging Face (copia de Extempo): https://huggingface.co/Extempo/detr-semantic-segmentation
- Modelo base en Hugging Face (Apple): https://huggingface.co/apple/coreml-detr-semantic-segmentation
- Modelo original en Hugging Face (Facebook): https://huggingface.co/facebook/detr-resnet-50-panoptic
- Commit de referencia del original de Apple: `7c771f8867a479d1441ac5fb0a8de31feea76bb6`
- Paper de DETR (referencia citada en la model card, sin URL en la información proporcionada): no disponible
