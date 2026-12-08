# fastforks/dinov2-vitl14-reg-fp16

## Resumen

`fastforks/dinov2-vitl14-reg-fp16` es una conversion a float16 de los pesos oficiales de DINOv2 ViT-L/14 con 4 tokens de registro (variante `dinov2_vitl14_reg4_pretrain`), publicada por el proyecto fastforks. No se trata de un modelo nuevo ni de un reentrenamiento: es el checkpoint original de Meta AI (Facebook Research) convertido a safetensors en precision de 16 bits, manteniendo nombres de claves, formas e indices intactos. El repositorio ocupa 0,6 GB frente a los 1,2 GB del original en float32, lo que reduce a la mitad el espacio en disco y el peso en memoria al cargar en GPU.

DINOv2 es un modelo de vision auto-supervisado que produce representaciones visuales densas (features por parche y un embedding global de imagen) sin necesidad de etiquetas. La variante ViT-L/14 con registros incorpora tokens especiales que eliminan artefactos de atencion en los mapas de features, un problema conocido en los ViT auto-supervisados. Es relevante para tareas de vision por computador que requieren features de proposito general: clasificacion lineal sobre features congeladas, segmentacion semantica, recuperacion de imagenes, deteccion de correspondencias y estimacion de profundidad, entre otras.

