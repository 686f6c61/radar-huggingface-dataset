# Ashish-Ranjan/qwen35-9b-system1-c42-w8a8

## Resumen

`qwen35-9b-system1-c42-w8a8` es un ajuste fino del modelo base `Qwen/Qwen3.5-9B` desarrollado por el usuario Ashish-Ranjan, orientado a la extracción estructurada de datos en formato JSON en una sola pasada y sin razonamiento intermedio (modo "system-1"). El modelo parte del backbone textual `Qwen3_5ForCausalLM` de 8,95B de parámetros, al que se le han eliminado la torre de visión y la cabeza MTP del modelo original (0,63B de parámetros descartados), y se ha especializado mediante LoRA de alto rango, DPO anclado con restricciones de esquema y un "model soup" en espacio de pesos.

La relevancia de esta variante concreta radica en su receta de cuantización y compresión de salida: combina un LoRA de JSON minificado sin espacios (42% del peso) con el modelo "GrandSoup" (58%), cuantizado a `W8A8-FP8` por canal dinámico con `compressed-tensors`, lo que reduce el tamaño del checkpoint a unos 10,24 GB y acelera la inferencia en vLLM 0.34+. El autor reporta una mejora del 31,1% en latencia frente a `bfloat16` (8,9 s de media end-to-end) y una reducción del 14,7% en tokens de salida gracias al JSON minificado.

El modelo está pensado para pipelines de extracción de información con esquemas estrictos, donde la latencia y el cumplimiento del formato son críticos, y se distribuye bajo licencia Apache 2.0 con el dataset sintético de entrenamiento también publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` (text-only, con capas Gated DeltaNet y MLP SwiGLU); sin torre de visión ni cabeza MTP |
| Parametros totales | 8,95B (backbone textual tras eliminar 0,63B de visión/MTP del modelo base de 9,58B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM con `max_model_len=65536`) |
| Tipos de cuantizacion | `W8A8-FP8` por canal dinámico (`float8_e4m3fn` + escalas `bfloat16`); `embed_tokens`, `lm_head`, normas y `conv1d`/`in_proj_a`/`in_proj_b` de Gated DeltaNet en `bfloat16` |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda los del modelo base Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con `compressed-tensors` (repo de 11,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3.5-9B`, un transformer causal con capas de atención clásicas (12 proyecciones `q, k, v, o`) combinadas con capas Gated DeltaNet (proyecciones `in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj`) y MLP SwiGLU (`gate, up, down`). El autor eliminó quirúrgicamente la torre de visión y la cabeza MTP (0,63B de parámetros) para dejar un backbone puramente textual de 8,95B, y parcheó `chat_template.jinja` y `tokenizer_config.json` para prefijar las etiquetas think vacías por defecto, forzando modo system-1 sin cadena de razonamiento cuando `enable_thinking` no se especifica.

El entrenamiento se organiza en cinco etapas: (1) eliminación de parámetros no textuales y bloqueo de plantilla system-1; (2) LoRA SFT de rango 64 (alpha 128) sobre todas las proyecciones lineales de atención, Gated DeltaNet y MLP, con enmascaramiento de pérdida solo en la completion JSON y `NEFTune` (alpha 5,0); (3) DPO anclado a SFT con restricciones de esquema (`beta=0,12`, `+0,35 * NLL`) sobre 509 pares de errores "near-miss" muestreados on-policy con vLLM bajo `StructuredOutputsParams(json=schema)` a partir de 9.600 rollouts sobre 1.200 prompts difíciles de aritmética multi-fila y corrección de hablante; (4) "model soup" en espacio de pesos lineales (WiSE-FT) para cancelar la varianza del generador sintético, con un pase opcional de LoRA de JSON sin espacios (`separators=(",", ":")`) ejecutado en 4× B200; y (5) cuantización `W8A8-FP8` por canal dinámico, activando `CutlassFP8ScaledMMLinearKernel` tanto a batch 1 como a alta concurrencia. El dataset de entrenamiento, `Ashish-Ranjan/system1-structured-extraction-synth`, contiene 9.832 registros sintéticos de SFT, RL, evaluación y DPO on-policy, con un 0% de solapamiento con `interfaze-ai/sob`.

