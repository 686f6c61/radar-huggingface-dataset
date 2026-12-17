# callensxavier/jepa-rustlm-verus-v1

## Resumen
JEPA-RustLM / Verus v1 es un ajuste fino (LoRA proyectado) del modelo Qwen2.5-Coder-7B-Instruct orientado a la generacion y verificacion formal de codigo Rust con Verus, un lenguaje de especificacion y verificacion que compila a SMT (Z3). Lo desarrolla el autor independiente callensxavier dentro de su proyecto HiveMind, y su propuesta tecnica central es restringir las actualizaciones LoRA al subespacio ortogonal nulo de las direcciones de prosa originales del modelo base, de modo que se especialice en un dominio (Rust/Verus) sin degradar las capacidades generales de lenguaje.

El modelo se entrenó con GRPO sobre datasets de Verus y MultiPL-E y se evalua con un arnes propio de verificacion (Verus v0.2026 + Z3 4.16) y con HumanEval-rs de MultiPL-E. El autor reporta 100% (8/8) de Pass@8 en tareas Verus+SMT y 95,83% (23/24) en HumanEval-rs, ademas de pruebas sobre repositorios Rust reales. El artefacto publicado ocupa 0,1 GB, lo que sugiere que se trata de un adaptador y no de un checkpoint completo de 7B.

Es relevante como ejemplo de especializacion de dominio con "olvido cero" verificado formalmente en Lean 4 y como caso practico de codigo Rust con obligaciones de verificacion asistidas por LLM. La adopcion real es muy baja (0 descargas, 0 likes) y la informacion disponible proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en subespacio nulo (`ThinProjectedLoRALinear`, `Delta W = B A P_0`) |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; el autor no la especifica) |
| Tipos de cuantizacion | No disponible (se menciona un artefacto GGUF en la seccion de releases, sin detallar niveles) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador LoRA proyectado y artefacto GGUF (segun la model card); safetensors no confirmado |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-7B-Instruct y aplica adaptadores LoRA cuya actualizacion se proyecta sobre el subespacio ortogonal nulo de un conjunto de direcciones de referencia (`P_0 = I - V_0^T V_0`), de forma que `||B A V_0^T||_F < 1e-5` y las direcciones de prosa del modelo base permanecen invariantes. El autor denomina a este esquema "zero-forgetting" y lo respalda con una formalizacion en Lean 4 (`JepaLeanMMLeCunSpec.lean`, teoremas T1-T24 sin `sorry`), incluida una tesis de composicion lineal de especialistas de dominio (teorema T23).

El entrenamiento usa GRPO (Group Relative Policy Optimization) sobre el dataset `verus-lang/verus` y `nuprl/MultiPL-E`, con un corpus local minado de 161 pares (rusty-SUNDIALS, fenris-cmrr y ejemplos parametricos de Verus/Rust). Se ejecuto en una NVIDIA Tesla T4 local con un minimo de 4.300 MiB de VRAM libre, y el autor menciona tambien GPUs voluntarias de HiveMind. No se detallan hiperparametros, numero de pasos, composicion exacta del dataset ni proceso de RLHF/DPO adicional.

## Capacidades
- Generacion de codigo Rust, incluyendo codigo anotado con especificaciones Verus y aserciones verificables por Z3.
- Razonamiento sobre obligaciones de verificacion SMT: el autor reporta Pass@8 del 100% en un conjunto de 8 tareas Verus v0.2026 + Z3 4.16.
- Resolucion de problemas de programacion en Rust estilo HumanEval (MultiPL-E humaneval-rs), con 23/24 Pass@8 reportado.
- Edicion y parcheo de proyectos Rust reales: la model card cita PRs sobre `rusty-SUNDIALS` (4/4 tests de conservacion y 113 tests core) y `fenris-cmrr` (6/6 tests).
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct (generacion de texto, codigo general, tool calling), aunque el autor no las evalua ni las documenta explicitamente.
- Composicion federada con otros especialistas del ecosistema HiveMind (phys, bio, lean4, security, quantum) mediante fusion en subespacios nulos disjuntos.
- Soporte de modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Generacion de codigo Rust con especificaciones Verus: el modelo produce funciones Rust acompanadas de precondiciones, postcondiciones e invariantes de bucle en Verus, que luego se validan con Z3. Es adecuado porque fue entrenado con GRPO sobre el dataset oficial de Verus y evaluado contra el verificador real.
- Integracion en pipelines de CI para Rust: el modelo puede proponer parches que se validan automaticamente con `cargo test` y `cargo clippy`; la model card documenta PRs reales con tests de conservacion fisica que pasaron 4/4.
- Asistencia a pruebas formales en proyectos cientificos: el autor lo usa junto a otros especialistas para generar invariantes de conservacion en simuladores (rusty-SUNDIALS) y comprobar propiedades fisicas.
- Revision de codigo Rust con foco en seguridad de memoria y contratos: al estar especializado en verus/SMT, puede senalar puntos donde faltan invariantes o donde una asercion no es demostrable por Z3.
- Composicion multi-dominio en HiveMind: al mantener invariantes las direcciones de prosa del modelo base, se puede fusionar con especialistas de Lean 4, biologia o fisica sin reentrenar, segun el teorema T23 del autor.
- Educacion y prototipado de verificacion formal: util para generar ejemplos de anotaciones Verus sobre funciones Rust pequenas y comprobar su verificabilidad con Z3 en un entorno de laboratorio.
- Evaluacion comparativa de tecnicas de olvido cero: el modelo y su paper sirven como referencia reproducible para investigadores que estudian proyeccion en subespacios nulos y composicion de LoRAs.

