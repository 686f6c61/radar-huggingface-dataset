# M31-Labs/eos-embed-suite

## Resumen

Eos embed suite es una coleccion de dos modelos de embeddings especializados en recuperacion de codigo (code retrieval), publicados por M31-Labs bajo licencia Apache-2.0. No son modelos generativos: son embedders que convierten fragmentos de codigo y consultas en lenguaje natural en vectores densos, pensados para busqueda semantica sobre repositorios. Se distribuyen como paquetes sellados en formato propietario `.mll` (variantes `XPBT` y `XSTE`) que se ejecutan mediante la libreria `eos`, sin runtime de Python ni servidor vectorial externo.

La suite incluye dos artefactos: `eos-embed-mini-3l-q8`, un BERT de 3 capas cuantizado a 8 bits con dimension nativa 384 y truncamiento Matryoshka a 64, 128 y 256 dimensiones; y `eos-embed-static-256-q8`, un embedder estatico basado en BPE por niveles de bytes con pooling SIF, de dimension 256 y truncable a 64 y 128. Ambos incorporan soporte de busqueda vectorial TurboQuant de 4 bits (TQ4), lo que reduce el almacenamiento a 64 bytes por vector a 128 dimensiones y 32 bytes a 64 dimensiones.

Su relevancia practica esta en el rendimiento en CPU pura: el modelo estatico indexa mas de 2.400 documentos por segundo en un Intel Core Ultra 9 285 con kernels AVX2+FMA, y ambos modelos alcanzan nDCG@10 competitivo al fusionarse con BM25F especifico de codigo en CorkscrewDB. El tamano del repositorio es de 0,1 GB y los artefactos individuales pesan entre 18,39 MiB y 39,36 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: BERT de 3 capas (mini-3l) y embedder estatico BPE por niveles de bytes con pooling SIF (static-256) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 (pesos), TurboQuant 4-bit (TQ4) para vectores; Matryoshka truncation a 64, 128, 256 y 384 dimensiones segun artefacto |
| Idiomas soportados | codigo (Go, Python, TypeScript, Rust en la evaluacion) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquetes sellados `.mll` (variantes `XPBT` y `XSTE`), no safetensors ni GGUF |
| Dimension nativa | 384 (mini-3l-q8), 256 (static-256-q8) |
| Tamano de artefacto | 18,39 MiB (mini-3l-q8), 39,36 MiB (static-256-q8) |
| Libreria de inferencia | `eos` (kernels CPU AVX2+FMA, CGO_ENABLED=0) |

## Arquitectura y entrenamiento

`eos-embed-mini-3l-q8` es un transformer tipo BERT de 3 capas con dimension nativa 384, cuantizado a 8 bits y entrenado con cuantizacion consciente (QAT) para TurboQuant de 4 bits. El truncamiento Matryoshka permite recortar el vector de salida a 64, 128 o 256 dimensiones sin reentrenar, con perdida de calidad gradual y medida. `eos-embed-static-256-q8` es un embedder estatico: tokeniza con BPE por niveles de bytes y agrega con pooling SIF (smooth inverse frequency) para producir un vector de 256 dimensiones, sin capas de atencion.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el empaquetado sellado `.mll` con kernel CPU propio (AVX2+FMA) que elimina dependencias de Python, CGO y servidores vectoriales, junto con la integracion de TurboQuant 4-bit y Matryoshka para busqueda vectorial de bajo coste en memoria.

## Capacidades

- Generacion de embeddings densos para fragmentos de codigo y consultas en lenguaje natural.
- Recuperacion semantica de codigo (code retrieval) sobre repositorios, con soporte para Go, Python, TypeScript y Rust en la evaluacion publicada.
- Truncamiento Matryoshka en inferencia para ajustar dimension y coste de almacenamiento.
- Busqueda vectorial cuantizada a 4 bits (TQ4) con ADC de producto interno.
- Fusion con BM25F especifico de codigo en CorkscrewDB para busqueda hibrida.
- Ejecucion en CPU pura con kernels AVX2+FMA, sin GPU ni CGO.
- SDK embebido en Go (`corkscrewdb.OpenEosMini3LProvider`) y CLI `eos` para busqueda e inferencia.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en repositorios: indexar fragmentos AST de un repositorio y consultar en lenguaje natural; `eos-embed-static-256-q8` indexa mas de 2.400 documentos por segundo en CPU, lo que permite reindexar repositorios medianos en menos de un segundo.
- Memoria de codigo para agentes: integrar el embedder como proveedor de CorkscrewDB para que agentes recuperen funciones y simbolos relevantes antes de generar parches, con vectores TQ4 de 64 bytes a 128 dimensiones.
- Asistencia en IDE sin servidor: desplegar busqueda local de codigo en el portatil del desarrollador mediante el CLI `eos search-code`, sin dependencias de Python ni servicios externos.
- Deduplicacion y clustering de codigo: usar los embeddings truncados a 64 dimensiones (32 bytes por vector en TQ4) para agrupar funciones similares en bases de codigo grandes con coste de memoria minimo.
- Recuperacion aumentada en pipelines de CI/CD: detectar codigo duplicado o patrones problematicos comparando embeddings de nuevas contribuciones contra un indice existente.
- Documentacion tecnica vinculada a codigo: emparejar fragmentos de documentacion en ingles con las funciones que describen, aprovechando el soporte bilingue codigo/ingles.
- Busqueda hibrida en herramientas internas: combinar el embedder con BM25F de CorkscrewDB para obtener nDCG@10 de hasta 0,9413 en el conjunto de evaluacion publicado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 64 funciones reservadas y 48 consultas en Go, Python, TypeScript y Rust, en CPU (Intel Core Ultra 9 285, CGO_ENABLED=0):

