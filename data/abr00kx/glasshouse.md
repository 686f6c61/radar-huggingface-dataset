# abr00kx/glasshouse

## Resumen

Glasshouse es un toolkit de analisis forense y estilometria desarrollado por el usuario abr00kx, publicado en Hugging Face bajo licencia AGPL-3.0. No es un modelo de lenguaje: es un conjunto de herramientas escritas en Go, Python y TypeScript para recolectar archivos de foros publicos y redes sociales, almacenarlos en un lakehouse Parquet consultable con DuckDB y ejecutar analisis de autoria, comportamiento y vinculacion entre plataformas. Su proposito declarado es la investigacion de desanonimizacion: vincular cuentas pseudonimas que parecen compartir autor mediante analisis estilometrico.

El repositorio incluye recolectores para imageboards, foros XenForo, MyBB y phpBB, Reddit, Hacker News, Bluesky, Mastodon, Lemmy, Discord y sitios de archivo, con control de tasa, gestion de proxies y crawls reanudables. El almacenamiento combina SQLite y DuckDB para datos de trabajo con un lakehouse Parquet comprimido en ZSTD, compactacion Z-order y snapshots. El codigo de analisis cita los papers que implementa y un audit automatizado (`make papers-check`) verifica que las matematicas coincidan con dichas publicaciones.

La relevancia del proyecto es doble: por un lado, ofrece infraestructura reproducible para investigacion academica sobre atribucion de autoria; por otro, su propia model card advierte que no esta listo para tribunales, que usa heuristicas sin calibrar y que todas sus salidas son candidatos estadisticos que requieren corroboracion independiente. El repositorio no incluye corpus: el usuario debe aportar sus propios datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (toolkit de software, no modelo neuronal) |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | No disponible (el repo contiene codigo Go, Python y TypeScript, no pesos) |

## Arquitectura y entrenamiento

Glasshouse no entrena ningun modelo. Es una suite de software con tres componentes: recolectores de datos (Go 1.26) para plataformas de foros y redes sociales, una capa de almacenamiento basada en SQLite y DuckDB con un lakehouse Parquet en ZSTD que aplica compactacion Z-order y snapshots, y un modulo de analisis en Python 3.10+ que implementa tecnicas de estilometria y vinculacion de cuentas citando los papers correspondientes (referencias arXiv 2610.12937, 2608.24964 y 2605.16407).

La innovacion tecnica destacable es el mecanismo de verificacion `make papers-check`, que audita automaticamente que las formulas implementadas en el codigo coincidan con las de las publicaciones citadas. Ademas, el proyecto separa explicitamente un "case tier" para fuerzas del orden, accesible solo por CLI local, sin exposicion via MCP, rutas web o gRPC, y con un registro de acto humano detras de cada identificacion nombrada, tasa de falsos positivos medida en el punto de operacion y cadena de evidencia.

## Capacidades

- Recoleccion de archivos publicos de imageboards, foros XenForo, MyBB y phpBB, Reddit, Hacker News, Bluesky, Mastodon, Lemmy, Discord y sitios de archivo.
- Crawls reanudables con control de tasa y gestion de proxies.
- Almacenamiento en lakehouse Parquet (ZSTD) con compactacion Z-order, snapshots y migracion sin perdida desde SQLite.
- Consultas analiticas sobre el lakehouse mediante DuckDB.
- Analisis estilometrico por autor para atribucion de autoria.
- Vinculacion de cuentas entre plataformas basada en estilo de escritura.
- Analisis de comportamiento de cuentas pseudonimas.
- Generacion de informes con puntuaciones y clusters marcados como candidatos estadisticos.
- Interfaz web en TypeScript para exploracion de datos.
- Tier de casos para fuerzas del orden con cadena de evidencia y calculo de tasa de falsos positivos (solo CLI local).

## Casos de uso

