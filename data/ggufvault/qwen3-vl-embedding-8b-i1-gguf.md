# ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF

## Resumen
`ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF` es la version cuantizada en formato GGUF del modelo `Qwen/Qwen3-VL-Embedding-8B`, un modelo de embeddings multimodales de 7.568.405.504 parametros (8.14B segun la model card) con arquitectura `Qwen3VLForConditionalGeneration`, publicada por el usuario `ggufvault` bajo licencia Apache 2.0. El objetivo de esta variante es ofrecer pesos cuantizados mediante llama.cpp (perfiles IQ4_NL e IQ4_XS generados con iMatrix) para ejecutar el modelo en local con Ollama, LM Studio, Jan, Open WebUI o el propio llama.cpp, con el fichero adicional `mmproj` que procesa la entrada visual.

El modelo base proviene de `Qwen/Qwen3-VL-8B-Instruct` y esta orientado a generar representaciones vectoriales de pares imagen-texto, texto-texto y documento, usables para busqueda, recuperacion, clasificacion y similitud semantica. Es relevante porque llevar un modelo de embeddings de 8B con vision a formatos GGUF cuantizados a 4 bits permite desplegar pipelines de busqueda multimodal en infraestructura modestas, algo normalmente reservado a modelos de 2B o a servicios en la nube.

La informacion publicada por el autor incluye tablas comparativas del modelo base con otros VLM de embedding (VLM2Vec, GME, RzenEmbed, entre otros) en tareas de imagenes, video y documentos visuales, con un resultado global de 77.9 en el conjunto "All" de 78 datasets. Los metadatos de idiomas no estan disponibles en la ficha del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (`qwen3_vl`), transformer multimodal con modulo de vision y proyector `mmproj` |
| Parametros totales | 7.568.405.504 (7.57B) segun metadatos del Hub; 8.14B segun la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS (iMatrix); existe un repositorio separado con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero `mmproj` para la vision) |

## Arquitectura y entrenamiento
El modelo base es un `Qwen3-VL` de la familia Qwen3, implementado en la clase `Qwen3VLForConditionalGeneration`. Se trata de un transformer multimodal que combina un codificador de vision con el modelo de lenguaje y un proyector (`mmproj`) que adapta las caracteristicas visuales al espacio de embeddings del texto. El modelo derivado `Qwen3-VL-8B-Instruct` se adapta a la tarea de embedding, de modo que las salidas son vectores para similitud semantica en lugar de texto generativo.

Esta version ha sido cuantizada por `ggufvault` con llama.cpp empleando cuantizacion ponderada iMatrix sobre un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y chain-of-thought). La composicion del dataset declarada incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La model card indica ademas el uso de la plantilla de chat ChatML heredada de `Qwen/Qwen3-VL-8B-Instruct` (5291 caracteres, compatible con `--jinja`) y unos valores por defecto de muestreo de `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.0` en `generation_config.json`. No se dispone de informacion sobre el número de tokens de entrenamiento, composicion completa del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades
- Generacion de embeddings multimodales: representacion vectorial de texto, imagenes y pares imagen-texto, segun el pipeline `image-text-to-text` y las etiquetas de `feature-extraction` y `sentence-similarity`.
- Recuperacion de informacion multimodal: busqueda y matching entre consultas textuales e imagenes, segun las tareas de Image RET, Video RET y VisDoc VR recogidas en las tablas comparativas.
- Clasificacion y clustering semantico: util para categorizacion automatica de imagenes y documentos por la familia de tareas incluidas en los benchmarks (`Class.`, `Clust.`, `Bitxt Mining`, `Rerank`, `STS`).
- Comprension visual y de video: `Image CLS`, `Image QA`, `Video CLS`, `Video QA` y `Video MRET` figuran en los resultados comparativos.
- Procesamiento de documentos visuales: el bloque VisDoc (VDRv1, VDRv2, VR y OOD) sugiere capacidad de manejar documentos con layout.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con `mmproj` para la parte visual.
- Soporte de plantilla de chat tipo ChatML y `--jinja`, orientado a integracion con harness de `sentence-transformers` o endpoints compatibles (`endpoints_compatible` en las etiquetas).
- No disponible: capacidades de tool calling o agentic reasoning no se declaran en la informacion del repositorio; tampoco se confirman idiomas soportados ni context window.