## Benchmarks y rendimiento

| Metrica | Valor medido (segun el autor) |
|---|---|
| Heldout Verus SMT Pass@8 | 100,0% (8/8) |
| MultiPL-E HumanEval-rs Pass@8 | 95,83% (23/24) |
| RankMe / Sym R@5 | 98,3 / 94,5% |
| WikiDelta (olvido de prosa) | -0,00004 |
| Pares de corpus local minados | 161 |
| Test en T4 GPU (`rustc_test_passed`) | True |
| Objetivo 98% | Parcial: Verus 100%, HumanEval-rs 95,83% (objetivo 98,0%) |
| rusty-SUNDIALS PR #94 | 4/4 tests de conservacion + 113 tests core PASS |
| fenris-cmrr `cargo test --release` | 6/6 PASS |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval completo) en la informacion disponible. Las cifras de Pass@8 corresponden a conjuntos pequenos (8 y 24 tareas) y deben interpretarse con cautela.

## Requisitos de hardware
- VRAM estimada para inferencia: el autor documenta ejecucion en una NVIDIA Tesla T4 con un minimo de 4.300 MiB de VRAM libre y verificaciones multi-dominio con al menos 6.675 MiB libres. No se especifica la cuantizacion usada en esas pruebas.
- GPU recomendadas: NVIDIA Tesla T4 (validada por el autor); para el modelo base de 7B en precision completa se requeririan GPUs de 16-24 GB (A100, H100, RTX 4090), aunque no hay datos publicados por el autor.
- Cabe en GPU de consumo: si, en principio en GPUs de 8-12 GB con cuantizacion de 4-8 bits del modelo base, aunque el autor no publica mediciones en RTX 3060/4060/4090.
- Opciones de despliegue: la model card menciona un artefacto GGUF y un embedder CPU sin VRAM en el puerto `:8096`; no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-RustLM / Verus v1 | 7B (base) + adaptador | No disponible | Verus+SMT 100% (8/8), HumanEval-rs 95,83% (23/24) | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32K (segun documentacion publica de Qwen) | No comparable directamente; el autor no reporta baseline | Apache-2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-14B-Instruct | 14B | 32K (segun documentacion publica de Qwen) | No disponible en esta ficha | Apache-2.0 (segun Qwen) | Hugging Face |
| Otros especialistas HiveMind (jepa-leanlm-v3, jepa-physlm-sundials-v1) | 7B (base) | No disponible | 98% CVE DPO / 0,919 LeanTrap (lean4); 90,55/100 composite (phys) | AGPL-3.0 | Hugging Face |

La comparativa con modelos de codigo Rust con verificacion formal (por ejemplo, variantes de Qwen2.5-Coder ajustadas a Verus) no esta disponible en la informacion proporcionada. El dato mas relevante es que el modelo base es Apache-2.0 y el ajuste se publica como AGPL-3.0, lo que cambia las condiciones de uso comercial.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: alto en un dominio formal; las metricas de Pass@8 se calculan sobre conjuntos muy pequenos (8 y 24 tareas) y no garantizan correccion en codigo Verus arbitrario. Las aserciones generadas deben validarse siempre con Z3 y `cargo test`.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica y los idiomas soportados figuran como no disponibles; no hay evaluacion multilingue.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte; el uso comercial en productos propietarios o como servicio en red puede obligar a liberar el codigo derivado. El modelo base Qwen2.5-Coder-7B-Instruct tiene licencia Apache-2.0, pero el adaptador publicado cambia a AGPL-3.0.
- Caveats para produccion: 0 descargas y 0 likes en Hugging Face; el autor es independiente y las metricas no han sido replicadas por terceros; el repo ocupa 0,1 GB, por lo que es un adaptador y requiere cargar el modelo base; el pipeline no esta declarado; la fecha de creacion (2026-12-03) y el contenido de la model card (referencias a Verus v0.2026, Z3 4.16, Lean v4.34.1) no son verificables desde esta ficha.
- Dependencia de herramientas externas: el flujo de verificacion requiere Verus, Z3 y un toolchain Rust concretos; los resultados pueden variar con versiones distintas.
- El objetivo declarado del autor (98% en HumanEval-rs) no se alcanzo (95,83%), segun su propia tabla de estado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/callensxavier/jepa-rustlm-verus-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- PR #1149 en HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #94 en rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- PR #5 en triangular-universal-optimality-lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #106 en SocrateAI-Scientific-Agora-K3-DarkMatter: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- PR #4 en SocrateAI-Scientific-Genetic: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- Dataset asociado (referenciado en la model card): `callensxavier/jepa-rustlm-verus-benchmark-v1`
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
