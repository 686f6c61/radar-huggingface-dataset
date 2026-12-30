# Amr-185/rad-dino-maira-2

## Resumen

RAD-DINO-MAIRA-2 es un vision transformer especializado en la codificacion de radiografias de torax, desarrollado por Microsoft Health Futures y publicado en el Hub bajo el identificador Amr-185/rad-dino-maira-2. Se trata de una variante de RAD-DINO, el encoder medico descrito en el articulo "RAD-DINO: Exploring Scalable Medical Image Encoders Beyond Text Supervision" (Perez-Garcia et al., 2024), y corresponde a la version concreta empleada como backbone visual en MAIRA-2, el sistema de generacion de informes radiologicos con anclaje espacial ("MAIRA-2: Grounded Radiology Report Generation", Bannur et al., 2024).

El modelo se entrena con el metodo de auto-supervision DINOv2 y se inicializa a partir de dinov2-base, lo que fija su arquitectura en un ViT-base de unos 86,6 millones de parametros. Frente a RAD-DINO original, se ha entrenado con un corpus mayor: 1.404.383 imagenes de torax procedentes de cinco conjuntos publicos (MIMIC-CXR, CheXpert, NIH-CXR, PadChest y BRAX) y un conjunto privado desidentificado (USMix).

Su relevancia actual radica en que ofrece, sin necesidad de supervision textual, representaciones visuales de calidad para tareas de imagen medica como clasificacion, segmentacion, recuperacion o generacion de informes. Es un modelo de investigacion, con licencia MSRLA, y no esta destinado a la practica clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT-base, DINOv2) |
| Parametros totales | 86.580.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen redimensionada a 518 px en el lado corto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades de lenguaje) |
| Licencia | MSRLA (Microsoft Research License Agreement), licencia "other" |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |
| Libreria | transformers |
| Pipeline | image-feature-extraction |
| Modelo base | facebook/dinov2-base |

## Arquitectura y entrenamiento

RAD-DINO-MAIRA-2 es un vision transformer de tipo ViT-base entrenado con DINOv2, un metodo de aprendizaje auto-supervisado que combina destilacion auto-supervisada y discriminacion de imagenes para producir representaciones densas sin etiquetas textuales. El modelo parte de los pesos de dinov2-base y se reentrena sobre imagenes de radiografia de torax. La salida incluye el token CLS para tareas de clasificacion y recuperacion, y los tokens de parche (patch tokens) para tareas densas como segmentacion o informes anclados.

El entrenamiento utilizo 1.404.383 imagenes procedentes de MIMIC-CXR (368.960), CheXpert (223.648), NIH-CXR (112.120), PadChest (136.787), BRAX (41.260) y un conjunto privado desidentificado (USMix, 521.608). Se excluyeron del conjunto de entrenamiento las imagenes de validacion y test empleadas para entrenar MAIRA-2, lo que evita fuga de datos en la evaluacion del sistema completo. El preprocesado convirtio todos los DICOM a PNG redimensionando el lado corto a 518 pixeles mediante interpolacion B-spline y escalando los valores a [0, 255]. Se uso precision mixta fp16 con PyTorch-FSDP sobre 8 nodos con 4 GPU A100 cada uno y un batch de 40 imagenes por GPU; el checkpoint liberado corresponde a 105.000 pasos, con 41 horas de computo por GPU.

## Capacidades

- Extraccion de embeddings de imagen a nivel de instancia (token CLS) y a nivel de parche (patch tokens), orientada a flujos de image-feature-extraction.
- Clasificacion de imagenes mediante una cabeza clasificadora entrenada sobre el token CLS.
- Segmentacion densa mediante un decodificador entrenado sobre los patch tokens.
- Agrupamiento (clustering) a partir de los embeddings de imagen.
- Recuperacion de imagenes por vecinos mas cercanos sobre el token CLS.
- Generacion de informes radiologicos cuando se conecta a un modelo de lenguaje, como en MAIRA-2.
- Funciona como backbone sin necesidad de fine-tuning para obtener buenos resultados en tareas downstream, segun la model card.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues, al ser un encoder de vision.

## Casos de uso

