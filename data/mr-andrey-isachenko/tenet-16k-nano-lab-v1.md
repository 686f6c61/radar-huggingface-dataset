# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia de la familia Tenet Lab, un proyecto de investigación aplicada y sistemas de modelos de lenguaje desarrollado por el autor de Hugging Face mr-andrey-isachenko (proyecto `tenet-lab`, originalmente Small Model Lab con CLI `sml`). El modelo es un fine-tuning sobre Qwen/Qwen2.5-3B-Instruct orientado a razonamiento de incidentes en pipelines de datos, uso de herramientas, SQL sobre DuckDB y eliminación de "slop" y rechazos falsos mediante técnicas de cirugía de subespacios (`Lancet`) y RL con recompensas verificables (`Tenet`).

La arquitectura es un transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) con kernels Triton personalizados. El checkpoint se distribuye en safetensors junto con artefactos de cirugía de subespacios (`lancet_basis.safetensors`, `lancet_recipe.json`) para reproducibilidad y pruebas de humo. El tag del repositorio indica una ventana de contexto de 16K y una orientación a modelos pequeños ("Nano"), aunque los metadatos del Hub reportan 16.384 parámetros en pesos, un dato inconsistente con el modelo base de 3B.

Es relevante ahora porque propone un flujo completo de entrenamiento y evaluación reproducible (pretraining con FineWeb-Edu, entorno RL multi-turno con DuckDB, GRPO con recompensas verificables, cuantización FP8 y compactación) para modelos pequeños que deben operar en tareas de producción concretas con coste de GPU reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) |
| Parametros totales | 16.384 según metadatos del Hub (inconsistente con el modelo base de 3B; no disponible un dato fiable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K (según el nombre del checkpoint; no confirmado en la model card) |
| Tipos de cuantizacion | FP8 (tag), GGUF en la familia v4; no detallado para este checkpoint |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (más `lancet_basis.safetensors`, `lancet_recipe.json`, `config.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-3B-Instruct, un transformer decoder denso con normalización RMSNorm, embeddings rotatorios (RoPE), atención con consultas agrupadas (GQA) y capas SwiGLU. El proyecto Tenet Lab incluye kernels `@triton.jit` fusionados para RMSNorm, SwiGLU y CrossEntropy por chunks, validados frente a los logits de GPT-2 124M con diferencia menor que 1e-4. El pretraining de la fase I se realizó sobre FineWeb-Edu con 4.0B tokens, un tokenizador BPE de 32K, esquema Warmup–Stable–Decay y una rama de cooldown Chinchilla-optimal de 1.5B tokens.

El ajuste posterior combina adaptación supervisada, destilación y RL multi-turno con GRPO sobre un entorno de herramientas con estado (`StatefulToolEnv`) construido con dbt Core, DuckDB y sqlglot. El entorno inyecta fallos contrafactuales multi-semilla (`product_bug`, `data_pipeline_artifact`, `mix_shift` y confounders) y utiliza una rúbrica multiplicativa con puerta (`R_total = R_outcome · R_evidence · R_process`) como recompensa verificable. La innovación técnica destacada es la cirugía de subespacios bi-proyectada (`Lancet`) para eliminar "slop" y rechazos falsos sin degradación en FP8, junto con técnicas de streaming shard surgery y TIES merge (diferencias máximas reportadas de 7.45e-9 y 0.0 respectivamente).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes en pipelines de datos y diagnóstico de fallos.
- Uso de herramientas (tool calling) y function calling en entornos con estado.
- Generación y ejecución de consultas SQL sobre DuckDB mediante herramientas aisladas.
- Razonamiento multi-paso y soporte de agentes en entornos multi-turno.
- RL con recompensas verificables (GRPO) como parte del pipeline de entrenamiento.
- Cuantización FP8 y compactación para despliegue en GPU de baja VRAM.
- Capacidades multilingües: limitadas al inglés (`en`).
- No se documenta visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo puede analizar síntomas, inspeccionar tablas y consultar logs mediante herramientas DuckDB para identificar la causa raíz (`product_bug`, `data_pipeline_artifact`, `mix_shift`), gracias al entorno RL entrenado específicamente para esta tarea.
- Agente SQL de autoservicio: integrado en un asistente que traduce preguntas de negocio en consultas SQL sobre DuckDB, ejecuta las consultas y valida resultados con recompensas de evidencia.
- Automatización de análisis post-mortem: genera informes estructurados de incidentes a partir de trazas y estado de tablas, con razonamiento multi-paso y verificación de evidencia.
- Asistente de operaciones de datos en producción: gestiona conversaciones multi-turno con contexto de hasta 16K tokens para mantener el estado de una investigación a lo largo de varias consultas.
- Evaluación y benchmark de agentes: sirve como checkpoint de referencia para pruebas de humo reproducibles (`sml-nano`) y comparación de técnicas de compactación y cuantización FP8.
- Despliegue en entornos con GPU limitada: su tamaño reducido y soporte FP8 permiten ejecutar el modelo en GPUs consumer o edge para tareas de razonamiento acotado.
- Generación de código de consulta y validación sintáctica: produce y corrige consultas SQL con sqlglot como validador en pipelines de CI/CD de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; para un modelo de 3B en FP16 se estiman aproximadamente 6-8 GB, y en FP8 alrededor de 3-4 GB, pero el dato no está confirmado en la model card.
- GPU recomendadas: no especificadas; el proyecto menciona ejecución en Colab T4 y GPUs de 4-16 GB para los GGUFs compactos de la familia v4.
- Cabe en GPU consumer: previsiblemente sí en RTX 3060/4060/4090 si se confirma el tamaño de 3B y la cuantización FP8; no confirmado para este checkpoint.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el proyecto ofrece CLI `tenet-lab` (`tenet fit`, `tenet inspect`, `tenet compact`) y GGUFs en la familia v4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | 16.384 (metadatos; base 3B) | 16K (según nombre) | Sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32K | Benchmarks públicos del modelo base | Apache-2.0 (Qwen) | Hugging Face |
| Tenet-3B-Qwen2.5-Unslop-v1 | 3B | no disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128K | Benchmarks públicos del modelo base | Llama 3.1 Community | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado principalmente en inglés y en dominios de datos/SQL, puede presentar sesgos de dominio.
- Riesgo de alucinación: presente como en cualquier LLM; el entrenamiento con recompensas de evidencia mitiga pero no elimina el riesgo en consultas SQL o diagnósticos.
- Limitaciones de contexto o idioma: solo inglés; el contexto de 16K no está confirmado en la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene sus propios términos que deben respetarse.
- Caveats para producción: los metadatos del Hub reportan 16.384 parámetros, lo que contradice el modelo base de 3B; es necesario verificar el checkpoint real antes de desplegar. El proyecto incluye componentes comerciales (AppSec Pro Pack, créditos Foundry) que no afectan a la licencia del modelo pero sí al ecosistema. No hay benchmarks públicos que validen el rendimiento frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
