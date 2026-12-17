# callensxavier/jepa-x-swarm-fused-v1

## Resumen

JEPA-X Swarm Fused v1 es un adaptador LoRA proyectado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, publicado por el autor callensxavier bajo licencia AGPL-3.0. Se presenta como una fusión federada de seis especialistas de dominio (biología, física, seguridad, Lean, Rust/Verus y computación cuántica) combinados linealmente dentro del subespacio nulo ortogonal `ker(V_0)` mediante la técnica denominada `ThinProjectedLoRALinear`, con actualizaciones de la forma `Delta W = B A P_0` donde `P_0 = I - V_0^T V_0`.

El objetivo declarado es evitar el olvido catastrófico del texto de referencia manteniendo invariantes las direcciones de prosa del modelo base (norma de `B A V_0^T` inferior a 1e-5) mientras se añaden capacidades especializadas por dominio. El autor acompaña la release con certificados en Lean 4 (teoremas T1-T24, 0 `sorry`), recibos de verificación y pull requests en repositorios públicos, además de una exportación cuantizada Q4_K_M en formato GGUF.

El modelo tiene un interés limitado para el público general: no hay resultados de benchmarks estándar publicados (MMLU, HumanEval, GSM8K), no se declaran idiomas soportados y el repositorio no registra descargas ni valoraciones. Es relevante únicamente como experimento de investigación sobre composición de adaptadores y olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en subespacio nulo |
| Parametros totales | 7.62B (modelo base) más adaptadores; el autor cita también especialistas de 1.54B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF), Q8_0 (GGUF en repositorios espejo), NF4 (entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF, safetensors, PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct y le aplica adaptadores LoRA cuya matriz de actualización se proyecta sobre el complemento ortogonal de un subespacio `V_0` que codifica las direcciones de prosa de referencia. La proyección se implementa en la capa `ThinProjectedLoRALinear` y se formaliza en Lean 4 (`lean4/JepaLeanMMLeCunSpec.lean`, teoremas T1-T24 sin `sorry`). La fusión de seis especialistas se realiza linealmente en `ker(V_0)` (teorema T23), de modo que las contribuciones de cada dominio se suman sin interferir entre sí ni con el comportamiento de prosa del modelo base.

Los datos de entrenamiento citados incluyen los datasets `CyberNative/Code_Vulnerability_Security_DPO`, `nuprl/MultiPL-E`, `InstaDeepAI/nucleotide_transformer_downstream_tasks_revised`, `SciCode1/SciCode` y `Qiskit/qiskit_humaneval`, además de 2.121 pares minados en el repositorio `callensxavier/jepa-x-swarm-benchmark-v1`. Se mencionan técnicas de GRPO y DPO en los adaptadores nocturnos promovidos en la versión v2.1.0. El entrenamiento se realizó en una NVIDIA Tesla T4 local con un mínimo de 4.300 MiB de VRAM libre, y el autor declara compatibilidad con un embedder de CPU sin VRAM (`:8096`). No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y código sobre el modelo base Qwen2.5-Coder-7B-Instruct.
- Especialización declarada en seis dominios: biología, física, seguridad, Lean 4, Rust/Verus y computación cuántica.
- Composición federada de especialistas mediante fusión lineal en `ker(V_0)`.
- Preservación declarada de la prosa de referencia del modelo base (deriva medida en Wiki y Lamb inferior a 0.001).
- Integración con HiveMind (puerto `:8094`), Ollama y catálogo OpenRouter según la model card.
- Compatibilidad con un embedder de CPU sin VRAM (`:8096`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Auditoría de vulnerabilidades en código: el especialista de seguridad, entrenado sobre `CyberNative/Code_Vulnerability_Security_DPO`, puede revisar fragmentos de código en busca de patrones de vulnerabilidad conocidos en pipelines de revisión estática.
- Verificación formal en Lean 4: el especialista Lean puede asistir en la generación de pruebas y tácticas para proyectos con kernel Lean v4.34.1, como los pull requests documentados en `triangular-universal-optimality-lean` y `HiveMind`.
- Programación en Rust con verificación Verus: el especialista Rust/Verus puede emplearse para generar invariantes y anotaciones de verificación en proyectos Rust, como el caso documentado en `rusty-SUNDIALS`.
- Cálculo cuántico con Qiskit: el especialista QuantumLM, entrenado sobre `Qiskit/qiskit_humaneval`, puede asistir en la generación de circuitos y código Qiskit para tareas de benchmark.
- Análisis bioinformático: el especialista de biología, entrenado sobre tareas downstream de Nucleotide Transformer, puede aplicarse a tareas de clasificación y análisis de secuencias.
- Investigación sobre olvido catastrófico: el modelo sirve como banco de pruebas reproducible para estudiar la composición de adaptadores LoRA en subespacios nulos, con certificados Lean y recibos de verificación adjuntos.
- Despliegue en entornos con recursos limitados: la exportación Q4_K_M (4.466 MiB) permite ejecutar el modelo en GPUs de consumo mediante Ollama o llama.cpp, según declara el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas internas de la proyección y de los adaptadores:

| Metrica | Valor medido |
|---|---|
| `1.54B_MeanAbsCos_r64_r128` | `|cos|=0.0355`, r64=98.79%, r128=99.95% |
| `7.62B_v2_MeanAbsCos_r64_r128` | `|cos|=0.0238`, r64=99.21%, r128=99.96% |
| `1.54B_T23_Norm_and_Drifts` | `||dW V0^T||=6.55e-08`, Wiki=-0.00024, Lamb=+0.00032 |
| `7.62B_v2_T23_Norm_and_Drifts` | `||dW V0^T||=1.41e-07`, Wiki=+0.00015, Lamb=+0.00040 |
| `HiveMind_GGUF_Deployment` | Q4_K_M (4.466,1 MiB), 6 tags Ollama + `:8094` + catálogo |
| `jepa_x_daily_p0_grpo` (1.5B) | trap_auroc=0.8616, prose_delta=0.000567, P0=1.87e-08, RankMe=51.72, LLR Honest AUROC=0.7925 |
| `gwaya_daily_p0_dpo` (3B) | trap_auroc=0.8434, dpo_pref_acc=100%, prose_delta=0.001914, P0=8.04e-08, RankMe=48.30, SFT NLL 1.0124 → 0.8647 |
| Verificación Lean | 29/29 Lean v4.34.1 PASS (0 sorryAx) en `JepaLeanMMLeCunSpec.lean` |
| Pull requests públicos | 5/5 verificados y abiertos |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 4,5 GB (4.466,1 MiB según el autor).
- VRAM estimada en Q8_0: aproximadamente 8 GB (no confirmado en la información disponible).
- GPU recomendadas: NVIDIA Tesla T4 (usada por el autor con mínimo de 4.300 MiB libres); cualquier GPU con al menos 6 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070 o superiores) usando Q4_K_M.
- Opciones de despliegue: Ollama (6 tags publicados), llama.cpp (formato GGUF), HiveMind en el puerto `:8094`, catálogo OpenRouter; el autor menciona también un embedder de CPU sin VRAM en `:8096`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JEPA-X Swarm Fused v1 | 7,62B + adaptadores | no disponible | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) | Adaptador experimental con certificados Lean |
| Qwen2.5-Coder-7B-Instruct | 7,62B | 32.768 tokens (según documentación pública del modelo base) | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base; sin especialización federada |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (según documentación pública del modelo base) | Apache-2.0 | Hugging Face | Usado por el autor como base de un adaptador nocturno |
| Qwen2.5-3B | 3B | 32.768 tokens (según documentación pública del modelo base) | Apache-2.0 | Hugging Face | Usado por el autor como base de `gwaya_daily_p0_dpo` |