## Casos de uso
- Busqueda multimodal en catalogo de producto: indexar imagenes de articulos con el modelo y permitir consultas en lenguaje natural que devuelvan el articulo mas similar por vector; el pipeline `image-text-to-text` y las puntuaciones de Image RET del base son directamente aplicables.
- Busqueda en ficheros visuales y documentos escaneados: usar el bloque VisDoc del modelo para recuperar paginas de facturas, contratos o manuales por consulta textual y por similitud de layout.
- Clustering de activos visuales: agrupar grandes volumenes de imagenes (redes sociales, archivo fotografico) por similitud semantica sin etiquetas, tarea cubierta por el benchmark `Clust.` del base.
- Reranking de resultados de busqueda: generar embeddings de query y de pasajes candidatos y ordenar por similitud; el rol de `Rerank` se recoge en las tablas del modelo base.
- Deduplicacion y deteccion de contenido duplicado: comparar imagenes y videos por similitud de vector para eliminar duplicados en pipelines de datos de entrenamiento.
- Moderacion y clasificacion de contenido multimedia: asignar categorias a imagenes y videos mediante clasificacion semantica con el modelo base.
- Integracion en un backend local sin GPU de gran capacidad: al estar cuantizado en GGUF (IQ4_NL/IQ4_XS), el modelo puede cargarse en Ollama o llama.cpp dentro de un entorno on-premise, evitando el envio de datos a servicios externos.

## Benchmarks y rendimiento
Los siguientes datos corresponden al modelo base `Qwen/Qwen3-VL-Embedding-8B` antes de la cuantizacion, tal como los reproduce la model card. No se han publicado resultados de benchmarks del repositorio cuantizado en si.

### Comparativa multimodal (imagen, video y documentos visuales)

| Modelo | Tamano | Image CLS | Image QA | Image RET | Image GD | Image Overall | Video CLS | Video QA | Video RET | Video MRET | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VLM2Vec | 2B | 58.7 | 49.3 | 65.0 | 72.9 | 59.7 | 33.4 | 30.5 | 20.6 | 30.7 | 28.6 | 44.0 | 47.7 |
| VLM2Vec-V2 | 2B | 62.9 | 56.3 | 69.5 | 77.3 | 64.9 | 39.3 | 34.3 | 28.8 | 36.8 | 34.6 | 69.2 | 59.2 |
| GME-2B | 2B | 54.4 | 29.9 | 66.9 | 55.5 | 51.9 | 34.9 | 42.0 | 25.6 | 31.1 | 33.6 | 76.8 | 55.3 |
| GME-7B | 7B | 57.7 | 34.7 | 71.2 | 59.3 | 56.0 | 37.4 | 50.4 | 28.4 | 37.0 | 38.4 | 79.3 | 59.1 |
| Ops-MM-embedding-v1 | 8B | 69.7 | 69.6 | 73.1 | 87.2 | 72.7 | 59.7 | 62.2 | 45.7 | 43.2 | 53.8 | 74.4 | 68.9 |
| IFM-TTE | 8B | 76.7 | 78.5 | 74.6 | 89.3 | 77.9 | 60.5 | 67.9 | 51.7 | 54.9 | 59.2 | 79.5 | 74.1 |
| RzenEmbed | 8B | 70.6 | 71.7 | 78.5 | 92.1 | 75.9 | 58.8 | 63.5 | 51.0 | 45.5 | 55.7 | 81.3 | 72.9 |
| Seed-1.6-embedding-1215 | unknown | 75.0 | 74.9 | 79.3 | 89.0 | 78.0 | 85.2 | 66.7 | 59.1 | 54.8 | 67.7 | 82.2 | 76.9 |
| Qwen3-VL-Embedding-2B | 2B | 70.2 | 74.4 | 74.9 | 88.6 | 75.0 | 72.8 | 63.8 | 52.3 | 51.6 | 61.1 | 80.2 | 73.4 |
| **Qwen3-VL-Embedding-8B** | 8B | 74.4 | 81.0 | 80.0 | 92.2 | 80.1 | 79.1 | 70.1 | 57.0 | 53.2 | 66.1 | 83.3 | **77.9** |

