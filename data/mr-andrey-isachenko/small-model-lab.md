# mr-andrey-isachenko/small-model-lab

## Resumen

Tenet Lab (originalmente Small Model Lab, paquete CLI `sml`) es un proyecto de investigación aplicada y sistemas de modelos de lenguaje del autor mr-andrey-isachenko, publicado bajo el identificador `mr-andrey-isachenko/small-model-lab`. El repositorio contiene un checkpoint de referencia mini (`sml-nano`) con pesos en safetensors y una receta de cirugía de subespacios (`lancet_basis.safetensors`, `lancet_recipe.json`), además de servir como punto de entrada a la familia Tenet de modelos afinados: Tenet-3B sobre Qwen2.5-3B-Instruct, Tenet-8B sobre Llama-3.1-8B-Instruct y Tenet-12B sobre Mistral-Nemo-Instruct-2407.

El proyecto aborda un problema concreto de producción: el razonamiento de incidentes en pipelines de datos (SQL sobre DuckDB, tool use multi-turno) con modelos pequeños, eliminando "slop" y rechazos falsos mediante dos técnicas propias: cirugía de subespacios bi-proyectada (`Lancet`) y RL seguro en subespacios (`Tenet`) con recompensas verificables (GRPO). La relevancia actual radica en que propone una metodología reproducible de compactación y cuantización FP8 sin degradación, orientada a desplegar modelos de 3B a 16B en GPUs de consumo y Mac.

El repositorio tiene 1390 descargas y 2 likes en el Hub, licencia Apache-2.0, y declara únicamente inglés como idioma soportado. Los metadatos del Hub indican 16.384 parámetros de pesos completos, lo que corresponde al checkpoint de referencia mini y no a los modelos Tenet completos de 3B, 8B y 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache, máscara causal intra-documento). El proyecto incluye además kernels `@triton.jit` fusionados de RMSNorm, SwiGLU y CrossEntropy por chunks |
| Parametros totales | 16.384 en el checkpoint de referencia del repo (metadatos del Hub). Los modelos Tenet de la familia son de 3B, 8B y 12B según su nombre y modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (mencionado en tags y en el título de la colección "FP8-safe"); GGUF en las variantes Compact/Edge v4 de la familia Tenet |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en las variantes compactas de la familia |

## Arquitectura y entrenamiento

El proyecto se organiza en ocho sprints. El Sprint 1 cubre un decoder moderno compatible con Llama/Qwen con RMSNorm, RoPE, GQA, SwiGLU, máscara causal intra-documento y KV-cache, junto con kernels Triton propios fusionados de RMSNorm, SwiGLU y CrossEntropy (forward y backward), validados frente a los logits de OpenAI `gpt2` (124M) con una tolerancia inferior a 1e-4. El preentrenamiento se realizó con un tokenizador BPE de 32k sobre FineWeb-Edu, con 4.0B tokens usando un schedule Warmup-Stable-Decay y una rama de cooldown óptima de Chinchilla de 1.5B tokens.

El Sprint 2 introduce un entorno de RL analítico y de incidentes (`StatefulToolEnv`), compatible con `verifiers`, construido sobre dbt Core, DuckDB y sqlglot, con herramientas MCP aisladas, inyección de fallos contrafactuales con múltiples semillas (`product_bug`, `data_pipeline_artifact`, `mix_shift` más confounders) y una rúbrica multiplicativa con compuerta (`R_total = R_outcome · R_evidence · R_process`). El Sprint 3 compara prompting, RAG híbrido y LoRA/adaptación sobre pesos abiertos de 1.5B a 3B, con destilación y RL multi-turno mediante GRPO con recompensas verificables.

