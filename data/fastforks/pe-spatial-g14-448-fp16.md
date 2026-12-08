# fastforks/pe-spatial-g14-448-fp16

## Resumen

`fastforks/pe-spatial-g14-448-fp16` es una conversion a float16 del checkpoint `timm/vit_pe_spatial_gigantic_patch14_448.fb`, un Vision Transformer de tipo "gigantic" con perception encoder (PE) y parches de 14x14 a resolucion 448x448, publicado originalmente en la libreria `timm`. El modelo base procede de Meta (el sufijo `.fb` indica pesos de Facebook/Meta) y esta pensado para extraccion de caracteristicas visuales de alta calidad, no para generacion de texto.

Esta ficha describe una re-publicacion de pesos: el autor `fastforks` no ha reentrenado ni modificado la arquitectura, solo ha convertido el `model.safetensors` original de float32 a float16, manteniendo en float32 los tensores sensibles (estadisticas de normalizacion, embeddings de posicion y token, tensores de dimension 0 o 1, y matrices que float16 degradaria con error relativo superior a 1e-3). De los 704 tensores de punto flotante, 201 quedan en float16.

La relevancia es practica: reduce el peso del repositorio de 7.407,6 MB a 3.709,6 MB (aproximadamente la mitad) manteniendo, segun la verificacion del autor, salidas byte-identicas a las del original cuando se carga en float16 sobre CUDA. Es util para quien quiera desplegar el ViT gigantic con menor huella de VRAM sin cambiar el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con perception encoder (PE), patch size 14, resolucion 448 |
| Parametros totales | no disponible (el repo pesa 3,7 GB en fp16, lo que sugiere del orden de 1.800 M de parametros, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de texto) |
| Tipos de cuantizacion | float16 (pesos); el original es float32 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-spatial-g14-448-fp16.safetensors`, 3.709.576.296 bytes) |

## Arquitectura y entrenamiento

Se trata de un Vision Transformer con perception encoder y parches de 14x14 sobre entradas de 448x448, en la variante "gigantic" de la familia `vit_pe_spatial` de `timm`. El modelo base es `timm/vit_pe_spatial_gigantic_patch14_448.fb`, cuyos pesos proceden de Meta. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de imagenes o tokens vistos, ni sobre si hubo etapas de ajuste supervisado o contrastivo.

La unica innovacion tecnica documentada en esta ficha es el proceso de conversion a float16 realizado por `fastforks`: redondeo determinista de cada valor float32 a float16, con conservacion selectiva en float32 de 503 de los 704 tensores flotantes por criterios de estabilidad numerica (valores absolutos superiores a 65504 o error relativo superior a 1e-3). Los nombres de claves, las formas y los tensores enteros se mantienen intactos. La verificacion del autor compara la salida `last_hidden_state` contra la referencia y reporta identidad byte a byte entre este archivo y el original cargado en float16, tanto en modo portable como en modo kernels, sobre una RTX 5060 Ti con torch 2.14.1+cu130.

## Capacidades

- Extraccion de caracteristicas visuales (`last_hidden_state`) para imagenes de 448x448.
- Vision por computador de proposito general: clasificacion, retrieval y tareas de representacion visual mediante embeddings.
- Uso como backbone congelado en pipelines de vision (deteccion, segmentacion, clasificacion con cabezales entrenables).
- No soporta generacion de texto, tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de audio.
- No dispone de modo "thinking" ni etiquetas think.
- No es un modelo instruct ni conversacional.

## Casos de uso

- Extraccion de embeddings visuales a gran escala: el modelo genera representaciones de alta dimensionalidad para imagenes de 448x448, utiles para busqueda visual y deduplicacion en catalogos de imagenes, con la ventaja de que el fp16 reduce a la mitad la VRAM necesaria frente al checkpoint original.
- Backbone congelado para clasificacion de imagenes: se puede conectar un cabezal lineal sobre `last_hidden_state` y entrenar solo ese cabezal, aprovechando la calidad de las features del ViT gigantic y el ahorro de memoria del fp16.
- Sistemas de moderacion de contenido visual: las features del modelo pueden alimentar un clasificador ligero que detecte categorias de imagen en un pipeline de revision, con inferencia en GPU de consumo.
- Preprocesado en pipelines multimodales: usar el ViT como encoder visual de un sistema mayor (por ejemplo, un VLM casero) donde el resto de componentes se entrenan por separado.
- Investigacion en representaciones visuales: comparar el comportamiento de features del modelo gigantic frente a variantes base o large de la misma familia `vit_pe_spatial`, con menor coste de almacenamiento al usar la version fp16.
- Despliegue en estaciones con una sola GPU de consumo: al ocupar aproximadamente 3,7 GB de pesos, cabe en tarjetas con 8 GB o mas de VRAM, lo que permite prototipar sin acceso a A100 o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion numerica de la conversion:

| Modo | Este archivo: error medio / maximo | Original: error medio / maximo | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,002545 / 0,01167 (cota 0,0039 / 0,018) | 0,002545 / 0,01167 (cota 0,0039 / 0,018) | identica | PASS |
| kernels | 0,005182 / 0,02189 (cota 0,0078 / 0,033) | 0,005182 / 0,02189 (cota 0,0078 / 0,033) | identica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,7 GB solo para pesos en float16, mas activaciones y buffers; en la practica se recomienda un minimo de 6-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM; el autor verifico sobre una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (RTX 3060 Ti, 4060 Ti, 4070, 5060 Ti, etc.).
- Opciones de despliegue: el autor indica que el archivo se usa directamente con el runner de `fastforks` en float16 sobre CUDA; sin esa libreria, es un safetensors estandar que se puede cargar con `load_state_dict` en PyTorch (el cast a float16 se realiza automaticamente al dtype del modelo). No se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/pe-spatial-g14-448-fp16 | no disponible (repo 3,7 GB fp16) | 448x448 | safetensors fp16 | Apache-2.0 | Hugging Face |
| timm/vit_pe_spatial_gigantic_patch14_448.fb | no disponible (repo 7,4 GB fp32) | 448x448 | safetensors fp32 | Apache-2.0 | Hugging Face |
| Otras variantes `vit_pe_spatial` de timm (base, large) | no disponible | 448x448 | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: hereda cualquier sesgo o limitacion del checkpoint original `timm/vit_pe_spatial_gigantic_patch14_448.fb`, sobre el que no se aporta informacion de sesgos.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de texto, razonamiento o agentes.
- El redondeo a float16 introduce un error maximo de 0,02189 en `last_hidden_state` en modo kernels (cota 0,033); aunque el autor reporta identidad byte a byte frente al original cargado en float16, no se garantiza paridad con el original en float32.
- La licencia Apache-2.0 se hereda del re-host de timm; el autor indica que el repositorio fuente no incluye archivo de licencia y que la licencia figura en la model card. Conviene verificar los terminos del checkpoint original antes de uso comercial.
- El modelo no esta afiliado a los autores originales; la conversion la realizan los mantenedores de `fastforks`.
- No se documentan idiomas, contexto de texto ni capacidades multimodales mas alla de la vision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de la conversion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/fastforks/pe-spatial-g14-448-fp16
- Modelo base en timm: https://huggingface.co/timm/vit_pe_spatial_gigantic_patch14_448.fb/tree/f2cea21ca9d5900061bee5e896031ab4e8352936
- Repositorio de fastforks: https://github.com/kleinicke/fastforks
- Script de conversion: `tools/convert_fp16.py` en el repositorio de fastforks (commit `5151c55e1`)
- Referencia de licencia en timm: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