Esta ficha describe el checkpoint convertido, que es funcionalmente equivalente al original en float32 dentro de las tolerancias documentadas por el autor (error medio de 0,00488 y maximo de 0,02127 en `last_hidden_state` en modo portable). No es un modelo generativo de texto ni un LLM: no tiene contexto de tokens de lenguaje, no soporta tool calling y no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) con 4 tokens de registro, auto-supervisado (DINOv2) |
| Parametros totales | no disponible (el checkpoint ocupa 612,3 MB en float16 y 1217,6 MB en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | float16 (99 de 344 tensores flotantes convertidos; el resto se mantiene en float32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 con tensores float32 preservados) |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de tamano L (large) con parches de 14x14 pixeles, entrenado por Meta AI con el objetivo auto-supervisado de DINOv2, que combina destilacion de auto-supervision con una perdida de consistencia entre vistas aumentadas de la misma imagen. La variante `reg4` anade cuatro tokens de registro al transformer, una tecnica introducida para corregir los artefactos de alta norma en la atencion que aparecen en modelos ViT auto-supervisados sin registros y que degradan la calidad de los mapas de features y de la segmentacion densa.

Esta publicacion concreta no entrena ni ajusta nada: convierte el checkpoint `dinov2_vitl14_reg4_pretrain.pth` (float32, torch pickle) a safetensors float16. El proceso, documentado y deterministico, aplana el checkpoint original con `flatten_checkpoint.py`, elimina el prefijo `module.` y aplica `convert_fp16.py`. Solo 99 de los 344 tensores flotantes pasan a float16; se conservan en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores de dimension 0 o 1 y cualquier matriz que float16 alteraria de forma perceptible (valores absolutos superiores a 65504 o error relativo mayor que 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Extraccion de features visuales densas: devuelve `last_hidden_state` con un vector por parche de 14x14 y un embedding global de imagen, aptos para tareas downstream.
- Clasificacion de imagenes con cabezal lineal sobre features congeladas (linear probing), sin reentrenar el backbone.
- Segmentacion semantica densa, incluida la variante con registros que mejora los mapas de atencion.
- Recuperacion de imagenes (image retrieval) y busqueda por similitud en espacios de embeddings.
- Estimacion de correspondencias entre imagenes y matching de puntos clave.
- Estimacion de profundidad monocular mediante cabezales entrenados sobre las features.
- Deteccion de objetos y segmentacion de instancias cuando se combina con cabezales o pipelines externos.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- No tiene capacidades multilingues ni de audio.

## Casos de uso

- Clasificacion de imagenes en produccion con bajo coste de entrenamiento: se congelan los pesos y se entrena una regresion logistica o un MLP ligero sobre el embedding global, lo que permite desplegar clasificadores nuevos en horas en lugar de dias.
- Busqueda visual y recuperacion de imagenes: se indexan los embeddings globales en una base vectorial (FAISS, pgvector) y se sirven busquedas por similitud coseno con latencia de milisegundos por consulta.
- Segmentacion semantica en pipelines de vision industrial: se usan los mapas de features por parche como entrada a un decodificador ligero para delimitar piezas, defectos o regiones de interes en lineas de inspeccion.
- Preprocesado para modelos multimodales: las features de DINOv2 se usan como encoder visual en arquitecturas vision-language, sustituyendo o complementando al encoder de CLIP.
- Deteccion de duplicados y near-duplicates en catalogos de imagenes: la similitud entre embeddings globales permite agrupar imagenes casi identicas con umbrales calibrados.
- Estimacion de profundidad y reconstruccion 3D: las features densas alimentan cabezales de profundidad monocular para generar mapas de disparidad o nubes de puntos en robots y drones.
- Anotacion asistida y etiquetado semiautomatico: los embeddings por parche permiten propagar etiquetas entre imagenes similares y reducir el coste de anotacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificacion de equivalencia numerica entre el checkpoint convertido y el original en float32, con los siguientes resultados sobre `last_hidden_state`:

| Modo | Error medio / maximo (este archivo) | Error medio / maximo (original) | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | 0,00488 / 0,02127 (limite 0,025 / 0,12) | 0,00488 / 0,02127 (limite 0,025 / 0,12) | identica | PASS |
| kernels | 0,01356 / 0,05036 (limite 0,025 / 0,12) | 0,01356 / 0,05036 (limite 0,025 / 0,12) | identica | PASS |

La verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comparando cada tensor retenido por el runner (parametros, buffers y copias de kernel plegadas y repackeadas) y comprobando que son byte a byte identicos en modo portable y en modo kernels.

## Requisitos de hardware

- VRAM estimada: el checkpoint en float16 ocupa 612,3 MB; con activaciones y overhead del runtime, la inferencia en float16 requiere aproximadamente 1,5-2,5 GB de VRAM para lotes pequenos, y mas con lotes grandes o resoluciones altas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos en float16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son adecuadas. La verificacion oficial se hizo en una RTX 5060 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas, y en CPU con llama.cpp no aplica (no es un modelo de lenguaje); en CPU se puede ejecutar con PyTorch en float32 o float16.
- Opciones de despliegue: fastforks (carga el archivo directamente en float16 sobre CUDA), PyTorch con `load_state_dict` (castea los tensores float16 al dtype del modelo), y cualquier runtime que lea safetensors. No aplica vLLM, TGI ni Ollama, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU, la resolucion de entrada y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dinov2-vitl14-reg-fp16 (este) | no disponible (ViT-L/14) | imagen, parches 14x14 | Apache-2.0 | Hugging Face, safetensors float16 | Conversion float16 del checkpoint oficial con registros |
| DINOv2 ViT-L/14 original (float32) | no disponible (ViT-L/14) | imagen, parches 14x14 | Apache-2.0 | Descarga directa de Meta AI (.pth) | Referencia en float32; 1217,6 MB |
| CLIP ViT-L/14 | no disponible (ViT-L/14) | imagen + texto | MIT (segun publicacion de OpenAI) | Hugging Face, multiples formatos | Alineado imagen-texto; features menos adecuadas para segmentacion densa |
| SigLIP ViT-L/14 | no disponible (ViT-L/14) | imagen + texto | Apache-2.0 (segun publicacion de Google) | Hugging Face | Alternativa multimodal con mejor rendimiento en retrieval texto-imagen |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para cuantificar diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling ni agentes.
- La conversion a float16 introduce un error numerico pequeno pero no nulo (error maximo de 0,02127 en modo portable y 0,05036 en modo kernels sobre `last_hidden_state`); para aplicaciones que exijan precision estricta, usar el checkpoint original en float32.
- El checkpoint es un modelo preentrenado sin cabezal de tarea: para clasificacion, segmentacion o profundidad hay que anadir y entrenar cabezales especificos.
- Los sesgos del modelo reflejan los datos de entrenamiento de DINOv2 (LVD-142M, no documentado en esta ficha); puede infrarepresentar categorias, culturas o condiciones visuales poco frecuentes en el corpus.
- Riesgo de alucinacion en el sentido generativo no aplica; el riesgo equivalente es la produccion de features poco informativas en dominios muy alejados del entrenamiento (imagenes medicas, satelitales de alta resolucion, etc.).
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor del modelo original siguen siendo de Meta AI; la conversion es de los mantenedores de fastforks, que no estan afiliados a Meta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; no hay evidencia de uso en produccion ni validacion por terceros.
- No hay informacion sobre idiomas ni sobre el dataset de entrenamiento en la model card; la ficha no puede confirmar cobertura multilingue ni composicion del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/dinov2-vitl14-reg-fp16
- Checkpoint original (float32): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_reg4_pretrain.pth
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Repositorio oficial de DINOv2: https://github.com/facebookresearch/dinov2
- Licencia Apache-2.0 de DINOv2: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
