# jvzhu/vivien-bookshop-curator

## Resumen

Vivien's Cross-Cultural Bookshelf Curator (version 0.1.0, repositorio `jvzhu/vivien-bookshop-curator`) es un modelo de recuperación semántica multilingüe orientado a la recomendación de libros, desarrollado por Vivien Jiaqian Zhu (朱嘉倩). Se construye como un finetuning ligero sobre el backbone de embeddings `BAAI/bge-m3`, con el que codifica tanto consultas en lenguaje natural como representaciones compactas de cada libro (título, autor, resumen y etiquetas de materia) y las ordena por similitud coseno.

Su propósito es concretamente acotado: dada una preferencia de lectura expresada libremente (por ejemplo, "estética japonesa, moda y el espacio entre cuerpo y textil"), devuelve los títulos del catálogo semilla más relevantes junto con una puntuación de similitud y una explicación heurística basada en los términos solapados. El catálogo semilla está formado por tres fichas de producto identificadas en la tienda Bookshop.org del autor, etiquetada como Eliva Press Catalogue, con temáticas de moda japonesa, literatura comparada sinojaponesa y etnografía visual.

Es relevante como ejemplo de patrón de diseño "catálogo limitado + backbone reutilizado": no se publican pesos nuevos del codificador, sino código y metadatos que cargan `BAAI/bge-m3` en tiempo de ejecución. El repositorio ocupa 0.0 GB y presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto incipiente sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (backbone BAAI/bge-m3) con búsqueda por similitud coseno sobre embeddings |
| Parametros totales | No disponible (los pesos no se distribuyen en el repo; depende de BAAI/bge-m3, cuyos parametros no se detallan en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el proyecto se declara multilingue y hereda el multilingueismo de BAAI/bge-m3) |
| Licencia | MIT para el codigo y los metadatos de este repositorio; los derechos de los libros pertenecen a sus titulares |
| Formato de pesos | No aplica: no se copian pesos en el repositorio; el backbone BAAI/bge-m3 se descarga de Hugging Face en tiempo de ejecucion |

## Arquitectura y entrenamiento

El modelo sigue un esquema de sentence-similarity en dos fases. En la indexacion, cada libro del catálogo (almacenado en `catalog/books.json`) se transforma en una cadena de texto compacta formada por título, autor, resumen original y etiquetas de materia curadas. En la consulta, tanto la petición del usuario como cada representación de libro se codifican con `BAAI/bge-m3` en embeddings multilingües, y el ranking se obtiene por similitud coseno. Las explicaciones devueltas listan los términos de la consulta compartidos con los del catálogo y las etiquetas de materia coincidentes; la propia model card aclara que se trata de heurísticas transparentes y no de explicaciones causales del comportamiento del encoder.

No se documentan detalles de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO. La model card describe el resultado como un finetuning sobre `BAAI/bge-m3` (según el campo `base_model:finetune`), pero no se especifican hiperparámetros, datos adicionales ni procedimiento de afinado. Se incluye además un fallback léxico local para pruebas y demostraciones sin conexión, que el autor indica explícitamente que no debe considerarse un modelo neuronal entrenado.

Un detalle operativo relevante: el repositorio no contiene pesos. Cualquier despliegue descarga `BAAI/bge-m3` desde Hugging Face en la primera ejecución, lo que convierte la dependencia del backbone en un requisito de red y de licencia externa al propio repositorio.

## Capacidades

- Generacion de embeddings multilingues para consultas en lenguaje natural y representaciones de libros, via la interfaz `BookCurator.recommend(query, top_k)`.
- Ranking semantico por similitud coseno sobre el catalogo semilla.
- Recomendacion explicable con puntuacion de similitud y listing de terminos y etiquetas de materia coincidentes.
- Recuperacion por temas de estudios de Asia Oriental: moda japonesa, estetica `ma`, literatura comparada sinojaponesa, literatura de Asia Oriental y etnografia visual.
- Interfaz de linea de comandos (`python -m src.recommend --query ... --top-k N`) y API de Python (`BookCurator.from_pretrained()`).
- Ejecucion en CPU mediante el flag `--device cpu`.
- Fallback lexico local para pruebas y demostraciones sin conexion.
- Extension del catalogo mediante la adicion de registros en `catalog/books.json`.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling, modo de razonamiento ni agentes.

## Casos de uso