| Modelo | Dim | nDCG@10 exacto | nDCG@10 TQ4 | Retencion TQ4 | nDCG@10 hibrido BM25F | R@5 hibrido | Indexacion (docs/s) | Encode consulta | Busqueda TQ4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| eos-embed-static-256-q8 | 256 | 0,8885 | 0,8491 | 95,6% | 0,9413 | 1,0000 | 2.462,5 | 0,017 ms | 48,9 µs |
| eos-embed-mini-3l-q8 | 384 | 0,8134 | 0,8186 | 100,6% | 0,9318 | 0,9792 | 20,8 | 8,152 ms | 87,9 µs |
| eos-embed-mini-3l-q8 | 128 | 0,7435 | 0,7348 | 98,8% | 0,9190 | 0,9583 | 20,3 | 8,506 ms | 28,9 µs |
| eos-embed-mini-3l-q8 | 64 | 0,6890 | 0,6725 | 97,6% | 0,9027 | 0,9271 | 20,4 | 8,428 ms | 14,8 µs |
| arctic-xs-q8 (baseline 6L) | 384 | 0,9399 | 0,9483 | 100,9% | 0,9753 | 1,0000 | 10,4 | 20,481 ms | 67,7 µs |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere GPU ni VRAM dedicada.
- CPU con soporte AVX2 y FMA (los kernels de `eos` estan compilados para estas extensiones); el benchmark se ejecuto en un Intel Core Ultra 9 285.
- Memoria RAM: los artefactos pesan 18,39 MiB y 39,36 MiB, por lo que caben en cualquier equipo; el indice vectorial ocupa 64 bytes por vector a 128 dimensiones en TQ4 y 32 bytes a 64 dimensiones.
- Despliegue mediante el CLI `eos` (`eos pull`, `eos search-code`, `eos embed`) o el SDK Go de CorkscrewDB; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia publicada: 0,017 ms por consulta en el modelo estatico y 8,152 ms en el modelo BERT de 3 capas; busqueda TQ4 entre 14,8 µs y 87,9 µs segun dimension.
- Throughput de indexacion: 2.462,5 docs/s (estatico) frente a 20,8 docs/s (BERT de 3 capas).

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | nDCG@10 (conjunto propio) | Licencia | Formato |
|---|---|---|---|---|---|---|
| eos-embed-static-256-q8 | no disponible | 256 (Matryoshka 64/128) | no disponible | 0,8885 exacto / 0,9413 hibrido | Apache-2.0 | `.mll` (XSTE) |
| eos-embed-mini-3l-q8 | no disponible | 384 (Matryoshka 64/128/256) | no disponible | 0,8134 exacto / 0,9318 hibrido | Apache-2.0 | `.mll` (XPBT) |
| arctic-xs-q8 (baseline 6L) | no disponible | 384 | no disponible | 0,9399 exacto / 0,9753 hibrido | no disponible | no disponible |

El unico comparador publicado en la model card es el baseline `arctic-xs-q8`, un modelo de 6 capas que obtiene mejor nDCG@10 (0,9399 frente a 0,8134 del mini-3l) pero indexa a 10,4 docs/s y tarda 20,481 ms por consulta, frente a los 2.462,5 docs/s y 0,017 ms del estatico. No se dispone de comparaciones con otros embedders de codigo ampliamente conocidos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Idiomas limitados a codigo e ingles; el rendimiento en consultas en castellano no esta evaluado.
- La evaluacion se basa en un conjunto propio y pequeno (64 funciones, 48 consultas) en cuatro lenguajes; la generalizacion a otros lenguajes y dominios no esta validada.
- El formato `.mll` es propietario y requiere la libreria `eos` o CorkscrewDB; no es compatible con ecosistemas estandar como sentence-transformers, Hugging Face Transformers ni ONNX.
- Dependencia de CPU con AVX2+FMA; en CPUs sin estas extensiones el rendimiento puede degradarse o no funcionar.
- El modelo estatico pierde calidad con el truncamiento (0,8491 nDCG@10 en TQ4 frente a 0,8885 exacto), aunque la fusion con BM25F compensa parcialmente.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/eos-embed-suite
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
