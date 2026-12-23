# codata/cdif-leppard

## Resumen

`codata/cdif-leppard` no es un modelo generativo, sino un artefacto de embeddings precomputados: un índice de vectores de grafo exportado desde Semantic Croissant / Pale Fire (componente `gnn_vectors`). Contiene 1.681.152 vectores de dimensión 768, generados a partir del modelo base de embeddings `nomic-embed-text` y propagados mediante una red neuronal de grafos de tipo APPNP / Residual-GCN con 2 capas, `alpha=0.5` y `knn=5`.

El problema que resuelve es la búsqueda semántica sobre grafos de conocimiento: en lugar de indexar solo el texto de cada variable o documento, incorpora la estructura del grafo (vecinos k-NN) mediante propagación GNN, de modo que los vectores resultantes capturan tanto el contenido semántico como el contexto relacional. El repositorio incluye además metadatos alineados por fila (identificador de documento, dataset, nombre de variable, unidad, tipo de dato, tipos de nodo, texto y URL de contenido) en formato Parquet.

Es relevante para equipos que necesitan recuperación semántica sobre catálogos de datos científicos o grafos de conocimiento sin tener que entrenar ni ejecutar el pipeline GNN: el índice se distribuye ya calculado en Safetensors (float32) y puede consultarse con un simple producto matricial. El tamaño del repositorio es de 10,5 GB, coherente con dos tensores de 1.681.152 × 768 en float32 (`H_gnn` y `H_raw`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN de propagacion sobre grafo (APPNP / Residual-GCN), no es un transformer generativo |
| Parametros totales | no disponible (es un indice de embeddings, no un modelo con pesos entrenados publicados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la dimension del vector es 768) |
| Tipos de cuantizacion | no disponible; los tensores se distribuyen en float32 |
| Idiomas soportados | no disponible (los vectores derivan de `nomic-embed-text`, que soporta multiples idiomas, pero la ficha no lo declara) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (`embeddings.safetensors`) + `metadata.parquet` + `config.json` |

Datos adicionales del indice:

| Propiedad | Valor |
|---|---|
| Indice | `all` |
| Numero de vectores | 1.681.152 |
| Dimension del embedding | 768 |
| Modelo base de embeddings | `nomic-embed-text` |
| Propagacion GNN | APPNP / Residual-GCN (`layers=2`, `alpha=0.5`, `knn=5`) |
| Fecha de exportacion | 2026-12-18T16:28:09.823738+00:00 |
| Tamano del repositorio | 10,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto combina dos fases. Primero, cada nodo del grafo se representa con un embedding de 768 dimensiones obtenido con `nomic-embed-text` a partir del campo de texto asociado (`H_raw`). Segundo, esos embeddings se propagan sobre un grafo k-NN construido con `knn=5` mediante APPNP / Residual-GCN de 2 capas y factor de teleportacion `alpha=0.5`, produciendo los vectores finales `H_gnn`. APPNP aproxima la propagacion personalizada de PageRank con un esquema de difusion que mezcla la representacion propia del nodo con la de sus vecinos, lo que suaviza los embeddings y aporta contexto estructural sin necesidad de entrenamiento supervisado.

No se dispone de informacion sobre el dataset de origen, el numero de tokens, la composicion del grafo ni sobre procesos de ajuste como RLHF o DPO, que no aplican a este tipo de artefacto. La innovacion tecnica destacable es precisamente el empaquetado reproducible: los tensores se exportan junto con metadatos alineados por fila en Parquet y un `config.json`, lo que permite reproducir la consulta por similitud coseno con un producto matricial (`H_gnn @ q`) tras normalizar el vector de consulta generado con `nomic-embed-text`.

## Capacidades

- Recuperacion semantica sobre un indice de 1.681.152 vectores de 768 dimensiones mediante similitud coseno.
- Representacion de nodos de grafo de conocimiento enriquecida con contexto relacional gracias a la propagacion APPNP / Residual-GCN.
- Consulta directa con vectores generados por `nomic-embed-text`, lo que exige usar el mismo modelo base para las consultas.
- Metadatos por fila: `doc_id`, `dataset_id`, `dataset_name`, `variable_name`, `unit`, `data_type`, `node_types`, `text` y `content_url`, utiles para filtrar y enlazar resultados con el recurso original.
- Doble representacion disponible: `H_raw` (embedding base sin propagar) y `H_gnn` (embedding propagado), lo que permite comparar o combinar ambas senales.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Busqueda semantica de variables en catalogos cientificos: dado un termino de consulta, se genera su embedding con `nomic-embed-text`, se normaliza y se multiplica por `H_gnn` para recuperar las variables mas cercanas, devolviendo `dataset_name`, `variable_name` y `unit` desde el Parquet.
- Descubrimiento de variables relacionadas en un grafo de conocimiento: al usar `H_gnn` en lugar de `H_raw`, la recuperacion incorpora vecinos k-NN del grafo, lo que ayuda a encontrar variables conceptualmente proximas aunque su texto no comparta terminos exactos.
- Enlazado de recursos entre datasets: los campos `content_url` y `dataset_id` permiten resolver los vecinos recuperados hacia sus fuentes originales, facilitando la integracion de catalogos heterogeneos.
- Sistemas de recomendacion de datos: para un dataset o variable de interes, se recuperan los K vecinos mas proximos y se sugieren como alternativas o complementos.
- Deduplicacion y agrupacion de variables: la similitud coseno entre vectores permite detectar variables duplicadas o casi identicas entre distintos datasets, usando `unit` y `data_type` como filtros adicionales.
- Clasificacion y anotacion asistida: los `node_types` y `data_type` del Parquet pueden usarse como etiquetas de referencia para entrenar o validar clasificadores sobre nuevas variables.
- Exploracion de dominios cientificos: agrupando los vectores por `dataset_name` o `node_types` se pueden construir mapas de temas y detectar areas poco cubiertas en el catalogo.
- Filtrado hibrido en motores de busqueda: combinar el score coseno con filtros estructurados sobre `unit`, `data_type` o `dataset_id` antes de ordenar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 10,5 GB de repositorio; los dos tensores float32 (`H_gnn` y `H_raw`) suman aproximadamente 10,3 GB, mas el Parquet de metadatos.
- VRAM/RAM para carga completa: en torno a 10-11 GB si se cargan ambos tensores en memoria en float32; unos 5,2 GB si solo se carga `H_gnn`.
- Carga en GPU: cualquier GPU con 12 GB o mas de VRAM puede alojar un tensor completo; una RTX 4090 (24 GB) permite cargar `H_gnn` y `H_raw` simultaneamente.
- GPU de datacenter: A100 (40/80 GB) y H100 permiten mantener el indice en memoria y servir consultas por lotes con mayor throughput.
- Opciones en consumer GPU: con 8 GB de VRAM es necesario cargar solo `H_gnn` o particionar el indice; en CPU es viable con suficiente RAM (16 GB o mas) usando NumPy.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. El uso previsto es mediante `safetensors.numpy.load_file` y `pyarrow.parquet`, o indexandolo en un motor vectorial (FAISS, hnswlib, Qdrant, Milvus) para busqueda aproximada.
- Latencia y throughput: no disponibles. La consulta exacta por producto matricial sobre 1,68 M de vectores de 768 dimensiones es una operacion BLAS de aproximadamente 1,3 GFLOP por consulta, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el artefacto es equivalente a un indice vectorial precomputado de 1,68 M de vectores de 768 dimensiones, categoria en la que las alternativas habituales son indices construidos por el propio usuario con FAISS o hnswlib sobre embeddings de `nomic-embed-text`; la diferencia es que aqui los vectores ya incorporan propagacion GNN sobre un grafo k-NN.

| Aspecto | `codata/cdif-leppard` | Indice FAISS propio sobre `nomic-embed-text` |
|---|---|---|
| Naturaleza | Indice precomputado con propagacion GNN | Indice construido por el usuario |
| Vectores | 1.681.152 | Depende del corpus |
| Dimension | 768 | 768 |
| Contexto relacional | Si (APPNP / Residual-GCN, `knn=5`) | No |
| Metadatos incluidos | Si (Parquet alineado) | No |
| Licencia | cc-by-4.0 | Depende del corpus y del modelo base |
| Disponibilidad | Publicado en Hugging Face | A construir |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde instrucciones; cualquier uso como chatbot o asistente es inviable.
- Las consultas deben generarse con el mismo modelo base (`nomic-embed-text`) y normalizarse; usar otro modelo de embeddings produce resultados sin sentido.
- El indice esta fijado a un snapshot concreto (exportado el 2026-12-18): no se actualiza automaticamente si cambia el grafo o los datos de origen.
- El repositorio no declara idiomas soportados; el comportamiento multilingue depende exclusivamente de `nomic-embed-text` y no esta verificado en esta ficha.
- No hay informacion sobre sesgos, calidad de los metadatos ni cobertura del grafo de origen, por lo que los resultados de recuperacion pueden heredar sesgos del catalogo subyacente.
- La licencia cc-by-4.0 permite uso comercial con atribucion; es obligatorio citar la fuente y conservar la indicacion de licencia.
- El repositorio tiene 0 descargas y 0 likes y no incluye pipeline declarado, lo que sugiere un artefacto poco validado por la comunidad; conviene verificar la integridad de los tensores y de los metadatos antes de usarlo en produccion.
- El campo `config.json` y el ejemplo de uso de la model card hacen referencia a `your-org/all` en lugar del ID real `codata/cdif-leppard`, por lo que el codigo de ejemplo debe adaptarse.
- La carga completa requiere alrededor de 10 GB de memoria; en entornos con RAM limitada es necesario particionar el indice o usar busqueda aproximada.

## Enlaces

- Hugging Face: https://huggingface.co/codata/cdif-leppard
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
