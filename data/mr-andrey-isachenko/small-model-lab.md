# mr-andrey-isachenko/small-model-lab

## Resumen

Small Model Lab (también denominado Tenet Lab, con CLI y paquete `sml`) es un proyecto de investigación aplicada de una sola persona, el autor `mr-andrey-isachenko`, orientado a razonamiento sobre incidentes en pipelines de datos con modelos pequeños y eficientes. El repositorio no contiene un único modelo entrenado de forma convencional, sino un laboratorio de sistemas de lenguaje: un checkpoint de referencia minúsculo (`sml-nano`, con 16.384 parámetros reales en safetensors) junto con la receta, los artefactos y la metodología para producir la familia Tenet a partir de pesos abiertos de Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407.

La propuesta técnica gira en torno a dos ideas: la cirugía de subespacios bi-proyectada `Lancet`, que elimina direcciones de rechazo y de "slop" preservando la norma y el ancla de razonamiento, y el RL seguro en subespacios `Tenet`, que aplica GRPO con recompensas verificables y una rúbrica multiplicativa con puertas para evitar el reward hacking. El entorno de entrenamiento es un simulador analítico de incidentes construido sobre dbt Core, DuckDB y sqlglot, con inyección de fallos contrafactuales.

Es relevante ahora porque aborda un nicho poco cubierto: modelos pequeños (1,5B-3B) que deben mantener JSON válido, razonamiento multi-turno y uso de herramientas en producción, sin degradación al cuantizar a FP8 ni colateral en razonamiento. La licencia Apache-2.0 y la compatibilidad con `transformers` y `vLLM` facilitan su evaluación, aunque el checkpoint publicado en este repositorio es solo un smoke-test reproducible y no el modelo de 3B final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, enmascaramiento causal intra-documento, KV-cache); el checkpoint del repo es un mini-checkpoint de referencia |
| Parametros totales | 16.384 (checkpoint `sml-nano` del repositorio); la familia Tenet parte de bases de 3B, 8B y 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, INT4 AWQ, GGUF (escala CKA-GGUF); el repositorio incluye `lancet_basis.safetensors` y `lancet_recipe.json` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF para la escala cuantizada |

## Arquitectura y entrenamiento

El diseño base es un decoder transformer moderno con RMSNorm, RoPE, atención GQA, SwiGLU y KV-cache, con kernels personalizados `@triton.jit` para RMSNorm fusionado, SwiGLU y CrossEntropy fragmentada en forward y backward, validados contra los logits de GPT-2 (124M) con error inferior a 1e-4. El preentrenamiento descrito usa un tokenizador BPE de 32k sobre FineWeb-Edu, con 4.0B tokens bajo un schedule Warmup-Stable-Decay y una rama de cooldown Chinchilla-óptima de 1.5B tokens.

Sobre esa base, el proyecto encadena adaptación y alineamiento: comparación controlada entre prompting, RAG híbrido, LoRA/SFT, destilación por rechazo con profesor de 30B+ y GRPO multi-turno; ablación pre-registrada de reward hacking comparando rúbrica multiplicativa con puertas frente a recompensa aditiva ingenua. La cirugía `Lancet` aplica biproyección de Gram-Schmidt modificada de las direcciones de rechazo y slop contra el ancla de razonamiento en float32, proyecta conjuntamente en `self_attn.o_proj` y `mlp.down_proj` con reescalado L2 por fila y selecciona capas por Signal-to-Collateral-Ratio (SCR). El GRPO posterior (`Tenet`) fusiona adaptadores LoRA solo a través de la proyección ortogonal `I - U U^T`. El sprint 9 reporta cirugía de shards en streaming y merge TIES con `streaming_surgery_max_abs_diff=7.45e-9`, `streaming_merge_max_abs_diff=0.0` y `max_row_crest_factor=1.1926`.

## Capacidades

