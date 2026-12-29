# dougalldeepmind/2026-12-29-qwen36-0-plain-less-chat

## Resumen

El modelo `dougalldeepmind/2026-12-29-qwen36-0-plain-less-chat` es un adaptador LoRA de ajuste supervisado fino (SFT) entrenado sobre el modelo base `Qwen/Qwen3.6-27B`, en la revision `8f33b98937c6031bb49e713dee3e8e185aafd26f`. Lo publica el usuario `dougalldeepmind` dentro de una receta experimental reproducible (`recipe: sft`, `seed 0`) asociada al repositorio `Lessons_from_constituitional_AFT` de Matthew Bozoukov. No es un modelo completo, sino un conjunto de pesos delta en formato PEFT LoRA (safetensors, r=64, alpha=128) que debe cargarse sobre el modelo base para su uso.

El adaptador se ha entrenado durante 1 época sobre la mezcla `dougalldeepmind/2026-12-29-plain-less-chat-mix` con una tasa de aprendizaje de 1e-4, batch efectivo de 16 (batch 1 × grad_accum 16) y longitud máxima de secuencia de 8192 tokens, completando 138 pasos de optimizador. El entrenamiento mantiene activado el modo de razonamiento (`thinking: true`), por lo que se espera que el modelo resultante emita etiquetas think propias de Qwen3 antes de la respuesta final.

Su relevancia es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin licencia declarada ni documentación de evaluación, orientado a reproducir experimentos sobre constituciones de entrenamiento y afinado de comportamiento, no a su uso en producción. El tamaño total del repositorio es de 1.3 GB, coherente con un adaptador LoRA de rango 64 sobre un modelo del orden de 27B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3.6-27B |
| Parametros totales | No disponible (base Qwen3.6-27B; el adaptador se describe por rango r=64 y alpha=128) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens durante el entrenamiento (contexto del base: no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con r=64, alpha=128 y dropout 0.05 montado sobre `Qwen/Qwen3.6-27B`. La receta `sft` se ejecutó con `epochs: 1.0`, `lr: 1e-4`, `batch_size: 1`, `grad_accum: 16` (batch efectivo 16), `max_seq_len: 8192`, agregación de pérdida `seq-mean-token-mean` y *dynamic batching* con presupuesto de 8000 tokens. Se completaron 138 pasos de optimizador según la información de procedencia (`train.optimizer_steps=138`).

Los datos de entrenamiento proceden de la mezcla `dougalldeepmind/2026-12-29-plain-less-chat-mix` en la revisión `c3557ee8cefbc2d27567e38a2f5bef636b135ca1` (fichero `mixture.jsonl`). La model card indica que la "constitución" del adaptador se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El modo `thinking` estaba activado durante el SFT, de modo que el adaptador aprende a emitir etiquetas think antes de la respuesta final. No se documentan el número total de tokens de entrenamiento, la composición del dataset ni técnicas como RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en modo *thinking* (etiquetas think activadas durante el entrenamiento).
- Las capacidades heredadas del modelo base Qwen3.6-27B (código, matemáticas, multilingüismo, tool calling) no están verificadas en este adaptador: no hay evaluación publicada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (dependería del base Qwen3.6-27B).
- Comportamiento de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de SFT: el repositorio incluye `train_config.yaml` resuelto y `training_meta.json` con el pin del base, revisión del dataset y SHA de git, lo que permite reejecutar el entrenamiento con `uv run train --config train_config.yaml`. Es el caso de uso principal dado el carácter de artefacto de investigación.
- Estudio de la influencia de la "constitución" en el comportamiento del modelo: la receta declara que la constitución se hereda de la mezcla `plain-less-chat-mix`, útil para quienes investigan cómo afectan las mezclas de datos al estilo de respuesta (menos "chat" y más "plain").
- Evaluación del impacto de LoRA r=64 sobre Qwen3.6-27B: el adaptador permite comparar sistemáticamente el base frente al ajustado en tareas de razonamiento con etiquetas think.
- Fine-tuning incremental desde un punto de partida reproducible: el adaptador puede cargarse como inicialización de nuevos experimentos sobre el mismo base y dataset.
- Banco de pruebas de pipelines de entrenamiento PEFT con *dynamic batching* y presupuesto de tokens: la configuración resuelta (8000 tokens, `seq-mean-token-mean`) sirve como referencia de hiperparámetros.
- Auditoría de trazabilidad de modelos: el fichero `training_meta.json` con git SHA, revisión del base y revisión del dataset facilita replicar y auditar artefactos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 1.3 GB en el repositorio (safetensors + tokenizer + metadatos); su inferencia requiere cargar simultáneamente el base Qwen3.6-27B.
- VRAM estimada para el base de 27B en fp16/bf16: del orden de 54-60 GB solo para pesos, más KV cache para el contexto (8192 tokens de entrenamiento; contexto de inferencia del base no disponible).
- GPU recomendadas para el base sin cuantizar: A100 80 GB, H100 80 GB, o múltiples GPU de 48-80 GB con paralelismo tensorial.
- En GPU de consumo (24 GB, p. ej. RTX 3090/4090): viable únicamente con cuantización agresiva del base combinada con el adaptador (por ejemplo, base en 4 bits y LoRA en bf16), sujeta a validación práctica; no hay datos publicados para este adaptador concreto.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI con soporte de PEFT/LoRA dinámico, siempre que el backend pueda cargar adaptadores sobre el base Qwen3.6-27B; no se documenta compatibilidad verificada con ninguno de ellos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este artefacto (LoRA sobre Qwen3.6-27B) | Adaptadores LoRA SFT tipicos sobre Qwen 27B | Modelo base Qwen3.6-27B |
|---|---|---|---|
| Tipo | Adaptador PEFT LoRA (r=64, α=128) | Adaptador PEFT LoRA | Modelo denso completo |
| Parametros | Base 27B + delta LoRA | Base 27B + delta LoRA | ~27B |
| Contexto de entrenamiento | 8192 | no disponible | no disponible |
| Evaluacion publicada | Ninguna | Variable | No disponible en la información |
| Licencia | No disponible | Variable | No disponible en la información |
| Disponibilidad | 0 descargas, 0 likes | Variable | Hugging Face (Qwen) |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinación: no evaluado; sin benchmarks publicados no se puede estimar la calidad del ajuste.
- Sesgos conocidos: no documentados; la "constitución" heredada del dataset no está declarada explícitamente, lo que dificulta auditar el comportamiento o los sesgos introducidos.
- Licencia no disponible: el adaptador no declara licencia, por lo que cualquier uso comercial queda sin autorización explícita y debe consultarse a los autores y la licencia del base Qwen3.6-27B.
- Idiomas no disponibles: no se documenta el soporte multilingüe del adaptador.
- Requiere cargar el base Qwen3.6-27B completo: no es un modelo autónomo y su despliegue implica costes de memoria y hardware propios de un modelo de 27B.
- Sin evaluación de seguridad ni de alineación: el modo *thinking* activado puede exponer cadenas de razonamiento internas; se debe gestionar el filtrado de las etiquetas think antes de mostrar respuestas al usuario.
- Contexto de 8192 tokens solo documentado para entrenamiento; no se garantiza la calidad con prompts más largos.
- Artefacto recién creado (2026-12-29), 0 descargas y 0 likes: sin validación comunitaria ni evidencia de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-29-qwen36-0-plain-less-chat
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`)
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-29-plain-less-chat-mix (revisión `c3557ee8cefbc2d27567e38a2f5bef636b135ca1`)
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `79bc98a26d0683227a1d7df2726f8e41cc064498`)
