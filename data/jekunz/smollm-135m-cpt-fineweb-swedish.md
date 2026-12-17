# jekunz/smollm-135m-cpt-fineweb-swedish

## Resumen

`jekunz/smollm-135m-cpt-fineweb-swedish` es un modelo de lenguaje de 134,5 millones de parámetros derivado de `HuggingFaceTB/SmolLM2-135M-Instruct` mediante preentrenamiento continuado (continual pre-training) sobre la porción sueca del corpus FineWeb-2. Lo publica Jenny Kunz (usuario `jekunz`) como artefacto de investigación asociado al artículo "Preferences for Idiomatic Language are Acquired Slowly — and Forgotten Quickly: A Case Study on Swedish" (TACL 2026, arXiv:2602.03484). Su propósito no es servir como asistente de producción, sino permitir el estudio empírico de cómo se adquieren y se olvidan preferencias lingüísticas idiomáticas durante el preentrenamiento.

Se trata de un transformer decoder-only de la familia Llama, con 134.515.008 parámetros y una ventana de contexto de 8.192 tokens, entrenado durante una única época con una tasa de aprendizaje de 5e-4 sobre 4 GPU A100 de 40 GB. El modelo está etiquetado como conversacional porque hereda la plantilla de chat de SmolLM2-135M-Instruct, pero carece de cualquier tipo de alineación posterior. Es relevante ahora por su valor metodológico: ofrece un punto de control reproducible para medir dinámicas de adquisición de idioma en modelos pequeños, un régimen donde los efectos son observables con presupuesto de cómputo reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), derivado de SmolLM2-135M-Instruct |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (longitud máxima durante el entrenamiento) |
| Tipos de cuantizacion | No disponible en la información proporcionada; al ser pesos safetensors en fp32/bf16 es convertible a GGUF/INT8/INT4 con herramientas estándar |
| Idiomas soportados | Sueco (sv); el modelo base es multilingüe, pero el entrenamiento continuado se centra en sueco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only denso de 134,5 millones de parámetros con atención causal estándar y posición rotatoria (RoPE). Sobre ese punto de partida se aplica preentrenamiento continuado durante 1 época sobre el subconjunto en sueco de `HuggingFaceFW/fineweb-2`. La configuración reportada incluye tasa de aprendizaje 5e-4, planificador coseno, warmup ratio de 0,05, tamaño de lote efectivo de 256 (lote 1 con 64 pasos de acumulación de gradiente), 4 GPU A100 de 40 GB y longitud máxima de contexto de 8.192 tokens.

No se aplica ningún tipo de alineación posterior (ni RLHF, ni DPO, ni SFT adicional más allá de lo que ya contenía el modelo base instruct). El objetivo experimental del artículo asociado es medir la velocidad de adquisición y la velocidad de olvido de preferencias por lenguaje idiomático en sueco cuando se somete a un modelo pequeño a preentrenamiento continuado y posteriormente a reentrenamiento en otro dominio. No se documentan innovaciones arquitectónicas propias: las modificaciones son exclusivamente de datos y de régimen de entrenamiento.

## Capacidades

- Generación de texto autoregresiva en sueco, con capacidad residual en otros idiomas heredada de SmolLM2.
- Modo conversacional básico mediante la plantilla de chat de SmolLM2-135M-Instruct (etiquetas de rol tipo chat template), aunque sin alineación que garantice seguimiento fiable de instrucciones.
- Razonamiento y matemáticas muy limitados, propios de un modelo de 135 millones de parámetros sin ajuste específico.
- Generación de código muy básica, sin garantías de corrección.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe residual procedente del modelo base, no reforzada durante el preentrenamiento continuado.

## Casos de uso

