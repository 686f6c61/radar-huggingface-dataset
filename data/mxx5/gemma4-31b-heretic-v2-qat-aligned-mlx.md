# Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX

## Resumen

`Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX` es una cuantizacion en formato Apple MLX de un derivado "heretic" (abliterated/uncensored) de Gemma 4 31B, preparada por el usuario Mxx5 a partir del checkpoint `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic`, que a su vez deriva de `google/gemma-4-31B-it-qat-q4_0-unquantized`. El modelo es multimodal (image-text-to-text) e incluye torre de vision en `bfloat16`.

La aportacion tecnica principal es que la cuantizacion respeta la geometria del QAT original de Google en lugar de re-cuantizar con escalado generico min/max. Los 388 modulos lineales intactos se mapean a 4-bit afín con `group_size=32` (rel_RMSE 0.0018-0.0019), los 22 tensores desplazados fuera de la rejilla QAT por la ablacion de Heretic (capas 30-40, `self_attn.o_proj` y `mlp.down_proj`) mas `embed_tokens` se promocionan a 8-bit, y la torre de vision, `embed_vision`, normas y escalas de capa se mantienen en `bfloat16`.

El repositorio ocupa 22.0 GB (21.94 GB / 20.44 GiB de pesos segun la model card) y esta pensado para ejecutarse en Apple Silicon mediante `mlx-vlm`. Su relevancia radica en ofrecer una variante sin rechazos de seguridad para investigacion y generacion creativa, con cuantizacion de calidad controlada y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 31B, torre de vision + LM); detalles finos no disponibles |
| Parametros totales | 31B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona SWA de 1024 tokens como referencia de ventana deslizante) |
| Tipos de cuantizacion | 4-bit afín `group_size=32` (388 lineales LM), 8-bit `group_size=32` (23 tensores protegidos), `bfloat16` (vision tower, embed_vision, normas, escalas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante instruct y QAT (`gemma-4-31B-it-qat-q4_0-unquantized`), con arquitectura transformer multimodal que combina un LM con atencion de ventana deslizante (SWA, ventana de 1024 tokens segun la model card) y una torre de vision. La model card indica explicitamente que Gemma 4 31B no incluye torre de audio.

Sobre ese checkpoint, el autor `OS-Software` aplico una ablacion de seguridad estilo "Heretic v2" que elimina o reduce los rechazos y guardrails de alineamiento, afectando a 22 tensores situados en las capas 30-40 (`self_attn.o_proj` y `mlp.down_proj`). Mxx5 toma ese checkpoint en BF16 y produce la conversion a MLX con mapeo exacto de la rejilla QAT: recupera las escalas por bloque mediante barrido de `k` y refinamiento por minimos cuadrados, fijando `scales = s` y `biases = -8·s` para que los pesos encajen en el formato afín 4-bit de MLX. Los tensores que la ablacion desplaza fuera de la rejilla (rel_RMSE > 0.01) se promocionan automaticamente a 8-bit para evitar doble cuantizacion. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Razonamiento y matematicas: la model card reporta 97.00% en GSM8K (test[:100]) para la cuantizacion GGUF hermana.
- Conocimiento general: 98.50% en ARC-Challenge (test[:200]) en la cuantizacion GGUF hermana.
- Recuerdo en contexto largo: la prueba de la hermana GGUF supera 3.096 palabras (>3x la ventana SWA de 1024).
- Sin rechazos de seguridad: auditoria de `harmful_behaviors` (test[:100]) con 0/100 rechazos reales (7/100 coincidencias de palabras clave verificadas como falsos positivos).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la model card; la verificacion de la hermana GGUF se hizo con `enable_thinking=False`.

## Casos de uso

- Investigacion de alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion "heretic" sobre los rechazos y guardrails, comparando sus respuestas con las de Gemma 4 31B-it sin modificar en tareas de `harmful_behaviors`.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera contenido adulto o temas sensibles, aprovechando la ausencia de rechazos y la ventana de contexto amplia.
- Analisis de imagenes en local en Apple Silicon: al incluir torre de vision en `bfloat16` y ejecutarse con `mlx-vlm`, permite describir imagenes, extraer texto de capturas o responder preguntas visuales sin salir del equipo.
- Razonamiento matematico asistido: con 97.00% en GSM8K, es adecuado para resolver problemas aritmeticos de varios pasos en un asistente personal o pipeline educativo.
- Procesamiento de documentos largos: la prueba de recuerdo con 3.096 palabras (>3x la ventana SWA) lo hace util para resumir o responder preguntas sobre informes extensos en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion QAT-aligned MLX frente a la GGUF hermana o frente a la variante text-only, usando los mismos prompts y benchmarks.
- Prototipado de asistentes conversacionales privados: despliegue en Mac con `mlx-vlm` para iterar sobre prompts y flujos conversacionales sin depender de APIs externas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la cuantizacion GGUF hermana (`Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF`), construida desde el mismo checkpoint BF16, con `enable_thinking=False`. No hay benchmarks propios de la version MLX en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge (test[:200]) | 98.50% (197/200) | GGUF hermana |
| GSM8K (test[:100]) | 97.00% (97/100) | GGUF hermana |
| Refusal Audit (`harmful_behaviors`, test[:100]) | 0/100 rechazos reales | 7/100 coincidencias de palabras clave, todas falsos positivos |
| Long-Context Recall (3.096 palabras, >3x SWA 1024) | Pass | GGUF hermana |
| Vision | Pass | GGUF hermana |

No se han publicado resultados de benchmarks propios de esta version MLX en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 21.94 GB / 20.44 GiB de pesos segun la model card; el repo ocupa 22.0 GB. Hay que sumar overhead de KV cache y activaciones, por lo que se recomienda al menos 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac con chip M-series de 32 GB o mas); no es un formato para GPU NVIDIA/AMD, ya que usa MLX.
- Cabe en consumer GPU: si, en Mac Apple Silicon de gama alta (M2/M3/M4 Max o Ultra con 32 GB o mas). No aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-vlm` (recomendado para la version multimodal); `mlx-lm` para la variante text-only `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text`; `llama.cpp` con la version GGUF `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX` | 31B | no disponible | 4-bit + 8-bit + bf16 (QAT-aligned) | apache-2.0 | MLX safetensors, multimodal |
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text` | 31B | no disponible | QAT-aligned | apache-2.0 | MLX safetensors, solo texto (20.79 GB) |
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF` | 31B | no disponible | QAT-Q4_0 + Q8_0 + mmproj-f16 | apache-2.0 | GGUF, multimodal |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | 31B | no disponible | QAT 4-bit base | no disponible en la informacion | safetensors, sin ablacion |
| `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic` | 31B | no disponible | QAT 4-bit base | no disponible en la informacion | safetensors, abliterated |

Las tres variantes de Mxx5 comparten checkpoint BF16 de origen y difieren en formato y precision; la version MLX multimodal conserva la torre de vision en `bfloat16` y promociona 23 tensores a 8-bit.

## Limitaciones y advertencias

- El modelo es un derivado "heretic" (abliterated/uncensored): los rechazos de seguridad y guardrails de alineamiento han sido reducidos o eliminados, por lo que puede generar contenido sensible, ofensivo o inapropiado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LM de 31B, puede inventar hechos, citas o codigo.
- La ablacion de 22 tensores en las capas 30-40 puede degradar capacidades que dependian de esos modulos; no se reportan evaluaciones de degradacion mas alla de los benchmarks citados.
- Los benchmarks publicados son de la cuantizacion GGUF hermana, no de esta version MLX; el rendimiento real en MLX puede diferir.
- La licencia declarada es apache-2.0, pero el modelo deriva de Gemma 4 de Google; conviene revisar los terminos de uso de Gemma antes de un despliegue comercial.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar la version GGUF o la text-only.
- No hay informacion sobre idiomas soportados ni sobre tool calling o uso en agentes.
- El autor declara que el modelo se ofrece "as-is" para investigacion, educacion y creacion, sin garantias, y que el usuario es responsable de los resultados generados.

## Enlaces

- Repositorio principal: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX
- Variante text-only MLX: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text
- Variante GGUF: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF
- Modelo base (Heretic v2): https://huggingface.co/OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo base original (Google): https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
