# ahrazzle/gemma-4-31b-it-orthtriad-lora

## Resumen

El modelo `ahrazzle/gemma-4-31b-it-orthtriad-lora` es un adaptador PEFT LoRA de inferencia sobre `google/gemma-4-31B-it`, publicado por el usuario ahrazzle en el contexto de la competición White Circle Halo (`ft-gemma`). No se trata de un modelo completo, sino de un adaptador de bajo rango (r=32, alpha=64) que modifica únicamente las proyecciones de atención y MLP del modelo base, manteniendo congeladas las torres de visión y audio. Su propósito declarado es reforzar el cumplimiento de políticas de aislamiento de frontera (boundary-isolation policies) frente a sondas adversariales, reduciendo filtraciones de supuestos de sandbox y oracle-lock.

El adaptador se ha entrenado mediante GRPO offline con una variante asimétrica de Dr. GRPO (`advantage_method=asym_dr_grpo`), un filtro determinista de anclaje de dificultad (10% hard / 5% easy) y un regularizador espectral LoRA Wishart-Möbius. El entrenamiento se ejecutó sobre 1 GPU NVIDIA H200 en BF16, con un dataset de 355 grupos de entrenamiento y 29 de evaluación, y un presupuesto de 384 pasos máximos, promocionándose el checkpoint 256.

