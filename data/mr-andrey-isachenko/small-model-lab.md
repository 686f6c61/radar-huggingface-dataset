# mr-andrey-isachenko/small-model-lab

## Resumen

Tenet Lab (originalmente Small Model Lab, paquete `sml`) es un proyecto de investigación aplicada sobre modelos de lenguaje pequeños desarrollado por Andrey Isachenko. El repositorio `mr-andrey-isachenko/small-model-lab` actúa como punto de entrada de la familia Tenet, que incluye checkpoints derivados por ajuste fino de Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407, además de un mini-checkpoint de referencia (`sml-nano`) almacenado en la raíz del repositorio para pruebas de humo reproducibles.

El objetivo declarado del proyecto es determinar cuánto puede reducirse un modelo manteniendo la capacidad necesaria para razonamiento sobre incidentes en pipelines de datos, y explorar técnicas de "cirugía de subespacios" (denominada Lancet) y RL seguro en subespacios (Tenet) para eliminar respuestas vacuas y rechazos falsos sin degradar el razonamiento ni el rendimiento en FP8. La arquitectura de los modelos base es transformer decoder con RMSNorm, RoPE, GQA y SwiGLU (compatible con Llama/Qwen).

La relevancia actual del proyecto reside en su enfoque en modelos pequeños (3B-12B) orientados a tool use, SQL sobre DuckDB y entornos de RL con recompensas verificables (RLVR), un área de creciente interés para despliegues en producción con requisitos de coste y latencia ajustados. Los metadatos del Hub indican 16.384 parámetros de pesos completos para el checkpoint de referencia, lo que corresponde al mini-checkpoint `sml-nano`, no a los modelos de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RMSNorm, RoPE, GQA, SwiGLU), compatible con Llama/Qwen |
| Parámetros totales | 16.384 (checkpoint de referencia `sml-nano`); familia Tenet: 3B, 8B y 12B según modelo base |
| Parámetros activos | no disponible (no se describe variante MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 mencionado como objetivo de compatibilidad; GGUF en releases v4 de la familia; cuantizaciones adicionales no detalladas |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en checkpoints Compact/Edge v4 de la familia |

## Arquitectura y entrenamiento

Los modelos base emplean una arquitectura transformer decoder moderna con RMSNorm, RoPE, GQA, SwiGLU, enmascaramiento causal intra-documento y KV-cache. El proyecto incluye kernels personalizados `@triton.jit` para RMSNorm fusionado, SwiGLU y CrossEntropy fragmentado (forward y backward), validados contra los logits de OpenAI `gpt2` (124M) con una tolerancia inferior a 1e-4. El preentrenamiento descrito se realizó con un tokenizador BPE de 32k sobre FineWeb-Edu (4.0B tokens con Warmup–Stable–Decay y una rama de cooldown Chinchilla-óptima de 1.5B).

El entrenamiento posterior combina adaptación, destilación y RL multi-turno mediante GRPO sobre pesos abiertos de 1.5B a 3B, en un entorno de herramientas con estado (`StatefulToolEnv`) construido sobre dbt Core, DuckDB y sqlglot, con inyección de fallos contrafactuales multi-semilla (`product_bug`, `data_pipeline_artifact`, `mix_shift` y confounders) y una rúbrica multiplicativa con puertas (`R_total = R_outcome · R_evidence · R_process`). Las innovaciones destacadas incluyen la cirugía de subespacios bi-proyectada Lancet, el RL seguro en subespacios Tenet y técnicas de fusión TIES con cirugía de shards en streaming (diferencias máximas absolutas de 7.45e-9 y 0.0 respectivamente, factor de cresta máximo por fila de 1.1926).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes en pipelines de datos (diagnóstico de fallos `product_bug`, `data_pipeline_artifact`, `mix_shift`).
- Tool calling y uso de herramientas con estado multi-turno (entorno compatible con `verifiers`).
- Generación y razonamiento SQL sobre DuckDB y dbt Core.
- RL con recompensas verificables (RLVR) y razonamiento multi-paso orientado a agentes.
- Compatibilidad con FP8 y despliegue en transformers.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Diagnóstico automatizado de incidentes en pipelines de datos: el modelo puede operar sobre un entorno con herramientas SQL (DuckDB, dbt) para inspeccionar tablas, aislar causas raíz y distinguir entre bugs de producto, artefactos de pipeline y cambios de distribución, usando la rúbrica de evidencia y proceso para validar sus conclusiones.
- Asistencia en ingeniería de datos: generación y depuración de consultas SQL y modelos dbt, aprovechando el ajuste específico sobre el entorno `StatefulToolEnv` y sqlglot para validación sintáctica.
- Agentes multi-paso con tool calling: integración en flujos que requieren varias llamadas a herramientas con estado persistente, adecuado por el entrenamiento con GRPO en entornos multi-turno.
- Evaluación de robustez y "slop" en modelos pequeños: el checkpoint de referencia `sml-nano` y los datasets de contraste (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench) permiten reproducir pruebas de regresión sobre calidad de respuesta y rechazos falsos.
- Despliegue en entornos con restricciones de VRAM: los releases Compact/Edge v4 de la familia (por ejemplo, variantes de 2.6 GiB a 10.1 GiB en GGUF) permiten ejecución en GPUs de 4-16 GB o Mac, útil para prototipado local y edge computing.
- Investigación reproducible en RLVR: el proyecto publica recetas, kernels Triton y entornos de entrenamiento, lo que facilita experimentos controlados de RL con recompensas verificables sobre modelos de 1.5B-3B.
- Auditoría y compactación de checkpoints: las herramientas `tenet fit`, `tenet inspect` y `tenet compact` permiten estimar VRAM, inspeccionar salud de cuantización MoE y podar checkpoints en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona validaciones internas (logits frente a gpt2 con tolerancia < 1e-4, diferencias de cirugía en streaming de 7.45e-9, factor de cresta máximo por fila de 1.1926) pero no tablas comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible para los checkpoints Tenet de 3B, 8B y 12B; los releases Compact/Edge v4 de la familia indican 2.6 GiB (Qwen3.5-4B), 5.0 GiB (Gemma-4-E4B), 9.7 GiB (Qwen3.6-16B-A3B y Gemma-4-14B-A4B) y 10.1 GiB (Qwen4-16B-A3B) en GGUF.
- GPU recomendadas: no especificadas; los releases Compact/Edge apuntan a GPUs de 4-16 GB y Mac. El notebook de Colab está preparado para T4.
- Cabe en GPU de consumo: sí, según los tamaños GGUF publicados para la familia (desde 2.6 GiB), aunque no se detalla para cada checkpoint Tenet v1.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles, llama.cpp/Ollama vía GGUF en los releases v4, y paquete `tenet-lab` para inspección y compactación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-3B (Qwen2.5-3B-Instruct) | 3B | no disponible | Apache 2.0 | Hugging Face | Ajuste con GRPO/RLVR y cirugía Lancet |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según modelo base estándar) | Apache 2.0 | Hugging Face | Modelo base sin ajuste específico de incidentes |
| Llama-3.1-8B-Instruct | 8B | 128.000 tokens (según modelo base estándar) | Llama 3.1 Community License | Hugging Face | Base de Tenet-8B; licencia con restricciones |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 tokens (según modelo base estándar) | Apache 2.0 | Hugging Face | Base de Tenet-12B |

