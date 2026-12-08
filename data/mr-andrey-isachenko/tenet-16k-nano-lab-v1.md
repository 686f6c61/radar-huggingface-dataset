# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia publicado por un laboratorio de investigación independiente (mr-andrey-isachenko) dentro del proyecto Tenet Lab, antes conocido como Small Model Lab. Se trata de un mini-checkpoint de tipo "nano" almacenado en la raíz del repositorio, pensado para pruebas de humo reproducibles, compatibilidad con `transformers` y validación de las técnicas de cirugía de subespacios (Lancet) y de RL con recompensas verificables (GRPO) que el proyecto desarrolla. La model card lo describe como el checkpoint de referencia `sml-nano`, no como un modelo de producción autónomo.

El modelo se apoya en la familia Qwen2.5 y declara como modelos base Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407, sobre los que el proyecto construye sus variantes Tenet-3B, Tenet-8B y Tenet-12B. La ficha de Hugging Face reporta 16.384 parámetros totales en safetensors y un tamaño de repositorio de 0,0 GB, lo que confirma que el checkpoint alojado es un artefacto mínimo de referencia y no un modelo completo de miles de millones de parámetros.

La relevancia del proyecto reside en su enfoque: eliminar rechazos falsos y "slop" conversacional mediante cirugía de subespacios biproyectada que preserva la norma, junto con RL multi-turno con recompensas verificables en entornos de herramientas SQL/DuckDB. El contexto declarado en el nombre es de 16K tokens, los idiomas soportados se limitan al inglés y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, enmascaramiento causal intra-documento, KV-cache) |
| Parametros totales | 16.384 (dato de safetensors del checkpoint alojado); los modelos base de la familia van de 3B a 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K tokens (según el nombre del modelo) |
| Tipos de cuantizacion | FP8, INT4 AWQ (evaluados en el proyecto); exportación LoRA a GGUF; carga en 4 bits vía `tenet-lab` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `lancet_basis.safetensors`), GGUF (escalera CKA-GGUF), LoRA en formato GGUF |

## Arquitectura y entrenamiento

El checkpoint de referencia emplea un decoder transformer moderno compatible con Llama/Qwen, con RMSNorm, RoPE, atención con query grouping (GQA), SwiGLU, enmascaramiento causal intra-documento y KV-cache. El proyecto incluye kernels propios en Triton (`@triton.jit`) para RMSNorm fusionado, SwiGLU y entropía cruzada por chunks en forward y backward, validados contra los logits de GPT-2 (124M) con una tolerancia inferior a 1e-4. El pretraining descrito se realizó sobre FineWeb-Edu con 4.000 millones de tokens, tokenizador BPE de 32k y un esquema de warmup-stable-decay con una rama de cooldown óptima de Chinchilla de 1.500 millones de tokens.