Las innovaciones destacadas son la cirugía de subespacios bi-proyectada (`Lancet`), el RL seguro en subespacios (`Tenet`) para eliminar slop y rechazos falsos sin daño colateral en el razonamiento, la compactación MoE (recetas `REAP`), la cuantización FP8 sin degradación, y en el Sprint 9 la cirugía de shards en streaming y el merge TIES (con `streaming_surgery_max_abs_diff=7.45e-9`, `streaming_merge_max_abs_diff=0.0` y `max_row_crest_factor=1.1926`). También se menciona el uso de CKA (análisis de representaciones).

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling y uso de herramientas MCP aisladas en entornos multi-turno.
- Razonamiento de incidentes en pipelines de datos: consultas SQL sobre DuckDB con dbt Core y sqlglot.
- RL con recompensas verificables (GRPO) y rúbricas de evidencia y proceso.
- Capacidades de agente y razonamiento multi-paso dentro del entorno `StatefulToolEnv`.
- Cuantización FP8 y compactación de modelos (variantes GGUF Compact/Edge v4 de 2.6 GiB a 10.1 GiB).
- Cirugía de subespacios y merge de modelos (TIES, streaming shard surgery).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo se integra en el entorno `StatefulToolEnv` con herramientas DuckDB y dbt para investigar fallos inyectados (`product_bug`, `data_pipeline_artifact`, `mix_shift`) y emitir una conclusión con evidencia y proceso verificables mediante la rúbrica multiplicativa.
- Generación y depuración de SQL analítico: las variantes Tenet afinadas con el dataset `Tenet-Incident-SQL-RLVR` están orientadas a consultas SQL sobre DuckDB, un escenario habitual en equipos de datos que necesitan asistencia en consultas complejas con validación automática.
- Agentes de tool use multi-turno: el soporte de herramientas MCP aisladas permite construir agentes que encadenan llamadas a herramientas con estado persistente entre turnos, adecuado para flujos de automatización de operaciones.
- Despliegue en GPUs de consumo y Mac: las variantes Compact/Edge v4 en GGUF (de 2.6 GiB a 10.1 GiB) permiten ejecutar modelos de 4B a 16B en equipos con 4-16 GB de VRAM o en Apple Silicon, útil para prototipado local y entornos con restricciones de hardware.
- Compactación de modelos MoE propios: las recetas `REAP` y las herramientas `tenet fit`, `tenet inspect` y `tenet compact` permiten reducir el coste de GPU (el autor declara hasta un -50% en compactación MoE personalizada) en despliegues de producción.
- Auditoría de seguridad de repositorios en entornos air-gapped: la herramienta `tenet audit` de Foundry y el sandbox de auditoría de seguridad de repositorios (11 GHSAs) apuntan a flujos de revisión de código sin conexión externa.
- Investigación reproducible en RL con recompensas verificables: los datasets `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR` permiten reproducir experimentos de GRPO y evaluar el efecto de `Lancet` y `Tenet` sobre slop y rechazos falsos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de validación de implementación (diferencia de logits frente a `gpt2` inferior a 1e-4, `streaming_surgery_max_abs_diff=7.45e-9`, `streaming_merge_max_abs_diff=0.0`, `max_row_crest_factor=1.1926`), pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el checkpoint de referencia del repo tiene 16.384 parámetros (prácticamente despreciable) y las variantes GGUF de la familia Tenet ocupan entre 2.6 GiB (Qwen3.5-4B) y 10.1 GiB (Qwen4-16B), lo que sugiere un rango de 4-16 GB de VRAM para esas variantes.
- GPU recomendadas: no disponible. El notebook de Colab de un clic está orientado a una GPU T4 (`tenet_1click_colab_t4.ipynb`), lo que indica soporte en GPUs de gama media con 16 GB.
- Cabe en consumer GPU: sí, según las variantes Compact/Edge v4 declaradas para "4-16 GB GPU / Mac".
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag), endpoints compatibles, GGUF para llama.cpp/Ollama (implícito en las variantes GGUF), y CLI propia `tenet-lab` con `tenet fit`, `tenet inspect` y `tenet compact`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| small-model-lab (checkpoint de referencia) | 16.384 (metadatos Hub) | No disponible | No disponible | Apache-2.0 | Hugging Face, 1390 descargas |
| Tenet-3B (Qwen2.5-3B-Instruct) | 3B | No disponible | No disponible | Apache-2.0 (heredada del base) | Hugging Face |
| Tenet-8B (Llama-3.1-8B-Instruct) | 8B | No disponible | No disponible | Licencia Llama 3.1 (no Apache-2.0) | Hugging Face |
| Tenet-12B (Mistral-Nemo-Instruct-2407) | 12B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo solo declara inglés como idioma, por lo que su uso en castellano no está soportado oficialmente.
- Riesgo de alucinación: no se documenta una evaluación específica; el proyecto afirma reducir "slop" y rechazos falsos mediante `Lancet` y `Tenet`, pero no se aportan métricas de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y el soporte multilingüe se limita al inglés.
- Restricciones de licencia: el repo declara Apache-2.0, pero los modelos base de la familia Tenet incluyen Llama-3.1-8B-Instruct, cuya licencia no es Apache-2.0 y condiciona el uso comercial de Tenet-8B. Conviene verificar la licencia de cada checkpoint derivado.
- Caveats para producción: el repositorio contiene un checkpoint de referencia mini de 16.384 parámetros, no un modelo de producción; los modelos utilizables son los de la familia Tenet publicados en repositorios separados. La model card incluye enlaces comerciales (Pro Pack de 49 USD, créditos de GPU, servicios B2B) que deben evaluarse con cautela. Los datos de benchmarks son inexistentes en la información disponible, por lo que no hay evidencia pública de rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- GGUF Qwen4-16B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- GGUF Qwen4-12B: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- GGUF Qwen3.6-16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- GGUF Gemma-4-14B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- GGUF Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- GGUF Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
