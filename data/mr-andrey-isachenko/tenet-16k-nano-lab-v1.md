# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia de la familia Tenet Lab, un proyecto de investigación aplicada sobre modelos de lenguaje pequeños orientado a razonamiento de incidentes en pipelines de datos. El modelo deriva de Qwen/Qwen2.5-3B-Instruct y se distribuye con arquitectura decoder tipo Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU) y pesos en safetensors, bajo licencia Apache-2.0.

El proyecto combina tres piezas: un entorno de RL verificable construido sobre dbt Core, DuckDB y sqlglot con inyección de fallos contrafactuales; un pipeline de adaptación y destilación con GRPO y recompensas verificables; y técnicas de cirugía de subespacios denominadas Lancet (bi-projected subspace surgery) junto con RL seguro en subespacios (Tenet), orientadas a reducir "slop" y rechazos falsos sin degradación en FP8.

Su relevancia actual radica en que propone un enfoque reproducible para obtener capacidad de razonamiento sobre incidentes de datos con modelos de 3B parámetros, cuantizables y desplegables en GPU de consumo, en lugar de depender de modelos de 30B+ parámetros. El repositorio incluye además el checkpoint mini de referencia (`sml-nano`) para pruebas de humo y compatibilidad con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) |
| Parametros totales | 3B (derivado de Qwen/Qwen2.5-3B-Instruct); los metadatos del Hub indican 16.384 para el checkpoint mini de referencia |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16K (segun el nombre del checkpoint) |
| Tipos de cuantizacion | FP8 mencionado en tags; cuantizacion GGUF disponible en otros checkpoints de la familia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en un decoder transformer estándar de la familia Qwen2.5, con normalización RMSNorm, embeddings rotatorios (RoPE), atención con query grouping (GQA) y FFN SwiGLU. El proyecto original incluye kernels propios en Triton (`@triton.jit`) para RMSNorm fusionado, SwiGLU y CrossEntropy por chunks, validados frente a los logits de GPT-2 124M con una diferencia inferior a 1e-4. El pretraining descrito en el proyecto se realizó sobre FineWeb-Edu (4.0B tokens, con esquema Warmup–Stable–Decay y una rama de cooldown Chinchilla-optimal de 1.5B tokens) con un tokenizador BPE de 32k.

El ajuste posterior combina adaptación supervisada (LoRA/SFT), destilación por rejection sampling desde un profesor de 30B+ y RL multi-turno con GRPO sobre un entorno de herramientas con estado (`StatefulToolEnv`) construido con dbt Core, DuckDB y sqlglot. Las recompensas son verificables y multiplicativas: `R_total = R_outcome · R_evidence · R_process`. El entorno inyecta fallos contrafactuales de varios tipos (`product_bug`, `data_pipeline_artifact`, `mix_shift` y confounders) con múltiples semillas. Las innovaciones destacadas del proyecto son la cirugía de subespacios Lancet (bi-projected subspace surgery), el RL en subespacios Tenet, la cirugía de shards en streaming con fusión TIES (`streaming_surgery_max_abs_diff=7.45e-9`, `streaming_merge_max_abs_diff=0.0`, `max_row_crest_factor=1.1926`) y la evaluación de degradación en FP8.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-turno sobre incidentes de pipelines de datos.
- Uso de herramientas (tool calling) con herramientas aisladas tipo MCP.
- Generación y análisis de SQL sobre DuckDB, con validación mediante sqlglot.
- Razonamiento con recompensas verificables y proceso de evidencia (`R_outcome`, `R_evidence`, `R_process`).
- Capacidad de agente en entornos con estado (`StatefulToolEnv`).
- Reducción de rechazos falsos y de "slop" mediante las técnicas Lancet/Tenet.
- Compatibilidad con cuantización FP8 y con el ecosistema `transformers`.
- Capacidades multilingües: no disponible (solo inglés declarado).

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo puede razonar sobre fallos inyectados (`product_bug`, `data_pipeline_artifact`, `mix_shift`) y producir una hipótesis con evidencia trazable, gracias a que fue entrenado con recompensas que exigen evidencia y proceso además del resultado.
- Generación y depuración de SQL analítico: puede escribir consultas sobre DuckDB y validarlas con sqlglot, integrándose en un flujo de revisión donde el resultado de la consulta actúa como recompensa verificable.
- Agentes de operaciones con herramientas: al soportar tool calling y entornos con estado, puede encadenar llamadas a herramientas (consultas, inspección de tablas, comprobación de métricas) en varios pasos.
- Asistente técnico en inglés para equipos de plataforma de datos: con 16K de contexto puede mantener conversaciones multi-turno con el historial del incidente y los artefactos relevantes.
- Evaluación comparativa de modelos pequeños: el proyecto publica el benchmark SecGym-Eval y datasets propios, por lo que el modelo sirve como referencia reproducible en experimentos de destilación y RL.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B cuantizable, encaja en GPU de consumo para prototipos de agentes SQL y pruebas de humo del pipeline Tenet.
- Investigación en cirugía de subespacios y RL verificable: el checkpoint permite reproducir experimentos de Lancet/Tenet y medir degradación en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 6-8 GB para un modelo de 3B parámetros, más el overhead de KV-cache para 16K de contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3-4 GB; en 4 bits, aproximadamente 2-3 GB.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 y RTX 3090 para desarrollo y pruebas.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 4090, RTX 3090 y, con cuantización de 4 bits, en tarjetas de 8 GB.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), vLLM y llama.cpp/Ollama mediante conversión a GGUF (el proyecto publica GGUFs de la familia).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | 3B | 16K | Apache-2.0 | Hugging Face (safetensors) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32K (según el modelo base) | Apache-2.0 | Hugging Face |
| Tenet-3B-Qwen2.5-Unslop-v1 | 3B | No disponible | Apache-2.0 | Hugging Face |
| Tenet-8B-Llama3.1-Unslop-v1 | 8B | No disponible | Licencia de Llama 3.1 | Hugging Face |

El modelo comparte base con Qwen2.5-3B-Instruct, por lo que su principal diferencia es el ajuste específico para razonamiento de incidentes con RL verificable y las técnicas Lancet/Tenet. Frente a Tenet-3B-Qwen2.5-Unslop-v1, el checkpoint Nano-Lab-v1 se presenta como referencia mini para pruebas de humo y compatibilidad con `transformers`.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; no hay evidencia de capacidades multilingües.
- El modelo está especializado en razonamiento de incidentes de datos y SQL; su rendimiento en tareas generales fuera de ese dominio no está documentado.
- Riesgo de alucinación en consultas SQL y en la atribución de causas de incidentes; las recompensas verificables reducen el problema pero no lo eliminan.
- La longitud de contexto de 16K es menor que la de Qwen2.5-3B-Instruct (32K), lo que limita el historial de conversación y los artefactos incluidos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Los metadatos del Hub indican 16.384 parámetros para el checkpoint mini de referencia, mientras que el nombre y la base apuntan a 3B; conviene verificar el `config.json` antes de desplegar.
- El tamaño del repositorio se reporta como 0.0 GB, lo que sugiere que los pesos completos podrían no estar subidos o estar gestionados de otra forma; es necesario comprobarlo antes de la descarga.
- El proyecto está en fase de investigación con múltiples sprints; la reproducibilidad depende de los scripts y datasets del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Benchmark SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
