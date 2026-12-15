# mobilint/swin_large_patch4_window12_384_ms_in22k_ft_in1k

## Resumen

`swin_large_patch4_window12_384_ms_in22k_ft_in1k` es una conversión a formato MXQ del conocido modelo Swin Transformer Large de la familia `timm` (PyTorch Image Models), publicada por Mobilint para su acelerador NPU Aries-RB. El modelo original es un Swin Transformer con parches de 4x4, ventana de atención de 12x12 y resolución de entrada de 384x384, preentrenado en ImageNet-22k y afinado posteriormente en ImageNet-1k. Resuelve el problema de clasificación de imágenes en 1.000 clases con una precisión top-1 del 87,166 % sobre el conjunto de validación completo de ImageNet (50.000 muestras).

La relevancia de esta ficha concreta radica en que no es un checkpoint estándar de PyTorch: es un artefacto compilado en formato propietario MXQv7 (367.590.467 bytes, unos 0,37 GB) que solo es consumible mediante la librería y el toolchain de Mobilint, con soporte declarado para los modos de ejecución `single`, `multi`, `global4` y `global8`. Para cualquier otro uso (fine-tuning, inferencia en GPU, exportación a ONNX o GGUF) conviene acudir al checkpoint original de `timm`, ya que este repositorio no distribuye pesos en safetensors ni ONNX pese a la etiqueta `onnx` del listado.

El modelo no es de propósito general ni lingüístico: es un clasificador de imágenes puro, sin capacidades de generación de texto, tool calling ni agentes. Su interés es, por tanto, de despliegue en hardware específico de borde o aceleradores de inferencia, no de investigación en IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer jerárquico con atención por ventanas desplazadas) |
| Parametros totales | no disponible (la model card no declara el recuento; el checkpoint Swin-Large de timm ronda los 197 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384 píxeles, parches 4x4, ventana 12x12) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | MIT según la model card del checkpoint; el código de `timm` es Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); no se distribuyen safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Swin Transformer en su variante Large: un transformer de visión jerárquico que parte de parches de 4x4 píxeles sobre imágenes de 384x384 y aplica auto-atención restringida a ventanas locales de 12x12 con desplazamiento entre bloques (shifted windows), lo que reduce el coste computacional respecto a la atención global y permite construir una jerarquía de mapas de características a varias escalas. El prefijo `ms` indica el uso de multi-scale (multi-escala) en el preentrenamiento, y `in22k_ft_in1k` indica preentrenamiento en ImageNet-22k seguido de fine-tuning en ImageNet-1k.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá de las dos fases citadas (ImageNet-22k para preentrenamiento e ImageNet-1k para ajuste fino), ni sobre si se aplicaron técnicas de regularización específicas como mixup, cutmix o label smoothing. Tampoco se documenta en la model card ninguna innovación de inferencia (decodificación especulativa, atención lineal, etc.); el único elemento diferencial es la compilación del grafo al formato MXQv7 de Mobilint con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), presumiblemente orientados a distintos esquemas de paralelismo o reparto de cómputo en el NPU Aries-RB.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k, con una precisión top-1 declarada del 87,166 % sobre las 50.000 muestras de validación.
- Extracción de características visuales jerárquicas (los bloques Swin producen mapas a múltiples escalas, útiles como backbone para detección o segmentación, aunque este checkpoint está afinado para clasificación).
- Inferencia en el acelerador NPU Aries-RB de Mobilint mediante la librería `mobilint`, con los modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, function calling, agentes, capacidades multilingües ni modo de razonamiento explícito.
- No dispone de capacidades de visión-lenguaje: no acepta prompts de texto ni produce descripciones; únicamente devuelve etiquetas de clase.

## Casos de uso

