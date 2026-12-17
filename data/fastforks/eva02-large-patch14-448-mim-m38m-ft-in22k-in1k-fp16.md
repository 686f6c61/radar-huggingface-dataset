# fastforks/eva02-large-patch14-448-mim-m38m-ft-in22k-in1k-fp16

## Resumen

`fastforks/eva02-large-patch14-448-mim-m38m-ft-in22k-in1k-fp16` es una conversión a precisión mixta (FP16) del checkpoint original `timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k`, desarrollado por BAAI-Vision y distribuido a través de la librería `timm`. No se trata de un modelo nuevo ni de un reentrenamiento: es una copia del mismo modelo ViT (Vision Transformer) de tipo EVA-02, con los tensores convertidos a FP16 y los vectores y tensores sensibles a la precisión mantenidos en FP32.

El modelo original es un backbone de visión EVA-02 Large con parches de 14x14 y resolución de entrada de 448x448, preentrenado con MIM (Masked Image Modeling) sobre el dataset MIM-38M y posteriormente afinado en ImageNet-22K y ImageNet-1K. Resuelve tareas de clasificación de imágenes y extracción de características visuales. Su relevancia es práctica: la conversión reduce el tamaño del checkpoint de 1220,37 MB a 613,23 MB, lo que facilita la descarga, el almacenamiento y la inferencia en CUDA FP16 sin pérdida de salida verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (EVA-02), patch 14x14, resolución de entrada 448x448 |
| Parametros totales | no disponible (el tamaño del checkpoint FP16 es de 613,23 MB; el original FP32 de 1220,37 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP16 (precisión mixta: tensores sensibles permanecen en FP32) |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un EVA-02 Large de BAAI-Vision, un Vision Transformer con parches de 14x14 y resolución de entrada de 448x448. El preentrenamiento se realizó con Masked Image Modeling (MIM) sobre el dataset MIM-38M, seguido de ajuste fino en ImageNet-22K y finalmente en ImageNet-1K, según indica el nombre del checkpoint (`mim_m38m_ft_in22k_in1k`).

Esta ficha corresponde a una conversión de precisión realizada por FastForks el 17 de diciembre de 2026, sin reentrenamiento. Los vectores y determinados tensores sensibles a la precisión se mantienen en FP32, mientras que el resto pasa a FP16. La validación publicada en la model card indica que, en una RTX 5060 Ti, tanto el checkpoint original cargado en CUDA FP16 como esta copia produjeron tensores de runner y salidas golden idénticos: 465 tensores en modo portable (1 llamada golden) y 705 tensores en modo kernels (2 llamadas golden). El SHA-256 esperado del archivo convertido es `3d5da44457cf62a93e8e0e3e1a44a1b9a5a2daf2bebc9e72e42dce07ec12c800`.

## Capacidades

- Clasificación de imágenes (el checkpoint base está afinado en ImageNet-1K).
- Extracción de características visuales para tareas downstream (detección, segmentación, retrieval) mediante el backbone EVA-02.
- Procesamiento de imágenes a resolución 448x448 con parches de 14x14.
- Inferencia en CUDA FP16 con salidas equivalentes al checkpoint original.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en producción: usar el modelo como clasificador directo sobre las 1000 clases de ImageNet-1K, aprovechando el checkpoint ya afinado y su tamaño reducido en FP16 para despliegues con menor huella de memoria.
- Extracción de embeddings visuales: emplear el backbone para generar representaciones de imagen que alimenten sistemas de búsqueda por similitud o recuperación de imágenes, dado que EVA-02 está diseñado como extractor de características.
- Backbone para fine-tuning en tareas específicas: partir de este checkpoint FP16 para adaptar el modelo a dominios concretos (detección, segmentación, clasificación médica o industrial) con menor coste de almacenamiento y descarga.
- Pipelines de visión en edge o GPU consumer: la reducción a 613,23 MB facilita el despliegue en equipos con VRAM limitada, como la RTX 5060 Ti usada en la validación del autor.
- Integración con la librería `timm`: cargar el modelo mediante `timm` para tareas de visión estándar dentro de frameworks de investigación existentes.
- Evaluación comparativa de precisión: usar la copia FP16 como referencia para medir el impacto de la cuantización frente al checkpoint original en FP32 en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de equivalencia numérica entre el checkpoint original y la copia FP16 en una RTX 5060 Ti (465 tensores en modo portable y 705 en modo kernels, con salidas golden idénticas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint FP16 ocupa 613,23 MB en disco, por lo que la huella en memoria es del orden de esa cifra más las activaciones de la entrada a 448x448.
- GPU recomendadas: no disponible; el autor validó la conversión en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, según la validación del autor en RTX 5060 Ti.
- Opciones de despliegue: carga mediante `timm` y ejecución en CUDA FP16; el autor menciona el uso de una versión de FastForks que lista este archivo para seleccionarlo automáticamente en nuevas descargas. No se detallan otros servidores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/eva02-large-patch14-448-mim-m38m-ft-in22k-in1k-fp16 | no disponible (checkpoint FP16 de 613,23 MB) | Imagen 448x448 | MIT | Hugging Face (0 descargas, 0 likes) |
| timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k | no disponible (checkpoint FP32 de 1220,37 MB) | Imagen 448x448 | MIT | Hugging Face (modelo base) |
| Otros backbones ViT de tamano Large (p. ej. ViT-Large de timm) | no disponible | Imagen variable | variable | Hugging Face |

La comparativa se limita al modelo base original, del que esta ficha es una conversión de precisión sin cambios arquitectónicos ni de rendimiento verificados más allá de la equivalencia numérica.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: hereda todas las limitaciones del checkpoint original de BAAI-Vision.
- Modelo exclusivamente de visión: no soporta texto, tool calling, agentes ni capacidades multilingües.
- No se han publicado métricas de precisión (accuracy, mAP, etc.) en la información disponible; no se debe asumir rendimiento sin evaluarlo.
- La validación de equivalencia se realizó únicamente en una RTX 5060 Ti y en dos modos concretos (portable y kernels); no se garantiza equivalencia en otras GPU o configuraciones.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de uso en producción.
- La licencia MIT del modelo base se mantiene, pero la herramienta de conversión de FastForks se distribuye bajo Apache-2.0; conviene revisar ambas licencias antes de uso comercial.
- Para aplicaciones que requieran máxima fidelidad numérica se recomienda el checkpoint original en FP32.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/eva02-large-patch14-448-mim-m38m-ft-in22k-in1k-fp16
- Modelo base: https://huggingface.co/timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k
- README del modelo base: https://huggingface.co/timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k/blob/fae13da496eea422cb162dfdb693dc125b68f04d/README.md
- Checkpoint original: https://huggingface.co/timm/eva02_large_patch14_448.mim_m38m_ft_in22k_in1k/resolve/fae13da496eea422cb162dfdb693dc125b68f04d/model.safetensors
- Aviso de copyright del editor (BAAI-Vision): https://raw.githubusercontent.com/baaivision/EVA/5623d08bb08a8268c7bc18e1d9b8b4bd651fe4d9/LICENSE
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
