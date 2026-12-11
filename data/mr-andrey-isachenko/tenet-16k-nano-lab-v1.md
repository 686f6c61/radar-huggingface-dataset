# mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1

## Resumen

Tenet-16K-Nano-Lab-v1 es un checkpoint de referencia de un proyecto de investigación independiente (Tenet Lab, anteriormente Small Model Lab) orientado al razonamiento sobre incidentes en pipelines de datos. El autor, mr-andrey-isachenko, lo publica como artefacto mínimo reproducible de su familia Tenet, que incluye variantes de 3B, 8B y 12B construidas sobre Qwen2.5-3B-Instruct, Llama-3.1-8B-Instruct y Mistral-Nemo-Instruct-2407 respectivamente. Este repositorio concreto alberga el mini-checkpoint "sml-nano", pensado para pruebas de humo y compatibilidad con transformers.

El modelo aborda un problema acotado pero real: cómo reducir el tamaño de un modelo de lenguaje sin perder la capacidad de diagnosticar fallos en pipelines de datos (product_bug, data_pipeline_artifact, mix_shift) y sin degradar el razonamiento ni incurrir en rechazos falsos. Para ello el proyecto combina cirugía de subespacios (Lancet), RL con recompensas verificables (GRPO) y entornos de herramientas con DuckDB y sqlglot.