## Capacidades

- Generación de texto y extracción estructurada de información en JSON conforme a un esquema proporcionado por el usuario.
- Decodificación restringida por esquema mediante `StructuredOutputsParams(json=schema)` en vLLM, con salida garantizada válida frente al esquema.
- Modo system-1 forzado por plantilla: elimina la cadena de razonamiento intermedia para reducir latencia en tareas de extracción.
- Salida JSON minificada (sin espacios) para reducir el número de tokens generados.
- Fine-tuning orientado a tareas de aritmética multi-fila y corrección de hablante (según los prompts de entrenamiento DPO descritos).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles por diseño (el modelo está optimizado para una sola pasada sin razonamiento).
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades de visión y audio: no disponibles; el modelo es text-only tras eliminar la torre de visión.

## Casos de uso

- Extracción de entidades y relaciones desde documentos no estructurados: el modelo recibe texto libre junto con un esquema JSON y devuelve un objeto válido en una sola pasada, aprovechando el modo system-1 para minimizar la latencia en pipelines de ingesta masiva.
- Normalización de registros tabulares o formularios: con prompts de aritmética multi-fila (parte del entrenamiento DPO), el modelo puede consolidar filas, corregir totales y devolver el resultado en JSON minificado, reduciendo el número de tokens de salida un 14,7% frente a la variante con espacios.
- Extracción de atributos de conversaciones (speaker correction): el ajuste incluye corrección de hablante, por lo que es adecuado para transcribir diálogos y asignar cada intervención a su emisor en un esquema estructurado.
- Servicio de extracción con SLA de latencia ajustada: el checkpoint `W8A8-FP8` con kernel Cutlass FP8 reporta 8,9 s de latencia media end-to-end en el leaderboard privado, lo que lo hace apto para APIs síncronas con presupuesto de tiempo estricto.
- Enriquecimiento de catálogos y bases de datos: integrar el modelo en un pipeline batch con vLLM a alta concurrencia (el kernel FP8 se activa también a alta concurrencia) para poblar campos estructurados a partir de descripciones de producto o texto libre.
- Generación de datos sintéticos etiquetados: el modelo puede usarse como extractor de referencia para anotar corpus con esquemas fijos, aprovechando la decodificación restringida para garantizar consistencia del formato.
- Evaluación y benchmarking de pipelines de structured output: al estar publicado el dataset sintético y varias variantes del mismo autor (GrandSoup, W8A8 directo, compact 70/30, block-FP8), sirve como baseline reproducible para comparar recetas de cuantización en tareas de extracción JSON.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Leaderboard privado SOB (Overall) | 77,52% (Text: 89,1%, Image: 76,1%, Audio: 38,4%) |
| Leaderboard privado SOB (Final Score) | 76,79% |
| Latencia media end-to-end (leaderboard privado) | 8,9 s (-31,1% frente a `bfloat16`) |
| Practice-130 (vLLM 0.34.0, 420 prompts) | 81,79% |
| Blind-OOD-90 (vLLM 0.34.0, 420 prompts) | 86,79% |
| Unseen-200 (vLLM 0.34.0, 420 prompts) | 87,00% |
| Reducción de tokens de salida (JSON minificado) | -14,7% |

