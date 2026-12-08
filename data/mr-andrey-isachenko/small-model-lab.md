# mr-andrey-isachenko/small-model-lab

## Resumen

Small Model Lab (también conocido como Tenet Lab) es un proyecto de investigación de una sola persona, desarrollado por Andrey Isachenko, que agrupa una familia de modelos pequeños especializados en razonamiento sobre incidentes de pipelines de datos, uso de herramientas y generación de SQL. El repositorio `small-model-lab` actúa como punto de referencia y contiene un mini-checkpoint (`sml-nano`) junto con la receta de cirugía de subespacios Lancet, además de enlazar los checkpoints derivados Tenet-3B, Tenet-8B y Tenet-12B, construidos sobre Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407 respectivamente.

El objetivo declarado del proyecto es determinar hasta qué punto se puede reducir el tamaño de un modelo manteniendo la capacidad necesaria para la resolución de incidentes en producción, y cómo técnicas de cirugía de subespacios biproyectada (Lancet) y RL seguro en subespacios (Tenet) pueden eliminar respuestas vacías y rechazos falsos sin degradar el razonamiento ni la precisión en FP8. La arquitectura subyacente es un decoder transformer compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU) con kernels Triton personalizados.

Es relevante ahora porque propone un pipeline completo y reproducible (pretraining, RL con recompensas verificables, cuantización y despliegue con vLLM) sobre modelos pequeños, con énfasis en eficiencia de VRAM y en la evaluación mediante OpenEvals sobre 3.566 prompts. El repositorio tiene 993 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache) |
| Parámetros totales | 16.384 en el checkpoint de referencia `sml-nano`; la familia incluye variantes de 3B, 8B y 12B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8, INT4 AWQ, 4-bit (load-in-4bit), GGUF (CKA-GGUF ladder) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base del proyecto es un decoder transformer moderno con normalización RMSNorm, embeddings rotatorios (RoPE), atención con query grouping (GQA), activación SwiGLU, enmascaramiento causal intra-documento y caché KV. Sobre esta arquitectura se implementaron kernels `@triton.jit` fusionados para RMSNorm, SwiGLU y CrossEntropy con forward y backward por chunks, validados contra los logits de GPT-2 (124M) con una tolerancia inferior a 1e-4. El pretraining se realizó con un tokenizador BPE de 32k sobre FineWeb-Edu, con 4.000 millones de tokens y un esquema Warmup-Stable-Decay, más una rama de cooldown óptima según Chinchilla de 1.500 millones de tokens.

El entrenamiento posterior combina varias fases: destilación por rechazo de muestras desde un profesor de más de 30B a través de una pasarela OpenRouter endurecida, ajuste fino con LoRA/SFT y RL multi-turno con GRPO sobre un entorno de herramientas con estado (`StatefulToolEnv`) construido sobre dbt Core, DuckDB y sqlglot. Este entorno inyecta fallos contrafactuales con múltiples semillas (`product_bug`, `data_pipeline_artifact`, `mix_shift` y confusores) y utiliza una rúbrica multiplicativa con puertas (`R_total = R_outcome · R_evidence · R_process`). La cirugía Lancet aplica biproyección de Gram-Schmidt modificada de direcciones de rechazo y respuestas vacías contra el ancla de razonamiento en float32, con proyección conjunta desde `self_attn.o_proj` y `mlp.down_proj` y reescalado por norma L2 por fila, seleccionando capas mediante la relación señal-colateral (SCR).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes de pipelines de datos y diagnóstico de fallos.
- Uso de herramientas y function calling mediante un entorno multi-turno con herramientas MCP aisladas.
- Generación y depuración de SQL sobre DuckDB y dbt.
- Razonamiento multi-paso para agentes.
- Modo de pensamiento abreviado (`terse-think`) y variante sin relleno (`unslop-only`).
- Cuantización y exportación de LoRA en formato GGUF.
- Cirugía de subespacios para eliminar rechazos falsos y respuestas vacías.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión y audio: no disponibles.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo se integra en un entorno con herramientas de dbt y DuckDB para inspeccionar tablas, ejecutar consultas y aislar la causa raíz de fallos como `product_bug` o `mix_shift`.
- Generación de SQL en producción: gracias al entrenamiento con recompensas verificables, produce consultas DuckDB válidas y puede encadenarse en flujos de validación con sqlglot.
- Agentes multi-paso con tool calling: el soporte de `StatefulToolEnv` permite mantener estado entre llamadas y resolver tareas que requieren varias consultas y comprobaciones.
- Asistente de operaciones para equipos de datos: responde en inglés con un estilo conciso (`terse-think`) y evita rechazos innecesarios gracias a la cirugía Lancet.
- Despliegue con restricciones de VRAM: las variantes de 3B y el checkpoint `sml-nano` permiten servir el modelo en GPUs de consumo con cuantización 4-bit o FP8.
- Investigación reproducible en RL: el pipeline GRPO con rúbrica multiplicativa sirve como base para experimentos de reward hacking y ablaciones pre-registradas.
- Evaluación de cuantización: la escalera CKA-GGUF y los informes de sensibilidad FP8/INT4 AWQ permiten medir la degradación por capa antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones con OpenEvals sobre 3.566 prompts y la verificación de 13 hipótesis (H1–H13), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para el checkpoint `sml-nano` (16.384 parámetros) el requisito es mínimo, y para las variantes de 3B, 8B y 12B depende de la cuantización (4-bit, FP8, INT4 AWQ).
- GPU recomendadas: no disponible; la model card menciona un notebook de Colab para T4 y despliegue con vLLM.
- GPU de consumo: las variantes de 3B y el checkpoint de referencia caben en GPUs de consumo; las de 8B y 12B requieren cuantización.
- Opciones de despliegue: vLLM, transformers, llama.cpp/GGUF (escalera CKA-GGUF) y el paquete `tenet-lab` vía PyPI.
- Latencia y throughput: no disponible; se mencionan métricas TTFT, TPOT, req/s y $/1k incidentes en la frontera de Pareto, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Small Model Lab (`sml-nano`) | 16.384 | no disponible | Apache 2.0 | Hugging Face |
| Tenet-3B (Qwen2.5-3B-Instruct) | 3B | no disponible | Apache 2.0 | Hugging Face |
| Tenet-8B (Llama-3.1-8B-Instruct) | 8B | no disponible | Apache 2.0 | Hugging Face |
| Tenet-12B (Mistral-Nemo-Instruct-2407) | 12B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos externos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un proyecto de investigación de una sola persona, con 2 likes y 993 descargas, por lo que la validación comunitaria es escasa.
- El checkpoint de referencia `sml-nano` tiene solo 16.384 parámetros y está pensado para pruebas de humo y compatibilidad con transformers, no para uso en producción.
- No se han publicado cifras de benchmarks que permitan estimar el riesgo de alucinación o la calidad real frente a alternativas.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- Aunque la licencia es Apache 2.0, los modelos base (Llama-3.1 y Mistral-Nemo) tienen sus propias condiciones que deben revisarse antes de un uso comercial.
- Las técnicas de cirugía de subespacios y RL con recompensas verificables son experimentales; su robustez fuera del dominio de incidentes de datos no está demostrada.
- La model card incluye enlaces y afirmaciones promocionales del autor que conviene contrastar de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/small-model-lab
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24705758
- ADR-005 (cirugía Lancet): docs/decisions/005-lancet-biprojected-surgery.md (en el repositorio de GitHub)