- Clasificación automática de imágenes en producción sobre NPU Aries-RB: el modelo se carga en formato MXQv7 y se ejecuta con la librería `mobilint` para etiquetar lotes de imágenes en 1.000 categorías con un 87,166 % de top-1, adecuado para triaje de contenidos o moderación de imágenes en dispositivos de borde.
- Backbone congelado para transferencia de aprendizaje: los pesos Swin-Large preentrenados en ImageNet-22k y afinados en ImageNet-1k sirven como extractor de características para tareas downstream (detección, segmentación, clasificación de dominio específico) cuando se dispone del checkpoint original de `timm` en PyTorch.
- Verificación de precisión de un pipeline de compilación: el repositorio incluye el resultado de la release check 1.5.1 (run `20261205T111608Z-9e7acb42`, toolchain `2ce0bc8a4676`) con un `retention_percent` de 100,0367 % frente al modelo de referencia, por lo que puede usarse como caso de prueba para validar que una nueva versión del toolchain de Mobilint no degrada la precisión.
- Benchmark de aceleradores: al estar evaluado sobre el conjunto completo de validación de ImageNet (50.000 muestras, con SHA-256 de anotaciones y de lista de muestras documentados), sirve como referencia reproducible para comparar rendimiento entre modos `single`, `multi`, `global4` y `global8` en el NPU Aries-RB.
- Indexación y búsqueda visual: las representaciones de los bloques Swin pueden alimentar un índice vectorial para búsqueda por similitud de imágenes en catálogos, siempre que se extraigan las características con la versión PyTorch del modelo.
- Filtrado previo en pipelines de datos: clasificar grandes volúmenes de imágenes antes de entrenar otros modelos, descartando o etiquetando categorías de ImageNet-1k de forma automática en hardware de bajo consumo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,87166 (87,166 %) | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-9e7acb42`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retention_percent (top-1) | 100,0367 % | val, 50.000 muestras | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 367.590.467 bytes (aproximadamente 0,37 GB), por lo que el peso en memoria es inferior a 1 GB en el formato distribuido. El consumo real en el NPU Aries-RB no se detalla.
- GPU recomendadas: no aplica para el artefacto MXQv7, que está destinado al NPU Aries-RB de Mobilint. Para ejecutar el modelo original de `timm` en GPU se necesitaría el checkpoint PyTorch, no incluido en este repositorio.
- Cabe en GPU consumer: no disponible para este artefacto; el checkpoint Swin-Large original de `timm` (en torno a 197 M de parámetros, dato no confirmado aquí) cabría en GPUs consumer de 8-16 GB en fp16, pero esa información no está en la documentación proporcionada.
- Opciones de despliegue: librería `mobilint` con el runtime de Mobilint sobre Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime en este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/swin_large_patch4_window12_384_ms_in22k_ft_in1k` (este) | no disponible | Imagen 384x384, ventana 12x12 | top-1 87,166 % en ImageNet-1k val | MIT (checkpoint), Apache-2.0 (código timm) | Formato MXQv7, solo runtime Mobilint |
| `timm/swin_large_patch4_window12_384.ms_in22k_ft_in1k` | no disponible en la información | Imagen 384x384, ventana 12x12 | no disponible en la información (es el modelo de referencia del que deriva este) | MIT (checkpoint), Apache-2.0 (código) | Pesos PyTorch en Hugging Face, uso general |
| Otros clasificadores de ImageNet-1k | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es la del propio repositorio frente a su modelo de referencia de `timm`, con un `retention_percent` de 100,0367 % en top-1. No se proporcionan datos de otros clasificadores (ResNet, EfficientNet, ViT, ConvNeXt) en la información disponible.

## Limitaciones y advertencias

- El artefacto está ligado al runtime y al NPU Aries-RB de Mobilint: no es portable a GPU, CPU u otros aceleradores sin volver al checkpoint original de `timm`.
- La etiqueta `onnx` aparece en los tags del repositorio, pero la model card no documenta ningún archivo ONNX; el formato real es MXQv7. No asumir compatibilidad con ONNX Runtime.
- No se detallan los tipos de cuantización aplicados ni si el proceso de compilación introduce pérdida de precisión más allá del 100,0367 % de retención declarado.
- Al ser un clasificador de ImageNet-1k, hereda los sesgos de ese dataset: clases desbalanceadas, etiquetas en inglés y una taxonomía fija de 1.000 categorías que no cubre dominios específicos (médico, industrial, satelital) sin reentrenamiento.
- Riesgo de clasificación errónea en imágenes fuera de distribución o con oclusiones; no hay mecanismo de abstención ni de confianza calibrada documentado.
- La licencia del checkpoint es MIT según la model card, pero el código de `timm` es Apache-2.0; para uso comercial conviene revisar ambas y los términos de los datasets de entrenamiento (ImageNet-22k e ImageNet-1k), cuyos términos no se registraron en el onboarding según la propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-15: es un artefacto recién publicado y sin validación comunitaria.
- No hay información sobre latencia, throughput ni consumo energético en Aries-RB, datos críticos para planificar un despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/swin_large_patch4_window12_384_ms_in22k_ft_in1k
- Modelo de referencia en `timm`: https://huggingface.co/timm/swin_large_patch4_window12_384.ms_in22k_ft_in1k
- README del modelo de referencia (commit `dfc8b0017a96aa64652f7009ea275c26f21b2a68`): https://huggingface.co/timm/swin_large_patch4_window12_384.ms_in22k_ft_in1k/blob/dfc8b0017a96aa64652f7009ea275c26f21b2a68/README.md
- Repositorio de código `timm`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en el archivo de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swin_large_patch4_window12_384_ms_in22k_ft_in1k
