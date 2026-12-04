# mradermacher/Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF

## Resumen

Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF es una cuantizacion en formato GGUF del modelo de embeddings multimodal Nemotron-3.5-Embed-8B-NVFP4, desarrollado originalmente por NVIDIA. La cuantizacion corre a cargo de mradermacher, un conocido publicador de versiones GGUF de la comunidad. El modelo base es un encoder de embeddings de 7.952.683.484 parametros (aproximadamente 8B) que genera representaciones vectoriales tanto de texto como de imagenes, orientado a tareas de recuperacion de informacion, RAG y busqueda semantica.

La relevancia de esta ficha radica en que se trata de una version cuantizada con tecnicas i1 (imatrix) que permite ejecutar un modelo de embeddings de 8B en hardware mas modesto que el modelo original en NVFP4, manteniendo la capacidad multimodal (texto e imagen). El modelo soporta mas de 30 idiomas, incluido el espanol, lo que lo hace adecuado para sistemas de recuperacion multilingue.

El repositorio incluye un amplio abanico de cuantizaciones que van desde 2,0 GB (i1-IQ1_S) hasta 5,2 GB (i1-Q4_1), lo que facilita el despliegue en distintos entornos. La licencia es openmdw-1.1, una licencia abierta especifica de OpenMDW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings (multimodal: texto e imagen); detalles internos no disponibles |
| Parametros totales | 7.952.683.484 (~8B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1 (todas i1/imatrix) |
| Idiomas soportados | Multilingue: en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (cuantizaciones i1); modelo base en NVFP4 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un modelo de embeddings multimodal que produce embeddings de texto e imagen (tags: multimodal-embedding, image-embeddings, text-embeddings). El modelo base es nvidia/Nemotron-3.5-Embed-8B-NVFP4, publicado por NVIDIA en formato NVFP4 (formato de cuantizacion de 4 bits de NVIDIA). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la cuantizacion i1 (imatrix) realizada por mradermacher, que utiliza un fichero imatrix para calcular pesos de importancia por tensor y asi mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Ademas, se ofrece un repositorio estatico separado con cuantizaciones no-i1 y, si procede, los ficheros mmproj necesarios para la parte de vision.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda.
- Generacion de embeddings de imagen (modelo multimodal), lo que permite busqueda cruzada texto-imagen e imagen-imagen.
- Soporte multilingue en mas de 30 idiomas, incluido el espanol.
- Orientado a tareas de retrieval, RAG (retrieval-augmented generation) y semantic search.
- Compatible con transformers y con vLLM segun los tags del repositorio.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas conversacionales; su funcion es producir representaciones vectoriales.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (thinking), al no ser un modelo de ese tipo.

## Casos de uso

- Sistemas RAG corporativos: el modelo genera embeddings de documentos y consultas para recuperar fragmentos relevantes antes de pasarlos a un LLM generativo; su naturaleza multilingue permite indexar documentacion en varios idiomas y consultar en espanol.
- Busqueda semantica en bases de conocimiento internas: se indexan articulos, manuales o tickets con embeddings de 8B y se recuperan por similitud semantica en lugar de por coincidencia de palabras clave.
- Busqueda multimodal de productos: al generar embeddings de imagen y texto, permite buscar productos por descripcion textual o por imagen similar en catalogos de e-commerce.
- Moderacion y deduplicacion de contenido: los embeddings permiten detectar duplicados o contenido casi identico en grandes corpus de texto e imagenes.
- Clasificacion y clustering de documentos: los vectores generados sirven como caracteristicas para agrupar noticias, tickets o imagenes por tematica sin entrenar un modelo desde cero.
- Sistemas de recomendacion basados en contenido: se calculan similitudes entre embeddings de items y de usuarios para sugerir contenido relacionado, aprovechando la representacion conjunta texto-imagen.
- Indexacion multilingue para atencion al cliente: se indexan FAQs y documentacion en varios idiomas y se recuperan respuestas relevantes independientemente del idioma de la consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero aproximado, mas overhead de contexto y runtime):
  - i1-IQ1_S: ~2,0 GB
  - i1-IQ2_M: ~3,0 GB
  - i1-IQ3_M: ~3,9 GB
  - i1-IQ4_XS: ~4,5 GB
  - i1-Q4_K_M: ~5,0 GB (recomendada como equilibrio calidad/velocidad)
  - i1-Q4_1: ~5,2 GB
- GPU recomendadas: al tratarse de un modelo de 8B cuantizado, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; para las cuantizaciones mas grandes se recomienda al menos 8 GB de VRAM. Para despliegue en servidor, A100 o H100 ofrecen mayor throughput en indexacion por lotes.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (desde ~2 GB hasta ~5,2 GB de pesos).
- Opciones de despliegue: llama.cpp, Ollama, y segun los tags tambien vLLM y transformers para el modelo base; el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF (este) | ~8B | no disponible | Si (texto+imagen) | openmdw-1.1 | GGUF (i1) |
| Modelo base nvidia/Nemotron-3.5-Embed-8B-NVFP4 | ~8B | no disponible | Si | openmdw-1.1 | NVFP4 |
| Otros modelos de embeddings de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generar texto, razonar ni mantener conversaciones; su unico proposito es producir embeddings.
- Las cuantizaciones de muy baja precision (i1-IQ1_S, i1-IQ1_M) degradan notablemente la calidad de los embeddings; el propio autor las etiqueta como "for the desperate" y "mostly desperate". Para produccion se recomienda i1-Q4_K_M o superior.
- La cuantizacion i1 puede introducir perdida de calidad respecto al modelo base en NVFP4; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de sesgos inheritos al dataset de entrenamiento del modelo base, no documentados en la informacion disponible.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el campo license del repositorio aparece como "other" con enlace a OpenMDW, por lo que conviene verificar los terminos exactos.
- No se dispone de informacion sobre la longitud de contexto maxima, lo que limita la planificacion de indexacion de documentos largos.
- Los ficheros mmproj para la parte de vision, si existen, se encuentran en el repositorio estatico separado, no en este; es necesario descargarlos aparte para usar las capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Nemotron-3.5-Embed-8B-NVFP4-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
