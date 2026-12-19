# DMoreQ/engram-judge-rust

## Resumen

engram/rust-6l es un bi-encoder ModernBERT de 6 capas y 26.935.360 parámetros, desarrollado por DMoreQ (proyecto engram-judge), especializado en detección de duplicados y búsqueda semántica de código Rust. Convierte fragmentos de código en embeddings de 384 dimensiones mediante mean pooling, lo que permite comparar pares de funciones o módulos por similitud coseno y decidir si son duplicados o variantes semánticas.

El modelo se destila a partir del profesor engram/rust-10l (inicializado sobre jhu-clsp/ettin-encoder-32m, licencia MIT) mediante rank self-distillation en 1.200 pasos con max_len = 1024, sobre un cuerpo de 6 capas seleccionado por Block-Influence ([0, 1, 3, 6, 8, 9]). Los pesos se cuantizan a INT8 por fila (.q8 + .scale), reduciendo el checkpoint a 27,2 MB en disco.

Su relevancia práctica radica en que está diseñado para ejecutarse completamente en local: sin acceso a red, sin Python en tiempo de ejecución y sin demonios en segundo plano, a través del runtime en Rust engram-judge. Es una pieza de infraestructura para pipelines de análisis estático y anti-reinvención de código Rust, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder, 6 capas (`[full, sliding, full, sliding, sliding, full]`), 384 de dimensión oculta, 6 cabezas, mean pooling |
| Parametros totales | 26.935.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (ventana de servicio recomendada; entrenamiento con max_len = 1024) |
| Tipos de cuantizacion | INT8 por fila (`.q8` + `.scale`), normas en F16 |
| Idiomas soportados | Código Rust (campo `language: code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (INT8 por fila) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT con atención alternando capas full y sliding (secuencia `[full, sliding, full, sliding, sliding, full]`), 384 dimensiones ocultas, 6 cabezas y vocabulario byte-level BPE de 50.368 tokens. El pooling es mean pooling sobre la secuencia, y la salida es un embedding de 384 dimensiones que se compara por similitud coseno. El umbral de decisión calibrado para la versión v3 es 0,666 (frente a 0,538 en v2), almacenado en `recipe.json`.

El entrenamiento parte del profesor engram/rust-10l (10 capas, inicializado sobre jhu-clsp/ettin-encoder-32m con licencia MIT) mediante rank self-distillation durante 1.200 pasos con max_len = 1024. El cuerpo de 6 capas se selecciona por Block-Influence sobre las capas [0, 1, 3, 6, 8, 9] del profesor. Los datos de entrenamiento citados en la model card incluyen 6.176 pares: 3.500 pares offline de Rust con `alpha_rename` y negativos duros conscientes del callee, más 474 reescrituras generadas por LLM. Tras la destilación, los pesos se cuantizan a INT8 por fila con `scripts/quantize.py`.

## Capacidades

- Detección de duplicados de código Rust por similitud semántica (tarea `similarity`).
- Generación de embeddings de código Rust para búsqueda vectorial local (tarea `embed`).
- Clasificación de pares de fragmentos como duplicados o no duplicados mediante umbral calibrado (0,666 en v3).
- Manejo de fragmentos largos: la ventana de servicio de 2048 tokens cubre la mediana de 766 tokens y el p90 de 1.245 tokens de los snippets Rust del corpus de evaluación.
- Ejecución offline: sin red, sin Python en runtime y sin demonios en segundo plano, a través de engram-judge.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo de representación, no generativo.
- No cubre otros lenguajes (Python, JavaScript, TypeScript, Java, C#): la model card indica explícitamente usar checkpoints hermanos específicos por lenguaje.

## Casos de uso

- Comprobación anti-reinvención en revisión de código: antes de aceptar una función nueva en un PR, el modelo compara su embedding con el de funciones existentes en el repositorio y marca posibles duplicados semánticos por encima del umbral 0,666, evitando reimplementaciones de utilidades ya presentes.
- Búsqueda semántica local de código Rust: indexar los embeddings de todos los módulos de un workspace y permitir consultas por similitud para localizar implementaciones relacionadas sin salir de la máquina ni enviar código a servicios externos.
- Deduplicación de corpus de entrenamiento: procesar grandes volúmenes de repositorios Rust para eliminar pares casi idénticos antes de construir datasets de entrenamiento, con un coste de 27,2 MB de disco y latencias de milisegundos.
- Integración en CI/CD: ejecutar engram-judge como paso de pipeline que compare los ficheros modificados contra el resto del repositorio y falle el build si se detectan duplicados por encima del umbral calibrado.
- Análisis de clones en auditorías de seguridad: agrupar variantes de una misma función (por ejemplo, copias de un validador o de un parser) para revisar que todas las copias reciben el mismo parche de seguridad.
- Construcción de índices vectoriales para asistentes de código locales: servir embeddings Rust a un motor de búsqueda vectorial embebido en herramientas de desarrollo que deben funcionar sin conexión.
- Detección de boilerplate: el modelo puntúa con F1 y AUC de 1,000 en el slice `S5_boilerplate` (13 pares), lo que permite filtrar plantillas repetidas y código generado mecánicamente antes de análisis más costosos.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card (suite `bench/` `2026-12-14b`, INT8, Apple M3, `--max-len 2048`, verdad de referencia verificada con rustc). La suite contiene 89 pares de `clap` y `ripgrep` (60 en `S1`, 16 en `S4`, 13 en `S5`).

| Brazo | Slice | n | F1 | AUC | Precision | Recall | p50 / p95 Metal | p50 / p95 CPU | Disco |
|---|---|---:|---:|---:|---:|---:|---|---|---:|
| v3 (t=0,666, Metal) | S1_semantic | 60 | 1,000 | 1,000 | 1,000 | 1,000 | 0,90 / 6,63 ms | 0,90 / 6,84 ms | 27,2 MB |
| v3 (t=0,666, Metal) | S5_boilerplate | 13 | 1,000 | 1,000 | 1,000 | 1,000 | 0,00 / 0,88 ms | 0,00 / 0,88 ms | 27,2 MB |
| v3 (t=0,666, Hybrid) | S4_near_miss | 16 | 1,000 | 0,100 | 1,000 | 1,000 | 2,70 / 7,05 ms | no disponible | 27,2 MB |
| v2 (t=0,538, Metal) | S1_semantic | 60 | 0,966 | 1,000 | 1,000 | 0,933 | 1,10 / 12,35 ms | 22,45 / 50,62 ms | 27,93 MB |
| v2 (t=0,538, Metal) | S5_boilerplate | 13 | 1,000 | 1,000 | 1,000 | 1,000 | 5,00 / 6,38 ms | 22,20 / 32,68 ms | 27,93 MB |
| v2 (t=0,538, Hybrid) | S4_near_miss | 16 | 1,000 | 0,100 | 1,000 | 1,000 | 6,55 / 11,25 ms | no disponible | 27,93 MB |
| v1 (t=0,53, Hybrid) | S1_semantic | 60 | 0,790 | 0,991 | 0,652 | 1,000 | 5,15 / 11,73 ms | no disponible | 55,86 MB |
| v1 (t=0,6605, Hybrid) | S1_semantic | 60 | 0,967 | 0,991 | 0,967 | 0,967 | 5,15 / 12,00 ms | no disponible | 55,86 MB |

Datos adicionales declarados por el autor:

- El AUC solo por longitud en `S1` es 0,500, lo que descarta que la métrica se explique por la longitud de los fragmentos.
- El umbral 0,666 de v3 se calibró sobre `bench/dev/datasets/rust_all.jsonl` (204 pares no `S4`), con F1 de duplicado 0,9754 y MCC 0,9510.
- Gates de release de v2: F1 en `S1` 0,9655 ≥ 0,92; AUC en `S1` 1,000 ≥ 0,985; AUC en `S5` 1,000; MCC en `S4` Hybrid 1,000 > 0,70; paridad PyTorch-Rust en F32 con `max |delta| = 1e-06` y `min_cosine = 1.0`.
- v1 (`R2-v3`, `KD-6L-BI`): test `s1_balanced` (252 pares) con AUC 0,9414 y F1 0,8841 a umbral 0,53; `s2_rust_mutants` (195 pares) con AUC 0,6573; `s4_rust_control` (120 pares) con AUC 0,9985.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 27,2 MB en disco en INT8; el RSS pico medido en v2 fue de 118,8 MB (Metal) y 129,2 MB (CPU). En v3 el RSS pico figura como "not measured".
- GPU recomendadas: no se especifican GPU discretas en la información disponible; las mediciones publicadas son sobre Apple M3 con Metal y sobre CPU.
- Cabe en cualquier GPU consumer actual: con menos de 30 MB de pesos, el modelo no plantea restricciones de memoria en tarjetas de gama baja.
- Opciones de despliegue: runtime en Rust engram-judge (repositorio github.com/dmoreq/engram-judge), con carga mediante `hf download DMoreQ/engram-judge-rust --local-dir ~/.engram/judge/models/rust-6l` y configuración en `index.json` con `"max_len": 2048`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: p50 de 0,90 ms y p95 de 6,63 ms en Metal para `S1_semantic`; p50 de 0,00 ms y p95 de 0,88 ms en `S5_boilerplate`; en CPU, p50 de 0,90 ms y p95 de 6,84 ms en `S1_semantic` (v3). En v2 sobre CPU, p50 de 22,45 ms y p95 de 50,62 ms en `S1_semantic`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engram/rust-6l (v3) | 26.935.360 | 2048 (servicio) | F1 1,000 y AUC 1,000 en S1 (60 pares); AUC 0,6573 en mutantes de un solo sitio | Apache 2.0 | Hugging Face (DMoreQ/engram-judge-rust) |
| engram/rust-10l (profesor) | no disponible | max_len 1024 en entrenamiento | no disponible | MIT | no disponible en la información proporcionada |
| jhu-clsp/ettin-encoder-32m (inicialización) | no disponible | no disponible | no disponible | MIT | no disponible en la información proporcionada |

No se han publicado en la información disponible comparativas con otros detectores de clones de código (por ejemplo, basados en AST o en embeddings multilingües), ni resultados de modelos alternativos sobre la misma suite `bench/` `2026-12-14b`.

## Limitaciones y advertencias

- Ámbito restringido a Rust: la model card excluye explícitamente Python, JavaScript, TypeScript, Java y C#; para esos lenguajes hay que usar checkpoints hermanos específicos.
- Ventana de servicio obligatoria de 2048 tokens: truncar a 512 deja el 77,3% de los pares en prefijos, ya que la mediana de los snippets Rust es de 766 tokens y el p90 de 1.245.
- Mutantes de un solo sitio: el AUC de 0,6573 en `s2_rust_mutants` está cerca del suelo de pooling del bi-encoder; la model card recomienda usar las comprobaciones deterministas de token/AST de engram para resolver esa banda.
- El slice `S4_near_miss` muestra AUC de 0,100 con F1 de 1,000 en modo Hybrid: el AUC bajo indica que la puntuación continua no separa bien los casos casi-duplicados, aunque la decisión binaria con umbral sea correcta.
- Riesgo de falsos positivos en código boilerplate o plantillas repetidas por diseño; el umbral 0,666 está calibrado sobre un conjunto de desarrollo concreto (204 pares no `S4`) y puede requerir recalibración en otros repositorios.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); las métricas de 1,000 provienen de una suite pequeña (60, 13 y 16 pares).
- No es un modelo generativo: no produce texto, explicaciones ni parches; solo embeddings y puntuaciones de similitud.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DMoreQ/engram-judge-rust
- Repositorio del runtime: https://github.com/dmoreq/engram-judge
- Suite de evaluación: `bench/datasets/SUITE.md` (referenciada en la model card, sin URL directa disponible)
- Modelo profesor: engram/rust-10l (referenciado en la model card, sin URL directa disponible)
- Inicialización del profesor: jhu-clsp/ettin-encoder-32m (referenciado en la model card, sin URL directa disponible)
