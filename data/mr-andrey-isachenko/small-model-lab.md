# mr-andrey-isachenko/small-model-lab

## Resumen

Tenet Lab (originalmente Small Model Lab, paquete CLI `sml`) es un proyecto de investigación aplicada en sistemas de modelos de lenguaje desarrollado por un laboratorio independiente de una sola persona, Andrey Isachenko. No se trata de un modelo único, sino de una familia de checkpoints pequeños (3B, 8B y 12B) construidos sobre Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407, orientados a razonamiento sobre incidentes en pipelines de datos y a la eliminación de "slop" (verbosidad vacía) y falsos rechazos mediante técnicas de cirugía de subespacios.

El repositorio `small-model-lab` contiene además un checkpoint de referencia minúsculo (`sml-nano`) con pesos safetensors, tokenizador y una base de proyección `lancet_basis.safetensors`, pensado para pruebas de humo reproducibles y compatibilidad con `transformers`. La investigación combina preentrenamiento desde cero con kernels Triton propios, entornos RL verificables sobre DuckDB/dbt, GRPO multi-turno, destilación por rechazo y técnicas de cirugía de pesos (Lancet) que preservan la norma y proyectan direcciones de rechazo/slop contra un ancla de razonamiento.

La relevancia actual del proyecto reside en su enfoque en modelos pequeños y eficientes para tareas de producción concretas (razonamiento de incidentes, SQL, tool use) con presupuestos de hardware modestos, así como en la documentación abierta de hipótesis pre-registradas (H1–H13) y artefactos reproducibles. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) con kernels Triton propios |
| Parámetros totales | 16.384 (checkpoint de referencia `sml-nano` según safetensors); familia: 3B, 8B, 12B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8, INT4 AWQ (mencionados en la investigación); GGUF en releases de la familia Tenet |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de referencia); GGUF en releases de la familia |
| Modelos base | Qwen/Qwen2.5-3B-Instruct, meta-llama/Llama-3.1-8B-Instruct, mistralai/Mistral-Nemo-Instruct-2407 |
| Tokenizador | BPE de 32k (entrenado en el proyecto para el preentrenamiento) |
| Fecha de creación | 2026-11-16 |
| Última actualización | 2026-12-09 |
| Descargas | 1084 |
| Likes | 2 |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer moderno compatible con Llama/Qwen, con RMSNorm, RoPE, atención con query grouping (GQA), SwiGLU, enmascaramiento causal intra-documento y KV-cache. El proyecto implementa kernels `@triton.jit` fusionados para RMSNorm, SwiGLU y CrossEntropy fragmentada (forward y backward), validados contra los logits de GPT-2 (124M) con una tolerancia inferior a 1e-4. El preentrenamiento se realizó sobre FineWeb-Edu con 4.000 millones de tokens, usando un schedule Warmup–Stable–Decay y una rama de cooldown Chinchilla-óptima de 1.500 millones de tokens.

