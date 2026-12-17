# fastforks/mapanything-apache-fp16

## Resumen

`fastforks/mapanything-apache-fp16` es una conversión a precisión mixta FP16 del checkpoint `facebook/map-anything-apache` de Meta, realizada por el proyecto FastForks sin reentrenamiento. Map Anything es un modelo de reconstrucción geométrica 3D a partir de imágenes (estimación de pose de cámara, profundidad, rayos y escala) que se distribuye bajo licencia Apache-2.0, una de las variantes abiertas de la familia Map Anything de Meta.

La conversión reduce el tamaño del checkpoint de 4914,06 MB a 2608,95 MB (un 46,9 % menos), manteniendo los vectores en FP32 y dejando en su precisión original las proyecciones de pose, escala y salida final, los embeddings de vista, la proyección de parches y los codificadores geométricos de entrada no utilizados. Está pensada para la ruta de reconstrucción solo-imagen y para inferencia CUDA en FP16.

Su relevancia es práctica: permite desplegar el modelo en GPUs con menos VRAM y con menor coste de almacenamiento y descarga, con validación publicada por el autor de la conversión sobre una RTX 5060 Ti en la que el checkpoint original en FP16 y esta copia producen tensores de ejecución y salidas golden idénticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconstruccion 3D multi-vista de la familia Map Anything; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 con precision mixta (vectores en FP32; proyecciones de pose, escala y salida, embeddings de vista, proyeccion de parches y codificadores geometricos no usados en precision original) |
| Idiomas soportados | no disponible (modelo de vision/reconstruccion, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de 2608,95 MB; el original ocupa 4914,06 MB) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada más allá de lo que revela la lista de módulos preservados en la conversión: `cam_rot_encoder`, `cam_trans_encoder`, `cam_trans_scale_encoder`, `dense_head.1.conv2.2`, `depth_encoder`, `depth_scale_encoder`, `encoder.model.patch_embed`, `info_sharing.view_pos_table`, `pose_head`, `ray_dirs_encoder` y `scale_head`. Estos nombres indican un modelo con un encoder de parches (estilo ViT), codificadores específicos para rotación y traslación de cámara, profundidad, rayos y escala, una tabla de posiciones de vista para intercambio de información entre vistas, y cabezas de predicción de pose, profundidad y escala. El checkpoint convertido contiene 665 tensores.

No hubo reentrenamiento: la conversión es puramente de precisión, aplicada el 2026-12-17 sobre el checkpoint `facebook/map-anything-apache` (commit `00f9c245bbcb60522d1ed7f9e9d88462c6e3f38a`). Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La validación publicada compara el checkpoint original cargado en CUDA FP16 con esta copia en dos modos (portable y kernels), con 665 tensores y 1 llamada golden por modo, obteniendo tensores de ejecución y salidas idénticas; también se verificó el streaming de bloques con `stream=True`, incluyendo el buffer empaquetado en host y los siete campos de salida.

## Capacidades

- Reconstrucción geométrica 3D a partir de imágenes en la ruta solo-imagen (image-only reconstruction path).
- Estimación de pose de cámara (rotación y traslación) mediante codificadores dedicados.
- Predicción de profundidad y de escala mediante codificadores y cabezas específicas.
- Predicción de direcciones de rayos (`ray_dirs_encoder`).
- Intercambio de información entre múltiples vistas mediante `info_sharing.view_pos_table`.
- Inferencia en CUDA FP16 con reducción de memoria y almacenamiento respecto al checkpoint original.
- Soporte de carga por streaming de bloques (`stream=True`) con buffer empaquetado en host.
- No se indica soporte de tool calling, agentes, generación de texto, visión generalista, audio ni modo de razonamiento; el modelo es de reconstrucción 3D, no un modelo de lenguaje.

## Casos de uso

