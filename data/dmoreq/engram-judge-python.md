# DMoreQ/engram-judge-python

## Resumen

Engram Judge Python (checkpoint `engram-python-6l`, versión v3) es un modelo bi-encoder de arquitectura ModernBERT de 6 capas y 26,9 millones de parámetros, desarrollado por DMoreQ, especializado en detección de duplicados y similitud semántica sobre código Python. Su función principal es comparar dos fragmentos de código y emitir una puntuación de similitud que permite detectar reimplementaciones, clones semánticos y variantes de código existente, resolviendo el problema de la "reinvención" de código en bases de código grandes y en flujos de revisión.

El modelo deriva de un teacher `ettin-encoder-32m` de 10 capas, seleccionado por importancia de bloques (capas `[0, 1, 3, 6, 8, 9]`), con 384 dimensiones ocultas, 6 cabezas de atención y pooling por media. Se distribuye en precisión INT8 por fila (`.q8` + `.scale`, 27,2 MB en disco) y está pensado para ejecutarse en local mediante el runtime `engram-judge`, sin acceso a red, sin Python en tiempo de ejecución y sin demonios en segundo plano.

Es relevante porque ofrece detección de clones con una ventana de servicio de 512 tokens y un umbral calibrado de 0,5702, con latencias de milisegundos en Apple M3 (p50 de 2,4 ms en GPU Metal para el slice semántico) y una huella de memoria reducida (124,8 MB de RSS pico en v2). La licencia Apache 2.0 facilita su integración en herramientas de análisis estático y pipelines de CI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT bi-encoder, 6 capas (selección BI `[0, 1, 3, 6, 8, 9]` de `ettin-encoder-32m` 10L), 384 dimensiones ocultas, 6 cabezas, mean pooling |
| Parámetros totales | 26.935.360 (26,9 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_len = 512` por defecto en servicio) |
| Tipos de cuantización | INT8 por fila (`.q8` + `.scale`); también disponible F16 en versiones históricas |
| Idiomas soportados | Código Python (etiqueta `code`); el registro de arquitectura admite checkpoints hermanos para otros lenguajes como Rust |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB; pesos INT8 de 27,2 MB en v3) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT. Se parte de un teacher de 10 capas (`ettin-encoder-32m`) afinado, del que se seleccionan 6 capas mediante un criterio de importancia de bloques (`[0, 1, 3, 6, 8, 9]`), reduciendo el modelo a 26,9 M de parámetros con 384 dimensiones ocultas y 6 cabezas de atención. La representación de cada fragmento de código se obtiene mediante mean pooling sobre la secuencia codificada, con vocabulario de 50.368 tokens (BPE a nivel de byte).

El entrenamiento se realizó exclusivamente sobre pares de Python, siguiendo la arquitectura de registro de lenguajes de `engram`. El pipeline incluye un afinado del teacher de 10 capas, la destilación a la variante BI-6L y una fase de self-KD por rangos combinada con invarianza de doble vista mediante renombrado alfa de AST, lo que enseña al modelo a reconocer equivalencia semántica pese a cambios en identificadores y estructura superficial. La cuantización es INT8 por fila con carga diferida en dispositivo (`TokEmbeddings::Int8`).

## Capacidades

- Detección de duplicados y clones semánticos de código Python mediante puntuación de similitud entre pares.
- Generación de embeddings de código para búsqueda de similitud y agrupamiento.
- Invarianza ante renombrado de identificadores y transformaciones sintácticas (entrenado con doble vista AST).
- Clasificación binaria de pares (duplicado / no duplicado) con umbral calibrado (0,5702 en v3).
- Ejecución completamente local y offline, sin acceso a red ni dependencias de Python en tiempo de ejecución.
- Compatibilidad con veto basado en AST para descartar falsos positivos en casos de "near-miss".
- No dispone de generación de texto, razonamiento general, tool calling, capacidades multimodales ni soporte multilingüe fuera de Python (requiere checkpoints hermanos para otros lenguajes).

## Casos de uso

- Revisión de pull requests en CI: el modelo compara el código nuevo de cada PR contra el corpus existente y marca posibles reimplementaciones de funciones ya presentes, usando la ventana de 512 tokens y el umbral calibrado para minimizar falsos positivos.
- Detección de código duplicado en monorepos: indexación de embeddings de todos los módulos Python para localizar clones semánticos que las herramientas basadas en texto no detectan, gracias a la invarianza ante renombrado de identificadores.
- Prevención de "reinvención" en equipos grandes: consulta local de similitud antes de escribir una utilidad nueva, con ejecución offline que evita enviar código propietario a servicios externos.
- Análisis de deuda técnica: agrupamiento de funciones similares para priorizar refactorizaciones y consolidar implementaciones redundantes.
- Auditoría de licencias y procedencia de código: comparación de fragmentos sospechosos contra un corpus de referencia para detectar copias con cambios superficiales.
- Filtrado de datasets de código: eliminación de pares duplicados o casi duplicados antes de entrenar modelos, usando las puntuaciones de similitud como criterio de deduplicación.
- Herramientas de análisis estático integradas en el editor: verificación en tiempo real de si una función escrita se parece a otra del proyecto, con latencias p50 de 2,4 ms en Metal y 2,15 ms en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Tarea | Dataset | F1 | AUC |
|---|---|---|---|---|
| engram-python-6l | text-classification | engram-python-s1 (custom) | 0,995 | 1,000 |

Resultados adicionales de la suite `bench/` (2026-12-14b, INT8, P1, Apple M3, `--max-len 512`):

| Arm | Slice | n | F1 | AUC | Precisión | Recall | p50 / p95 Metal | p50 / p95 CPU |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `python-6l` v3 (`t=0.5702`, shipped) | S1_semantic | 200 | 0,995 | 1,000 | 1,000 | 0,990 | 2,4 / 13,4 ms | 2,15 / 12,3 ms |
| `python-6l` v3 (`t=0.5702`, shipped) | S5_boilerplate | 39 | 1,000 | 1,000 | 1,000 | 1,000 | 0,0 / 4,6 ms | 0,0 / 4,4 ms |
| `python-6l` v3 + AST veto | S4_near_miss | 80 | 1,000 | 0,465 | 1,000 | 1,000 | 4,8 / 18,8 ms | — |
| `python-6l` v2 (`t=0.7265`) | S1_semantic | 200 | 1,000 | 1,000 | 1,000 | 1,000 | 3,25 / 27,2 ms | 23,4 / 66,4 ms |
| `python-6l` v2 (`t=0.7265`) | S5_boilerplate | 39 | 1,000 | 1,000 | 1,000 | 1,000 | 0,0 / 8,0 ms | 18,3 / 25,4 ms |
| shipped v1 `t=0.52` | S1_semantic | 200 | 0,623 | 0,728 | 0,491 | 0,850 | 6,2 / 20,2 ms | 23,6 / 64,4 ms |
| shipped v1 `t=0.52` | S4_near_miss | 80 | 0,709 | 0,599 | 0,557 | 0,975 | 8,8 / 21,8 ms | 33,4 / 67,4 ms |
| shipped v1 `t=0.52` | S5_boilerplate | 39 | 0,667 | 0,891 | 0,514 | 0,947 | 4,5 / 6,4 ms | 15,9 / 23,4 ms |

Según el autor, v2 mejora el F1 de S1 en +37,50 pp (IC 95 % [+29,49, +47,37], `p_holm = 0.0`) y el de S5 en +33,33 pp (`p_holm = 8e-06`) respecto a v1, con 124,8 MB de RSS pico y 27,93 MB en disco. En la comparativa histórica P2 (F16, Typed Veto), `engram/python-6l` obtuvo F1 0,9600 (AUC 0,9872) en Python S1 frente a 0,9208 (AUC 0,9824) del modelo base `2g` de 10 capas Java+Python, con una diferencia de +3,22 F1 (IC 95 % [+0,70, +5,98]).

## Requisitos de hardware

- VRAM estimada: muy reducida; los pesos INT8 ocupan 27,2 MB en disco y el RSS pico medido es de 124,8 MB en v2, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor reporta mediciones en Apple M3 con backend Metal. Funciona en CPU con latencias p50 de 2,15 ms (S1) a 23,4 ms (v2).
- Cabe en GPU consumer: sí, en cualquier tarjeta actual (RTX 4090, RTX 3060, etc.) e incluso en dispositivos sin GPU.
- Opciones de despliegue: runtime `engram-judge` (Rust, offline, sin Python en tiempo de ejecución); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 2,4 ms y p95 de 13,4 ms en Metal para S1 con v3; p50 de 2,15 ms y p95 de 12,3 ms en CPU para el mismo slice.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engram-python-6l (v3) | 26,9 M | 512 tokens | F1 0,995 / AUC 1,000 en engram-python-s1 (declarado por el autor) | Apache 2.0 | Hugging Face (DMoreQ/engram-judge-python) |
| `2g` (10L Java+Python base) | no disponible | no disponible | F1 0,9208 / AUC 0,9824 en Python S1 (P2) | no disponible | no disponible |
| `ettin-encoder-32m` (teacher 10L) | ~32 M (10 capas) | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de benchmarks de otros modelos comparables de detección de clones de código en la información disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con pares de Python; para otros lenguajes (por ejemplo Rust) es necesario servir un checkpoint hermano como `engram/rust-6l`.
- La ventana de contexto está limitada a 512 tokens, por lo que fragmentos de código más largos deben truncarse o dividirse.
- Los resultados de benchmark del model-index (F1 0,995, AUC 1,000) están marcados como no verificados y proceden del autor.
- En el slice S4_near_miss, el AUC sin veto AST es bajo (0,465), lo que indica que la discriminación de casos casi idénticos depende del veto AST.
- El umbral de decisión es sensible a la versión: 0,52 en v1, 0,7265 en v2 y 0,5702 en v3; usar el umbral incorrecto degrada notablemente la precisión.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación de pares.
- El modelo está orientado a similitud y clasificación de pares; no genera texto ni mantiene conversaciones.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.
- El proyecto tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/DMoreQ/engram-judge-python
- Repositorio del runtime: https://github.com/dmoreq/engram-judge
- Playbook de ingeniería del modelo (referenciado en la model card): `docs/reports/model-engineering-playbook.md` dentro del repositorio anterior
- Suite de benchmarks (referenciada en la model card): `bench/datasets/SUITE.md` dentro del repositorio anterior