- Investigación de dinámicas de preentrenamiento: el caso principal es reproducir o extender los experimentos del artículo TACL 2026 sobre adquisición y olvido de preferencias idiomáticas en sueco, usando el checkpoint como punto de partida o de comparación.
- Análisis de olvido catastrófico en modelos pequeños: permite medir cuánto conocimiento del inglés o de otros idiomas se degrada tras una época de preentrenamiento continuado en sueco, con un coste de cómputo de solo 4 A100 durante una época.
- Estudios de tokenización y fertilidad en sueco: al estar entrenado sobre FineWeb-2 sueco, sirve para analizar cómo un tokenizador originalmente orientado al inglés se comporta con morfología sueca.
- Experimentos de calibración de hiperparámetros de CPT: la configuración publicada (lr 5e-4, warmup 0,05, batch efectivo 256) actúa como línea base reproducible para comparar otras recetas de preentrenamiento continuado.
- Evaluación de sesgos y alucinación sin alineación: útil como control negativo en estudios que comparan modelos alineados frente a no alineados, dado que el autor advierte explícitamente de la ausencia de alineación.
- Docencia y formación: modelo lo bastante pequeño para ejecutarse en una GPU de consumo y mostrar de forma tangible los efectos del preentrenamiento continuado sobre un corpus específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (134,5 M × 4 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en bf16/fp16: aproximadamente 0,27 GB de pesos.
- VRAM estimada en cuantización INT8: aproximadamente 0,14 GB; en INT4: aproximadamente 0,07 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU y en Apple Silicon.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con más de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (carga directa desde safetensors), conversión a GGUF para `llama.cpp` y `Ollama`, y servidores tipo vLLM o TGI aunque el tamaño del modelo hace que estos sean innecesarios.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (135 M), en una RTX 4090 se esperaría un throughput de miles de tokens por segundo en bf16, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Notas |
|---|---|---|---|---|---|
| `jekunz/smollm-135m-cpt-fineweb-swedish` | 134,5 M | 8.192 | Sueco | Apache 2.0 | CPT sobre FineWeb-2 sueco, sin alineación |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135 M | 8.192 | Inglés (multilingüe residual) | Apache 2.0 | Modelo base; sí tiene SFT/DPO |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 362 M | 8.192 | Inglés | Apache 2.0 | Misma familia, mayor tamaño y alineado |
| `AI-Sweden-Models/gpt-sw3-126m` | 126 M | 2.048 | Sueco | Apache 2.0 | Modelo sueco nativo, contexto menor |

La comparación con SmolLM2-135M-Instruct es directa: mismo esqueleto y misma licencia, pero el modelo de `jekunz` ha sido reentrenado en sueco y ha perdido la alineación instruct del original. Frente a `gpt-sw3-126m`, el modelo de `jekunz` ofrece un contexto cuatro veces mayor (8.192 frente a 2.048) pero carece de entrenamiento nativo en sueco desde cero.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo de investigación para estudiar dinámicas de preentrenamiento y que no recomienda su uso con fines prácticos.
- Ausencia total de alineación: no ha habido RLHF, DPO ni SFT posterior, por lo que el modelo reflejará los sesgos del corpus web y producirá abundantes alucinaciones.
- Entrenado sobre un corpus web (FineWeb-2 sueco), con los sesgos de dominio, registro y calidad que ello implica.
- El preentrenamiento continuado de una sola época sobre sueco puede degradar el rendimiento en inglés y en otras lenguas del modelo base (olvido catastrófico), algo que el propio artículo estudia.
- La etiqueta "conversational" del Hub se debe a la plantilla de chat heredada, no a una capacidad conversacional fiable.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor sobre calidad y alucinaciones hacen desaconsejable su despliegue en producción sin validación exhaustiva.
- El tamaño del repositorio reportado (70,0 GB) es anómalo para un modelo de 134,5 M de parámetros y sugiere la presencia de artefactos adicionales (checkpoints de entrenamiento u otros ficheros) no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/smollm-135m-cpt-fineweb-swedish
- Artículo TACL 2026 (ACL Anthology): https://aclanthology.org/2026.tacl-1.57/
- Preprint arXiv: https://arxiv.org/abs/2602.03484
- DOI del artículo: https://doi.org/10.1162/tacl.a.727
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
