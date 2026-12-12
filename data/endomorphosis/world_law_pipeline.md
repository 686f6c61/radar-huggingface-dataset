# endomorphosis/world_law_pipeline

## Resumen

`world_law_pipeline` no es un modelo de lenguaje, sino un repositorio de código publicado en Hugging Face que implementa el pipeline de datos que construye y mantiene dos datasets legales: `endomorphosis/world_municipal_law` y `endomorphosis/world_national_law`. Lo desarrolla el usuario endomorphosis y resuelve el problema de recopilar, normalizar, validar y publicar legislación municipal y nacional de forma automatizada a escala global, con staging, control de versiones y subida por shards a Hugging Face.

El repositorio contiene scrapers para más de 230 jurisdicciones (Europa, Asia, Latinoamérica, África, Australia), un normalizador con esquema versionado (v1.1.0, 34 columnas con procedencia opcional), un uploader con ledger sha256 y política de retención de documentos, y utilidades de crosswalk de códigos administrativos (CBS, TERYT, RÚIAN, KSH, GKZ, INE, ISTAT, INSEE, AGS, BFS, JIS, IBGE, INEGI, UBIGEO, CUT, BPS, LAU, NUTS). El tamaño del repositorio es de 1.5 GB, con Python 3.13, `pyarrow`, `huggingface_hub` y `requests` como dependencias principales.

Su relevancia actual reside en la infraestructura de gobernanza de datos que implementa: política de holds para fuentes que prohíben publicación, cuarentena de documentos mal clasificados, poda verificada de ficheros procesados, guardia de disco con umbrales de advertencia y parada, y commits idempotentes con reintentos ante 429/5xx. Es una pieza de ingeniería de datos legales, no un artefacto de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de datos en Python (scrapers, normalizador, uploader); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (los scrapers cubren fuentes en múltiples idiomas, pero no se declara lista) |
| Licencia | no disponible |
| Formato de pesos | no disponible; el pipeline produce parquet ZSTD shardeado, metadatos, manifiestos y dataset cards |
| Tamano del repositorio | 1.5 GB |
| Version de esquema | v1.1.0 (34 columnas, procedencia opcional) |
| Entorno de ejecucion | Python 3.13, `pyarrow`, `huggingface_hub`, `requests`, `openpyxl`, `tesseract` |
| Datasets objetivo | `endomorphosis/world_municipal_law`, `endomorphosis/world_national_law` |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal. El repositorio es un conjunto de scripts organizados por responsabilidad: `run_loop.py` actúa como normalizador y uploader orquestador (descubrimiento, ordenación por lotes, holds, overrides por documento, escritura en streaming por shards, plan de commit al Hub con borrado de shards obsoletos); `normalize.py`, `schema.py` y `SCHEMA.md` definen el contrato de staging y la política de holds (§2.1); `card.py` genera las dataset cards; `tools/split_national.py` realizó la migración puntual del 2026-10-11 de lugares con `place_key` que empieza por `iso_` desde el dataset municipal al nacional; `tools/prune_processed.py` poda de forma verificada las fuentes en `processed/` y el estado de lotes confirmados.

La recolección se reparte en `scrapers/eu/` (NL CVDR, PL e-dzienniki), `scrapers/national/` (colectores nacionales y subnacionales en `shared/collect_*.py`, unas 230 jurisdicciones, emisores de archivo y scripts de ejecución), `scrapers/asia_latam/` (JP reiki vía gyosei, d1-law, joureikun y legalsquare; ES BOP; BR, PE, MX, CL, ID, ZA, AU; trabajos de archivo en `arch/`) y `scrapers/web/` (crawler DE Ortsrecht con auditoría de robots). `archive_fetcher/` implementa obtención desde Wayback y Common Crawl con control de rate limit y staging. `codes/` construye el crosswalk `place_id` ↔ código nacional y restaura falsos positivos de tipos anteriores mediante `audit_former_types.py`.

Las innovaciones técnicas destacables son de ingeniería de datos: ledger sha256 en `state/ledger.jsonl` para garantizar idempotencia, bloqueo `flock` en `state/run_loop.lock`, commit plan separado por repositorio (`planned_commit.jsonl` y `planned_commit_national.jsonl`) con retención en staging solo del repo cuyo commit falló, y guardia de disco con dos umbrales configurables (`--disk-warn-gb` 15 y `--disk-stop-gb` 8) que escribe `state/disk_alert.json` y detiene la construcción de nuevos lugares sin impedir el commit de los ya construidos.

## Capacidades

- Scraping y recolección de legislación municipal y nacional en más de 230 jurisdicciones.
- Normalización a un esquema versionado de 34 columnas con campos de procedencia opcionales.
- Validación de filas y aplicación de política de holds para fuentes que prohíben su publicación.
- Cuarentena por documento mediante `state/doc_overrides.json` para ficheros mal clasificados o no legales.
- Escritura de parquet ZSTD shardeado con metadatos, manifiesto y dataset card generada automáticamente.
- Subida idempotente al Hub con ledger sha256, reintentos con backoff ante 429/5xx y borrado de shards obsoletos.
- Enrutado automático entre los repositorios municipal y nacional según el prefijo `iso_` del `place_key`.
- Poda verificada de fuentes procesadas y de estado de lotes confirmados.
- Crosswalk de códigos administrativos entre `place_id` y sistemas nacionales (CBS, TERYT, RÚIAN, KSH, GKZ, INE, ISTAT, INSEE, AGS, BFS, JIS, IBGE, INEGI, UBIGEO, CUT, BPS, LAU, NUTS).
- Obtención de documentos desde Wayback Machine y Common Crawl con rate limiting.
- OCR de documentos escaneados mediante `tesseract` en los colectores que lo requieren.
- Ejecución segura en modo `--once --dry-run` y ejecución horaria protegida por lock.