- Investigacion academica sobre atribucion de autoria: el toolkit permite construir corpus de foros publicos, almacenarlos en Parquet y ejecutar analisis estilometricos reproducibles citando los papers implementados, lo que facilita la revision por pares.
- Periodismo de investigacion OSINT: un periodista puede recolectar cuentas pseudonimas en varias plataformas (Reddit, Bluesky, Mastodon) y obtener clusters candidatos que sugieran un mismo autor, usados como pista inicial sujeta a corroboracion.
- Analisis de campanas de desinformacion: la vinculacion entre plataformas y el analisis de comportamiento permiten agrupar cuentas que comparten estilo y pautas de actividad, ayudando a identificar redes coordinadas.
- Moderacion y confianza y seguridad: equipos de integridad de plataformas pueden usar el analisis estilometrico para detectar cuentas sockpuppet o evasiones de ban dentro de un mismo foro.
- Docencia en forense digital: el lakehouse sintetico de ejemplo y la separacion clara entre heuristicas calibradas y no calibradas permiten ensenar tecnicas de atribucion con datos controlados.
- Archivado y preservacion de comunidades: los recolectores con crawls reanudables y snapshots Parquet sirven para preservar hilos de foros en peligro de desaparicion, con consultas SQL posteriores via DuckDB.
- Analisis de estilo para peritaje preliminar: el tier de casos, con cadena de evidencia y tasa de falsos positivos, puede apoyar una fase inicial de investigacion legal, siempre con corroboracion humana y sin valor probatorio directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es una suite de software de recoleccion y analisis estadistico.
- CPU y RAM suficientes para ejecutar Go 1.26, Python 3.10+ y DuckDB; el consumo depende del tamano del lakehouse Parquet.
- Almacenamiento en disco proporcional al corpus recolectado; el repo en si ocupa 0.0 GB.
- Plataforma soportada: Linux (segun los badges de la model card).
- Despliegue local: CLI (`glasshouse`) e interfaz web en TypeScript; el tier de casos es exclusivamente CLI local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|
| Glasshouse | Recoleccion multi-plataforma, lakehouse Parquet y estilometria | AGPL-3.0 | Hugging Face, primera release publica |
| Alternativas de estilometria (p. ej. bibliotecas academicas de atribucion) | Analisis de estilo sobre corpus ya existentes | Variable | No disponible en la informacion proporcionada |
| Frameworks de scraping genericos | Solo recoleccion | Variable | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento ni de parametros frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni produce pesos: no debe evaluarse como modelo generativo.
- La propia model card declara que el software no esta listo para tribunales, carece de validacion externa y usa heuristicas sin calibrar o no publicadas.
- Todas las salidas son candidatos estadisticos (pistas de investigacion), no identificaciones ni evidencia judicial.
- El repositorio no incluye corpus; el usuario debe aportar sus propios datos en formato Parquet.
- Riesgo de sesgos y falsos positivos en la vinculacion de cuentas; la tasa de falsos positivos solo se mide en el tier de casos y en el punto de operacion.
- La desanonimizacion tiene implicaciones legales y eticas; el proyecto remite a su documento de gobernanza y exencion legal para investigacion.
- Licencia AGPL-3.0: el uso comercial y la integracion en servicios en red exigen cumplir con las obligaciones de copyleft de la AGPL.
- Solo plataforma Linux segun la model card; soporte de otros sistemas no declarado.
- Estado de primera release publica: interfaces y comportamiento pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/abr00kx/glasshouse
- Paper citado: https://arxiv.org/abs/2610.12937
- Paper citado: https://arxiv.org/abs/2608.24964
- Paper citado: https://arxiv.org/abs/2605.16407
- Gobernanza (desanonimizacion): docs/governance/LEGAL_EXEMPTION_DEANONYMIZATION_RESEARCH.md (en el repositorio)
- Gobernanza (tier fuerzas del orden): docs/governance/LAW_ENFORCEMENT_TIER.md (en el repositorio)
- Guia de datos: docs/DATASETS.md (en el repositorio)
- Codigo de conducta: CODE_OF_CONDUCT.md (en el repositorio)
