# lemonskyer/sovg

## Resumen

SoVG-Net es un modelo de grounding visual (localización y segmentación de objetos a partir de una expresión referencial en lenguaje natural) desarrollado por lemonskyer y presentado en CVPR 2026 junto con un nuevo benchmark denominado RefCOCOs. El problema que aborda es el grounding de objetos pequeños: en RefCOCOs el objetivo ocupa de media aproximadamente un 2 % de la imagen, frente al 20 % típico de los datasets clásicos de visual grounding, lo que hace que los modelos existentes fallen con frecuencia en estos casos.

La arquitectura combina un backbone visual DINOv2 ViT-L/14, un codificador textual BERT y un módulo propietario llamado Hierarchical Textual Infusion (HTI) que inyecta características textuales en cuatro puntos intermedios del backbone visual (bloques 15, 18, 21 y 24). Un decodificador cross-modal de tres capas selecciona tokens visuales y alimenta dos cabezas, una de cajas delimitadoras y otra de máscaras de segmentación. El repositorio de Hugging Face (7,8 GB) incluye los pesos del modelo y las anotaciones del benchmark.

Es relevante ahora porque propone tanto un recurso de evaluación nuevo para un caso poco cubierto (objetos pequeños) como una línea base sólida para esa tarea, con resultados publicados en el split de validación de RefCOCOs de 72,69 % de precisión REC Acc@0.5 y 60,85 % de mIoU en RES.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: DINOv2 ViT-L/14 (visual) + BERT (textual) + módulo HTI + decodificador cross-modal de 3 capas con cabezas de cajas y máscaras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch state dict, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (las expresiones referenciales de RefCOCOs están en inglés, según la procedencia de COCO) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`.pth`); checkpoint recomendado de 1,77 GiB y checkpoint completo de entrenamiento de 5,32 GiB |

## Arquitectura y entrenamiento

SoVG-Net es un modelo de grounding visual con dos torres: DINOv2 ViT-L/14 como codificador de imagen y BERT como codificador de texto. La innovación principal es el módulo Hierarchical Textual Infusion (HTI), que permite a los tokens visuales consultar las características de BERT en cuatro puntos intermedios del backbone visual (bloques 15, 18, 21 y 24, con índices cero `[14, 17, 20, 23]`). Un decodificador cross-modal de tres capas selecciona los tokens visuales relevantes y pasa las características resultantes a las cabezas de cajas y de máscaras. Según la model card, esta configuración está inspirada en métodos previos de visual grounding y agradece explícitamente a DINOv2, BERT y COCO.

El entrenamiento se realiza sobre RefCOCOs, un benchmark construido a partir de imágenes de COCO 2014 train2014 mediante un pipeline de anotación automática impulsado por modelos de lenguaje multimodal (MLLMs). El conjunto de entrenamiento contiene 203.831 expresiones referenciales, con 59.719 en validación y 29.858 en cada uno de los splits testA y testB. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se documenta el proceso de entrenamiento del módulo HTI más allá de la selección del checkpoint por precisión de cajas (epoch 90).

## Capacidades

- Grounding visual: localización de objetos mediante cajas delimitadoras a partir de una expresión referencial en lenguaje natural.
- Segmentación de instancias: generación de máscaras de segmentación para el objeto referido, aunque la model card advierte que las puntuaciones de segmentación no están verificadas para el checkpoint publicado.
- Manejo de objetos pequeños: diseñado específicamente para objetivos que ocupan alrededor del 2 % de la imagen.
- Comprensión de expresiones referenciales complejas: el módulo HTI permite alinear características textuales de BERT con representaciones visuales en múltiples niveles de profundidad.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo de pensamiento, visión generativa ni audio.

## Casos de uso

- Análisis de imágenes aéreas o de satélite: localización de vehículos, personas o infraestructuras que ocupan una fracción mínima de la escena, aprovechando el entrenamiento específico en objetos pequeños de RefCOCOs.
- Inspección industrial y control de calidad: detección y segmentación de defectos o componentes pequeños en líneas de producción mediante expresiones como "el tornillo suelto de la esquina inferior derecha".
- Robótica de manipulación fina: identificación de objetos pequeños en la mesa de trabajo para guiar pinzas o manipuladores, usando las cajas y máscaras como entrada al planificador de agarre.
- Sistemas de asistencia visual: ayuda a personas con discapacidad visual mediante la localización de objetos pequeños señalados por descripciones en lenguaje natural.
- Análisis médico o científico de imágenes: localización de lesiones o estructuras pequeñas en imágenes de alta resolución, siempre que se valide el dominio antes de producción.
- Evaluación de modelos de grounding: uso de RefCOCOs como benchmark para medir la robustez de modelos existentes en objetos pequeños, comparando sus resultados con los de SoVG-Net.
- Búsqueda visual en catálogos: localización de productos pequeños dentro de imágenes de escaparates o estanterías a partir de descripciones textuales.

## Benchmarks y rendimiento

Resultados publicados en la tabla principal del paper para el benchmark RefCOCOs:

| Split | REC Acc@0.5 (%) | RES mIoU (%) |
|---|---:|---:|
| val | 72,69 | 60,85 |
| testA | 63,39 | 53,31 |
| testB | 72,33 | 60,40 |

La model card advierte que las puntuaciones de segmentación (RES) no están verificadas para el checkpoint publicado en Hugging Face (epoch 90, seleccionado por precisión de cajas). No se han publicado en la información disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint recomendado ocupa 1,77 GiB en disco, por lo que la inferencia en FP32 requiere aproximadamente 3-4 GB de VRAM contando activaciones, y el checkpoint completo de entrenamiento (5,32 GiB) requiere del orden de 6-8 GB.
- GPU recomendadas: no se especifican en la model card; por el tamaño del backbone (DINOv2 ViT-L/14) y el decodificador, una GPU con 8 GB o más es razonable para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 (12 GB), RTX 4070 o superiores, aunque no hay confirmación oficial.
- Opciones de despliegue: el modelo se distribuye como PyTorch state dict y se carga con el código de SoVG-Net; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados comparativos con otros modelos de grounding visual (por ejemplo, métodos clásicos de REC/RES sobre RefCOCO). La model card menciona que SoVG-Net se establece como una línea base fuerte para el grounding de objetos pequeños, pero no incluye una tabla comparativa con alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoVG-Net | no disponible | no disponible | REC Acc@0.5 72,69 % (val RefCOCOs) | MIT | Hugging Face |
| Alternativas de grounding visual | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones de segmentación del checkpoint publicado no están verificadas; solo la precisión de cajas está respaldada por la selección del checkpoint.
- El modelo está entrenado específicamente para objetos pequeños; su rendimiento en objetos grandes no está documentado en la información disponible.
- Los datos de RefCOCOs se generaron con un pipeline automático basado en MLLMs, por lo que pueden heredar sesgos y errores de anotación de esos modelos.
- El modelo se evalúa sobre imágenes de COCO 2014 train2014; la generalización a otros dominios (imágenes médicas, satelitales, etc.) no está verificada.
- No se documentan idiomas soportados más allá del inglés implícito en COCO; el uso con expresiones en castellano no está validado.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los componentes subyacentes (DINOv2, BERT, COCO) para su caso concreto.
- No hay información sobre sesgos demográficos ni sobre robustez frente a expresiones ambiguas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lemonskyer/sovg
- Paper CVPR 2026: https://openaccess.thecvf.com/content/CVPR2026/papers/Jia_Small_Object_Great_Challenge_A_Benchmark_for_Small_Object_Visual_CVPR_2026_paper.pdf
- COCO 2014 train2014: https://cocodataset.org/#download
