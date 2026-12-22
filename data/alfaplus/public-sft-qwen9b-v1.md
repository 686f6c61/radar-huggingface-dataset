# alfaplus/public-sft-qwen9b-v1

## Resumen

`alfaplus/public-sft-qwen9b-v1` es un adaptador LoRA de tipo PEFT publicado por el usuario alfaplus sobre el modelo base `Qwen/Qwen3.5-9B`. Se trata de un ajuste fino supervisado (SFT) realizado con QLoRA sobre un subconjunto de 2.400 ejemplos del dataset público `databricks/databricks-dolly-15k`, con el objetivo de dar al modelo base un comportamiento de instrucciones y conversación en inglés.

El adaptador tiene rango 32, alpha 64 y 86,6 millones de parámetros entrenables, y se entrenó durante 3 épocas (450 pasos de optimizador) en una sola GPU con 23,5 GiB de VRAM. El autor lo describe explícitamente como un experimento de laboratorio y no como un producto: no se ejecutó ninguna evaluación de benchmarks y el entrenamiento se limitó a un único seed y a datos exclusivamente en inglés.

Su relevancia es acotada pero útil como referencia reproducible: documenta de forma muy detallada la procedencia de los datos (hashes SHA-256, filtrado por longitud, semilla de barajado) y la configuración exacta de entrenamiento, lo que lo convierte en un ejemplo didáctico de pipeline QLoRA sobre la arquitectura Qwen3.5. Para uso en producción, sin embargo, carece de validación cuantitativa y de cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B, checkpoint `Qwen3_5ForConditionalGeneration` (multimodal con torre de visión y audio; el adaptador solo cubre el decodificador de texto) |
| Parametros totales | 86.556.672 parámetros entrenables en el adaptador (r=32, alpha=64); el modelo base Qwen3.5-9B tiene 9B parámetros según su denominación |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (max_seq_len); la longitud de contexto nativa del modelo base no se indica en la información disponible |
| Tipos de cuantizacion | El adaptador se distribuye en fp32 (adapter_model.safetensors); el entrenamiento usó cuantización 4-bit NF4 con doble cuantización (bitsandbytes) sobre el base |
| Idiomas soportados | Inglés (único idioma declarado en la model card y en los tags) |
| Licencia | apache-2.0 para los pesos del adaptador; el dataset subyacente es CC-BY-SA-3.0 (no cambia por esta publicación) |
| Formato de pesos | safetensors (adapter_model.safetensors, 346.302.176 bytes, 496 tensores) + adapter_config.json + tokenizer y chat_template en JSON/Jinja |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B` (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), cuyo checkpoint pertenece a la clase `Qwen3_5ForConditionalGeneration`, una arquitectura multimodal con torre de visión, torre de audio y decodificador de texto. El adaptador LoRA se limita al decodificador de texto: los módulos objetivo resueltos con `target_modules=auto` son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, excluyendo explícitamente las torres de visión y audio y las capas MTP.

El entrenamiento empleó QLoRA: el modelo base se cargó en 4-bit NF4 con doble cuantización mediante bitsandbytes y el cálculo se realizó en bf16. La configuración LoRA es r=32, lora_alpha=64, lora_dropout=0,05 y bias=none. Se usó el kernel Liger (`apply_liger_kernel_to_qwen3_5`), atención sdpa, gradient checkpointing y el optimizador `paged_adamw_8bit` con learning rate 1e-4, schedule cosine y warmup_ratio 0,03 (13 pasos). El batch efectivo fue de 16 (4 por dispositivo × grad_accum 4), con 3 épocas y 450 pasos totales, semilla 42. La pérdida se calculó únicamente sobre los tokens de la respuesta del asistente (all_tokens_loss=false).

Los datos provienen de `databricks/databricks-dolly-15k` (15.011 registros, sha256 `2df9083338b4abd6bceb5635764dab5d833b393b55759dffb0959b6fcbf794ec`). Se descartaron 210 ejemplos (1,4%) que superaban 1.024 tokens tras aplicar el chat template de Qwen3.5-9B, se barajó con semilla 42 y se tomaron los primeros 2.400 ejemplos (máximo 1.023 tokens). El entrenamiento se realizó en una sola GPU con 23,5 GiB de VRAM, pico de 11,9 GiB, durante 4.957 segundos (aproximadamente 1,38 horas) a 250,5 tokens/s, con 413.852 tokens por época. La pérdida de entrenamiento bajó de 1,860 en el paso 5 a 0,966 en el paso 450, con una media de 1,284; no hubo conjunto de validación. Las muestras se renderizaron con el chat template de Qwen3.5 incluyendo etiquetas think vacías antes de la respuesta.

## Capacidades

- Generación de texto conversacional en inglés, ajustada mediante SFT sobre instrucciones de Dolly-15k.
- Seguimiento de instrucciones en tareas de respuesta abierta, clasificación, extracción de información, resumen y preguntas cerradas, tal como aparecen en el dataset de entrenamiento.
- Soporte de conversaciones de dos turnos (user/assistant) según el formato de mensajes utilizado en el entrenamiento.
- No se ha declarado ni verificado soporte de tool calling, function calling ni uso como agente multi-paso.
- No se ha declarado ni verificado capacidad de razonamiento extendido (modo thinking): el chat template incluye etiquetas think vacías, pero no se entrenó ni evaluó ese comportamiento.
- Capacidades multimodales del modelo base (visión y audio) no cubiertas por el adaptador, ya que las torres correspondientes quedaron excluidas del entrenamiento.
- Capacidades multilingües no disponibles: solo inglés en los datos de entrenamiento.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el adaptador puede cargarse sobre Qwen3.5-9B con PEFT y usarse para experimentar con respuestas siguiendo instrucciones en dominios cubiertos por Dolly-15k (preguntas abiertas, resumen, extracción), con un coste de almacenamiento de solo 0,4 GB frente a los pesos completos del base.
- Educación y reproducción de pipelines QLoRA: la model card documenta hashes, semilla, configuración y métricas de entrenamiento con suficiente detalle para reproducir el ajuste paso a paso, lo que lo hace útil como material de referencia en cursos o tutoriales de fine-tuning.
- Evaluación comparativa de adaptadores: al ser un adaptador pequeño sobre un base conocido, sirve como línea base para medir el efecto de distintas configuraciones LoRA (rango, alpha, número de pasos) en tareas de instrucción en inglés.
- Generación de respuestas en tareas de clasificación y extracción de información: el dataset Dolly incluye categorías de clasificación y extracción de información, por lo que el adaptador puede emplearse en pruebas de concepto de estas tareas siempre que se validen los resultados manualmente.
- Investigación sobre pérdida enmascarada por rol: el entrenamiento con loss únicamente en tokens del asistente permite estudiar el efecto de esta técnica en la calidad de las respuestas en modelos Qwen3.5, usando este adaptador como punto de partida.
- Integración en entornos de desarrollo con PEFT y transformers: el adaptador se carga con `PeftModel.from_pretrained` sobre el base en bf16, lo que permite incorporarlo a notebooks o scripts de experimentación sin necesidad de infraestructura de servicio dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que solo se realizó entrenamiento y que no se ejecutó ninguna evaluación. El único dato numérico de rendimiento es la pérdida de entrenamiento (1,860 en el paso 5, 0,966 en el paso 450, media 1,284), que no constituye una métrica de evaluación.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade 86,6 millones de parámetros (unos 0,35 GB en fp32). El modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM; en cuantización 4-bit, alrededor de 5-6 GB. Con el adaptador cargado en bf16 sobre el base, el total ronda los 18-19 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base en bf16; GPUs con 8-12 GB pueden servir si se cuantiza el base a 4-bit, aunque no se ha verificado en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con el base en bf16; en GPUs de 8-12 GB solo con cuantización del base, sin datos verificados.
- Opciones de despliegue: PEFT + transformers (método documentado en la model card, usando `AutoModelForImageTextToText` y `PeftModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI. Para usar llama.cpp u Ollama sería necesario fusionar el adaptador con el base y convertir a GGUF, lo que no está documentado.
- Latencia y throughput: no se han publicado datos de inferencia. Durante el entrenamiento se registró un throughput de 250,5 tokens/s en una GPU con 23,5 GiB de VRAM, pero corresponde a entrenamiento, no a inferencia.
- Nota de carga: la model card advierte de que cargar el base con `AutoModelForCausalLM` puede omitir silenciosamente pesos del decodificador de texto, por lo que recomienda usar `AutoModelForImageTextToText` con la revisión exacta del commit indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfaplus/public-sft-qwen9b-v1 | 86,6M entrenables (adaptador LoRA sobre Qwen3.5-9B) | 1.024 tokens en entrenamiento | Sin benchmarks publicados | apache-2.0 (adaptador); dataset CC-BY-SA-3.0 | Hugging Face, 11 descargas, 0 likes |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible en la información | no disponible | apache-2.0 | Hugging Face |
| Adaptadores SFT públicos sobre Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Entrenamiento muy corto: 3 épocas, 450 pasos y 2.400 ejemplos; el autor lo califica de experimento de laboratorio y no de producto.
- Sin evaluación: no se ejecutó ningún benchmark ni se creó un conjunto de validación, por lo que no hay evidencia cuantitativa de mejora frente al base.
- Un único seed (42): no hay estimación de varianza entre ejecuciones.
- Solo inglés: los datos de entrenamiento son exclusivamente en inglés y el modelo no está validado para otros idiomas.
- Contexto de entrenamiento limitado a 1.024 tokens: las respuestas o instrucciones más largas no fueron cubiertas durante el ajuste.
- Riesgo de alucinación: como cualquier modelo de lenguaje ajustado con SFT, puede generar contenido incorrecto; sin evaluación no se puede acotar este riesgo.
- Sesgos: los datos provienen de Dolly-15k, escrito por anotadores humanos, con los sesgos propios de ese corpus; no se documenta ningún análisis de sesgo.
- Licencia del dataset: CC-BY-SA-3.0 exige atribución y compartir igual; el adaptador se publica como apache-2.0, pero el uso de los datos subyacentes sigue sujeto a CC-BY-SA-3.0.
- Carga delicada: usar `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText` puede omitir pesos del decodificador de texto y romper la aplicación del LoRA.
- No incluye pesos fusionados ni checkpoints intermedios: solo el adaptador final del paso 450.
- Capacidades multimodales no cubiertas: las torres de visión y audio del base quedaron fuera del entrenamiento, por lo que el adaptador no aporta nada en esas modalidades.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/alfaplus/public-sft-qwen9b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/databricks/databricks-dolly-15k
