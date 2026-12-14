# anne-voigt/biodata-registry

## Resumen

`anne-voigt/biodata-registry` no es un modelo de lenguaje, sino un paquete Python instalable mediante pip que implementa un registro de manifiestos de datasets en YAML para agentes bioinformaticos. Su funcion principal es descubrir e indexar manifiestos (un fichero YAML por dataset) en tiempo de importacion, validarlos contra un esquema tipado (`DatasetManifest`) y exponer esa metadata a traves de un servidor FastMCP, de modo que procesos agente puedan consultar informacion de datasets via el protocolo MCP.

El paquete incluye como primera entrada el dataset de microarray bulk PDAC de Moffitt et al. 2015 (GSE71729) y define un modelo de datos estricto con campos como `dataset_id`, `organism`, `modality`, `platform`, `valid_workflows` y `limitations`. Ademas incorpora dos artefactos auxiliares: pattern sets (matrices de pesos genes x patrones, por ejemplo resultados de CoGAPS para transferencia con projectR) y tablas de referencia genetica (mapas HGNC/Ensembl, longitudes de genes, conjuntos Hallmark), ambas con verificacion de integridad mediante sha256.

Es relevante para desarrolladores e investigadores que construyen agentes bioinformaticos porque estandariza como se declara y consume la metadata de un dataset, impone reglas de rechazo (`get_prohibited_inferences`) y permite que un agente consulte que analisis son validos sobre cada dataset antes de ejecutarlos. No contiene pesos, no realiza inferencia y no es un modelo entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete Python; no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card menciona `spdx: none_stated` para los pattern sets) |
| Formato de pesos | No disponible; el paquete distribuye manifiestos YAML, matrices TSV y tablas gzip |
| Interfaz | API Python (`get_registry`, `load_manifest`, `list_available_datasets`) y servidor FastMCP |
| Herramientas MCP | `list_datasets`, `get_manifest`, `get_prohibited_inferences`, `get_contrast_definition` |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |
| Fecha de creacion | 2026-06-16 |
| Ultima actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento: el repositorio es una libreria Python. Su diseno se apoya en tres piezas. Primero, un registro que escanea `biodata_registry/manifests/<dataset_id>.yaml` en tiempo de importacion y valida cada fichero contra un esquema tipado (`DatasetManifest`) con campos obligatorios como `accession`, `organism`, `modality`, `platform`, `data_level`, `feature_id_type`, `expression_source`, `metadata_source`, `group_columns`, `valid_workflows` y `limitations`. Segundo, un servidor FastMCP (`python -m biodata_registry.server`) que expone cuatro herramientas de consulta de metadata. Tercero, subsistemas separados para pattern sets (ADR-0045) y tablas de referencia genetica (ADR-0047).

Los pattern sets se almacenan como matrices TSV genes x patrones con verificacion criptografica: `fetch_pattern_matrix(id)` rechaza un set si falla la validacion, no tiene matriz alojada, no tiene sha256 registrado o no coincide con ese hash. La derivacion se realiza con `scripts/ingest/cancer_gear/derive_pattern_tsv.py` y debe ser reproducible. Las tablas de referencia genetica se distribuyen comprimidas con gzip dentro del wheel, con un `MANIFEST.yaml` que registra fuente, release, licencia, generador, recuento de filas y dos sha256 (tabla descomprimida y fichero tal como se distribuye); cada lectura verifica ambos y lanza `IntegrityError` si no coinciden.

## Capacidades

- Descubrimiento e indexacion automatica de manifiestos YAML de datasets en tiempo de importacion.
- Validacion de manifiestos contra un esquema tipado (`DatasetManifest`).
- Exposicion de metadata de datasets a agentes mediante servidor FastMCP y cuatro herramientas MCP.
- Consulta de reglas de rechazo (`get_prohibited_inferences`) y de definiciones de contrastes (`get_contrast_definition`).
- Gestion de pattern sets con comprobacion de compatibilidad (`pattern_set_compatibility`), verificacion de copias (`verify_pattern_copy`) y fetch estricto con validacion de integridad.
- Carga de tablas de referencia genetica: mapas de identificadores (`load_gene_map`), longitudes de genes y conjuntos Hallmark, con verificacion de sha256 en cada lectura.
- Overlay de simbolos geneticos previos (`previous_symbol_overlay`).
- Extension sin cambios de codigo: anadir un YAML en el directorio de manifiestos basta para que el registro lo detecte.
- No incluye generacion de texto, razonamiento, codigo, vision, audio ni tool calling generativo: las "herramientas" son funciones de consulta de metadata, no capacidades de un LLM.

