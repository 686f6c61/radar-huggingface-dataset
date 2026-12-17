# Ashish-Ranjan/qwen35-9b-system1-w8a8

## Resumen

`qwen35-9b-system1-w8a8` es un ajuste fino del modelo base `Qwen/Qwen3.5-9B` (arquitectura `Qwen3_5ForCausalLM`, 8,95 mil millones de parametros en su variante solo texto) especializado en extraccion estructurada de JSON en una sola pasada, sin razonamiento encadenado. Lo publica el usuario Ashish-Ranjan dentro de una suite abierta denominada System-1 Structured JSON Extraction, orientada a decodificacion restringida por esquema en vLLM 0.34 o superior.

El modelo aplica una receta de cinco etapas: eliminacion del torre de vision y de la cabeza MTP del backbone original (de 9,58B a 8,95B parametros), bloqueo de la plantilla de chat para forzar modo sin razonamiento, LoRA de alto rango (r=64, alpha=128) sobre proyecciones de atencion, Gated DeltaNet y MLP SwiGLU, DPO anclado con rollouts on-policy bajo restricciones de esquema, y un model soup en espacio de pesos seguido de cuantizacion dinamica por canal W8A8-FP8 con `compressed-tensors`.

Su relevancia practica reside en que ofrece un checkpoint cuantizado a FP8 listo para vLLM con kernel `CutlassFP8ScaledMMLinearKernel`, con una reduccion de latencia declarada del 23,4% frente a `bfloat16` manteniendo un 100% de cumplimiento JSON en las pruebas del autor. El repositorio ocupa 11,0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` (solo texto, con capas Gated DeltaNet y MLP SwiGLU; torre de vision y cabeza MTP eliminadas) |
| Parametros totales | 8,95 mil millones (backbone de extraccion solo texto; el modelo base completo declara 9,58B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (segun el ejemplo de `max_model_len` de la model card) |
| Tipos de cuantizacion | W8A8-FP8 dinamico por canal (`float8_e4m3fn` con escalas `bfloat16`); `embed_tokens`, `lm_head`, normas y `conv1d`/`in_proj_a`/`in_proj_b` de Gated DeltaNet permanecen en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer con atencion clasica combinada con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y bloques MLP SwiGLU. La primera etapa del ajuste elimina 0,63B parametros correspondientes a la torre de vision y a la cabeza MTP, dejando un backbone de 8,95B estrictamente textual. La plantilla `chat_template.jinja` y `tokenizer_config.json` se modifican para preinsertar las etiquetas think vacias por defecto, de modo que vLLM no entre en modo de razonamiento cuando no se solicita explicitamente.

El entrenamiento combina LoRA de rango 64 y alpha 128 sobre todas las proyecciones lineales de atencion (q, k, v, o), Gated DeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj) y MLP (gate, up, down), con enmascaramiento de perdida solo sobre la completion JSON y NEFTune con alpha 5.0. Sobre ese SFT se aplica DPO anclado al modelo SFT (beta 0,12 y termino NLL con peso 0,35) usando 9.600 rollouts on-policy generados en vLLM bajo `StructuredOutputsParams(json=schema)` a partir de 1.200 prompts dificiles de aritmetica multi-fila y correccion de hablante, con 509 pares de errores casi correctos. Finalmente se fusionan checkpoints independientes mediante model soup en espacio de pesos (estilo WiSE-FT) y se cuantiza el resultado a W8A8-FP8 por canal.

El dataset sintetico asociado, `Ashish-Ranjan/system1-structured-extraction-synth`, contiene 9.832 registros de SFT, RL, evaluacion y DPO on-policy, con un 0% de solapamiento declarado con `interfaze-ai/sob`.

## Capacidades

- Generacion de texto con decodificacion restringida por esquema JSON (structured outputs) en vLLM 0.34 o superior.
- Extraccion de campos estructurados en una sola pasada, sin razonamiento encadenado (modo System-1 forzado por plantilla).
- Cumplimiento de JSON declarado del 100% en las pruebas del autor bajo `StructuredOutputsParams`.
- Soporte de conversaciones multi-turno mediante plantilla de chat compatible con transformers y vLLM.
- Capacidad de procesar prompts largos gracias a una ventana de 65.536 tokens.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modos de razonamiento extendido; el diseno excluye explicitamente el modo thinking.

## Casos de uso

- Extraccion de entidades y campos desde texto libre hacia JSON validado por esquema: el modelo se invoca con `StructuredOutputsParams(json=schema)` y devuelve directamente un objeto conforme al esquema, evitando postprocesado y reintentos.
- Pipelines de ingestion documental: conversion de facturas, contratos o formularios en registros estructurados, aprovechando la ventana de 65.536 tokens para documentos largos y la cuantizacion FP8 para reducir coste por peticion.
- Enrutamiento y clasificacion en sistemas RAG: generacion de etiquetas y metadatos estructurados a partir de consultas de usuario, con latencia baja al operar sin cadena de razonamiento.
- Extraccion de tablas multi-fila con aritmetica: el ajuste DPO se centro en prompts de aritmetica multi-fila, por lo que encaja en tareas de agregacion de lineas y totales dentro de un JSON de salida.
- Normalizacion de transcripciones con correccion de hablante: el dataset de DPO incluye correccion de hablante, util para diarizacion y asignacion de intervenciones en JSON.
- Servicio de extraccion a alta concurrencia en produccion: el checkpoint activa `CutlassFP8ScaledMMLinearKernel` tanto con batch 1 como con alta concurrencia, con una reduccion de latencia del 23,4% frente a `bfloat16` declarada por el autor.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir variantes hermanas (block-FP8, compact-JSON, bfloat16), sirve como referencia para medir el impacto de W8A8-FP8 en tareas de extraccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en vLLM 0.34.0 local para este checkpoint (W8A8-FP8):

| Benchmark | Resultado |
|---|---|
| Practice-130 | 81,34% |
| Blind-OOD-90 | 86,83% |
| Unseen-200 | 85,04% |
| Cumplimiento JSON | 100,0% |
| Reduccion de latencia frente a bfloat16 | -23,4% (batch 1 y alta concurrencia) |

Resultados de otros miembros de la suite, segun la model card:

| Modelo | Resultado |
|---|---|
| qwen35-9b-system1-grandsoup (bfloat16) | 78,19% Overall SOB |
| qwen35-9b-system1-v3w8a8 | 77,22% Final Score, 9,0 s |
| qwen35-9b-system1-c42-w8a8 | 76,79% Final Score, 8,9 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,0 GB en W8A8-FP8; con overhead de KV cache para 65.536 tokens de contexto se requiere holgadamente mas de 12 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: el kernel `CutlassFP8ScaledMMLinearKernel` esta orientado a arquitecturas Blackwell (el autor menciona B200 en el entrenamiento); no se detallan requisitos minimos para otras generaciones.
- Encaje en GPU de consumo: no disponible; la cuantizacion FP8 no es compatible de forma nativa con todas las GPU consumer, por lo que no se confirma su ejecucion en RTX 4090 u otras.
- Opciones de despliegue: vLLM 0.34 o superior con `trust_remote_code=True`; tambien es cargable con transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: se declara una reduccion de latencia del 23,4% frente a `bfloat16` en batch 1 y alta concurrencia; no se publican valores absolutos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| qwen35-9b-system1-w8a8 | 8,95B | 65.536 | Extraccion JSON System-1, W8A8-FP8 | Apache 2.0 |
| qwen35-9b-system1-grandsoup | 8,95B | 65.536 | Extraccion JSON System-1, bfloat16 | Apache 2.0 |
| qwen35-9b-system1-fp8 | 8,95B | 65.536 | Ablacion Block-FP8 [128,128] | Apache 2.0 |
| Qwen/Qwen3.5-9B | 9,58B | no disponible | Modelo base multimodal con torre de vision y MTP | Apache 2.0 |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente para extraccion JSON en una pasada; su rendimiento fuera de tareas de extraccion estructurada no esta documentado y probablemente sea inferior al del modelo base.
- El modo de razonamiento esta desactivado por defecto mediante plantilla; tareas que requieran cadena de pensamiento no se benefician de el.
- Los benchmarks publicados son internos del autor (Practice-130, Blind-OOD-90, Unseen-200) y no corresponden a suites estandar, por lo que no son directamente comparables con resultados de terceros.
- El dataset de entrenamiento es 100% sintetico, con el riesgo de sesgo y de sobreajuste a los generadores sinteticos que ello implica, aunque el autor declara mitigarlo con model soup.
- No se documentan idiomas soportados; el comportamiento multilingue no esta verificado.
- La cuantizacion W8A8-FP8 puede degradar ligeramente la precision frente a `bfloat16` en entradas fuera de distribucion; el autor no publica la comparacion numerica completa entre ambos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos sinteticos deben cumplir sus propias condiciones.
- El numero de descargas (31) y de likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Dataset: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante v3w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Variante c42-w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Variante grandsoup: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Variante compact-w8a8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Variante fp8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Variante extract: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Repositorio de vLLM: https://github.com/vllm-project/vllm