El entrenamiento posterior combina varias fases: un entorno RL verificable multi-turno (`StatefulToolEnv`) construido sobre dbt Core, DuckDB y sqlglot, con inyección de fallos contrafactuales multi-semilla (`product_bug`, `data_pipeline_artifact`, `mix_shift`) y una rúbrica multiplicativa con puertas (`R_total = R_outcome · R_evidence · R_process`); comparación controlada entre prompting, RAG híbrido, LoRA/SFT, destilación por rechazo con profesor de 30B+ y GRPO multi-turno; y una ablación pre-registrada de reward hacking (H5) entre recompensa multiplicativa con puertas y aditiva ingenua. La fase de cirugía incluye análisis de deriva de representaciones con CKA, asignación de precisión mixta guiada por CKA, cirugía de subespacios de rango 1 (W' = W - r(r^T W)) y la técnica Lancet de doble ancla con biproyección de Gram-Schmidt modificada en float32, preservación de norma por fila y selección de capas por Signal-to-Collateral-Ratio (SCR). También se documenta una cirugía de shards en streaming con TIES merge (`streaming_surgery_max_abs_diff=7.45e-9`, `streaming_merge_max_abs_diff=0.0`).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes en pipelines de datos (diagnóstico de fallos de tipo `product_bug`, `data_pipeline_artifact`, `mix_shift`).
- Tool use y function calling en entornos multi-turno con herramientas aisladas tipo MCP.
- Generación y depuración de SQL sobre DuckDB y dbt.
- Razonamiento multi-paso orientado a agentes con recompensas verificables.
- Modo de respuesta concisa ("terse") y reducción de slop y falsos rechazos mediante cirugía Lancet.
- Soporte de cuantización FP8 e INT4 AWQ para despliegue.
- Capacidades multilingües: únicamente inglés declarado.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Diagnóstico automatizado de incidentes en pipelines de datos: el modelo recibe trazas y estado del entorno (dbt/DuckDB) y emite un diagnóstico con evidencia, apoyándose en el entrenamiento RL verificable sobre fallos inyectados.
- Asistente SQL en producción: genera y corrige consultas sobre DuckDB con validación mediante ejecución real, adecuado por su entrenamiento específico en SQL y tool calling.
- Agente multi-paso de operaciones de datos: integrado en un bucle de herramientas MCP para inspeccionar tablas, ejecutar consultas y proponer remediaciones, gracias al soporte de `StatefulToolEnv`.
- Atención al cliente técnica acotada: respuestas concisas en inglés sin verbosidad, aprovechando la variante "terse" y la reducción de slop.
- Despliegue en hardware de consumo: los releases GGUF compactos (2,6 GiB a 9,7 GiB) permiten ejecución en GPUs de 6–16 GB y en Mac.
- Evaluación e investigación reproducible: el checkpoint `sml-nano` y los datasets asociados sirven para pruebas de humo, comparación de técnicas de cirugía y reproducción de hipótesis H1–H13.
- Filtrado de falsos rechazos en asistentes existentes: la técnica Lancet puede aplicarse como cirugía post-entrenamiento sobre modelos base para reducir rechazos innecesarios sin degradar el razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona hipótesis verificadas (H1–H13, 13/13) y métricas internas de cirugía (diferencias máximas absolutas en streaming surgery y merge, crest factor máximo de fila de 1.1926), pero no se proporcionan puntuaciones de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el checkpoint de referencia `sml-nano` es minúsculo (16.384 parámetros); la familia completa requiere aproximadamente 6 GB (3B en FP16), 16 GB (8B) y 24 GB (12B) en precisión completa, y menos con cuantización.
- Releases GGUF compactos: Qwen3.5-4B (2,6 GiB), Gemma-4-E4B (5,0 GiB), Qwen3.6-16B-A3B y Gemma-4-14B-A4B (9,7 GiB cada uno).
- GPU recomendadas: no disponible de forma explícita; por tamaño, A100/H100 para los modelos 8B–12B en FP16, RTX 4090 para 8B cuantizado y GPUs de 6–16 GB para los GGUF compactos.
- Cabe en GPU de consumo: sí, para los releases GGUF compactos y los modelos 3B cuantizados.
- Opciones de despliegue: `transformers`, vLLM (mencionado en la investigación), llama.cpp/Ollama vía GGUF, text-generation-inference (tag `text-generation-inference`), endpoints compatibles.
- Latencia y throughput: la investigación menciona análisis de economía de serving (TTFT, TPOT, req/s, $/1k incidentes) y una frontera de Pareto, pero no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-3B (Qwen2.5-3B-Instruct) | 3B | no disponible | Apache-2.0 | Hugging Face | Fine-tune con RL verificable y cirugía Lancet |
| Tenet-8B (Llama-3.1-8B-Instruct) | 8B | no disponible | Apache-2.0 (según repo) | Hugging Face | Fine-tune con RL verificable y cirugía Lancet |
| Tenet-12B (Mistral-Nemo-Instruct-2407) | 12B | no disponible | Apache-2.0 (según repo) | Hugging Face | Fine-tune con RL verificable y cirugía Lancet |
| Qwen2.5-3B-Instruct (base) | 3B | 32k (típico de la familia) | Apache-2.0 | Hugging Face | Modelo base sin cirugía ni RL específico |
| Llama-3.1-8B-Instruct (base) | 8B | 128k (típico de la familia) | Llama 3.1 Community License | Hugging Face | Modelo base con licencia no Apache |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica en la información disponible.
- Sesgos: no documentados en la model card; al derivar de Qwen2.5, Llama-3.1 y Mistral-Nemo, hereda los sesgos de sus respectivos corpus.
- Alucinación: riesgo inherente a modelos de 3B–12B; el proyecto mitiga falsos rechazos y slop, pero no documenta tasas de alucinación.
- Licencia: el repo declara Apache-2.0, pero los modelos base Llama-3.1 y Mistral-Nemo tienen licencias propias que pueden imponer restricciones adicionales al uso comercial de los derivados.
- Checkpoint de referencia: `sml-nano` tiene solo 16.384 parámetros y no es un modelo funcional para producción; sirve para pruebas de humo.
- Proyecto de una sola persona: menor garantía de mantenimiento y soporte a largo plazo.
- Técnicas de cirugía (Lancet, TIES merge) son experimentales y su robustez fuera de los dominios evaluados no está documentada.
- No se publican cifras de benchmarks estándar, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- GGUF Qwen3.6-16B-A3B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- GGUF Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- GGUF Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- GGUF Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
