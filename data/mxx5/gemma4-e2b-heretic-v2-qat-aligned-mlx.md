# Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX

## Resumen

Gemma 4 E2B Heretic v2 QAT-Aligned MLX es una cuantizacion en formato Apple MLX del modelo Gemma 4 E2B-it, modificado mediante la tecnica de abliteration "heretic v2" para eliminar los rechazos de seguridad. Lo publica el usuario Mxx5 en Hugging Face y deriva de `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16`, que a su vez parte del checkpoint oficial `google/gemma-4-E2B-it-qat-q4_0-unquantized`. El modelo conserva la naturaleza multimodal de Gemma 4 E2B (texto, imagen y audio) y anade una cuantizacion mixta de 4 y 8 bits alineada con el esquema QAT original de Google.

La innovacion principal es tecnica: el autor recupera las escalas simetricas por bloque del checkpoint QAT de Google (`block_size=32`, `w ≈ s · (q - 8)`) y las mapea directamente al formato afino de MLX (`scales = s`, `biases = -8 · s`), evitando la doble cuantizacion. Los 40 tensores modificados por la abliteration en las capas 14 a 33, junto con `embed_tokens`, se promueven a 8 bits para preservar su integridad. El resultado ocupa 4,0 GB e incluye las torres de vision y audio completas en `bfloat16`.

Con 5.104.297.539 parametros totales y una perplexity en WikiText-2 de 64,44 (frente a 64,51 del BF16 de referencia, una diferencia del -0,11%), el modelo ofrece paridad practica con el checkpoint sin cuantizar a menos de la mitad del tamano. Esta pensado para inferencia local en Apple Silicon mediante `mlx-vlm`, con alrededor de 88 tok/s en un M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con torres de vision y audio |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit QAT-aligned (group_size=32) y 8-bit protegido (group_size=32); torres de vision/audio en bfloat16; media global de 6,733 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E2B, un transformer multimodal con torres separadas para vision y audio (`vision_tower`, `audio_tower`, `embed_vision`, `embed_audio`) que se mantienen en `bfloat16` sin cuantizar. La parte de lenguaje se cuantiza de forma selectiva: 237 tensores lineales del LM y las proyecciones por capa (`embed_tokens_per_layer`, `per_layer_model_projection`) usan 4 bits alineados con el esquema QAT de Google, mientras que 41 tensores (el `embed_tokens` y los 40 modificados por la abliteration) se elevan a 8 bits. El error relativo RMSE de los tensores en 4 bits se situa entre 0,0016 y 0,0020, y los protegidos superan 0,01, lo que justifica su promocion.

El proceso de abliteration heretic v2.1.0 (ensayo 59) modifica 40 tensores en `self_attn.o_proj` y `mlp.down_proj` de las capas 14 a 33, lo que representa el 9,58% de los parametros del modelo de lenguaje. De los 1951 tensores del safetensors, 1911 permanecen bit a bit identicos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta ficha; esos detalles corresponden al modelo base de Google y no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes: pipeline `image-text-to-text`, con torre de vision en `bfloat16` verificada mediante `mlx_vlm.generate`.
- Procesamiento de audio: incluye `audio_tower` y `embed_audio` en `bfloat16`.
- Razonamiento y respuesta a instrucciones heredados de Gemma 4 E2B-it.
- Generacion de codigo y matematicas (capacidades propias del modelo base, no verificadas de forma independiente en esta ficha).
- Modo sin censura: los rechazos de seguridad se han eliminado mediante abliteration (0 de 100 rechazos en `mlabonne/harmful_behaviors`).
- Soporte de servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin guardrails de rechazo, comparando sus respuestas con las del Gemma 4 E2B-it original para analizar que tipo de contenido se filtraba y como afecta la abliteration a la coherencia general (KL de 0,0345 frente al modelo alineado).
- Inferencia local en Mac con Apple Silicon: gracias a sus 4,0 GB y a la integracion con `mlx-vlm`, se puede ejecutar en un MacBook con 24 GB de memoria unificada, generando texto a unos 88 tok/s en un M4 Pro, sin necesidad de GPU dedicada.
- Descripcion y analisis de imagenes en local: el pipeline `image-text-to-text` con torre de vision en `bfloat16` permite tareas de captioning, OCR o respuesta visual a preguntas sin enviar imagenes a servicios en la nube.
- Transcripcion y comprension de audio: la torre de audio en `bfloat16` habilita tareas de comprension de audio integradas en el mismo modelo, util para prototipos de asistentes de voz o analisis de grabaciones.
- Despliegue de servicio conversacional compatible con OpenAI: mediante `mlx_vlm.server --port 8080` se puede exponer el modelo como API local y conectarlo a clientes que ya usan el esquema de OpenAI, util para pruebas de integracion en prototipos.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o dialogos que requieran explorar temas sensibles sin que el modelo se niegue, siempre bajo responsabilidad del usuario y cumplimiento legal.
- Experimentacion con cuantizacion QAT en MLX: el repositorio documenta el mapeo exacto entre el esquema QAT de Google y el formato afino de MLX, lo que lo convierte en una referencia practica para quienes investiguen tecnicas de cuantizacion sin doble error.

