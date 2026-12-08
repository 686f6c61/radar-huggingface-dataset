# fastforks/pe-core-g14-448-fp16

## Resumen

pe-core-g14-448-fp16 es una conversion a float16 del checkpoint `timm/vit_pe_core_gigantic_patch14_448.fb`, un Vision Transformer de la familia Perception Encoder (PE) de Meta, distribuido a traves del repositorio `timm`. No es un modelo nuevo ni reentrenado: es un artefacto de pesos derivado, publicado por el proyecto fastforks, que reduce a la mitad el peso en disco de los pesos originales en float32 (de 7528,2 MB a 3769,6 MB) manteniendo nombres de claves, formas y tensores enteros intactos.

El modelo base es un ViT "gigantic" con patch de 14x14 y resolucion de entrada de 448x448, pensado para extraccion de caracteristicas visuales (tag `features` en el repo). No es un modelo generativo de texto: no tiene tokenizador de lenguaje, no genera respuestas y no soporta tool calling ni razonamiento multi-paso. Su utilidad esta en producir embeddings de imagen de alta calidad para tareas de vision por computador.

La relevancia de esta ficha es practica: el artefacto permite cargar el ViT gigantic en GPUs con menos VRAM al operar en float16 en CUDA, con verificacion de que la salida es byte-identica a la del original casteado a float16 por el propio runner. Es un ejemplo de publicacion de pesos optimizados para inferencia, no de un modelo con capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), patch 14x14, resolucion 448x448 |
| Parametros totales | no disponible (repo de 3,8 GB en fp16; el original en fp32 ocupa 7528,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | float16 (208 de 621 tensores flotantes convertidos; el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas declaradas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-core-g14-448-fp16.safetensors`, 3769598360 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer de tipo "gigantic" con parches de 14x14 y entrada de 448x448, integrado en `timm` como checkpoint de la familia Perception Encoder. La arquitectura es un transformer estandar aplicado a parches de imagen; no hay componentes MoE, SSM ni hibridos documentados en la informacion disponible. No se dispone de datos sobre el numero de parametros exacto, el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO (no aplicables a un encoder de vision).

La innovacion de este artefacto no esta en el entrenamiento sino en el proceso de conversion. fastforks aplica un criterio selectivo: convierte a float16 solo 208 de los 621 tensores flotantes, y mantiene en float32 las estadisticas de normalizacion, los embeddings de posicion y de tokens, los tensores de dimension 0 y 1, y cualquier matriz que float16 alteraria de forma perceptible (valores con |x| > 65504 o error relativo superior a 1e-3). El script `convert_fp16.py` es determinista y la verificacion confirma que, al cargar el archivo en float16 sobre CUDA, todos los tensores que maneja el runner (parametros, buffers y copias de kernel plegadas y reempaquetadas) son byte-identicos en modo portable y en modo kernels.

## Capacidades

- Extraccion de caracteristicas visuales: genera representaciones de imagen (por ejemplo `last_hidden_state`) aptas para clasificacion, recuperacion o downstream tasks.
- Procesamiento de imagenes a resolucion 448x448 con parches de 14x14.
- Inferencia en float16 sobre CUDA con salida equivalente al original casteado a float16.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Extraccion de embeddings para busqueda visual: el modelo produce representaciones de imagen de alta dimension que pueden indexarse en un motor vectorial para recuperacion por similitud; el formato fp16 reduce el coste de almacenamiento y de memoria en GPU.
- Clasificacion de imagenes por transferencia: se puede congelar el encoder y entrenar una cabeza lineal sobre `last_hidden_state` para dominios especificos (medico, industrial, satelital) con menos VRAM que el checkpoint original.
- Sistemas de moderacion de contenido visual: usar los embeddings como entrada a un clasificador ligero que detecte categorias prohibidas, aprovechando la resolucion 448x448 para captar detalles finos.
- Preprocesado en pipelines de vision por computador: integrar el encoder como etapa de feature extraction en un pipeline de deteccion o segmentacion, beneficiandose de la reduccion de peso en disco (3,8 GB frente a 7,5 GB).
- Investigacion en representaciones visuales: comparar el comportamiento de los embeddings en fp16 frente a fp32 para estudiar la sensibilidad numerica de distintas capas, dado que la model card documenta el error medio y maximo por modo.
- Despliegue en GPUs de consumo: la version fp16 permite cargar el ViT gigantic en tarjetas como la RTX 5060 Ti citada en la verificacion, donde el original en float32 podria no caber con holgura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificacion numerica de la conversion, que se reproduce a continuacion.

| Modo | Error medio / maximo (este archivo) | Error medio / maximo (original) | Salida este archivo vs original | Resultado |
|---|---|---|---|---|
| portable | 0,02676 / 0,1327 (cota 0,041 / 0,2) | 0,02676 / 0,1327 (cota 0,041 / 0,2) | identica | PASS |
| kernels | 0,1049 / 0,4529 (cota 0,16 / 0,68) | 0,1049 / 0,4529 (cota 0,16 / 0,68) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 3769,6 MB en disco; en float16 sobre CUDA se requiere espacio para pesos y activaciones, aunque la cifra exacta de VRAM no esta disponible en la informacion proporcionada.
- GPU recomendadas: la verificacion se realizo en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130; no se documentan otras GPU.
- Cabe en GPU de consumo: si, segun la verificacion en RTX 5060 Ti.
- Opciones de despliegue: el artefacto esta pensado para el runner de fastforks en modo float16 sobre CUDA; sin fastforks es un safetensors plano que se carga con `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/pe-core-g14-448-fp16 | no disponible (fp16: 3769,6 MB) | no aplica | safetensors fp16 | Apache-2.0 | Hugging Face |
| timm/vit_pe_core_gigantic_patch14_448.fb (original) | no disponible (fp32: 7528,2 MB) | no aplica | safetensors fp32 | Apache-2.0 | Hugging Face |
| Otros ViT gigantic de `timm` | no disponible | no aplica | safetensors | Apache-2.0 (segun checkpoint) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite prompts conversacionales.
- La conversion no ha sido reentrenada; cualquier sesgo presente en el checkpoint original de Meta/timm se hereda sin cambios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios fuera de distribucion.
- La model card no documenta sesgos demograficos, geograficos ni culturales del encoder.
- Limitaciones de idioma: no aplica, al no procesar texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el copyright permanece con los autores originales y el aviso `NOTICE` describe la modificacion; conviene revisar la licencia del checkpoint base en `timm`.
- El artefacto depende del runner de fastforks para garantizar la equivalencia byte-identica; fuera de ese entorno, la carga con `load_state_dict` castea los tensores y puede cambiar el comportamiento numerico.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/pe-core-g14-448-fp16
- Modelo base en `timm`: https://huggingface.co/timm/vit_pe_core_gigantic_patch14_448.fb/tree/fb096c09d13bd2e3827aed4dbdffb8a6b8e0c10b
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` (commit `5151c55e1`) en el repositorio fastforks
- Evidencia de licencia en `timm`: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