Los resultados corresponden a las métricas reportadas por el autor en la model card; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint `W8A8-FP8` ocupa 10,24 GB en disco (repo de 11,0 GB en total), por lo que la inferencia en FP8 requiere del orden de 11-13 GB de VRAM considerando pesos, escalas y overhead de runtime; la variante `bfloat16` del mismo backbone (GrandSoup) requiere aproximadamente el doble (en torno a 18-20 GB).
- GPU recomendadas: el kernel `CutlassFP8ScaledMMLinearKernel` está orientado a arquitecturas Blackwell (el entrenamiento se realizó en 4× B200); para FP8 en producción se recomienda H100/H200 o B200. En GPUs sin soporte nativo FP8 el modelo puede ejecutarse en `bfloat16` o mediante kernels de emulación, con menor rendimiento.
- Cabe en GPU consumer: la variante FP8 (≈10-13 GB) puede caber en GPUs consumer de 16 GB o más (por ejemplo RTX 4080/4090 de 16-24 GB), siempre que el runtime soporte `compressed-tensors` FP8; en GPUs de 12 GB o menos no es viable sin cuantización adicional a 4 bits, que no está publicada para esta variante.
- Opciones de despliegue: vLLM 0.34+ (soporte nativo de `compressed-tensors` y `StructuredOutputsParams`), con `trust_remote_code=True`; también es compatible con `transformers`. No se mencionan soportes para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: 8,9 s de latencia media end-to-end reportada en el leaderboard privado; no se proporcionan cifras de throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen35-9b-system1-c42-w8a8` (este) | 8,95B | 65.536 | 76,79% Final Score, 8,9 s | Apache 2.0 | Hugging Face |
| `qwen35-9b-system1-v3w8a8` | 8,95B | 65.536 | 77,22% Final Score, 9,0 s | Apache 2.0 | Hugging Face |
| `qwen35-9b-system1-grandsoup` | 8,95B | 65.536 | 78,19% Overall SOB (bfloat16) | Apache 2.0 | Hugging Face |
| `qwen35-9b-system1-compact-w8a8` | 8,95B | 65.536 | No disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (base) | 9,58B | No disponible | No disponible | No disponible en la información | Hugging Face |

Las alternativas más directas son las otras variantes del mismo autor dentro de la suite System-1, que comparten backbone y difieren en la receta de fusión y cuantización: `grandsoup` ofrece la mayor puntuación (78,19% Overall SOB) pero en `bfloat16` y sin la reducción de tokens del JSON minificado; `v3w8a8` obtiene una puntuación ligeramente superior (77,22% frente a 76,79%) a costa de 0,1 s más de latencia; `compact-w8a8` aplica una receta más agresiva (70/30) sin métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación en campos no presentes en el texto de entrada: aunque la decodificación restringida garantiza validez sintáctica frente al esquema, no garantiza veracidad semántica de los valores extraídos.
- El modo system-1 elimina la cadena de razonamiento, lo que puede degradar tareas que requieren inferencia compleja (aritmética multi-paso, razonamiento lógico) fuera del dominio de extracción para el que fue ajustado.
- El rendimiento en modalidades de imagen y audio del leaderboard (76,1% y 38,4% respectivamente) es notablemente inferior al textual (89,1%); además, el modelo es text-only tras eliminar la torre de visión, por lo que esas métricas provienen del pipeline de evaluación y no de capacidades nativas del checkpoint.
- La cuantización `W8A8-FP8` puede introducir pérdida de precisión frente a `bfloat16` (el `grandsoup` en `bfloat16` reporta 78,19% frente al 77,52% del FP8), y requiere hardware y runtime con soporte FP8 (vLLM 0.34+, kernels Cutlass, arquitecturas Blackwell/Hopper).
- El modelo está especializado en extracción JSON con esquema; su uso como modelo conversacional general no está validado y probablemente degrade la calidad frente al base `Qwen/Qwen3.5-9B`.
- Los idiomas soportados no están declarados; el ajuste se realizó sobre un dataset sintético en inglés presumiblemente, por lo que el rendimiento en otros idiomas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-9B` puede tener condiciones adicionales que no se detallan en la información disponible y deben verificarse antes de producción.
- El número de descargas (40) y likes (0) indica un modelo reciente y poco validado por la comunidad; conviene evaluar con datos propios antes de adoptarlo en producción.
- El recuento de parámetros del repositorio no está verificado por la plataforma; el tamaño de 8,95B proviene de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Dataset de entrenamiento: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Variante `v3w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Variante `grandsoup`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Variante `w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Variante `compact-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Variante `fp8` (block-FP8): https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Variante `extract` (WiSE-FT bfloat16): https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
