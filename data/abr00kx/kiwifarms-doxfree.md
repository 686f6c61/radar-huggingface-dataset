# abr00kx/kiwifarms-doxfree

## Resumen

`abr00kx/kiwifarms-doxfree` no es un modelo de lenguaje, sino un dataset de texto estructurado publicado en Hugging Face. Contiene 15.321.401 entradas de foro (posts) distribuidas en 92.029 hilos, extraidas del foro publico Kiwi Farms entre 2013 y 2026, con la informacion personal de terceros eliminada del texto pero conservando todos los campos de identidad de los miembros del foro. El autor es Ashley Melanie Brooks (usuario `abr00kx`), y el repositorio esta marcado como privado y con acceso restringido.

El conjunto se presenta como una "copia dox-free" del almacen de posts v3, en formato Apache Parquet, con 64 columnas por registro y esquema documentado. Su proposito declarado es la investigacion sobre comunidades online, calidad de datos, deduplicacion y gobernanza de datos, no el entrenamiento de modelos. La licencia es `internal-research-only` y la model card prohibe explicitamente el entrenamiento de IA y la redistribucion.

Es relevante ahora por su enfoque en provenance y redaccion de PII a nivel de fila (707.562 filas redactadas), y por las fuertes restricciones de acceso y uso que lo convierten en un caso de estudio de gobernanza de datos mas que en un recurso listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (dataset de texto, no modelo) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en |
| Licencia | internal-research-only (`license: other`) |
| Formato de pesos | no aplica; datos en Apache Parquet |
| Numero de posts | 15.321.401 |
| Numero de hilos | 92.029 |
| Rango temporal | 2013–2026 |
| Columnas por registro | 64 |
| Filas redactadas | 707.562 |
| Tamano del corpus | 10M < n < 100M (categoria de tamano declarada) |
| Acceso | repositorio privado, gated (research purpose + data-use agreement) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un corpus de datos. La "arquitectura" del recurso es un almacen columnar en Parquet organizado por particiones `platform=kiwifarms/year=YYYY/part_NNNN.parquet`, con un directorio `meta/` que contiene `threads.parquet` y `duplicates.parquet`, y un `manifest.json` de control. Cada fila conserva 64 columnas; las columnas `CommentClean` y `CommentRaw` aparecen redactadas, y se anaden `PIIRedacted` y `RedactionFlags` para registrar la redaccion del export.

El proceso de construccion (descrito en `METHODOLOGY.md` y `HISTORY.md`) incluye deduplicacion por clave exacta y redaccion heuristica de correos, telefonos, direcciones postales, SSN, IP, perfiles sociales, coordenadas, direcciones de wallet, enlaces de dox-drop y registros etiquetados como dox. Los nombres se eliminan solo cuando la fila lleva una senal de dox o un identificador estructurado; el propio autor advierte que ese paso es heuristico. No hay OCR sobre imagenes o PDF, por lo que el texto contenido en adjuntos no se redacta. No se documenta ningun proceso de RLHF, DPO ni entrenamiento, al no ser un modelo.

## Capacidades

- Almacenamiento y consulta de texto de foro estructurado mediante SQL sobre Parquet (por ejemplo, DuckDB), con filtros por hilo, autor y fecha.
- Preservacion de metadatos de comunidad: `AuthorName`, `PosterID`, `AuthorUserID`, campos de perfil, firmas, menciones, citas y marcas de tiempo.
- Redaccion de PII de terceros registrada por fila mediante `PIIRedacted` y `RedactionFlags`.
- Deduplicacion por clave exacta con tabla de duplicados en `meta/duplicates.parquet`.
- Metadatos de provenance y gobernanza (manifest, datasheet, changelog, citation).
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un recurso de datos, no un modelo.

## Casos de uso

- Investigacion sobre dinamicas de comunidades online: analisis de 92.029 hilos y 15,3 millones de posts para estudiar polarizacion, acoso y retorica extremista con fines academicos y bajo acuerdo de uso.
- Estudio de calidad y deduplicacion de datos: el corpus incluye tabla de duplicados y flags de redaccion, util para evaluar tecnicas de limpieza sobre texto real de foro.
- Auditoria de tecnicas de redaccion de PII: comparar `CommentRaw` frente a `CommentClean` y revisar `RedactionFlags` para medir cobertura y falsos negativos de la redaccion heuristica.
- Gobernanza de datos y cumplimiento: usar los documentos `ETHICS.md`, `LICENSE.md` y `DATASHEET.md` como plantilla para disenar politicas de acceso gated y acuerdos de uso en corpus sensibles.
- Analisis temporal de discurso: series de 2013 a 2026 particionadas por ano para estudiar evolucion de vocabulario y temas.
- Construccion de pipelines de extraccion SQL: el ejemplo de carga con DuckDB sirve como base para prototipos de consulta sobre almacenes Parquet particionados.
- Docencia en etica de datos: caso practico de un corpus con contenido ofensivo y restricciones de redistribucion para discutir limites de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica VRAM de inferencia: no es un modelo.
- Almacenamiento: el corpus se declara en la categoria 10M < n < 100M registros; el espacio en disco depende del numero de columnas y de la compresion Parquet, dato no disponible.
- Consulta: puede procesarse con DuckDB, Polars o PyArrow en una maquina de proposito general; el volumen de 15,3 millones de filas es manejable en un equipo con RAM suficiente, aunque la cifra exacta no esta disponible.
- GPU: no requerida para el uso previsto del dataset.
- Despliegue: el acceso es gated y el repositorio privado, por lo que la descarga requiere aprobacion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Volumen | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| `abr00kx/kiwifarms-doxfree` | Dataset de foro (Parquet) | 15,3M posts, 92k hilos | en | internal-research-only | Privado, gated |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros datasets de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El contenido es texto de foro sin moderar: insultos, acoso, amenazas, retorica extremista y referencias a violencia.
- La eliminacion de nombres es heuristica; el propio autor remite a `DOXFREE.md` y a una cola de revision restringida antes de confiar en la redaccion.
- No hay OCR: el texto dentro de imagenes y PDF adjuntos no se redacta.
- La deduplicacion es solo por clave exacta; permanecen textos editados y casi duplicados.
- Se conservan identidades de miembros del foro (`AuthorName`, `PosterID`, `AuthorUserID`, perfiles, firmas); no es un release anonimizado.
- Licencia `internal-research-only`: prohibido el entrenamiento de IA, la redistribucion y el uso para identificar, localizar, contactar o acosar a personas.
- El acceso es gated y requiere finalidad de investigacion y acuerdo de uso; el repositorio es privado.
- No constituye asesoramiento legal; se exige revision de counsel, DPO y controller antes de cualquier uso ampliado.
- Solo idioma ingles.
- Riesgo de reidentificacion por la combinacion de metadatos conservados, aunque el texto se haya redactado.

## Enlaces

- Hugging Face: https://huggingface.co/abr00kx/kiwifarms-doxfree
- ORCID del creador: https://orcid.org/0009-0001-1041-6240
- DOI del software: https://doi.org/10.5281/zenodo.25165866
- Documentos internos referenciados en la model card: `DOXFREE.md`, `DATASHEET.md`, `SCHEMA.md`, `STATS.md`, `QUALITY.md`, `METHODOLOGY.md`, `HISTORY.md`, `ETHICS.md`, `LICENSE.md`, `CHANGELOG.md`, `CITATION.cff`
