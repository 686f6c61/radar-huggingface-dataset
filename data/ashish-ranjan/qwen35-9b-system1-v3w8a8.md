# Ashish-Ranjan/qwen35-9b-system1-v3w8a8

## Resumen
`Ashish-Ranjan/qwen35-9b-system1-v3w8a8` es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen3.5-9B` orientado a extraccion estructurada de JSON en un solo paso, sin razonamiento intermedio (modo "System-1"). Lo desarrolla el usuario Ashish-Ranjan como parte de una suite open source presentada a la competicion Interfaze System One Extraction Challenge BLR 2026, donde este checkpoint obtuvo una puntuacion final de 77,22 % (puesto 5/6 empatado en la tabla).

El modelo parte del backbone textual `Qwen3_5ForCausalLM` de 8,95 B de parametros, al que se le eliminaron la torre de vision y la cabeza MTP del modelo base (0,63 B de parametros). Sobre esa base se aplico LoRA de alto rango, DPO anclado con rollouts on-policy restringidos por esquema, un model soup en espacio de pesos y, finalmente, cuantizacion dinamica por canal W8A8-FP8 con `compressed-tensors`. El resultado es un checkpoint de 10,24 GB pensado para servirse en `vLLM 0.34+` con `StructuredOutputsParams`, con una latencia media de 9,0 s en una RTX PRO 6000 (un 30,6 % mas rapido que en bfloat16).

Su relevancia reside en que demuestra que un modelo de ~9 B cuantizado a FP8 puede igualar en tareas de extraccion estructurada a modelos frontera mucho mayores y mas lentos, siempre que se fuerce el modo sin cadena de pensamiento mediante plantilla y se entrene con datos sinteticos especificos de esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Qwen3_5ForCausalLM` (texto), con capas Gated DeltaNet y MLP SwiGLU; torre de vision y cabeza MTP eliminadas |
| Parametros totales | 8,95 B (backbone textual tras eliminar 0,63 B de vision/MTP del modelo base de 9,58 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65 536 tokens (segun `max_model_len=65536` en el ejemplo de `vLLM`) |
| Tipos de cuantizacion | W8A8-FP8 dinamico por canal (`float8_e4m3fn` + escalas `bfloat16`); `embed_tokens`, `lm_head`, normas y `conv1d`/`in_proj_a`/`in_proj_b` de Gated DeltaNet se mantienen en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con `compressed-tensors` (repo de 11,0 GB; checkpoint FP8 de 10,24 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `Qwen/Qwen3.5-9B`, un transformer decoder-only de la familia Qwen3.5 que combina atencion clasica con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y MLP SwiGLU. El autor elimino la torre de vision y la cabeza MTP (multi-token prediction) del modelo base, reduciendo el backbone de 9,58 B a 8,95 B de parametros, dado que el uso previsto es exclusivamente textual. Ademas, parcheo la plantilla de chat (`chat_template.jinja`) y `tokenizer_config.json` para que el modelo prefije las etiquetas think vacias por defecto, de modo que `vLLM` no entre en modo de razonamiento cuando no se solicita explicitamente.

El entrenamiento se desarrollo en cinco etapas: (1) eliminacion quirurgica de vision/MTP y bloqueo de la plantilla System-1; (2) LoRA de alto rango (`r=64`, `alpha=128`) sobre todas las proyecciones lineales de atencion, Gated DeltaNet y MLP SwiGLU, con mascara de perdida solo en la completion JSON y `NEFTune` (`alpha=5.0`); (3) DPO anclado a SFT con 9 600 rollouts on-policy generados en `vLLM` bajo `StructuredOutputsParams(json=schema)` sobre 1 200 prompts dificiles de aritmetica multi-fila y correccion de hablante, entrenando con `beta=0.12` y un termino `+0.35 * NLL` sobre 509 pares de errores "casi aciertos"; (4) model soup en espacio de pesos (estilo WiSE-FT) para cancelar la varianza del generador sintetico, con un pase opcional de LoRA para JSON sin espacios (`separators=(",", ":")`) que reduce los tokens de salida un ~15 %; y (5) cuantizacion W8A8-FP8 por canal con kernel `CutlassFP8ScaledMMLinearKernel`, activo tanto a `batch=1` como a alta concurrencia. El dataset sintetico asociado (`Ashish-Ranjan/system1-structured-extraction-synth`) contiene 9 832 registros de SFT, RL, evaluacion y DPO on-policy, sin solapamiento con `interfaze-ai/sob`.

## Capacidades
- Generacion de texto con decodificacion restringida por esquema JSON (`StructuredOutputsParams` en `vLLM`).
- Extraccion de campos estructurados en un solo paso, sin cadena de pensamiento (modo System-1 forzado por plantilla).
- Razonamiento aritmetico multi-fila y correccion de hablante en tareas de extraccion (segun los prompts de entrenamiento descritos).
- Procesamiento de entradas de texto, imagen-OCR y audio-ASR dentro del pipeline de la competicion, aunque el backbone es solo texto y el modelo no incluye torre de vision propia.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible; el modelo esta disenado para extraccion en un unico paso.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Salida JSON compacta (sin espacios) disponible en variantes de la suite (checkpoints `c42` y `compact`).

## Casos de uso
- Extraccion de datos estructurados desde texto libre: el modelo convierte descripciones, correos o transcripciones en JSON conforme a un esquema dado en una sola pasada, gracias al modo System-1 y a la decodificacion restringida por esquema en `vLLM`.
- Digitalizacion de documentos con OCR: en el pipeline de la competicion el modelo alcanzo un 76,8 % en la tarea Image-OCR; se usaria recibiendo el texto OCR y devolviendo campos estructurados (fechas, importes, nombres).
- Procesamiento de transcripciones de audio: con un 38,2 % en Audio-ASR en el leaderboard, es adecuado para pipelines donde la transcripcion previa alimenta un extractor JSON de entidades y correcciones de hablante.
- Enriquecimiento de registros en bases de datos: dado un esquema fijo, el modelo normaliza y completa campos faltantes a partir de notas o descripciones, con salida JSON compacta para reducir tokens y latencia.
- Clasificacion y enrutado de tickets: el esquema JSON puede definir categorias y campos obligatorios, permitiendo usar el modelo como clasificador estructurado en un backend de atencion al cliente.
- Extraccion de entidades en tiempo casi real: con 9,0 s de latencia media E2E en una RTX PRO 6000 y cuantizacion FP8, es viable para lotes moderados o servicios con SLA de decenas de segundos.
- Generacion de datasets sinteticos etiquetados: el modelo puede etiquetar corpus no estructurados segun un esquema, aprovechando que fue entrenado con datos sinteticos de extraccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion final competicion (Interfaze System One Extraction Challenge BLR 2026) | 77,22 % (puesto 5/6 empatado) |
| Overall SOB (leaderboard privado) | 78,01 % |
| Texto | 89,7 % |
| Image-OCR | 76,8 % |
| Audio-ASR | 38,2 % |
| Latencia media E2E (RTX PRO 6000, `vLLM 0.34`) | 9,0 s (-30,6 % frente a bfloat16) |
| Comparacion con `Interfaze-1` (referencia no clasificada) | 77,22 % frente a 77,40 % (diferencia de 0,18 %) con 5x menos latencia (9,0 s frente a 45,2 s) |
| Comparacion con `Claude Opus 5.5` en Audio-ASR | 38,2 % frente a 37,8 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint FP8 ocupa 10,24 GB, por lo que se necesita al menos ~12 GB de VRAM para pesos mas overhead de KV cache; con contexto de 65 536 tokens la KV cache crece de forma significativa y conviene planificar 24 GB o mas.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluacion del autor), B200 (usada para el pase opcional de LoRA), y GPUs con soporte de kernels FP8 (`CutlassFP8ScaledMMLinearKernel`); en GPUs sin FP8 nativo el modelo puede cargarse pero perdera la aceleracion.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (por ejemplo RTX 4090 de 24 GB) siempre que se limite la longitud de contexto; con 65 536 tokens la KV cache puede exceder esos limites.
- Opciones de despliegue: `vLLM 0.34+` (soporte nativo de `compressed-tensors` y `StructuredOutputsParams`); `transformers` con `trust_remote_code=True`; no se mencionan `llama.cpp`, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 9,0 s de latencia media E2E en RTX PRO 6000 con `vLLM 0.34`; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ashish-Ranjan/qwen35-9b-system1-v3w8a8` | 8,95 B (FP8) | 65 536 | 78,01 % (privado), 77,22 % final | Apache 2.0 | Hugging Face |
| `Ashish-Ranjan/qwen35-9b-system1-grandsoup` | 8,95 B (bfloat16) | 65 536 | 78,19 % Overall SOB | Apache 2.0 | Hugging Face |
| `Ashish-Ranjan/qwen35-9b-system1-c42-w8a8` | 8,95 B (FP8) | 65 536 | 76,79 % final, 8,9 s | Apache 2.0 | Hugging Face |
| `Interfaze-1` (referencia no clasificada) | no disponible | no disponible | 77,40 % | no disponible | no disponible |
| `Claude Opus 5.5` (solo Audio-ASR) | no disponible | no disponible | 37,8 % en Audio-ASR | propietaria | API |

## Limitaciones y advertencias
- El modelo esta especializado en extraccion JSON de un solo paso; su rendimiento en generacion libre, razonamiento abierto o conversacion general no esta evaluado y probablemente sea inferior al del modelo base.
- El modo System-1 se fuerza mediante la plantilla de chat; si el usuario modifica la plantilla o activa `enable_thinking`, el comportamiento puede degradarse.
- El rendimiento en Audio-ASR (38,2 %) es bajo en terminos absolutos, aunque supere a la referencia comparada; no es adecuado para extraccion desde audio sin una etapa previa de transcripcion robusta.
- Riesgo de alucinacion en campos JSON cuando el esquema no restringe tipos o valores; la decodificacion restringida por esquema mitiga pero no elimina este riesgo.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue fuera del ingles.
- La cuantizacion W8A8-FP8 depende de kernels FP8; en hardware sin soporte se degrada el rendimiento o la compatibilidad.
- El autor advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-9B` tiene su propia licencia que conviene revisar antes de produccion.
- El checkpoint se publico en diciembre de 2026 y tiene 50 descargas y 0 likes: es un modelo muy reciente y poco validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Dataset asociado: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint `grandsoup` (bfloat16): https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Checkpoint `c42-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Checkpoint `w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Checkpoint `compact-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Checkpoint `fp8` (ablacion block-FP8): https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Checkpoint `extract` (WiSE-FT bfloat16): https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