- Descubrimiento de lecturas en una libreria academica especializada: el sistema recibe una consulta tematica libre y devuelve los tres titulos del catalogo mejor ordenados, lo que sirve como filtro inicial antes de la revision humana de las fichas de producto.
- Asesoramiento bibliografico en humanidades digitales: un investigador describe un interes (por ejemplo, "etnografia visual, performance y etica de la representacion digital") y obtiene el titulo mas afin junto con las etiquetas de materia que justifican la coincidencia.
- Construccion de un buscador semantico de escaparate: el codigo de ranking puede embeberse en una web o intranet que ofrezca busqueda tematica sobre un catalogo propio, reutilizando el backbone BGE-M3 subyacente.
- Clasificacion y etiquetado previo de catalogos nuevos: antes de incorporar un titulo a `catalog/books.json`, el embedding de su resumen puede compararse con el de los registros existentes para detectar duplicados tematicos o etiquetas mal asignadas.
- Pruebas de concepto de recomendacion explicable: al devolver los terminos solapados junto a la puntuacion, el sistema permite auditar por que un libro sale arriba, algo util en entornos academicos o editoriales con requisitos de transparencia.
- Demostracion docente de embeddings multilingues: el codigo y el fallback lexico permiten comparar en clase el comportamiento de una busqueda puramente lexica frente a una basada en embeddings, sin necesidad de infraestructura GPU.
- Integracion en pipelines de datos editoriales: la salida estructurada por titulo, puntuacion y temas coincidentes facilita su encadenado con generadores de informes o con exportaciones CSV de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (recall, MRR, nDCG), evaluaciones comparativas ni resultados de tareas estandar.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. La huella dependera del backbone `BAAI/bge-m3` que se cargue en tiempo de ejecucion, cuyos parametros no se detallan.
- GPU recomendadas: no disponible; el autor documenta explicitamente la ejecucion en CPU con `--device cpu`.
- Ejecucion en GPU de consumo: no confirmada ni descartada; no hay datos de memoria ni de rendimiento.
- Opciones de despliegue: el repositorio usa la libreria `sentence-transformers`, con instalacion mediante `pip install -r requirements.txt`, y el codigo tiene el flag `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jvzhu/vivien-bookshop-curator | No disponible (depende de BAAI/bge-m3) | No disponible | sentence-similarity / recomendacion de libros | MIT (codigo y metadatos) | Hugging Face, repositorio de 0.0 GB |
| BAAI/bge-m3 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Embeddings multilingues de proposito general | No disponible en la informacion proporcionada | Hugging Face (backbone declarado) |
| Otras alternativas de recomendacion semantica de libros | No disponible | No disponible | sentence-similarity | No disponible | No disponible |

La unica comparacion solida que permite la informacion es con el propio backbone: frente a `BAAI/bge-m3` de proposito general, este repositorio anade un catalogo semilla de tres titulos, un esquema de puntuacion con explicacion heuristica y un fallback lexico, pero no publica pesos propios ni evaluaciones. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- El catalogo semilla contiene solo tres titulos identificados en Bookshop.org; no representa el catalogo completo de la tienda.
- El modelo recomienda unicamente dentro de su catalogo actual y no busca en todo el catalogo de Bookshop.org.
- Las puntuaciones de similitud son senales de ordenacion, no probabilidades, valoraciones de calidad ni juicios de gusto.
- Las explicaciones son heuristicas basadas en solapamiento de terminos; no son explicaciones causales del modelo de embeddings.
- El autor declara que el modelo no infiere la identidad del lector ni pretende saber que libros le gustaran; no debe presentarse como critico literario de proposito general ni como motor de previsiones de ventas.
- La lista de idiomas no se especifica aunque el proyecto se etiqueta como multilingue; no hay evaluacion publicada de calidad por idioma.
- Los pesos no se incluyen: el software depende de la descarga externa de `BAAI/bge-m3` y de su licencia.
- Los derechos de los libros, sus descripciones y las marcas de Bookshop.org no se incluyen como activos del paquete; los resumenes son originales y concisos.
- Precios y disponibilidad en vivo quedan excluidos intencionadamente por su variabilidad.
- El fallback lexico no es un modelo neuronal entrenado y no debe evaluarse como tal.
- No hay contrapartida comunitaria (0 descargas, 0 likes) ni benchmarks que permitan estimar la fiabilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvzhu/vivien-bookshop-curator
- Backbone declarado: https://huggingface.co/BAAI/bge-m3
- Tienda Bookshop.org del autor: https://bookshop.org/shop/vivien_jiaqian_zhu
- Producto: Exploring Art, Knowledge and Movement in Japanese Fashion: https://bookshop.org/p/books/exploring-art-knowledge-and-movement-in-japanese-fashion-vivien-jiaqian-zhu/2686eccf64bd1194?ean=9789999325554
- Producto: Sino-Japanese Literature in Perspective: A Short Communication to the World Literature: https://bookshop.org/p/books/sino-japanese-literature-in-perspective-a-short-communication-to-the-world-literature-vivien-jiaqian-zhu/a4927be891bdcd0e?ean=9789999338639
- Producto: The Visual Ethnographer's Data Other: Secrets Unveiled for a Sociological J. M. Coetzee: https://bookshop.org/p/books/the-visual-ethnographer-s-data-other-secrets-unveiled-for-a-sociological-j-m-coetzee-vivien-jiaqian-zhu-26417-22025-20521/e8697433f020833b?ean=9789999347532