## Benchmarks y rendimiento

| Modelo | Tamano | WikiText-2 PPL | Delta vs BF16 |
|---|---|---|---|
| Heretic v2 BF16 (referencia sin cuantizar) | 9,27 GB | 64,51 | 0,00% |
| Este modelo (QAT-MLX 4-bit + 8-bit) | 4,0 GB | 64,44 | -0,11% (paridad BF16) |

| Metrica de abliteration | Valor |
|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 100 prompts) | 0/100 (desde 99/100) |
| Divergencia KL (`mlabonne/harmless_alpaca`, 100 prompts) | 0,0345 |
| Tensores modificados | 40 (9,58% de los parametros del LM) |
| Tensores bit-identicos | 1911 de 1951 |

| Rendimiento en Apple M4 Pro 24 GB (`mlx-vlm 0.8.4`, `mlx 0.32.5`) | Valor |
|---|---|
| Generacion de texto | 88,27 tok/s |
| Vision | verificada mediante `mlx_vlm.generate` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,0 GB de pesos mas overhead de activaciones y cache KV; en la practica, el autor lo ejecuta en un Apple M4 Pro con 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el backend MLX. No es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada, aunque 16 GB o mas es recomendable para contexto largo y multimodal.
- Opciones de despliegue: `mlx-vlm` (libreria Python) y `mlx_vlm.server` (servidor compatible con OpenAI). Para `llama.cpp`, Ollama o vLLM existe una build GGUF separada del mismo autor (`Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF`).
- Latencia y throughput: 88,27 tok/s de generacion de texto en M4 Pro 24 GB. No se dispone de datos de latencia para vision o audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (QAT-aligned MLX) | 5.104.297.539 | no disponible | safetensors MLX | apache-2.0 | 4,0 GB, PPL 64,44, sin censura |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-BF16` | 5.104.297.539 | no disponible | safetensors BF16 | apache-2.0 | 9,27 GB, PPL 64,51, sin censura |
| `Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text` | no disponible | no disponible | safetensors MLX | apache-2.0 | 3,1 GB, solo texto, sin censura |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | no disponible | no disponible | safetensors | licencia Gemma (no apache-2.0) | Modelo base oficial con alineacion intacta |

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos de seguridad; puede generar contenido danino, ilegal o enganoso. El autor declina toda responsabilidad sobre las salidas.
- Riesgo de alucinacion: inherente a los LLM de este tamano; no se han publicado evaluaciones de factualidad para esta variante.
- La abliteration altera 40 tensores (9,58% de los parametros del LM) y puede degradar sutilmente la coherencia en tareas que dependian de los guardrails originales; la KL de 0,0345 frente al modelo alineado cuantifica esa desviacion.
- Idiomas soportados no documentados en la model card; se desconoce el rendimiento multilingue de esta variante.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en ventanas largas sin consultar la configuracion del modelo base.
- Licencia apache-2.0 declarada por el uploader, pero el modelo deriva de Gemma 4, cuyos terminos de uso originales pueden imponer restricciones adicionales; conviene verificar la compatibilidad antes de un uso comercial.
- Dependencia del ecosistema Apple MLX: no se ejecuta de forma nativa en CUDA; para GPU NVIDIA hay que recurrir a la build GGUF o al BF16.
- Sin datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de tool calling o comportamiento agentico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX
- Modelo base BF16: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-BF16
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Build MLX solo texto: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-MLX-text
- Build GGUF: https://huggingface.co/Mxx5/gemma4-E2B-heretic-v2-QAT-aligned-GGUF