- Clasificacion de patologias toracicas: entrenar una cabeza lineal o un pequeno MLP sobre el token CLS para detectar hallazgos como cardiomegalia, derrame pleural o neumotorax, aprovechando que el encoder ya aporta caracteristicas entrenadas sobre 1,4 millones de radiografias de torax.
- Segmentacion anatomica y de hallazgos: conectar un decodificador como U-Net o FPN a los patch tokens para delimitar pulmones, corazon o zonas de consolidacion, sin necesidad de reentrenar el backbone.
- Generacion de informes con anclaje espacial: usar el modelo como codificador visual en una arquitectura de tipo MAIRA-2, donde el modelo de lenguaje decodifica texto condicionado por los tokens del encoder y puede citar regiones concretas.
- Recuperacion de casos similares (image retrieval): indexar los embeddings CLS de un archivo hospitalario y recuperar los vecinos mas cercanos para apoyar la lectura de una radiografia nueva o para construir conjuntos de revision.
- Agrupamiento no supervisado de estudios: agrupar embeddings para descubrir fenotipos o culturas de estudio sin etiquetas, util como paso exploratorio antes de anotar.
- Preentrenamiento de modelos medicos multimodales: servir de base visual para futuros sistemas que combinen radiografia con informes o datos clinicos tabulares.
- Deteccion de deriva y control de calidad de datos: comparar la distribucion de embeddings de estudios nuevos frente a la de entrenamiento para detectar cohortes anomalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al manuscrito de RAD-DINO (arXiv:2401.10815) y al de MAIRA-2 (arXiv:2406.04449) para la metodologia de evaluacion, pero no incluye tablas de metricas propias.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,35 GB solo para los pesos (86,6 M de parametros); en la practica se necesitan aproximadamente 1-2 GB sumando activaciones y la entrada de imagen de 518 px, dependiendo del tamano de lote.
- Cabe con holgura en cualquier GPU de consumo: es viable en una RTX 3060 o superior, y tambien en GPUs de gama media y en CPU para inferencia puntual.
- GPU de datacenter (A100, H100) solo son relevantes para extraccion masiva de caracteristicas por lotes o para reentrenamiento.
- Opciones de despliegue: transformers (pipeline image-feature-extraction), TorchScript/ONNX si se exporta manualmente, y servidores basados en transformers. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama no estan soportados de forma nativa.
- No se han publicado datos de latencia ni throughput en la informacion disponible.
- Coste de entrenamiento reportado: 41 horas de computo por GPU A100, 8 nodos x 4 GPU, precision mixta fp16 con FSDP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAD-DINO-MAIRA-2 | 86,6 M | Imagen (lado corto 518 px) | Codificacion de radiografia de torax | MSRLA | Hugging Face (esta ficha) |
| RAD-DINO (microsoft/rad-dino) | 86,6 M (ViT-base) | Imagen (lado corto 518 px) | Codificacion de radiografia de torax | MSRLA | Hugging Face |
| dinov2-base (facebook/dinov2-base) | 86,6 M | Imagen (224-518 px) | Embeddings visuales genericos | Apache-2.0 | Hugging Face |
| MAIRA-2 | no disponible en esta ficha | Imagen + texto | Generacion de informes radiologicos | MSRLA | Articulo arXiv:2406.04449 |

RAD-DINO-MAIRA-2 frente a RAD-DINO: misma arquitectura y mismo tamano, pero entrenado con mas datos y con la exclusion de los conjuntos de validacion/test de MAIRA-2. Frente a dinov2-base: mismo backbone, pero especializado en radiografia de torax mediante reentrenamiento DINOv2 sobre 1,4 millones de imagenes medicas, a cambio de una licencia mas restrictiva. Frente a MAIRA-2: MAIRA-2 es el sistema multimodal completo que emplea esta variante de RAD-DINO como codificador visual.

## Limitaciones y advertencias

- Uso restringido a investigacion: la model card indica explicitamente que el modelo no esta destinado a la practica clinica.
- Licencia MSRLA: es una licencia de Microsoft Research con condiciones adicionales a la licencia MIT/Apache, por lo que conviene revisar el texto completo antes de cualquier uso comercial.
- Sesgo de poblacion: los datos de entrenamiento provienen de tres paises, por lo que el comportamiento puede estar sesgado hacia esas poblaciones y los sesgos subyacentes de los conjuntos de datos no estan bien caracterizados.
- Sin capacidades de lenguaje: no genera texto ni interpreta prompts, por lo que requiere una cabeza o un modelo de lenguaje externo para tareas de prediccion o generacion.
- Riesgo de alucinacion de hallazgos no aplica de forma directa por ser un encoder, pero cualquier cabeza o decodificador conectado a el hereda el riesgo de falsos positivos y negativos en contexto clinico.
- No se proporcionan resultados de benchmarks en la ficha, por lo que no es posible comparar su rendimiento cuantitativo de forma directa con otras alternativas sin acudir al manuscrito.
- La variante publicada es un reupload bajo el identificador Amr-185/rad-dino-maira-2, con 0 descargas y 0 likes en el momento de la consulta; el enlace canonico de la model card apunta a microsoft/rad-dino-maira-2.

## Enlaces

- https://huggingface.co/Amr-185/rad-dino-maira-2
- https://huggingface.co/microsoft/rad-dino-maira-2/blob/main/LICENSE
- https://huggingface.co/microsoft/rad-dino
- https://huggingface.co/facebook/dinov2-base
- https://openreview.net/forum?id=a68SUt6zFt (DINOv2)
- https://arxiv.org/abs/2401.10815 (RAD-DINO)
- https://arxiv.org/abs/2406.04449 (MAIRA-2)
- https://arxiv.org/abs/1910.09700 (Lacoste et al., impacto medioambiental)
- https://www.nature.com/articles/s41597-019-0322-0 (MIMIC-CXR)
- https://ojs.aaai.org/index.php/AAAI/article/view/3834 (CheXpert)
- https://openaccess.thecvf.com/content_cvpr_2017/html/Wang_ChestX-ray8_Hospital-Scale_Chest_CVPR_2017_paper.html (NIH-CXR)
- https://www.sciencedirect.com/science/article/abs/pii/S1361841520301614 (PadChest)
- https://www.nature.com/articles/s41597-022-01608-8 (BRAX)
