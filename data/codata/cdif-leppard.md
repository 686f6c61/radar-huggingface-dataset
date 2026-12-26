# codata/cdif-leppard

## Resumen

CDIF Leppard es un modelo experimental de extraccion de informacion cientifica desarrollado por CODATA, construido sobre una red neuronal de grafos (GNN) y disenado para identificar, interpretar y estructurar variables cientificas junto con sus unidades asociadas a partir de conjuntos de datos y documentacion heterogenea. Forma parte del marco CDIF 1.1 (Cross-Domain Interoperability Framework) y supone el primer modelo de IA de CODATA, publicado como version pre-release.

Tecnicamente no es un modelo generativo, sino un indice de embeddings sobre grafo: contiene 1.681.152 nodos (vectores) de 768 dimensiones, generados a partir del modelo base `nomic-ai/nomic-embed-text-v1.5` y propagados mediante APPNP / Residual-GCN con 2 capas, alpha=0.5 y kNN=5. El repositorio ocupa aproximadamente 10,5 GB e incluye los tensores `H_gnn` y `H_raw` en safetensors, metadatos alineados por fila en Parquet y la configuracion del indice.

Su relevancia radica en que habilita interoperabilidad semantica y datos de investigacion accionables por maquina: descubrimiento de variables por perfil, armonizacion de esquemas, normalizacion de unidades de medida y anclaje a ontologias (CF Standard Names, QUDT, Darwin Core). El modelo se distribuye bajo licencia CC-BY-4.0 y cuenta con un toolkit CLI companion en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN sobre embeddings (APPNP / Residual-GCN, layers=2, alpha=0.5, knn=5) |
| Parametros totales | no disponible (indice de 1.681.152 nodos x 768 dimensiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un indice de embeddings, no un modelo de contexto) |
| Tipos de cuantizacion | no disponible (tensores float32) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (embeddings.safetensors) + metadata.parquet + config.json |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de red neuronal de grafos (GNN) aplicada sobre un grafo de conocimiento cientifico. Los embeddings de partida provienen de `nomic-ai/nomic-embed-text-v1.5`, modelo base de 768 dimensiones. Sobre esos embeddings base se aplica propagacion APPNP / Residual-GCN con 2 capas, parametro alpha=0.5 y un grafo kNN con k=5, generando dos tensores: `H_gnn` (embeddings propagados por el grafo) y `H_raw` (embeddings base brutos), ambos float32 y de forma (1681152, 768).

Cada nodo del indice esta alineado por fila con metadatos almacenados en `metadata.parquet`, que incluyen `doc_id`, `dataset_id`, `dataset_name`, `variable_name`, `unit`, `data_type`, `node_types`, `text` y `content_url`. El conjunto cubre variables cientificas y metadatos de repositorios heterogeneos vinculados con vocabularios y ontologias del marco CDIF.

No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO; el modelo se exporto el 2026-12-18 y no se documenta un proceso de entrenamiento supervisado especifico mas alla de la generacion y propagacion de embeddings sobre el grafo.

## Capacidades

- Busqueda semantica de variables cientificas mediante similitud sobre embeddings (`H_gnn` y `H_raw`).
- Descubrimiento de conjuntos de datos similares por perfil de variables, incluso cuando titulos y resumenes emplean terminologia distinta.
- Armonizacion de esquemas y descubrimiento de joins entre datasets CSV/CDIF heterogeneos.
- Recomendacion de variables co-medidas (analisis de lagunas) a partir de datasets pares del grafo.
- Normalizacion y prediccion de unidades de medida con conversiones QUDT y `pint`.
- Audicion de metadatos FAIR y deteccion de anomalias en unidades o `cdif:physicalDataType`.
- Anclaje a vocabularios y ontologias controladas: CF Standard Names, QUDT QuantityKinds y Darwin Core (`schema:propertyID` / `schema:sameAs`).
- Vinculacion de literatura (secciones de Methods o texto) a datasets reales del indice.
- Soporte de propagacion de contexto de 2 capas (APPNP) para el anclaje semantico.
- No es un modelo generativo: no produce texto ni mantiene conversacion; las tareas generativas en el CLI se delegan a modelos LLM externos (por ejemplo `gemma4:31b` o `gemma4:e2b`).

## Casos de uso

