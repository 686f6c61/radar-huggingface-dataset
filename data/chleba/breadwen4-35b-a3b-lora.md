# chleba/breadwen4-35b-a3b-lora

## Resumen

Breadwen4-35B-A3B (`chleba/breadwen4-35b-a3b-lora`, versión v5.4) es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen4-35B-A3B (55B parámetros totales / 3B activos, arquitectura MoE). Lo desarrolla el usuario chleba mediante su framework `jepa_rsi_llm` y publica el adaptador con licencia Apache 2.0. El adaptador ocupa unos 30 MB y se acompaña de un paquete JEPA (latent verifier) de unos 85 MB, con un total de repositorio de 0,2 GB.

El objetivo declarado es un post-entrenamiento "net-positive" ejecutable en una única RTX 5090 (32 GiB) que mejore al modelo base en código, instrucciones, contexto largo, razonamiento 3D/GLSL/Rust y ciencia, sin degradar el resto de capacidades. El método se describe como "Zero-SFT QSA-Only Dr. GRPO + DAPO + Goldilocks Deadzone & Anti-Loop + Canary Gate + Detached Latent JEPA": refuerzo verificable (GRPO/DAPO) sin SFT, con un verificador latente JEPA independiente para reranking sin ejecución.

Es relevante porque propone una vía ligera (adaptador pequeño sobre un MoE grande) para ajustar modelos de razonamiento sobre hardware de consumo, con benchmarks deterministas publicados y comparación paired contra el base. La información de idiomas no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre base MoE Qwen/Qwen4-35B-A3B; 160 objetivos heterogéneos (r=8 Shared Experts, r=24 Global QSA) |
| Parametros totales | Base 55B; adaptador 7,62M parámetros |
| Parametros activos | 3B (según la model card del base) |
| Longitud de contexto | no disponible (el benchmark LongBench v2 / RULER se evalúa, pero no se cita la ventana del base) |
| Tipos de cuantizacion | Adaptador precision-agnostic; companion pre-merged en NVFP4 (Basalt, 34,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter_model.safetensors + adapter_config.json); GGUF/vLLM/MLX vía guías de fusión del repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de 55B parámetros totales y 3B activos. Según la model card, el LoRA ataca 160 módulos heterogéneos con rangos distintos (r=8 en Shared Experts, r=24 en Global QSA) y se dirige solo a pesos nativos en BF16, evitando los expertos routeados cuantizados. El entrenamiento se describe como Zero-SFT: no hay fase de supervisión fina previa, y se usa RL verificable con Dr. GRPO, DAPO, "Goldilocks Deadzone & Anti-Loop" y "Canary Gate".

Además del adaptador se distribuye un verificador latente JEPA desacoplado (9,2 MB) que puntúa candidatos sin ejecutar código, con AUROC reportado de 0,8859 zero-shot en GPQA/MMLU/BBH y 0,7748 en Tangente. La diversidad latente (mean_eff_rank_z9) sube a 69,47 frente a 66,71 del base. El número de tokens de entrenamiento, la composición del dataset y el uso exacto de RLHF/DPO no están detallados en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (las etiquetas think se mencionan en el ecosistema de modelos de razonamiento).
- Generación de código en múltiples lenguajes, con mejoras reportadas en HumanEval+, MBPP+, LiveCodeBench y CRUXEval.
- Generación de shaders GLSL y código Rust (suite held-out con 90,0% GLSL y 60,0% Rust).
- Razonamiento 3D y generación de escenas Three.js (suite 3D-55 con 100% en geometría sólida).
- Soporte de tool calling / function calling evaluado con BFCL (92,2%).
- Instrucciones y contexto largo (IFEval 85,8%, LongBench v2 79,2%, RULER 100%).
- Multilingüe: el benchmark Belebele alcanza 97,0%, aunque la lista de idiomas no está disponible.
- Verificador latente JEPA desacoplado para reranking de candidatos sin ejecución.

## Casos de uso

- Asistente de código en producción: el adaptador mejora HumanEval+ y MBPP+ y soporta tool calling (BFCL 92,2%), por lo que puede integrarse en pipelines de revisión de PR y generación de tests.
- Generación de shaders GLSL: la suite GLSL+Rust reporta 90,0% en GLSL; útil para herramientas de autoría de efectos y motores gráficos que necesiten código de shader correcto.
- Escenas Three.js y contenido 3D: la suite 3D-55 reporta 100% en geometría sólida y 66,7% en Three.js, adecuado para prototipado de escenas web interactivas.
- Desarrollo en Rust: 60,0% en la suite Rust; útil como asistente en refactorizaciones y generación de código de sistemas con verificación posterior.
- Razonamiento científico y preguntas complejas: GPQA Diamond 83,3% y SciBench 83,0% permiten usarlo en tutoría técnica o triaje de preguntas de dominio.
- Atención al cliente con contexto largo: LongBench v2 79,2% y RULER 100% lo hacen apto para conversaciones multi-turno con documentos extensos.
- Reranking sin ejecución en pipelines de agentes: el verificador JEPA (AUROC 0,886) permite puntuar candidatos de código o razonamiento sin ejecutarlos, reduciendo coste de validación.

## Benchmarks y rendimiento

Resultados publicados por el autor (grading determinista, sin LLM judge), comparando con el base Qwen4-35B-A3B:

| Benchmark / suite | Base Qwen4 | v5.4 | Delta |
|---|---|---|---|
| Overall Macro-24 (n=2.396) | 80,44% | 81,20% | +0,76% |
| Paired Micro-All (n=2.396) | 80,88% | 82,26% | +1,38% (+33 tareas, -2,4% tokens) |
| Code & Tools (5 benchmarks, n=554) | 73,5% | 79,4% | +5,9% |
| HumanEval+ | — | 92,7% | +12,2% |
| MBPP+ | — | 85,8% | +9,2% / +14,0% unseen |
| LiveCodeBench | — | 31,2% | +5,0% |
| CRUXEval | — | 95,0% | +2,0% |
| BFCL | — | 92,2% | +1,1% |
| IFEval | — | 85,8% | +0,8% |
| LongBench v2 | — | 79,2% | +2,1% |
| RULER | — | 100,0% | — |
| Belebele | — | 97,0% | — |
| SciBench | — | 83,0% | +5,0% |
| GPQA Diamond (n=198) | — | 83,3% | +1,5% |
| BBEH | — | 50,0% | 0,0% |
| MMLU-Pro | — | 83,6% | — |
| MATH-500 | 90,7%/92,0% | 92,7% | supera ambas runs del base |
| HMMT | — | 70,0% | — |
| MedQA | — | 98,0% | — |
| FinQA | — | 60,0% | empata con base #2 |
| LegalBench | — | 81,2% | +1,0% vs base #2 |
| GLSL+Rust (n=40, held-out) | 67,50% | 75,00% | +7,50% |
| Fixed 3D-55 (Three.js/Solid/Spatial) | 60,00% | 65,45% | +5,45% |
| General-60 (n=60, temp=0.0) | 75,00% | 76,67% | +1,67% |
| mean_eff_rank_z9 (diversidad latente) | 66,71 | 69,47 | +2,76 |
| Verificador JEPA AUROC zero-shot / Tangente | 0,300 / — | 0,886 / 0,775 | — |

Notas: el autor reporta un control A/A paired de 1.096 tareas del base con 79,6% y 79,7%, frente a 80,3% de v5.4. En Reasoning y Maths hay ligeras caídas agregadas (68,1% vs 70,0%; 81,9% vs 83,7%) que el autor atribuye a varianza del base a temp=1.0.

## Requisitos de hardware

- El base es un MoE de 55B/3B activos: en BF16 completo requiere ~110 GB de VRAM, por encima de una GPU de consumo.
- La model card referencia explícitamente una RTX 5090 (32 GiB) para el entrenamiento/uso del adaptador sobre el base cuantizado.
- Companion pre-merged en NVFP4 (34,4 GB, 260 tok/s) diseñado para caber en una única RTX 5090.
- Opciones de despliegue: vLLM, llama.cpp, MLX, GGUF y el formato Basalt NVFP4, con guías en el repositorio `chleba/jepa_rsi_llm`.
- Servidores con A100/H100 (80 GB) pueden alojar el base en BF16 con precisión completa.
- Latencia y throughput detallados: solo se cita 260 tok/s para el companion NVFP4; no hay más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| breadwen4-35b-a3b-lora v5.4 | 55B totales / 3B activos (+7,62M adaptador) | no disponible | Macro-24 81,20%, GLSL+Rust 75,0% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen4-35B-A3B (base) | 55B totales / 3B activos | no disponible | Macro-24 80,44%, GLSL+Rust 67,5% | Apache 2.0 (según model card del adaptador) | Hugging Face |
| chleba/breadwen-35b-a3b-NVFP4-basalt | 55B totales / 3B activos (NVFP4, 34,4 GB) | no disponible | 260 tok/s, versión pre-merged de v5.4 | Apache 2.0 | Hugging Face |

No hay datos suficientes para comparar con otros modelos de la misma categoría (tamaño o tarea) fuera del ecosistema Breadwen/Qwen4.

## Limitaciones y advertencias

- El adaptador requiere el modelo base Qwen/Qwen4-35B-A3B y está pensado para pesos BF16 de ese base; no se garantiza compatibilidad con otras cuantizaciones.
- Riesgo de alucinación habitual en modelos de razonamiento y de código; los resultados de benchmarks no eliminan errores en producción.
- Idiomas soportados no especificados; aunque Belebele da 97%, no hay garantía fuera del inglés.
- El adaptador está etiquetado como "precision-agnostic", pero la model card advierte que solo apunta a pesos BF16 nativos, lo que puede limitar su aplicación directa sobre modelos ya cuantizados.
- Licencia Apache 2.0 del adaptador, pero el uso comercial debe verificar la licencia del base Qwen4-35B-A3B y del companion NVFP4.
- Las mejoras son modestas en agregado (+0,76% Macro, +1,38% Micro) y hay caídas ligeras en Matemáticas y Razonamiento que el autor atribuye a varianza; conviene validar en el caso de uso concreto.
- El verificador JEPA está desacoplado y debe integrarse aparte; no forma parte del adaptador de inferencia estándar.
- Muchos benchmarks son de suites propias del autor (Matilda-24, General-60, 3D-55) y no están estandarizados en la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chleba/breadwen4-35b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companion NVFP4: https://huggingface.co/chleba/breadwen-35b-a3b-NVFP4-basalt
- Repositorio de entrenamiento y guías: https://github.com/chleba/jepa_rsi_llm
- Paper referenciado (arXiv 2607.26056): https://arxiv.org/abs/2607.26056
- Informe completo Matilda-24 en el repo: `results/MATILDA24_FULL_V5_4_REPORT.md` (dentro de `chleba/jepa_rsi_llm`)
