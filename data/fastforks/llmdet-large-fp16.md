# fastforks/llmdet-large-fp16

## Resumen

llmdet-large-fp16 es una conversión a FP16 del checkpoint llmdet_large de iSEE-Laboratory, un modelo de detección de objetos de vocabulario abierto (open-vocabulary object detection) derivado de MM-Grounding-DINO. No es un modelo de lenguaje generativo, sino un detector visual que combina una torre de imagen con una torre de texto para localizar objetos descritos mediante lenguaje natural. La conversión la ha realizado el proyecto FastForks sin reentrenar los pesos, reduciendo el tamaño del checkpoint de 1376,36 MB a 910,53 MB.

El modelo original fue desarrollado por Fu et al. (iSEE Laboratory) y se distribuye bajo licencia Apache-2.0. La conversión mantiene en FP32 los vectores y los tensores sensibles a precisión (torre de texto, proyección de texto y bbox_embed), de modo que la degradación numérica es mínima. El repositorio ocupa 0,9 GB y está pensado para su uso con la librería FastForks, que descarga automáticamente esta variante en inferencia CUDA FP16.

La relevancia de esta ficha radica en que documenta una variante de precisión reducida de un detector open-vocabulary publicado, útil para quienes necesitan reducir huella de almacenamiento y ancho de banda de descarga sin cambiar el comportamiento del modelo. No se dispone de información sobre parámetros totales, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector open-vocabulary basado en MM-Grounding-DINO con torre de texto (LLMDet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (con tensores seleccionados en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base llmdet_large es un detector de objetos open-vocabulary construido sobre MM-Grounding-DINO, que a su vez deriva de la familia Grounding DINO. La arquitectura combina un backbone de imagen, un backbone de texto (torre de texto) y un módulo de fusión cruzada que permite localizar objetos a partir de descripciones textuales arbitrarias. LLMDet introduce el uso de un modelo de lenguaje para generar representaciones textuales más ricas que mejoran la capacidad de grounding.

La conversión realizada por FastForks no implica reentrenamiento: se limita a transformar el checkpoint original de iSEE-Laboratory/llmdet_large a FP16, preservando en FP32 los vectores y tensores sensibles a precisión (prefijos `model.text_backbone.`, `model.text_projection.` y `bbox_embed.`). La validación en una NVIDIA RTX 5060 Ti con inferencia CUDA FP16 produjo tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido, en dos modos: portable (1261 tensores, 1 llamada de referencia) y kernels (1333 tensores, 1 llamada de referencia).

## Capacidades

- Detección de objetos open-vocabulary: localiza objetos descritos mediante texto libre, no limitado a un conjunto cerrado de clases.
- Grounding visual-lingüístico: asocia regiones de la imagen con consultas textuales.
- Inferencia en CUDA FP16 con resultados equivalentes al checkpoint original según la validación del autor de la conversión.
- Compatibilidad con la librería FastForks, que gestiona la descarga automática de esta variante en FP16.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión generativa ni modo de razonamiento; el modelo es un detector, no un generador de texto.

## Casos de uso

- Detección de objetos con consultas abiertas en pipelines de visión por computador: el modelo permite localizar categorías no predefinidas escribiendo la descripción en texto, lo que resulta útil en entornos donde el catálogo de clases cambia con frecuencia.
- Anotación asistida de datasets: puede generar cajas delimitadoras preliminares a partir de descripciones textuales para acelerar el etiquetado manual en proyectos de visión.
- Búsqueda visual por descripción: integrado en un sistema de recuperación, permite localizar regiones de una imagen que coinciden con una consulta textual.
- Moderación de contenido visual: detección de objetos o escenas descritas mediante texto para filtrar imágenes en plataformas.
- Robótica y automatización: localización de objetos señalados por instrucciones en lenguaje natural en entornos controlados.
- Análisis de imágenes en comercio electrónico: detección de productos o atributos descritos textualmente para catalogación automática.
- Despliegue con huella reducida: al ocupar 0,9 GB en FP16 frente a 1376,36 MB del original, es adecuado para entornos con almacenamiento o ancho de banda limitados, siempre que se use la librería FastForks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es la equivalencia numérica entre el checkpoint original y el convertido en CUDA FP16 sobre una NVIDIA RTX 5060 Ti (tensores materializados y salidas de referencia idénticos en los modos portable y kernels).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 910,53 MB en FP16, por lo que se espera una huella de VRAM del orden de 1-2 GB en inferencia, aunque no se confirma en la información proporcionada.
- GPU recomendadas: la validación se realizó en una NVIDIA RTX 5060 Ti; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: librería FastForks (con descarga automática de esta variante en CUDA FP16); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/llmdet-large-fp16 | no disponible | no disponible | Apache-2.0 | Hugging Face (repo 0,9 GB) |
| iSEE-Laboratory/llmdet_large | no disponible | no disponible | Apache-2.0 | Hugging Face (checkpoint 1376,36 MB) |
| MM-Grounding-DINO | no disponible | no disponible | Apache-2.0 (según OpenMMLab) | OpenMMLab |

La comparativa se limita al modelo original y a su base arquitectónica, ya que no se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje generativo; no debe evaluarse con benchmarks de texto como MMLU o GSM8K.
- Los datos de entrenamiento tienen términos separados de la licencia Apache-2.0 del modelo; el uso comercial debe revisar dichos términos.
- No se redistribuyen imágenes ni anotaciones en el repositorio.
- La conversión a FP16 mantiene en FP32 los tensores sensibles a precisión; para precisión completa debe usarse el checkpoint original.
- Requiere una versión de FastForks que liste este archivo en la model card; la descarga automática en CUDA FP16 selecciona esta copia.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni comportamiento en dominios fuera de los datos de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/llmdet-large-fp16
- Modelo base: https://huggingface.co/iSEE-Laboratory/llmdet_large
- Checkpoint original: https://huggingface.co/iSEE-Laboratory/llmdet_large/resolve/bec37f296f05b22f6c6b39bc05a6c611239f4e31/model.safetensors
- Repositorio LLMDet: https://github.com/iSEE-Laboratory/LLMDet/tree/53366243fba758ad3d7a042c0c1457dee91a02b2
- Conversor FastForks: https://github.com/kleinicke/fastforks/blob/b4c50e7a3b2d0773a4b055c273dc20f98d2e35f8/tools/convert_fp16.py