## Casos de uso

- Construcción de un corpus legal municipal global: el pipeline recorre los colectores de `scrapers/national/shared/` para más de 230 jurisdicciones, normaliza cada fila al esquema v1.1.0 y publica shards parquet ZSTD en `endomorphosis/world_municipal_law`, lo que permite disponer de un corpus homogéneo para investigación jurídica comparada.
- Publicación de legislación nacional y supranacional: los lugares con `place_key` que empieza por `iso_` se enrutan automáticamente al repositorio `endomorphosis/world_national_law` con su propio layout (`world_law/data`, `metadata`, `manifests`, `places.parquet`), de modo que un mismo ciclo de ejecución alimenta ambos datasets sin intervención manual.
- Cumplimiento de restricciones de publicación por fuente: la política de holds (§2.1) retiene las filas cuya política de origen prohíbe publicar, y `state/doc_overrides.json` permite poner en cuarentena documentos concretos mal clasificados; es adecuado para equipos que necesitan publicar solo lo redistribuible.
- Recuperación de legislación desaparecida: `archive_fetcher/` consulta Wayback y Common Crawl con rate limiting para obtener documentos que ya no están en la web original, útil para reconstruir series históricas de normativa municipal.
- Integración de datos legales con sistemas de información geográfica: `codes/build_place_codes.py` genera el crosswalk entre `place_id` y códigos administrativos nacionales (INE, ISTAT, INSEE, LAU, NUTS, entre otros), lo que permite cruzar el corpus legal con cartografía y estadísticas oficiales.
- Operación desatendida en producción: `python run_loop.py --once` está diseñado para ejecución horaria segura, con bloqueo `flock`, ledger sha256 que evita reprocesar ficheros y reintentos con backoff ante errores transitorios del Hub; encaja en un cron o en un orquestador externo.
- Control de costes de almacenamiento: el guardia de disco con umbrales de 15 GB (advertencia) y 8 GB (parada) más la poda verificada de `processed/` permite mantener el pipeline en marcha en volúmenes de disco acotados sin acumular descargas crudas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un pipeline de datos y no de un modelo de inferencia, no aplican métricas como MMLU, HumanEval o GSM8K. Los únicos indicadores operativos documentados son los umbrales de disco (`--disk-warn-gb` 15, `--disk-stop-gb` 8) y el tamaño del repositorio (1.5 GB), así como la cobertura de unas 230 jurisdicciones en `scrapers/national/shared/collect_*.py`.

## Requisitos de hardware

- No requiere GPU: es un pipeline de scraping, normalización y subida, ejecutable en CPU.
- VRAM estimada para inferencia: no aplica.
- GPU recomendadas: no aplica.
- Cabe en cualquier máquina con Python 3.13; el requisito principal es espacio en disco para staging, `out/`, `processed/`, `quarantine/` y `held/`.
- El guardia de disco asume espacio libre en `/` con umbrales de advertencia a 15 GB y parada a 8 GB, configurables por línea de comandos.
- Dependencias de sistema: `tesseract` para los colectores OCR, con `TESSDATA_PREFIX` por defecto en `/home/box/tessdata`.
- Despliegue: ejecución directa con `python run_loop.py --once` (o `--once --dry-run` para validación previa), protegida por `flock` en `state/run_loop.lock`.
- Latencia y throughput: no disponibles; dependen del número de lugares pendientes, del rate limit de las fuentes y del tamaño de los shards.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada pipelines comparables de recolección y publicación de legislación municipal y nacional a escala global con esquema versionado, política de holds y subida idempotente al Hub.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con métricas de inferencia.
- Licencia no declarada en la información disponible; antes de reutilizar el código en producción conviene verificar los términos en el repositorio de Hugging Face.
- Los idiomas soportados no se declaran explícitamente; la cobertura real depende de cada scraper y de las fuentes que consulte.
- Riesgo de obsolescencia de los scrapers: los portales legales cambian de estructura y los colectores pueden romperse sin aviso; el repositorio incluye tests sintéticos (`test_hold_policy.py`, `test_routing.py`, `test_disk_prune.py`) pero el test de paridad del CID estadounidense (`test_us_cid.py`) requiere un checkout externo de `ipfs_datasets_py`.
- Rutas codificadas de forma fija no parametrizables por variables de entorno: `/workspace/ipfs_datasets_py[_latest]`, `/workspace/municipal_law/_verify_tmp` y algunas rutas en scripts puntuales como `scrapers/national/archive/peek.py`.
- Los inputs cacheados del crosswalk (`codes/`) no se incluyen en el repositorio; hay que regenerarlos ejecutando el script correspondiente.
- La política de holds puede reducir la cobertura publicada de determinadas jurisdicciones cuyas fuentes prohíben la redistribución.
- Los umbrales de disco están pensados para un volumen concreto; en entornos con menos espacio puede ser necesario ajustarlos para evitar paradas prematuras.
- El repositorio excluye deliberadamente virtualenvs, cachés, descargas crudas y datos de staging/output, por lo que no constituye una copia completa y reproducible sin ejecutar el pipeline.
- Uso comercial: no disponible en la información proporcionada; verificar la licencia y, además, las condiciones de las fuentes legales recolectadas, que pueden imponer restricciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/endomorphosis/world_law_pipeline
- Dataset municipal: https://huggingface.co/datasets/endomorphosis/world_municipal_law
- Dataset nacional: https://huggingface.co/datasets/endomorphosis/world_national_law
