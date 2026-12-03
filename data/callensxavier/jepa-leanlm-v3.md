# callensxavier/jepa-leanlm-v3

## Resumen

JEPA-LeanLM v3 es un adaptador de ajuste fino sobre Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario independiente callensxavier, orientado a razonamiento formal en Lean 4 y demostración automática de teoremas. El modelo aplica una técnica propietaria denominada "orthogonal null-space projected LoRA" (Proyección P_0), en la que las actualizaciones de los adaptadores LoRA se restringen algebraicamente al espacio nulo ortogonal de una matriz de referencia V_0, de modo que las direcciones de representación del modelo base permanecen invariantes. Según la model card, esta restricción se formaliza y verifica en Lean 4 mediante 27 teoremas (T1-T24 más extensiones) sin `sorry`.

El modelo se publica en dos variantes, 1.54B y 7.62B, cuantizadas en NF4, y combina varias fases de entrenamiento: DPO sobre un dataset de vulnerabilidades de código (CVE), ajuste con GRPO sobre MiniF2F-Test y ProofNet-Lean4, y una fase de "Hyperspherical Uniformity". El autor reporta mejoras medibles en Pass@8 sobre MiniF2F (del 4,2 % al 12,5 % en la variante de 7B) y una precisión del 98,0 % en la tarea de detección de vulnerabilidades. Es relevante por su enfoque poco habitual de "cero olvido" (zero-forgetting) mediante proyección geométrica, aunque se trata de un artefacto de investigación con validación externa limitada.

El repositorio de Hugging Face tiene un tamaño de 0,1 GB, cero descargas y cero likes en el momento de la consulta, y la licencia es AGPL-3.0. La información disponible proviene exclusivamente de la model card del autor; no se han localizado evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en espacio nulo ortogonal (P_0) |
| Parametros totales | 7,62B (variante principal) y 1,54B (variante secundaria) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | NF4 (variantes publicadas); se menciona artefacto GGUF en los materiales de release |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptadores proyectados P_0 y artefacto GGUF; `release_manifest.json` con verificación SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct y le superpone capas `ThinProjectedLoRALinear`, donde la actualización de pesos se calcula como Delta W = B·A·P_0, con P_0 = I - V_0^T·V_0. Esta proyección garantiza que las componentes de los adaptadores sean ortogonales a las direcciones de referencia V_0, de forma que la norma de Frobenius ||B·A·V_0^T||_F se mantiene por debajo de 10^-5. El autor denomina a este mecanismo "zero-forgetting" y lo presenta como la base para componer especialistas de dominio de forma lineal mediante "HiveMind Swarm Federated Fusion" (teorema T23).

El entrenamiento combina varias fases: DPO sobre CyberNative/Code_Vulnerability_Security_DPO (fase CVE), GRPO sobre MiniF2F-lean4 y ProofNet-lean4 (fase P_0-Kernel-GRPO), y una fase de uniformidad hiperesférica (Run 8F). Se reportan métricas de control de deriva sobre Salesforce/wikitext y EleutherAI/lambada_openai (WikiTest +0,000088; Lambada delta -0,0309 en la fase Run7C). El entrenamiento se realizó en una NVIDIA Tesla T4 local con al menos 4.300 MiB de VRAM libre, según la model card. La verificación formal se realizó en Lean 4 con Mathlib4 v4.34.1.

## Capacidades

- Generación de demostraciones formales en Lean 4 y Mathlib4.
- Razonamiento matemático y demostración automática de teoremas (MiniF2F, ProofNet).
- Detección y clasificación de vulnerabilidades de código (CVE), con precisión reportada del 98,0 %.
- Generación de código general, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Búsqueda interactiva en árbol sobre objetivos Lean 4 (script `jepa_lean4_interactive_tree_search.py`), con poda reportada del 78 %.
- Composición federada de especialistas de dominio mediante fusión en ker(V_0).
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; heredable del modelo base.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking": no disponible.

## Casos de uso