La comparación con alternativas de la misma categoría (adaptadores de dominio sobre modelos de código) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes), lo que impide validar el modelo por uso comunitario.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento real en tareas generales no está verificado de forma independiente.
- Los idiomas soportados no están declarados; se desconoce el comportamiento multilingüe.
- La licencia AGPL-3.0 impone obligaciones copyleft para uso en red y distribución; es restrictiva para integración en productos propietarios.
- Las métricas presentadas (trap_auroc, prose_delta, RankMe, LLR Honest AUROC) son internas del autor y no equivalentes a benchmarks estándar; su interpretación requiere el informe técnico adjunto.
- El modelo depende del comportamiento del modelo base Qwen2.5-Coder-7B-Instruct; los sesgos y riesgos de alucinación heredados no se han evaluado de forma independiente.
- La fecha de creación del repositorio (2026-12-03) y las referencias a versiones futuras del modelo base deben tratarse con cautela; no hay verificación externa de las afirmaciones de la model card.
- El uso en producción requiere validación propia de las métricas de prosa y de los dominios especializados, dado que las pruebas documentadas se limitan a cinco pull requests y a verificaciones Lean.
- La model card menciona etiquetas think en el contexto de los adaptadores nocturnos; no se documenta su comportamiento en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-x-swarm-fused-v1
- Repositorio GGUF Q8_0 (JEPA-X): https://huggingface.co/callensxavier/jepa-x-swarm-v2-gguf
- Repositorio GGUF Q8_0 (GWAYA): https://huggingface.co/callensxavier/gwaya-agora-p0-dpo-3b-gguf
- Dataset de benchmark: `callensxavier/jepa-x-swarm-benchmark-v1`
- GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- DOI Zenodo v2.1.0: https://doi.org/10.5281/zenodo.25317082
- Pull request Lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- Pull request HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- Pull request rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- Pull request K3-DarkMatter: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- Pull request Genetic: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
