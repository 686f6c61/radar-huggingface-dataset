# callensxavier/jepa-quantumlm-v1

## Resumen

JEPA-QuantumLM v1 es un adaptador de dominio cuántico (etiquetado `quantum_p0`) construido sobre el modelo base Qwen2.5-Coder-7B-Instruct mediante LoRA proyectado en el subespacio nulo ortogonal `ker(V_0)`. Lo desarrolla el autor independiente callensxavier dentro del proyecto HiveMind (repositorio GitHub público), con el objetivo de especializar un modelo de código en programación cuántica (Qiskit, Stim, QuTiP) sin degradar las capacidades originales del modelo base, un problema conocido como olvido catastrófico. La técnica central es la proyección `P_0 = I - V_0^T V_0`, de modo que las actualizaciones `Delta W = B A P_0` quedan confinadas al subespacio ortogonal a las direcciones de referencia, con verificación formal en Lean 4 (teoremas T1-T24, sin `sorry`).

El repositorio publicado contiene artefactos GGUF cuantizados (el paquete `jepa-quantumlm-v2-ker-v0-1.5b-q8_0.gguf` ocupa 1,53 GiB y el repo completo 1,7 GB), un adaptador PyTorch de 3,58 MiB, un Modelfile de Ollama y recibos de verificación. Los metadatos del Hub indican 1.543.714.304 parámetros de pesos completos, coherente con un adaptador sobre un modelo de ~1,5B o con pesos parciales empaquetados; el modelo base declarado es de 7B, por lo que la discrepancia entre ambos datos debe tenerse en cuenta al desplegarlo.