Los datos de contexto de los modelos base se indican como referencia estándar de dichos modelos; la model card de Tenet no declara longitudes de contexto propias. No se dispone de comparativas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo declara únicamente inglés; no hay soporte multilingüe verificado.
- El dominio de especialización es acotado (razonamiento sobre incidentes en pipelines de datos, SQL/DuckDB), lo que puede limitar su rendimiento en tareas generales frente a los modelos base sin ajustar.
- Riesgo de alucinación inherente a modelos de 3B-12B, especialmente en generación SQL y diagnóstico de causas raíz; se recomienda validación con herramientas externas.
- El checkpoint de referencia del repositorio (`sml-nano`) tiene solo 16.384 parámetros y está pensado para pruebas de humo, no para uso productivo.
- La licencia Apache 2.0 aplica al repositorio; los modelos base Llama-3.1-8B y Mistral-Nemo tienen sus propias licencias que pueden imponer restricciones adicionales al uso comercial de los derivados.
- La model card contiene material promocional (packs de pago, créditos, enlaces de afiliación) que conviene tratar con cautela al evaluar el proyecto.
- No se documentan evaluaciones independientes de sesgos, seguridad ni robustez adversarial.
- La información sobre contexto, cuantizaciones y benchmarks es incompleta; verificar antes de un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