### Comparativa en tareas de embedding textual

| Modelo | Tamano | Mean (Task) | Mean (Type) | Bitxt Mining | Class. | Clust. | Inst. Retri. | Multi. Class. | Pair. Class. | Rerank | Retri. | STS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NV-Embed-v2 | 7B | 56.29 | 49.58 | 57.84 | 57.29 | 40.80 | 1.04 | 18.63 | 78.94 | 63.82 | 56.72 | 71.10 |
| GritLM-7B | 7B | 60.92 | 53.74 | 70.53 | 61.83 | 49.75 | 3.45 | no disponible | no disponible | no disponible | no disponible | no disponible |

La ficha original del modelo base incluye más columnas y modelos que no aparecen reproducidas integramente en el repositorio cuantizado.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 9.0 GB con los ficheros IQ4_NL e IQ4_XS; como referencia, un unico perfil de 4 bits para 7.57-8.14B parametros suele requerir en torno a 5-6 GB para pesos, mas overhead del codificador de vision (`mmproj`) y de la cache KV. No hay cifras oficiales de VRAM en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card. Por tamano, encaja en GPU con 8-16 GB de VRAM para el perfil IQ4; para los perfiles Q4_K_M/Q5_K_M/Q6_K/Q8_0 del repositorio hermano se necesitara mas VRAM.
- ¿Cabe en consumer GPU? Si, dentro del rango de 8-16 GB para el perfil IQ4_NL/IQ4_XS, siempre que el runtime soporte el fichero `mmproj` para la parte de vision. No se confirma en la informacion proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el tag `library_name: transformers` indica que tambien se puede cargar con la libreria de Hugging Face, aunque es un repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
La tabla de la seccion de benchmarks ya incluye los modelos comparables de la misma categoria (VLM embedding multimodal): VLM2Vec 2B, VLM2Vec-V2 2B, GME-2B, GME-7B, Ops-MM-embedding-v1 8B, IFM-TTE 8B, RzenEmbed 8B y Seed-1.6-embedding-1215. De todos ellos, solo RzenEmbed, IFM-TTE y Ops-MM-embedding-v1 tienen tamano comparable (8B). Qwen3-VL-Embedding-8B obtiene el mejor "All" de la tabla (77.9 frente a 74.1 de IFM-TTE, 72.9 de RzenEmbed y 68.9 de Ops-MM-embedding-v1). En la comparativa textual, los modelos observados son NV-Embed-v2 7B y GritLM-7B. Licencia de los modelos comparables: no disponible en la informacion proporcionada salvo para el modelo de esta ficha (Apache 2.0).

## Limitaciones y advertencias
- Los benchmarks publicados corresponden al modelo base antes de la cuantizacion; no hay evaluacion independiente de IQ4_NL ni IQ4_XS, por lo que puede haber degradacion de calidad respecto al modelo original, especialmente en tareas de similitud fina.
- La cuantizacion IQ4_NL/IQ4_XS reduce la precision del codificador de vision (`mmproj`) y puede introducir perdidas no cuantificadas en tareas de VisDoc o Video.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni evaluaciones de robustez; las etiquetas de idioma en el Hub aparecen como no disponibles.
- No hay datos de longitud de contexto en la informacion proporcionada; conviene asumir el limite del modelo base.
- Riesgo de alucinacion: no se reporta, pero es un modelo de embedding y no de generacion: su uso previsto es la produccion de vectores, no la respuesta a preguntas abiertas.
- La model card indica que esta version solo proporciona IQ4_NL e IQ4_XS; los perfiles K-Quants estandar estan en un repositorio separado, lo que puede afectar a la reproducibilidad si solo se descarga este repo.
- Produccion: la licencia Apache 2.0 permite uso comercial, pero la cuantizacion es obra de un tercero (`ggufvault`), no de Qwen; no se incluye garantia sobre la fidelidad respecto al modelo original.
- El repositorio proviene de una cuenta de cuantizacion independiente y no oficial; conviene validar los hashes y los ficheros antes de usarlos en flujos criticos.

## Enlaces
- Repositorio cuantizado: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Perfil de autor: https://huggingface.co/ggufvault
- Repositorio guante de K-Quants: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-GGUF
- Linea ascendente del modelo: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