La relevancia actual es de nicho: es un experimento de investigación reproducible (licencia AGPL-3.0, entrenado en una Tesla T4 con un mínimo de 4.300 MiB de VRAM libre) que documenta resultados honestos, incluidos fallos, y publica un DOI de Zenodo para la versión v2.1.0. No es un modelo de propósito general, sino una pieza de un pipeline de especialización con garantías algebraicas de no interferencia entre dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en el subespacio nulo ortogonal `ker(V_0)` (`ThinProjectedLoRALinear`, `Delta W = B A P_0`) |
| Parametros totales | 1.543.714.304 según metadatos del Hub (modelo base declarado: 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q8_0` (artefacto `jepa-quantumlm-v2-ker-v0-1.5b-q8_0.gguf`); adaptador en `NF4` (`jepa_quantumlm_7b_nf4_p0.pt`) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5-Coder-7B-Instruct) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF, PyTorch (`.pt`), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct y aplica un adaptador LoRA cuya actualización se proyecta sobre el complemento ortogonal de un conjunto de direcciones de referencia `V_0`: `Delta W = B A P_0` con `P_0 = I - V_0^T V_0`. La propiedad clave es que `||B A V_0^T||_F < 1e-5`, es decir, las direcciones de prosa de referencia permanecen algebraicamente invariantes, lo que permite componer especialistas de dominio de forma lineal (fusión federada HiveMind, teorema T23). La construcción está verificada formalmente en Lean 4 (`lean4/JepaLeanMMLeCunSpec.lean`, teoremas T1-T24, `0 sorry`). La versión v2.1.0 añade un adaptador split-graph `ker(V_0)` para Tesla T4 en NF4 con `||BAV_0^T||_F` máximo de `1.02e-08` en las capas 16 a 27 (`q_proj`, `v_proj`).

El entrenamiento combina datasets de programación cuántica (`Qiskit/qiskit_humaneval`, `Qiskit/qiskit_humaneval_hard`, `SocrateAI-Scientific-QuantumComputing`) con GRPO (optimización de política con recompensas verificables) y un corpus local minado de 133 pares (QuantumComputing, optimalidad triangular, qf-pgpe). Se entrenó en una NVIDIA Tesla T4 local con un mínimo de 4.300 MiB de VRAM libre, y también en GPUs voluntarias de HiveMind. El bucle Wave 1 v2 mejoró el Pass@8 de reparación en Turn-2 del 25,0 % al 62,5 % (5/8), pero el Turn-1 cayó al 0,0 % y la puntuación compuesta quedó en 51,41/100 frente al objetivo de 85,0; el ratchet de promoción estricto decidió `promoted_v2=false` y conservó el artefacto v1. La versión v2.1.0 reporta un AUROC ciego OOD de 0,9531 (IC 95 % [0,8438, 1,0000]) frente a 0,7500 en v1, con control aleatorizado de 0,4963.

## Capacidades

- Generación de código de programación cuántica: Qiskit, Stim, QuTiP, circuitos, síndromes y corrección de errores cuánticos (QEC).
- Razonamiento multi-paso con verificación por oráculos (Pass@8 en tareas retenidas de Qiskit/Stim/QuTiP).
- Tool calling y function calling heredados del modelo base Qwen2.5-Coder-7B-Instruct (etiqueta `conversational`, `endpoints_compatible`).
- Capacidad de agente en bucles autónomos: el autor reporta ejecución de comandos de verificación, apertura de pull requests en GitHub y ejecución de kernels Lean y `rustc` desde el bucle.
- Capacidades multilingües: no disponibles como dato explícito; se asumen las del modelo base.
- Capacidad especial de dominio: verificación física cuántica reportada (fidelidad de even-cat 0,99999987, reducción de LER en Astrolabe-QEC de 7,5x, de 0,1079 a 0,0144).
- Compatibilidad con embedder CPU de cero VRAM (`:8096`).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Generación asistida de circuitos Qiskit: el modelo puede producir código de circuitos, puertas y mediciones a partir de una descripción en lenguaje natural, aprovechando su especialización en `qiskit_humaneval` y `qiskit_humaneval_hard`.
- Corrección de errores cuánticos (QEC): generación y depuración de rutinas de síndrome y decodificación con Stim, con una reducción reportada de 7,5x en el LER de Astrolabe-QEC.
- Simulación física con QuTiP: construcción de Hamiltonianos, estados de Bell y cálculos de tripletes/singletes, un dominio presente en las tareas de evaluación del autor.
- Agente de verificación en pipelines de investigación: el modelo puede ejecutar comandos de oráculo, abrir pull requests y registrar recibos JSON de verificación, como se documenta en las contribuciones a repositorios Lean, Rust y de física.
- Especialización multi-dominio sin olvido: al confinar las actualizaciones a `ker(V_0)`, se pueden fusionar adaptadores de distintos dominios (física, Rust, seguridad, Lean 4) sin interferencia algebraica, lo que lo hace adecuado para plataformas de modelos compuestos.
- Despliegue en hardware modesto: con el GGUF `Q8_0` de 1,53 GiB y un Modelfile de Ollama, puede ejecutarse en una Tesla T4 o en GPUs de consumo con poca VRAM para tareas de código cuántico.
- Evaluación reproducible de investigación: el paquete incluye paper en LaTeX/PDF, manifiesto SHA-256 y recibos sellados, útil para replicar experimentos de adaptación proyectada.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| `v2_Loop_Turn2_Repair_Pass8` | 62,5 % (5/8), frente a 25,0 % en v1 |
| `v2_Loop_Turn1_and_Composite` | 12,5 % / 51,41/100 (objetivo 85,0) |
| `v2_Loop_Peak_RankMe_and_Sym_R5` | 87,52 (iter2) / 85,16 % (iter1) |
| `Ratchet_Decision` | `promoted_v2=false` (se conserva v1 `jepa_quantumlm_7b_nf4_p0.pt`) |
| `Mined_Local_Corpus_Pairs` | 133 |
| `Target_Goal_85pct_Status` | No alcanzado (51,41/100; 3 tareas sin resolver) |
| AUROC ciego OOD `OOD_W5 test_ext` (v2.1.0) | 0,9531 (IC 95 % [0,8438, 1,0000]); v1: 0,7500; control aleatorizado: 0,4963 |
| `Max ||BAV_0^T||_F` (capas 16-27) | 1,02e-08 (umbral < 1e-5) |
| Fidelidad even-cat (cat-qubit) | 0,99999987 |
| Reducción de LER Astrolabe-QEC | 7,5x (0,1079 -> 0,0144) |
| Reproducción `Alice-Bob-SW/felis/samples` | 9/9 |
| Verificación Lean v4.34.1 (`PotentialSuperposition.lean`) | PASS, 0 `sorryAx` |
| `physics_conservation_invariants.rs` | 4/4 PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador NF4 se entrenó y verificó en una Tesla T4 con un pico de `<= 4,286 GiB` y un mínimo de 4.300 MiB de VRAM libre preservado; el GGUF `Q8_0` de 1,53 GiB permite inferencia en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: NVIDIA Tesla T4 (entorno de referencia del autor), GPUs HiveMind voluntarias; no se documentan requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPUs de consumo con al menos ~4,3 GB libres, según la política de gobernanza del autor; no se especifican modelos concretos.
- Opciones de despliegue: Ollama (se incluye `modelfiles/Modelfile.jepa-quantumlm-v2-ker-v0-1.5b`), llama.cpp mediante el GGUF `Q8_0`, y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). No se mencionan vLLM ni TGI.
- Embedder en CPU de cero VRAM compatible (`:8096`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-QuantumLM v1 / v2.1.0 | 1.543.714.304 (metadatos Hub) | No disponible | Código cuántico (Qiskit, Stim, QuTiP) con adaptador proyectado `ker(V_0)` | AGPL-3.0 | Hugging Face + GitHub HiveMind |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | Código generalista | No disponible en esta ficha | Hugging Face |
| Modelos de código cuántico especializados alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con otros modelos especializados en programación cuántica no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen2.5-Coder-7B-Instruct y las versiones anteriores del propio adaptador (v1 frente a v2 y v2.1.0).

## Limitaciones y advertencias

- El objetivo de calidad del autor (85,0/100) no se alcanzó en el bucle Wave 1 v2: la puntuación compuesta quedó en 51,41/100 y el Turn-1 Pass@8 regresó a 0,0 %, con 3 tareas sin resolver.
- El ratchet de promoción marcó `promoted_v2=false`, por lo que el artefacto recomendado por el autor es la versión v1 (`jepa_quantumlm_7b_nf4_p0.pt`), no la v2.
- Discrepancia entre los parámetros reportados por el Hub (1.543.714.304) y el tamaño del modelo base declarado (7B): debe verificarse qué pesos contiene realmente cada artefacto antes de usarlo en producción.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; puede ser incompatible con despliegues comerciales propietarios.
- Riesgo de alucinación en código cuántico no verificado por oráculo: los propios resultados del autor muestran regresiones en tareas retenidas, por lo que se recomienda validación automática (tests, kernels Lean, oráculos).
- Idiomas soportados no documentados explícitamente.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin comprobarla.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy limitado y poca validación externa.
- Los resultados de benchmarks son internos del autor (bucle propio, corpus minado de 133 pares) y no están contrastados con evaluaciones independientes.
- El entrenamiento se realizó con restricciones estrictas de VRAM (mínimo 4.300 MiB libres), lo que puede limitar el tamaño de lote y la calidad del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-quantumlm-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- DOI Zenodo v2.1.0: https://doi.org/10.5281/zenodo.25317082
- PR #5 en `triangular-universal-optimality-lean`: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #1149 en HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #94 en `rusty-SUNDIALS`: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- PR #106 en `SocrateAI-Scientific-Agora-K3-DarkMatter`: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- PR #4 en `SocrateAI-Scientific-Genetic`: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- Dataset de benchmarks: `callensxavier/jepa-quantumlm-benchmark-v1` (Hugging Face)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