- Reconstrucción 3D en GPUs de gama media: al ocupar 2608,95 MB en disco frente a 4914,06 MB, el checkpoint cabe y se carga con menos VRAM en tarjetas consumer como la RTX 5060 Ti usada en la validación, permitiendo prototipos de reconstrucción multi-vista en estaciones de trabajo locales.
- Pipelines de fotogrametría y captura de escenas: el modelo estima pose de cámara, profundidad y escala a partir de un conjunto de imágenes, lo que sirve como etapa inicial de reconstrucción de escenas antes de un refinamiento denso.
- Integración en servicios de inferencia con CUDA FP16: al ser una conversión sin reentrenamiento con salidas idénticas verificadas, se puede sustituir el checkpoint original por esta copia en un servidor existente sin cambiar el código ni recalibrar resultados.
- Despliegue en entornos con ancho de banda o almacenamiento limitados: la reducción del 46,9 % en tamaño acelera la descarga y el almacenamiento en caché de modelos en clústeres o contenedores.
- Investigación reproducible sobre Map Anything: el repositorio incluye el script de conversión (`convert_fp16.py`), la lista exacta de módulos preservados y el SHA-256 esperado del fichero resultante, lo que permite reproducir la conversión y auditar la fidelidad numérica.
- Procesado por streaming en memoria limitada: el soporte verificado de `stream=True` con buffer empaquetado en host facilita cargar el checkpoint por bloques en máquinas con RAM ajustada.
- Evaluación comparativa de precisión: al conservar en FP32 las proyecciones sensibles (pose, escala, salida final, embeddings de vista y proyección de parches), es adecuado para experimentos que miden el impacto de FP16 en la precisión geométrica sin tocar las capas críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia numérica entre el checkpoint original en CUDA FP16 y esta conversión:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 665 | 1 | tensores de ejecución y salidas golden idénticos al original en FP16 |
| kernels | 665 | 1 | tensores de ejecución y salidas golden idénticos al original en FP16 |

Hardware de validación: RTX 5060 Ti. También se verificó `stream=True` con el buffer empaquetado en host y los siete campos de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 2608,95 MB en disco, por lo que la carga en FP16 requiere del orden de esa cifra más las activaciones, cuyo tamaño no se detalla.
- GPU de referencia en la validación: RTX 5060 Ti (consumer), donde se comprobó la equivalencia con el original en CUDA FP16.
- Cabe en GPU consumer: sí, al menos en RTX 5060 Ti según la validación publicada; no se indican otras tarjetas probadas.
- GPUs de centro de datos (A100, H100): compatibles en principio por ser CUDA FP16, pero no hay datos de rendimiento publicados para ellas.
- Opciones de despliegue: inferencia CUDA FP16 con la librería `fastforks` (el autor indica que una versión de FastForks que liste este fichero en la model card lo selecciona automáticamente en una descarga nueva); carga por streaming con `stream=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| fastforks/mapanything-apache-fp16 | no disponible | no disponible | safetensors, 2608,95 MB | Apache-2.0 | Conversion FP16 de precision mixta, sin reentrenamiento |
| facebook/map-anything-apache | no disponible | no disponible | safetensors, 4914,06 MB | Apache-2.0 | Checkpoint original de Meta; usar para precision completa |
| Otras variantes de Map Anything | no disponible | no disponible | no disponible | no disponible | Las notas de licencia upstream describen variantes separadas del modelo; no se detallan en la informacion proporcionada |

## Limitaciones y advertencias

- La conversión está pensada para la ruta de reconstrucción solo-imagen; no se garantiza su uso en otras rutas o variantes del modelo.
- Los vectores permanecen en FP32 y varias capas sensibles conservan su precisión original, pero el resto se ejecuta en FP16; para precisión completa debe usarse el checkpoint original.
- La equivalencia numérica se verificó en una RTX 5060 Ti con 1 llamada golden por modo; no hay validación publicada en otras GPUs ni con otros datos de entrada.
- No se dispone de información sobre sesgos, tasas de alucinación geométrica, límites de número de vistas o resolución de entrada.
- El modelo no es un modelo de lenguaje: no tiene soporte multilingüe ni capacidades de texto, tool calling o agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `fastforks` no es un estándar de despliegue ampliamente adoptado; conviene auditar el código de conversión antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse el aviso de licencia y el fichero NOTICE del repositorio, y respetarse las notas de licencia upstream de Meta para las distintas variantes.
- El SHA-256 esperado del fichero convertido es `59e6b08cde102e56604f4b4b85fc6108b93a8a87a40ebaf2ec79b3f68de676b3`; verificar la integridad tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/mapanything-apache-fp16
- Modelo base: https://huggingface.co/facebook/map-anything-apache
- README del modelo base (commit referenciado): https://huggingface.co/facebook/map-anything-apache/blob/00f9c245bbcb60522d1ed7f9e9d88462c6e3f38a/README.md
- Checkpoint original: https://huggingface.co/facebook/map-anything-apache/resolve/00f9c245bbcb60522d1ed7f9e9d88462c6e3f38a/model.safetensors
- Repositorio Map Anything de Meta: https://github.com/facebookresearch/map-anything
- Notas de licencia upstream: https://github.com/facebookresearch/map-anything#models
- Herramientas de conversion FastForks: https://github.com/kleinicke/fastforks/tree/a852892bf8af68eee8b32943b753538e68df68fc/tools