## Casos de uso

- Construccion de agentes bioinformaticos que necesitan saber que datasets estan disponibles y con que modalidad antes de planificar un analisis: el agente llama a `list_datasets` via MCP y obtiene IDs, titulos y modalidades.
- Validacion previa de workflows: un agente consulta `valid_workflows` y `limitations` de un manifiesto para decidir si un analisis concreto (por ejemplo, un contraste diferencial sobre microarray bulk) es admisible antes de ejecutarlo.
- Aplicacion de reglas de rechazo en produccion: `get_prohibited_inferences` devuelve las inferencias prohibidas declaradas en el manifiesto, lo que permite al agente negarse a responder o a ejecutar analisis no soportados.
- Transferencia de patrones con projectR: un investigador recupera un pattern set CoGAPS (`cogaps_pdac_epi`, `cogaps_semaan_ipmn`), comprueba compatibilidad con un dataset destino (`tcga_paad_tpm`) y verifica la copia local contra el sha256 registrado antes de usarla.
- Normalizacion de identificadores geneticos en pipelines: `load_gene_map("hgnc_ensembl_symbol")` proporciona el mapeo Ensembl a simbolo y `load_gene_map("gencode_gene_lengths", cast=float)` las longitudes de gen, con verificacion de integridad en cada lectura.
- Reproducibilidad de analisis: el registro de `upstream_copies` con commit o fecha de recuperacion, sha256 y bytes permite auditar de donde procede cada artefacto y reproducir la derivacion del TSV almacenado.
- Integracion en entornos MCP existentes: al exponerse como servidor FastMCP, cualquier cliente compatible con MCP puede consultar la metadata sin acoplarse al codigo Python del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K. La model card unicamente menciona un criterio de paridad para los pattern sets: `use_status: tool` requiere paridad a r >= 0.99 en cada patron conservado, tanto en datos bulk como espaciales.

## Requisitos de hardware

- No requiere GPU: es un paquete Python de gestion de metadata y validacion de ficheros.
- VRAM estimada: no aplica.
- CPU y memoria: suficiente con un entorno Python estandar; el consumo depende del tamano de las tablas de referencia genetica y de las matrices de patrones que se carguen.
- Despliegue: instalacion via `pip install -e .`; el servidor MCP se lanza con `python -m biodata_registry.server`.
- Latencia y throughput: no disponibles; el coste dominante sera la lectura y verificacion sha256 de ficheros, no el computo.
- Compatibilidad: requiere un cliente MCP para consumir las herramientas del servidor; las matrices de patrones se alojan de forma privada en OHSU (`pdac-research-data`), por lo que el acceso a las mismas depende de permisos externos.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida. Como referencia conceptual, el paquete ocupa un nicho proximo a registros de metadata de datasets (por ejemplo, catalogos tipo DataLad o esquemas de validacion como JSON Schema aplicados a bioinformatica), pero no se dispone de datos verificables para establecer una comparacion en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo ni procesa imagenes o audio. Cualquier expectativa de inferencia es incorrecta.
- La licencia no esta declarada en Hugging Face; la model card indica `spdx: none_stated` para los pattern sets. Antes de uso comercial o redistribucion publica hay que verificar los terminos con el autor.
- Los pattern sets incluidos tienen permiso de alojamiento privado en OHSU (`licence.hosting_permission: granted`), pero ese permiso no es una licencia y no cubre redistribucion publica.
- `cogaps_pdac_epi` tiene como `canonical_copy` el RDS de PDAC_Atlas, descrito como lectura de trabajo pendiente de confirmar con los autores: posible inestabilidad en la referencia canonica.
- `cogaps_semaan_ipmn` excluye el `Pattern_8` por `technical_read_depth`; los resultados que usen ese set deben incorporar el caveat correspondiente.
- Los sets entrenados en fase precancerosa requieren `exploratory_on: [pdac]`, es decir, su uso en PDAC es exploratorio.
- El acceso a las matrices alojadas es privado; sin permisos no se puede ejecutar `fetch_pattern_matrix`.
- Solo hay un dataset registrado de serie (GSE71729, Moffitt et al. 2015, microarray bulk); la cobertura es minima y depende de que se anadan manifiestos.
- El paquete se instala en modo editable desde una ruta local; no se indica publicacion en PyPI, lo que complica el despliegue reproducible en produccion.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas porque no aplican a un componente de metadata; el riesgo equivalente es un manifiesto mal cumplimentado que induzca a un agente a un analisis no valido, mitigado por la validacion de esquema pero no por la correccion cientifica del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/anne-voigt/biodata-registry
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este paquete.