La relevancia actual reside en su enfoque metodológico: pre-registro de hipótesis (H1-H13), ablaciones de reward hacking, y evaluación de sensibilidad a cuantización FP8/INT4. No obstante, el checkpoint publicado es un artefacto de laboratorio, no un modelo listo para producción, y la información pública sobre sus pesos reales es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder compatible con Llama/Qwen (RMSNorm, RoPE, GQA, SwiGLU, KV-cache, máscara causal intra-documento) |
| Parametros totales | 16.384 (según safetensors del repo; el dato no es coherente con un modelo de 3B y probablemente refleja solo el mini-checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16K (según el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | FP8, INT4 AWQ (evaluados en el proyecto); GGUF disponible en otras variantes de la familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (config.json, tokenizer_config.json, model.safetensors, lancet_basis.safetensors, lancet_recipe.json) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Llama/Qwen con RMSNorm, RoPE, atención GQA, SwiGLU y enmascaramiento causal intra-documento. El proyecto incluye kernels personalizados `@triton.jit` fusionados para RMSNorm, SwiGLU y CrossEntropy por chunks, validados contra los logits de GPT-2 124M con una tolerancia inferior a 1e-4. El preentrenamiento se realizó sobre FineWeb-Edu con 4.000 millones de tokens, tokenizador BPE de 32k, esquema Warmup-Stable-Decay y una rama de cooldown Chinchilla-óptima de 1.500 millones de tokens.

Sobre esa base se aplican varias etapas: destilación por rechazo con profesores de 30B+ vía OpenRouter, SFT/LoRA, y RL multi-turno con GRPO sobre un entorno de herramientas con estado (StatefulToolEnv) construido con dbt Core, DuckDB y sqlglot. La innovación central es la cirugía de subespacios Lancet: biproyección de Gram-Schmidt modificada de direcciones de rechazo y "slop" contra un ancla de razonamiento en float32, proyección conjunta desde `self_attn.o_proj` y `mlp.down_proj` con reescalado L2 por fila, y selección de capas por Signal-to-Collateral-Ratio. Se reporta también cirugía de shards en streaming con TIES merge (diferencia máxima absoluta de 7,45e-9 y 0,0 respectivamente).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento sobre incidentes de pipelines de datos con inyección de fallos contrafactuales multi-semilla.
- Uso de herramientas (tool calling) mediante entorno MCP con dbt Core, DuckDB y sqlglot.
- Generación y depuración de SQL sobre DuckDB.
- Razonamiento multi-paso en conversaciones multi-turno.
- Modo de RL con recompensas verificables (GRPO) y rúbrica multiplicativa con puertas (R_total = R_outcome · R_evidence · R_process).
- Soporte de cuantización FP8 e INT4 AWQ evaluado en el proyecto.
- Capacidades multilingües: solo inglés declarado.
- No se declara soporte de visión, audio ni modo thinking explícito.

## Casos de uso

- Diagnóstico de incidentes en pipelines de datos: el modelo se integra en un entorno con dbt y DuckDB para inspeccionar tablas, ejecutar consultas y clasificar la causa raíz (product_bug, data_pipeline_artifact, mix_shift) con evidencia verificable.
- Generación y validación de SQL en producción: puede producir consultas DuckDB y comprobarlas contra el esquema real mediante herramientas, lo que reduce errores de sintaxis y referencias inexistentes.
- Automatización de triaje en guardias de datos: con 16K de contexto puede procesar logs y metadatos de varias tablas en una sola conversación para priorizar alertas.
- Asistente interno para ingenieros de datos: conversaciones multi-turno que mantienen el estado de la investigación de un incidente a lo largo de varias consultas.
- Evaluación de robustez y cuantización: sirve como banco de pruebas reproducible para medir degradación FP8/INT4 y cirugía de subespacios en modelos pequeños.
- Investigación en RL con recompensas verificables: el checkpoint y los datasets asociados permiten reproducir experimentos de GRPO y ablaciones de reward hacking.
- Filtrado de rechazos falsos: la cirugía Lancet está diseñada para eliminar negativas indebidas sin dañar el razonamiento, útil en asistentes técnicos que no deben rechazar consultas legítimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona hipótesis H1-H13 verificadas y métricas internas (CKA, SCR, TTFT, TPOT, req/s, $/1k incidentes), pero no ofrece cifras comparables de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible para este checkpoint concreto; el dato de 16.384 parámetros del safetensors no permite estimar un despliegue realista.
- GPU recomendadas: no disponible. El proyecto cita una notebook de Colab para T4 en su repositorio, lo que sugiere viabilidad en GPUs de gama media para el mini-checkpoint.
- Cabe en GPU de consumo: probablemente sí para el mini-checkpoint, pero no confirmado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), vLLM (usado en el Sprint 4 del proyecto), llama.cpp/Ollama solo para las variantes GGUF de la familia.
- Latencia y throughput: el proyecto reporta métricas de TTFT, TPOT, req/s y coste por cada 1.000 incidentes en su análisis de economía de servicio, pero no se incluyen valores numéricos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Tenet-16K-Nano-Lab-v1 | 16.384 (checkpoint) | 16K (según nombre) | Apache-2.0 | Razonamiento de incidentes con herramientas y cirugía de subespacios |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache-2.0 | Instrucción general, base del Tenet-3B |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community | Instrucción general, base del Tenet-8B |
| Mistral-Nemo-Instruct-2407 | 12B | 128K | Apache-2.0 | Instrucción general, base del Tenet-12B |

Los tres modelos base son alternativas directas y mejor documentadas para uso general; el Tenet añade especialización en diagnóstico de incidentes y técnicas de cirugía, pero carece de benchmarks públicos que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- El recuento de parámetros del safetensors (16.384) es incoherente con un modelo de 3B y sugiere que el checkpoint publicado no es el modelo completo; no debe asumirse que reproduce las capacidades descritas en la model card.
- Solo se declara inglés; no hay soporte multilingüe verificado.
- Riesgo de alucinación en la generación de SQL y en la clasificación de causas raíz, especialmente fuera del dominio de pipelines de datos.
- Los sesgos del modelo no están documentados; al derivar de Qwen2.5-3B-Instruct hereda los sesgos de su base y de FineWeb-Edu.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los profesores de destilación pueden imponer condiciones adicionales que el autor no detalla.
- Es un artefacto de investigación de una sola persona, con 2 likes y 1.084 descargas; no hay garantía de mantenimiento ni soporte.
- Las etiquetas think no se mencionan; no se debe asumir un modo de razonamiento extendido.
- La fecha de creación (2026) y el tamaño del repo (0.0 GB) son datos anómalos que conviene verificar antes de cualquier uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-16K-Nano-Lab-v1
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de benchmark: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset de RL: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Tenet-3B: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Tenet-8B: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Tenet-12B: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Variante GGUF Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