- Armonizacion automatica de esquemas y descubrimiento de joins: dado un CSV/CDIF y un repositorio de destino, el modelo alinea variables equivalentes usando `H_gnn` + `H_raw` y genera un esquema CDIF 1.1 fusionado con conversiones de unidades QUDT + `pint`. Es adecuado porque la propagacion por grafo captura equivalencias que la coincidencia superficial de nombres pierde.
- Busqueda de datasets por perfil de variables ("find similar datasets"): a partir de una consulta como "water temperature, dissolved oxygen, pH, turbidity, nitrate" se recuperan los top-k datasets que miden los mismos fenomenos aunque el texto descriptivo difiera.
- Analisis de lagunas y recomendacion de variables co-medidas: dado un dataset parcial, se minan datasets pares del grafo para sugerir variables frecuentemente co-medidas que faltan, util en diseno experimental y curacion de datos.
- Auditoria de metadatos FAIR y de unidades: comparando la unidad declarada de cada columna con sus top-k vecinos, el modelo marca probables errores de metadata o de unidades, adecuado en pupitres de curacion y pipelines de control de calidad.
- Anclaje a vocabularios y ontologias: se mapean columnas crudas de CSV, exportaciones CDIF o texto web a CF Standard Names, QUDT QuantityKinds y Darwin Core, con propagacion de contexto del grafo a 2 capas.
- Vinculacion literatura-metodologia a datasets: extrayendo variables medidas de la seccion de Methods de un articulo se vinculan a datasets reales del indice, util en revisiones sistematicas y catalogos de datos.
- Integracion en repositorios cientificos: ingesta de grafos CDIF con vocabularios y ontologias vinculados en CKAN, Dataverse o triple stores mediante el toolkit companion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 10,5 GB, principalmente por `embeddings.safetensors` con tensores float32 de forma (1681152, 768) x 2 (H_gnn y H_raw).
- Para inferencia por similitud (producto escalar `H_gnn @ q`) se recomienda cargar los tensores con `safe_open` en modo zero-copy mmap (framework numpy) y usar busqueda aproximada por kNN sobre GPU o con indices FAISS/hnswlib.
- VRAM estimada: los tensores float32 completos rondan ~5 GB cada uno; si se cargan ambos en memoria son ~10 GB. Con cuantizacion o carga parcial (mmap) puede reducirse sustancialmente.
- Cabe en GPU de consumo (por ejemplo RTX 3090/4090 de 24 GB) con carga completa; tambien es viable en Apple Silicon y en CPU usando mmap y un indice kNN externo, aunque con mayor latencia.
- Para entornos de produccion a mayor escala se recomienda GPU de datacenter (A100/H100) cuando se realizan busquedas sobre el indice completo repetidamente.
- Opciones de despliegue: uso directo via `huggingface_hub`, `safetensors` y `pyarrow`. No es compatible con vLLM/llama.cpp/Ollama/TGI al no ser un modelo generativo. El toolkit `cdif-repository-integrator` invoca modelos LLM externos (por ejemplo `gemma4:31b` o `gemma4:e2b`) para las tareas de generacion.
- Latencia y throughput concretos no disponibles; dependen del backend de kNN y del hardware.

## Comparativa con modelos similares

No se dispone de comparativa directa con otros modelos de la misma categoria publicada en la informacion proporcionada.

| Modelo | Tipo | Nodos / dimension | Licencia | Disponibilidad |
|---|---|---|---|---|
| codata/cdif-leppard | GNN sobre embeddings (APPNP) | 1.681.152 / 768 | CC-BY-4.0 | Hugging Face |
| nomic-ai/nomic-embed-text-v1.5 | Modelo base de embeddings de texto | No aplica | no disponible en la informacion proporcionada | Hugging Face |
| Otros indices de embeddings cientificos | no disponible | no disponible | no disponible | no disponible |

El modelo base `nomic-embed-text-v1.5` es el componente generador de los embeddings de partida; CDIF Leppard anade la propagacion por grafo (APPNP) y los metadatos alineados de variables cientificas. La comparativa frente a otros modelos de embeddings cientificos especializados no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- Es una version pre-release experimental; la API, el formato del indice y los metadatos pueden cambiar sin aviso.
- No es un modelo generativo: no responde a prompts ni produce texto; no debe esperarse razonamiento libre ni generacion de codigo.
- El dominio esta restringido a variables cientificas y unidades dentro del marco CDIF 1.1; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de falsos positivos en la armonizacion de esquemas y en la prediccion de unidades: el usuario debe validar resultados antes de fusionar datasets o corregir metadatos.
- La cobertura depende de los datos indexados (1.68M+ nodos); variables raras o fuera de los vocabularios soportados (CF, QUDT, Darwin Core) pueden no recuperarse.
- No se documentan sesgos especificos ni evaluaciones multilingues; los idiomas soportados no estan disponibles.
- Los tensores se distribuyen en float32 y el repositorio es grande (~10,5 GB); es necesario planificar almacenamiento y memoria.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; verificar los terminos de los datos fuente vinculados (repositorios y ontologias referenciados) antes de un despliegue en produccion.
- El CLI delega las tareas generativas en modelos LLM externos (`gemma4:31b`, `gemma4:e2b`); la calidad de esos pasos depende de esos modelos, no de CDIF Leppard.

## Enlaces

- Hugging Face: https://huggingface.co/codata/cdif-leppard
- Repositorio CLI y codigo: https://github.com/CDIF4EOSC/cdif-repository-integrator
- Documentacion de arquitectura GNN: https://github.com/CDIF4EOSC/cdif-repository-integrator/blob/main/docs/README.md
- Modelo base de embeddings: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