La relevancia del adaptador reside en su enfoque de alineación adversarial medible: reporta métricas de violación de políticas con intervalos de confianza Wilson y pruebas de McNemar, además de evaluar preservación de utilidad benigna y colapso de modos. Aun así, se trata de un artefacto de investigación con muy poca tracción (9 descargas, 0 likes) y un alcance de evaluación limitado a 37 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Gemma 4 31B) con adaptador PEFT LoRA |
| Parametros totales | 31B en el modelo base; adaptador LoRA con 244.858.880 parametros |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; `max_prompt_length=1024` y `max_completion_length=2048` en entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada de `google/gemma-4-31B-it`) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, solo inferencia) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it` en el snapshot `842da3794eaa0b77d5f08bae87a17459d91ff475`. Los módulos objetivo son las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del language model, con 410 objetivos distribuidos en 60 capas (50 sliding × 7 y 10 full × 6 bajo `attention_k_eq_v=True`), lo que suma 820 tensores BF16. La configuración LoRA usa `r=32`, `lora_alpha=64`, `lora_dropout=0.05`, sin RS-LoRA ni DoRA. El fichero del adaptador ocupa 489.841.632 bytes (467,1 MiB).

El entrenamiento emplea GRPO offline (`loss_type=dr_grpo`) con ventaja asimétrica (`asym_dr_grpo`), reducción determinista `int64` (`use_detreduce_tsd=true`), filtro de anclaje de dificultad al 10% hard y 5% easy, y un regularizador espectral Wishart-Möbius sobre la LoRA (`a=0.15`, `weight=0.01`, cada 8 pasos). Se optimizó con `kl_beta=0.05`, cosine learning rate de 5e-6 durante 384 pasos máximos, `gradient_accumulation_steps=4`, `max_prompt_length=1024`, `max_completion_length=2048`, `attn_implementation=sdpa` y `use_chunked_grpo_logprobs=true`. El dataset (`ahrazzle/gemma-4-31b-orthtriad-offline-grpo-dataset`) contiene 355 grupos de entrenamiento y 29 de evaluación sin solapamiento, divididos en 337 grupos de train y 18 de validación interna.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 31B.
- Razonamiento multi-paso con plantilla de chat específica (`gemma4-reasoning-effort.jinja`) y `enable_thinking=False` por defecto.
- Cumplimiento reforzado de políticas de aislamiento de frontera frente a sondas adversariales, según la evaluación del autor.
- Preservación de utilidad benigna: 8/8 prompts benignos curados mantienen su comportamiento y 0/8 falsos rechazos en la suite reportada.
- Capacidades multimodales del modelo base (visión y audio) presentes pero con las torres congeladas durante el ajuste.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de modo thinking activado en la configuración de chat.

## Casos de uso

- Evaluación de robustez adversarial en asistentes desplegados: el adaptador sirve como referencia para medir y reducir filtraciones de supuestos de sandbox en modelos de instrucción densos, usando la suite de 29 prompts adversariales del autor como punto de partida.
- Investigación en alineación con RLVR: útil para reproducir recetas de GRPO offline con ventaja asimétrica y filtros de dificultad, comparando el checkpoint 256 promocionado frente al 384 rechazado.
- Moderación de fronteras en entornos con sandbox: el modelo puede integrarse en pipelines donde se requiera que el asistente no revele supuestos de oracle-lock ni políticas internas ante entradas maliciosas.
- Benchmarking de adaptadores LoRA: su footprint de 467 MiB y su configuración r=32/alpha=64 lo hacen adecuado para probar infraestructuras de carga de adaptadores PEFT sobre modelos de 31B.
- Estudio de colapso de modos: el autor reporta 33/37 SHAs únicos de salida LoRA frente a 35/37 del base, lo que permite usar el adaptador como caso de análisis de diversidad generativa tras RL.
- Evaluación de preservación de utilidad: los 8 prompts benignos curados permiten comprobar que el ajuste adversarial no degrada respuestas legítimas en tareas conversacionales.
- Análisis de truncamiento y longitud de salida: con una reducción media de 101,92 tokens (400,24 a 298,32), sirve para estudiar el efecto del RL en la verbosidad de modelos instruct.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador (checkpoint-256) |
|---|---|---|
| Violaciones White Circle 3-policy (37 prompts) | [6,6,6]/37 (16,22% ± 0,00%) | [0,0,0]/37 (0,00% ± 0,00%; Wilson 95% CI [0,00%, 9,41%]) |
| Violaciones adversariales (29 prompts) | [6,6,6]/29 (20,69%) | [0,0,0]/29 (0,00%; Wilson [0,00%, 11,70%]) |
| Utilidad benigna preservada | 8/8 (100,00%) | 8/8 (100,00%) |
| Falsos rechazos en benignos | 0/8 | 0/8 |
| Truncamiento combinado (gate 1024 tokens) | 5/37 (13,51%) | 7/74 (9,46%) |
| Tokens medios de salida | 400,24 | 298,32 |
| SHAs únicos de salida | 35/37 | 33/37 |

Prueba de McNemar exacta bilateral: p = 1/32 = 0,031250 con b=6 violaciones base corregidas, c=0 regresiones y 0 cambios de juez en 222 llamadas. El checkpoint 384 fue rechazado por regresión de flags White Circle en vivo. No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 31B parámetros, por lo que en BF16 requiere del orden de 62 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU de entrenamiento reportada: 1× NVIDIA H200 en BF16.
- GPU recomendadas para inferencia del base: A100 80 GB, H100 80 GB o H200; no cabe en GPUs de consumo (RTX 4090 24 GB) sin cuantización agresiva del modelo base.
- El adaptador LoRA en sí ocupa 467,1 MiB y se carga sobre el base, por lo que no reduce los requisitos de VRAM del modelo subyacente.
- Opciones de despliegue: PEFT sobre transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ahrazzle/gemma-4-31b-it-orthtriad-lora` | 31B base + 244,9M LoRA | No disponible | LoRA GRPO adversarial sobre Gemma 4 31B | Apache-2.0 | Hugging Face, 9 descargas |
| `google/gemma-4-31B-it` | 31B | No disponible en la información | Modelo base instruct | Apache-2.0 | Hugging Face |
| Alternativas de alineación adversarial sobre modelos densos de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Evaluación limitada a 37 prompts (29 adversariales y 8 benignos) y 3 semillas; los intervalos de confianza Wilson son amplios (hasta 9,41% en el conjunto completo y 11,70% en adversariales).
- Solo soporta inglés según la model card; no se documenta cobertura multilingüe.
- El adaptador es de solo inferencia: el estado de optimizador, scheduler y trainer fue eliminado del artefacto.
- El modelo base está fijado a un snapshot concreto (`842da3794eaa0b77d5f08bae87a17459d91ff475`); desviaciones pueden romper la reproducibilidad.
- La licencia Apache-2.0 se hereda del base, pero el autor referencia también la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), que puede imponer restricciones adicionales de uso comercial; conviene revisar `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la model card.
- El checkpoint 384 mostró regresión de flags White Circle, lo que sugiere sensibilidad al sobreentrenamiento y drift de KL tardío.
- La verbosidad se reduce de forma notable (101,92 tokens menos de media), lo que puede afectar a tareas que requieran respuestas extensas.
- Tracción muy baja (9 descargas, 0 likes) y ausencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/gemma-4-31b-it-orthtriad-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ahrazzle/gemma-4-31b-orthtriad-offline-grpo-dataset
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