El pipeline de adaptación combina prompting, RAG híbrido, LoRA/SFT y destilación por rechazo con un profesor de más de 30B, seguido de RL multi-turno con GRPO en un entorno de herramientas con estado (`StatefulToolEnv`) construido sobre dbt Core, DuckDB y sqlglot, con inyección de fallos contrafactuales y una rúbrica multiplicativa con puertas (`R_total = R_outcome · R_evidence · R_process`). La innovación central es Lancet, una cirugía de subespacios biproyectada y preservadora de norma que proyecta direcciones de rechazo y slop contra un ancla de razonamiento en float32, con proyección conjunta desde `self_attn.o_proj` y `mlp.down_proj`, reescalado por norma L2 por fila y selección de capas por Signal-to-Collateral-Ratio. También se documenta cirugía de shards en streaming y merge TIES con diferencias máximas absolutas de 7,45e-9 y 0,0 respectivamente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes de pipelines de datos y diagnóstico de fallos (`product_bug`, `data_pipeline_artifact`, `mix_shift` con confundidores).
- Uso de herramientas (tool calling) en entornos multi-turno con estado.
- Generación y depuración de SQL sobre DuckDB y dbt.
- RL con recompensas verificables y rúbricas con puertas para evaluar evidencia y proceso.
- Razonamiento multi-paso orientado a agentes dentro del entorno de herramientas.
- Modo "terse-think" y variantes "unslop-only" personalizables mediante la CLI `tenet-lab`.
- Exportación de adaptadores LoRA en formato GGUF y cuantización FP8/INT4.
- Capacidades multimodales: no disponibles.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo se integra en el entorno `StatefulToolEnv` para inspeccionar tablas, ejecutar consultas DuckDB y emitir un diagnóstico con evidencia trazable, aprovechando la rúbrica de proceso para puntuar la calidad del razonamiento.
- Generación y revisión de SQL en producción: puede construir consultas sobre dbt y DuckDB y verificar resultados contra el estado del entorno, lo que encaja en pipelines de validación previa a despliegue.
- Pruebas de humo de infraestructura de inferencia: al ser un checkpoint mínimo de 16.384 parámetros, sirve para validar integraciones con `transformers`, vLLM y TGI antes de escalar a los modelos Tenet-3B, 8B o 12B.
- Investigación en eliminación de rechazos falsos: permite reproducir la cirugía Lancet y medir el Signal-to-Collateral-Ratio por capa sin necesidad de GPU de gran capacidad.
- Evaluación de cuantización: el proyecto incluye escaleras CKA-GGUF y comparativas FP8 frente a INT4 AWQ, de modo que el checkpoint sirve para calibrar el impacto de la cuantización en la fidelidad de representaciones.
- Experimentación con RL y recompensas verificables: útil para reproducir el ablation de reward hacking (H5) comparando rúbrica multiplicativa con puertas frente a recompensa aditiva ingenua.
- Ajuste de estilo conversacional: la CLI permite generar variantes "unslop-only" o "terse-think" y exportarlas como LoRA GGUF para desplegarlas sobre los modelos base de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones con vLLM OpenEvals sobre 3.566 prompts y la verificación de 13 de 13 hipótesis (H1–H13), pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de otras tareas en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el checkpoint de 16.384 parámetros, que es un artefacto de prueba de humo y cabe en cualquier GPU consumer.
- Para los modelos base de la familia (3B, 8B, 12B): no se han publicado requisitos de VRAM específicos en la información disponible.
- GPU recomendadas: no disponible; la model card menciona un notebook de Colab para T4 y evaluaciones con vLLM, lo que sugiere compatibilidad con GPUs de gama media y profesional.
- Cabe en GPU consumer: sí para el checkpoint de referencia; para las variantes de 3B a 12B, no disponible.
- Opciones de despliegue: `transformers`, vLLM, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama vía GGUF, y la CLI `tenet-lab` con carga en 4 bits.
- Latencia y throughput: no disponibles; la model card menciona métricas de TTFT, TPOT, req/s y coste por 1.000 incidentes en la frontera de Pareto, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | 16.384 (checkpoint de referencia) | 16K | Apache 2.0 | Hugging Face |
| Tenet-3B-Qwen2.5-Unslop-v1 | 3B | no disponible | Apache 2.0 | Hugging Face |
| Tenet-8B-Llama3.1-Unslop-v1 | 8B | no disponible | Apache 2.0 (sujeta a la del modelo base) | Hugging Face |
| Tenet-12B-Nemo-Unslop-v1 | 12B | no disponible | Apache 2.0 (sujeta a la del modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint alojado tiene 16.384 parámetros, por lo que no es un modelo funcional para producción; su uso previsto es la reproducibilidad y las pruebas de humo.
- El modelo está entrenado y evaluado únicamente en inglés; no se declara soporte multilingüe.
- El contexto de 16K procede del nombre del modelo y no se detalla en la model card.
- Riesgo de alucinación y de sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.
- Las variantes basadas en Llama-3.1 y Mistral-Nemo heredan las restricciones de licencia de sus modelos base, aunque el proyecto declare Apache 2.0.
- El proyecto es un laboratorio unipersonal en fase de investigación con ocho sprints; la madurez de producción y el soporte a largo plazo no están garantizados.
- Las afirmaciones sobre eliminación de rechazos falsos y preservación del razonamiento provienen del propio autor y no se han verificado de forma independiente en la información disponible.
- La fecha de creación del repositorio (2026-11-16) y la referencia DOI a Zenodo deben verificarse antes de citarlas en trabajos académicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- Tenet-3B-Qwen2.5-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B-Llama3.1-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B-Nemo-Unslop-v1: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
