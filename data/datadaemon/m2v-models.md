# dataDaemon/m2v-models

## Resumen

`dataDaemon/m2v-models` es un repositorio de checkpoints empaquetados en formato binario `.m2v` v1 para el runtime de Rust [`m2v`](https://crates.io/crates/m2v). No se trata de un modelo generativo, sino de embeddings estaticos (Model2Vec) preempaquetados que permiten ejecutar busqueda semantica local y calculo de embeddings sin depender de Python ni de PyTorch. El autor es el usuario de Hugging Face `dataDaemon` y los pesos derivan de dos checkpoints de MinishLab: `minishlab/blink-8M` (prosa general en ingles) y `minishlab/blink-code-16M` (recuperacion de codigo fuente).

El interes practico esta en el formato: cada binario contiene una cabecera de 64 bytes, una tabla hash de vocabulario abierta con FNV-1a, cadenas de tokens UTF-8, escalas `f32` por fila y pesos cuantizados `i8` alineados a 32 bytes, con verificacion CRC32 del payload al abrir. Esto permite inferencia en CPU y en `wasm32` con latencias de microsegundos y huellas de un solo digito en megabytes, algo imposible con transformers clasicos.

La relevancia actual es de nicho pero clara: equipos que necesitan embeddings deterministas, ligeros y sin dependencias de Python para busqueda local, filtrado o catalogos vectoriales pequenos y medianos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado del repo es 0.0 GB (probablemente por metadatos incompletos de la plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estaticos, pooling de subwords sin atencion contextual) |
| Parametros totales | No disponible de forma explicita; los checkpoints base son de 8M y 16M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; `max_tokens` configurable en el runtime, ejemplos con 256 |
| Tipos de cuantizacion | `i8` simetrica por fila (formato `.m2v` v1) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.m2v` v1 binario (cabecera 64 bytes, tabla hash FNV-1a, tokens UTF-8, escalas `f32`, pesos `i8` alineados a 32 bytes) |

Artefactos disponibles:

| Fichero | Checkpoint base | Dimensiones | Tamano | CRC32 del payload | Carga de trabajo |
|---|---|---|---|---|---|
| `blink-code-16m-256.m2v` | `minishlab/blink-code-16M` | 256 | 18.797.184 B (17,93 MiB) | `0x5cd263bf` | Recuperacion de codigo con separacion camelCase y snake_case |
| `blink-8m-256.m2v` | `minishlab/blink-8M` | 256 | 9.037.376 B (8,62 MiB) | `0x6a345b86` | Prosa y consultas generales en ingles |

## Arquitectura y entrenamiento

Los pesos subyacentes son Model2Vec: se parte de un modelo transformer de MinishLab y se destila a embeddings estaticos mediante pooling de subwords. El resultado elimina la atencion contextual entre tokens a cambio de latencia de microsegundos y huellas de pocos megabytes. Los checkpoints base son `minishlab/blink-8M` (8M de parametros, orientado a prosa general) y `minishlab/blink-code-16M` (16M de parametros, con tokenizacion adaptada a identificadores de codigo).

El empaquetado `.m2v` v1 aplica cuantizacion simetrica `i8` por fila con escalas `f32`, orden little-endian y alineacion de pesos a 32 bytes. Cada fichero se genero con `--dims 256 --verify`, se valido contra el checkpoint Model2Vec original mediante paridad de coseno y se abrio con `OpenOptions { verify_checksum: true, max_tokens: 256 }` en Rust `m2v` 0.10.0. Las banderas de tokenizacion son `FLAG_LOWERCASE | FLAG_WORDPIECE` para `blink-8m-256.m2v`, y anaden `FLAG_SPLIT_CAMEL` para `blink-code-16m-256.m2v`. No se documentan detalles sobre el dataset de entrenamiento original, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Generacion de embeddings estaticos de 256 dimensiones para texto en ingles.
- Busqueda semantica local y similitud por coseno entre cadenas.
- Recuperacion de codigo fuente con separacion de identificadores camelCase y snake_case (variante `blink-code-16m`).
- Inferencia en CPU y en `wasm32` sin Python ni PyTorch.
- Verificacion de integridad CRC32 al abrir el fichero.
- API Rust con asignacion cero en el camino critico (`embed_into` sobre buffers `[f32; 256]`).
- No soporta generacion de texto, razonamiento, tool calling, agentes ni vision.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio: integrar `m2v` como dependencia Rust y embeber documentos y consultas en el mismo espacio de 256 dimensiones para recuperar resultados localmente sin servidor.
- Filtrado y deduplicacion de registros: calcular embeddings de titulos o descripciones y agrupar por umbral de coseno en pipelines de datos, con huella de 8,62 MiB en memoria.
- Recuperacion de codigo en herramientas de desarrollo: usar `blink-code-16m-256.m2v` para indexar un repositorio y ofrecer busqueda por lenguaje natural con separacion de identificadores.
- Extensiones de navegador o edge computing en `wasm32`: el formato binario y la ausencia de dependencias permiten embeber el modelo en un modulo WebAssembly con latencia de microsegundos.
- Enrutamiento y clasificacion ligera: comparar la similitud de una consulta con un conjunto de prototipos precalculados para dirigirla a un flujo o categoria.
- Cache semantica de respuestas: almacenar embeddings de preguntas previas y recuperar respuestas por similitud antes de invocar un modelo generativo, reduciendo coste y latencia.
- Sistemas de recomendacion basados en contenido: embeber catalogos pequenos y medianos y calcular vecinos mas cercanos en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona validacion de paridad de coseno contra el checkpoint Model2Vec original y verificacion CRC32, sin cifras de MMLU, MTEB u otras metricas.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU y `wasm32`.
- Memoria RAM: aproximadamente 8,62 MiB para `blink-8m-256.m2v` y 17,93 MiB para `blink-code-16m-256.m2v` en disco; la carga en memoria es del mismo orden.
- GPU: no necesaria; no se documenta soporte GPU.
- Cabe en cualquier GPU de consumo, pero no aporta ventaja usarla.
- Despliegue: runtime Rust `m2v` 0.10.0 desde crates.io; tambien ejecutable en `wasm32`.
- Latencia: la model card indica inferencia de microsegundos, sin cifras concretas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| `dataDaemon/m2v-models` (blink-8M) | 8M (base) | 256 | `max_tokens` configurable | Apache 2.0 | `.m2v` v1 | Embeddings estaticos en Rust |
| `dataDaemon/m2v-models` (blink-code-16M) | 16M (base) | 256 | `max_tokens` configurable | Apache 2.0 | `.m2v` v1 | Embeddings estaticos para codigo |
| `minishlab/blink-8M` | 8M | No disponible | No disponible | No disponible en la informacion | safetensors (Model2Vec) | Embeddings estaticos |
| `minishlab/blink-code-16M` | 16M | No disponible | No disponible | No disponible en la informacion | safetensors (Model2Vec) | Embeddings estaticos para codigo |

No se dispone de datos de rendimiento comparativo (MTEB u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser embeddings estaticos, no capturan atencion contextual entre tokens; la semantica de frases ambiguas o dependientes del contexto se degrada frente a modelos transformer.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- La tokenizacion de `blink-8m-256.m2v` es uncased WordPiece; las mayusculas y la puntuacion se normalizan, lo que puede perder informacion en dominios sensibles a mayusculas.
- No se documentan sesgos especificos, pero al derivar de datos web en ingles es probable que herede sesgos del corpus original.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud por coseno puede producir falsos positivos en recuperacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los checkpoints base de MinishLab.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- El tamano del repo reportado (0.0 GB) no coincide con los artefactos listados; verificar la integridad descargando los ficheros y comprobando CRC32.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dataDaemon/m2v-models
- Runtime Rust `m2v` en crates.io: https://crates.io/crates/m2v
- Checkpoint base `minishlab/blink-8M`: https://huggingface.co/minishlab/blink-8M
- Checkpoint base `minishlab/blink-code-16M`: https://huggingface.co/minishlab/blink-code-16M