- Generación de texto conversacional en inglés, con foco en razonamiento sobre datos y diagnóstico de incidentes.
- Razonamiento multi-turno con uso de herramientas (`StatefulToolEnv`) sobre dbt Core, DuckDB y sqlglot, con herramientas MCP aisladas.
- Generación y depuración de SQL analítico en el contexto de pipelines de datos.
- RL con recompensas verificables y rúbrica con puertas (`R_total = R_outcome · R_evidence · R_process`).
- Soporte de tool calling y function calling a través del entorno compatible con `verifiers`.
- Capacidades de cuantización y despliegue: FP8, INT4 AWQ y GGUF, con asignación de precisión mixta guiada por CKA.
- Cirugía de pesos para reducir rechazos falsos y slop preservando el razonamiento (Lancet, Tenet).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo se integra en el entorno `StatefulToolEnv` para consultar DuckDB, inspeccionar linajes dbt y distinguir entre `product_bug`, `data_pipeline_artifact` y `mix_shift`, usando la rúbrica con puertas para exigir evidencia antes de concluir.
- Generación y revisión de SQL en producción: dado un esquema y una pregunta analítica, produce consultas sqlglot-parseables y verificables, lo que permite validación automática en CI antes de ejecutar contra el almacén.
- Agente de operaciones multi-paso: encadena consultas, comprobaciones de evidencia y acciones correctivas en conversaciones multi-turno, con penalización explícita de slop y rechazos falsos.
- Destilación y ajuste de modelos pequeños: el repositorio sirve como receta reproducible para llevar capacidades de un profesor de 30B+ a modelos de 1,5B-3B mediante destilación por rechazo y GRPO.
- Investigación en alineamiento y reward hacking: la ablación H5 entre rúbrica multiplicativa y recompensa aditiva permite estudiar empíricamente el hacking de recompensas en entornos con herramientas.
- Compresión y despliegue económico: la asignación de precisión mixta guiada por CKA y la cirugía de subespacios permiten servir modelos de 3B-12B en FP8 o INT4 AWQ con menor VRAM y sin degradar el JSON de salida.
- Evaluación de robustez ante cuantización: la escala CKA-GGUF y los benchmarks sobre 3.566 prompts de vLLM OpenEvals permiten comparar checkpoints antes de elegir uno para producción.
- Smoke-testing de infraestructura: el checkpoint `sml-nano` de 16.384 parámetros permite validar pipelines de `transformers`, cirugía en streaming y merges TIES sin coste de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona validación de kernels contra GPT-2 con error inferior a 1e-4, evaluación sobre 3.566 prompts de vLLM OpenEvals y métricas de serving (TTFT, TPOT, req/s, $/1k incidentes) en la frontera de Pareto, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de las evaluaciones OpenEvals.

## Requisitos de hardware

- El checkpoint `sml-nano` del repositorio (16.384 parámetros) cabe en CPU y en cualquier GPU consumer; su función es el smoke-testing, no la inferencia útil.
- La familia Tenet parte de bases de 3B, 8B y 12B: en FP16, 3B requiere aproximadamente 6-7 GB de VRAM, 8B unos 16 GB y 12B unos 24 GB; en FP8 o INT4 AWQ las necesidades se reducen aproximadamente a la mitad o a un cuarto respectivamente.
- GPU recomendadas: A100 40/80 GB y H100 para serving a escala con vLLM; RTX 4090 (24 GB) para 8B en FP8 o 12B en INT4; T4 (16 GB) para los flujos de LoRA Studio en Colab indicados por el autor.
- Despliegue: `transformers`, `vLLM` (usado por el autor para OpenEvals y serving), llama.cpp/Ollama vía GGUF, y TGI por la compatibilidad declarada con text-generation-inference.
- Latencia y throughput: no disponible; el autor reporta métricas de TTFT, TPOT, req/s y coste por 1k incidentes, pero sin valores numéricos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Small Model Lab / Tenet (este repo) | 16.384 en el checkpoint publicado; familia de 3B-12B | no disponible | Apache-2.0 | Hugging Face, `pip install tenet-lab` | Laboratorio de investigación con cirugía Lancet y GRPO Tenet |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según la familia Qwen2.5) | Apache-2.0 | Hugging Face, amplio ecosistema | Base del checkpoint Tenet-3B; sin cirugía ni RL específico de incidentes |
| Llama-3.1-8B-Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, requiere aceptar términos | Base del checkpoint Tenet-8B; licencia no Apache |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 tokens | Apache-2.0 | Hugging Face | Base del checkpoint Tenet-12B; contexto largo |

La comparación de rendimiento frente a estas bases no puede establecerse con los datos disponibles: la model card no publica cifras de benchmarks que permitan contrastar la mejora de Tenet sobre sus modelos base.

## Limitaciones y advertencias

- El repositorio contiene un checkpoint de referencia de 16.384 parámetros, no un modelo de 3B listo para producción; los pesos de la familia Tenet se publican en repositorios separados.
- El único idioma declarado es el inglés; no hay soporte multilingüe documentado.
- Los datos de entrenamiento y evaluación se centran en un dominio estrecho (incidentes de pipelines de datos sobre dbt y DuckDB), por lo que la generalización fuera de ese dominio no está validada.
- No se publican resultados de benchmarks estándar, lo que impide verificar afirmaciones de rendimiento frente a alternativas.
- Riesgo de alucinación y de rechazos falsos: precisamente los fenómenos que la cirugía Lancet y el GRPO Tenet pretenden mitigar, pero sin métricas públicas que cuantifiquen la mejora.
- Proyecto de una sola persona con hipótesis H1-H13 autocertificadas; conviene tratar los resultados como preliminares y reproducirlos de forma independiente.
- La licencia Apache-2.0 del repositorio no cubre automáticamente los pesos base de Llama-3.1, que se rigen por la Llama 3.1 Community License y sus restricciones de uso comercial.
- El tamaño del repo reportado es 0.0 GB, lo que sugiere que los artefactos grandes no están alojados aquí; verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Tenet-3B-Qwen2.5-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B-Llama3.1-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B-Nemo-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4 de LoRA Studio: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- ADR-005 sobre cirugía bi-proyectada Lancet: https://github.com/mrAndreyIsachenko/tenet-lab/blob/main/docs/decisions/005-lancet-biprojected-surgery.md
- Resumen del sprint 1 (hipótesis H1-H13): https://github.com/mrAndreyIsachenko/tenet-lab/blob/main/reports/sprint1/summary.md
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
