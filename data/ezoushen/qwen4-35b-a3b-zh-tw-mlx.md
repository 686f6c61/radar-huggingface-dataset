# ezoushen/Qwen4-35B-A3B-zh-TW-MLX

## Resumen

Qwen4-35B-A3B-zh-TW-MLX es un ajuste fino (LoRA fusionado) del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptado al chino tradicional de Taiwan y empaquetado en formato MLX para su ejecución nativa en Apple Silicon. Lo publica el usuario ezoushen y su objetivo es corregir la deriva hacia el chino simplificado y el vocabulario de China continental que muestra el modelo base cuando se le pide responder en chino tradicional. Según la model card, la proporción de respuestas zh-TW con algún carácter simplificado baja del 60,53% (modelo base) al 2,89% con este ajuste.

El modelo conserva la arquitectura MoE del Qwen4 original (etiqueta qwen4_moe, con atención de tipo Gated DeltaNet e indexer de posición propios de la familia), aunque el build MLX es solo texto: no incluye codificador de visión ni cabeza MTP de decodificación especulativa. Los pesos se distribuyen en siete shards safetensors que suman 31,9 GB (29,7 GiB) en cuantización de 4 bits, lo que lo hace viable en equipos Apple con memoria unificada alta.

Es relevante ahora porque cubre un nicho concreto —inferencia local en Mac de un modelo grande en chino tradicional— y porque documenta con métricas reproducibles tanto las mejoras como los fallos residuales (fuga de simplificado en modo thinking, vocabulario continental, dependencia de un PR no fusionado de mlx-lm). No es un modelo de propósito general para producción multilingüe, sino una herramienta especializada con un alcance de pruebas declarado y acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe; atención Gated DeltaNet e indexer de posición según la model card) |
| Parametros totales | 55.518.000.128 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el nombre del modelo base, no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (única cuantización publicada en MLX); existe build GGUF del mismo autor |
| Idiomas soportados | zh (chino tradicional de Taiwan), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (7 shards, 31,9 GB), librería mlx |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen4-35B-A3B-4bit-text` (revisión a273992c), un build MLX de 4 bits del Qwen4-35B-A3B oficial, y le aplica un adaptador LoRA (mencionado como LPFchan en las notas de versión) orientado a chino tradicional de Taiwan. La model card cita componentes arquitectónicos del Qwen4 subyacente: atención Gated DeltaNet, un indexer de posición y contadores de padding, detalles que el parche `mlx-lm-batched-cache.patch` debe tener en cuenta para la decodificación por lotes. El build MLX no incluye cabeza MTP (decodificación especulativa) ni codificador de visión.

Los datos de ajuste citados en las etiquetas son yentinglin/twllm-data, twinkle-ai/tw-reasoning-instruct-50k, erhwenkuo/dolly-15k-chinese-zhtw, twinkle-ai/tw-function-call-reasoning-10k, HuggingFaceH4/ultrachat_200k y openai/gsm8k. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La model card tampoco detalla hiperparámetros del LoRA (rango, alpha, capas objetivo) ni la estrategia de fusión. Un detalle técnico relevante: la versión del 9 de diciembre de 2026 reutiliza el `output.weight` del GGUF previo de Unsloth (revisión 85a51187) como `lm_head`, byte a byte idéntico al de la revisión posterior 252c8a4e, de modo que los pesos publicados no cambian respecto a la release anterior.

## Capacidades

- Generación de texto conversacional en chino tradicional de Taiwan e inglés.
- Razonamiento configurable mediante `chat_template_kwargs`: `enable_thinking: false` para chat y herramientas rutinarias, o `reasoning_effort: "low"` cuando conviene más razonamiento (el valor por defecto de Qwen4 es `"high"`).
- Tool calling y function calling: supera una prueba de agente con 111 herramientas en ambas configuraciones de pensamiento (una ejecución por preset).
- Razonamiento multi-paso en modo thinking bajo, con fugas residuales de caracteres simplificados documentadas (2 turnos de agente con texto final en simplificado).
- Fidelidad al chino tradicional: 2,89% de respuestas con algún carácter simplificado con thinking desactivado, frente al 60,53% del modelo base.
- Respuestas en inglés sin caracteres CJK en el 99% de los casos (99/100).
- No incluye visión, audio ni cabeza MTP de decodificación especulativa.

## Casos de uso

- Asistentes conversacionales en chino tradicional para usuarios de Taiwan: con thinking desactivado y la configuración de muestreo recomendada (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 0), el modelo mantiene registro tradicional en conversaciones multi-turno, con una tasa de fuga de simplificado del 2,89% que conviene filtrar o revisar en producción.
- Agentes con tool calling en local sobre Mac: la prueba de 111 herramientas con `max_tokens: 8192` demuestra que puede encadenar llamadas a funciones; útil para automatizaciones personales o internas donde no se quiere enviar datos a la nube.
- Generación de contenido editorial en zh-TW: redacción de borradores, resúmenes y respuestas de soporte en traditional Chinese, con la advertencia de que el 12,89% de las respuestas usan terminología continental (用戶, 性價比, 反饋) y requiere una capa de normalización léxica.
- Prototipado de aplicaciones LLM en Apple Silicon: el servidor `mlx_lm.server` expone una API compatible con `/v1/chat/completions`, lo que permite integrar el modelo en clientes OpenAI-compatible sin infraestructura GPU dedicada.
- Traducción y adaptación de contenido de chino simplificado a tradicional: el modelo conserva el simplificado en el 98,99% de las entradas nativas en simplificado y en el 83,67% de las peticiones en simplificado con fraseo de Taiwan, por lo que sirve para tareas de normalización controlada, no para conversión automática fiable.
- Evaluación comparativa de ajustes zh-TW: al publicar métricas frente al modelo base (caracteres simplificados por 10.000 caracteres CJK: 279,52 frente a 0,83), es útil como referencia para investigadores que trabajen en adaptación dialectal del chino.
- Despliegue de un modelo de 55.500 millones de parámetros en un solo equipo: la cuantización de 4 bits en 31,9 GB permite ejecutarlo en Mac con memoria unificada suficiente, sin clústeres GPU.

## Benchmarks y rendimiento

Resultados medidos contra el modelo base `mlx-community/Qwen4-35B-A3B-4bit-text` (a273992c) sobre `mlx_lm.server` parcheado:

| Prueba | Modelo base MLX | Este modelo |
|---|---:|---:|
| Respuestas zh-TW con algún carácter simplificado (thinking off, 380) | 60,53% (230/380) | 2,89% (11/380) |
| Caracteres simplificados por 10.000 caracteres CJK (thinking off) | 279,52 | 0,83 |
| Respuestas con término continental (用戶, 性價比, 反饋…) | 18,68% (71/380) | 12,89% (49/380) |
| Entradas nativas en simplificado que permanecen en simplificado | 100,00% (98/98) | 98,99% (98/99) |
| Entradas en simplificado con fraseo de Taiwan que permanecen en simplificado | 97,96% (96/98) | 83,67% (82/98) |
| Respuestas en inglés sin caracteres CJK (100) | 98,00% (98/100) | 99% (99/100) |
| Prueba de agente con 111 herramientas | no disponible | superada en ambas configuraciones (una ejecución por preset) |

La model card indica explícitamente que no se midieron en este build MLX los benchmarks generales (TMMLU+, GPQA Diamond, BBH, MMLU-Pro), la fuga de simplificado en thinking-low aislado (160 prompts), la fuga con system prompt corto (120 prompts), la divergencia KL ni el throughput. No se han publicado resultados de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 31,9 GB de pesos en 4 bits, más overhead de caché KV y del runtime; se recomienda al menos 48 GB de memoria unificada para margen operativo (estimación, no dato de la model card).
- GPU: exclusivamente Apple Silicon (MLX); no hay soporte CUDA en este build. Para GPU NVIDIA habría que usar el build GGUF del mismo autor o el modelo base.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en Mac con memoria unificada alta (familias M-series con 48 GB o más, estimación).
- Despliegue: `mlx_lm.server` con `mlx==0.32.5`, el PR no fusionado ml-explore/mlx-lm#2140 en el commit 7b35ab57159442082a64f0a8282ea61b4940cd17 y el parche `mlx-lm-batched-cache.patch` para servicio con múltiples peticiones. Alternativa: build GGUF del mismo autor.
- Latencia y throughput: no medidos en este build según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zh-TW-MLX (este) | 55.518 M totales (3B activos según nombre) | no disponible | Chino tradicional de Taiwan, MLX 4 bits | cc-by-sa-4.0 | Hugging Face, 92 descargas |
| mlx-community/Qwen4-35B-A3B-4bit-text (base) | 55.518 M totales | no disponible | Modelo general, MLX 4 bits | según Qwen4 (no disponible) | Hugging Face |
| ezoushen/Qwen4-35B-A3B-zh-TW-GGUF | no disponible | no disponible | Mismo ajuste zh-TW, formato GGUF | cc-by-sa-4.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 55.518 M totales | no disponible | Modelo general, pesos completos | según Qwen4 (no disponible) | Hugging Face |

Los datos de rendimiento comparado se limitan a las métricas de fidelidad al chino tradicional de la tabla de benchmarks; no hay datos públicos en la información disponible sobre MMLU, HumanEval u otras pruebas generales para ninguno de los modelos de la comparativa.

## Limitaciones y advertencias

- Sesgo léxico continental: el 12,89% de las respuestas en zh-TW usan términos de China continental (用戶, 性價比, 反饋), lo que exige postprocesado o un glosario en producción.
- Fuga de simplificado en modo thinking: dos turnos de agente con thinking-low devolvieron texto final con caracteres simplificados; ninguno apareció en los 49 finales de texto con thinking desactivado.
- Conversión limitada de simplificado a tradicional: el 83,67% de las entradas en simplificado con fraseo de Taiwan permanecen en simplificado, frente al 98,99% de las nativas; no es una herramienta fiable de conversión.
- Dependencia de runtime frágil: requiere `mlx==0.32.5`, un PR no fusionado (ml-explore/mlx-lm#2140) y un parche para decodificación por lotes; cualquier actualización de mlx-lm puede romper el despliegue.
- Solo texto y una única cuantización: sin codificador de visión ni cabeza MTP; no hay variantes de 8 bits o bf16 en MLX.
- Alcance de pruebas estrecho: no se midieron benchmarks generales, divergencia KL ni throughput en este build; las métricas de agente son de una sola ejecución por preset.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede inventar hechos, y la model card no documenta evaluaciones de veracidad.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obligación de compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos propietarios y verificar la licencia del modelo base Qwen4, no indicada en la información disponible.
- Idiomas: solo zh y en; no hay soporte declarado de castellano ni de otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-MLX
- Build GGUF del mismo autor: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-GGUF
- Colección Qwen 4 35B A3B: https://huggingface.co/collections/ezoushen/qwen-4-35b-a3b-6b16ef9b43ea7054356b07a8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base MLX intermedia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- GGUF de Unsloth con cabeza MTP: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/MTP
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Parche de caché por lotes: https://huggingface.co/ezoushen/Qwen4-35B-A3B-zh-TW-MLX/resolve/main/mlx-lm-batched-cache.patch
- Paper citado en las etiquetas: arxiv:2406.18518