- Asistencia a la demostración formal en Lean 4: el modelo puede proponer tácticas y demostraciones parciales para objetivos de Mathlib4, integrándose en un bucle de búsqueda en árbol con verificación del compilador Lean como oráculo.
- Detección de vulnerabilidades en revisión de código: la fase CVE-DPO reporta 98,0 % de precisión y 0,9741 de AUROC, lo que permite usarlo como clasificador de parches o como generador de avisos en pipelines de revisión.
- Investigación en ajuste fino con olvido controlado: sirve como caso de estudio reproducible de LoRA proyectada en espacio nulo para investigadores que quieran replicar la técnica P_0 sobre otros modelos base.
- Composición de especialistas multi-dominio: la fusión federada en ker(V_0) permite combinar adaptadores de dominios distintos (Lean 4, CVE, matemáticas) sin reentrenar el modelo completo.
- Generación de código asistida en producción: al heredar Qwen2.5-Coder-7B-Instruct, puede emplearse en autocompletado y generación de parches, con la salvedad de que la model card no documenta el soporte de tool calling.
- Docencia e investigación en demostración automática: los artefactos incluyen paper técnico, recibos de verificación JSON y scripts de evaluación, útiles para reproducir experimentos en entornos académicos.
- Experimentación en hardware modesto: la variante de 1,54B en NF4 y el embedder CPU sin VRAM permiten probar el flujo en equipos sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado reportado | Referencia base |
|---|---|---|
| MiniF2F-Test Pass@8 (7B, P_0-GRPO) | 12,5 % (6/48) | 4,2 % base (3,00x) |
| MiniF2F-Test Pass@8 (1,5B, P_0-GRPO) | 8,3 % (4/48) | 3,61x Rand@1 frente a no proyectado (0,0 %) |
| ProofNet Rand@1 (7B) | 3,1 % | 1,9 % base |
| ProofNet SelfJEPA@1 (7B) | 3,1 % | 0,0 % base |
| CVE DPO precisión / AUROC (Run7C, 7B) | 98,0 % / 0,9741 | no disponible |
| Run8E mid_top12 (1,5B) Lean4 / 6-Dom / CVE | +0,7196 / +0,4353 / 98,0 % (0,9717 AUROC) | no disponible |
| RankMe / LeanTrap AUROC (Run8F) | 106,2 / 0,9187 | no disponible |
| Intrusión máxima en subespacio P_0 | 1,00e-7 (7B RL) / 2,43e-7 (Run8F) | no disponible |
| Teoremas Lean 4 verificados | 27/27 (0 sorry, 0 axiomas personalizados) | no disponible |
| WikiText delta / Lambada delta (Run7C) | -0,0042 / -0,0309 | no disponible |

## Requisitos de hardware

- VRAM estimada: la variante de 7,62B en NF4 requiere aproximadamente 4-6 GB para los pesos, más overhead de activaciones y contexto; la variante de 1,54B en NF4 cabe en torno a 1-2 GB.
- El autor indica que el entrenamiento se realizó en una NVIDIA Tesla T4 con al menos 4.300 MiB de VRAM libre, lo que sugiere que la inferencia en NF4 es viable en GPUs de gama media.
- GPU recomendadas: T4, RTX 3060/4060 (12 GB), RTX 4090; para la variante de 7B en precisión completa se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, especialmente la variante de 1,54B en NF4 y la de 7,62B en NF4 en GPUs con 8 GB o más.
- Opciones de despliegue: se menciona un artefacto GGUF (compatible con llama.cpp y Ollama); para vLLM o TGI no se documenta soporte explícito.
- Existe un embedder CPU sin VRAM compatible con el puerto 8096, según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-LeanLM v3 (este) | 7,62B / 1,54B | no disponible | Lean 4 + CVE con LoRA proyectada P_0 | AGPL-3.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32.768 tokens (según ficha oficial de Qwen) | Código general | Apache-2.0 | Amplia |
| DeepSeek-Prover-V2 | 671B (MoE) | no disponible | Demostración formal Lean 4 | MIT | Hugging Face |
| Goedel-Prover | 32B | no disponible | Demostración formal Lean 4 | no disponible | Hugging Face |

La comparación con Qwen2.5-Coder-7B-Instruct es directa porque este modelo es un ajuste fino del mismo. Frente a DeepSeek-Prover-V2 y Goedel-Prover, la diferencia principal es el tamaño (mucho menor aquí) y el enfoque de olvido controlado, no solo el rendimiento en demostración. No se dispone de comparaciones directas publicadas por terceros.

## Limitaciones y advertencias

- Todos los resultados proceden de la model card del autor; no hay evaluaciones independientes ni réplicas externas documentadas.
- El repositorio tiene cero descargas y cero likes, lo que indica ausencia de validación por parte de la comunidad.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red requiere publicar el código fuente modificado, lo que puede ser incompatible con productos propietarios.
- El modelo está especializado en Lean 4 y CVE; su rendimiento en tareas generales de código o conversación no está documentado y podría degradarse respecto al base.
- Los idiomas soportados no se especifican; se asume herencia del modelo base, pero no está confirmado.
- Riesgo de alucinación en demostraciones formales: las tácticas generadas deben verificarse siempre con el compilador Lean; el propio autor usa un oráculo de verificación.
- La técnica P_0 y la fusión federada se presentan con teoremas verificados en Lean 4, pero la verificación formal de propiedades algebraicas no garantiza el rendimiento empírico en dominios no evaluados.
- El entrenamiento se realizó en una única T4 y GPUs voluntarias, lo que limita la escala y la robustez de los resultados.
- No se documenta el soporte de tool calling, modo thinking ni contexto extendido; conviene validar estos extremos antes de usarlo en producción.
- La fecha de creación del repositorio (2026-12-03) es posterior a la fecha actual de consulta, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-leanlm-v3
- Repositorio GitHub: https://github.com/xaviercallens/HiveMind
- Dataset de benchmark: https://huggingface.co/callensxavier/jepa-leanlm-v3-benchmark
- DOI Zenodo: https://doi.org/10.5281/zenodo.24767491
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset MiniF2F-Lean4: https://huggingface.co/datasets/yangky11/miniF2F-lean4
- Dataset ProofNet-Lean4: https://huggingface.co/datasets/rahul3613/ProofNet-lean4
- Dataset CVE DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
