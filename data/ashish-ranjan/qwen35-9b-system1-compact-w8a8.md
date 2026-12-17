# Ashish-Ranjan/qwen35-9b-system1-compact-w8a8

## Resumen

`Ashish-Ranjan/qwen35-9b-system1-compact-w8a8` es un ajuste fino del modelo base `Qwen/Qwen3.5-9B` orientado a la extraccion estructurada de JSON en una sola pasada, sin razonamiento intermedio. Lo desarrolla el usuario Ashish-Ranjan como parte de una familia de checkpoints open source ("System-1 Structured JSON Extraction") publicada bajo licencia Apache 2.0. El modelo deriva de un backbone `Qwen3_5ForCausalLM` de 8,95B parametros, tras eliminar la torre de vision y la cabeza MTP del modelo original (que sumaban unos 0,63B parametros).

La propuesta tecnica es forzar un modo "system-1": la plantilla de chat y la configuracion del tokenizador rellenan por defecto las etiquetas think vacias, de modo que vLLM nunca entra en modo de razonamiento si no se activa explicitamente. El checkpoint combina un LoRA de alto rango para JSON minificado sin espacios en blanco (70%), un model soup (30%) y una cuantizacion channel-wise dinamica W8A8-FP8 mediante `compressed-tensors`. El repo ocupa 11,0 GB y esta pensado para servir con vLLM 0.34+ y `StructuredOutputsParams`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForCausalLM` (text-only), con atencion estandar, capas Gated DeltaNet y MLP SwiGLU |
| Parametros totales | 8,95B (backbone text-only tras eliminar 0,63B de vision y MTP) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (segun el ejemplo de `max_model_len=65536` de la model card) |
| Tipos de cuantizacion | W8A8-FP8 channel-wise dinamico (`float8_e4m3fn` + escalas `bfloat16`); `embed_tokens`, `lm_head`, normas y `conv1d`/`in_proj_a`/`in_proj_b` de Gated DeltaNet en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, ~10,24 GB de pesos) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer de 9,58B parametros con mezcla de atencion clasica y capas Gated DeltaNet. El primer paso del pipeline elimina los 0,63B parametros de la torre de vision y la cabeza MTP, dejando un backbone text-only de 8,95B, y parchea `chat_template.jinja` y `tokenizer_config.json` para prefijar las etiquetas think vacias por defecto. Sobre esa base se aplica un LoRA de rango 64 y alpha 128 sobre las proyecciones lineales de atencion (`q, k, v, o`), Gated DeltaNet (`in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj`) y MLP SwiGLU (`gate, up, down`), con enmascarado de perdida solo en la completion JSON y NEFTune con alpha 5,0.

El entrenamiento posterior incluye DPO anclado a SFT con restricciones de esquema: se muestrearon 9.600 rollouts on-policy en vLLM bajo `StructuredOutputsParams(json=schema)` sobre 1.200 prompts dificiles de aritmetica multi-fila y correccion de hablante, y se entrenaron 509 pares de errores cercanos con beta 0,12 y un termino adicional de 0,35 veces la NLL del SFT. Despues se aplica un model soup en espacio de pesos (WiSE-FT) para cancelar la varianza del generador sintetico y un pase LoRA opcional sobre 4x B200 para JSON minificado sin espacios (`separators=(",", ":")`), que reduce los tokens de salida aproximadamente un 15%. La cuantizacion final es W8A8-FP8 channel-wise con kernel `CutlassFP8ScaledMMLinearKernel`, activo tanto con `batch=1` como en alta concurrencia.

Los datos de entrenamiento provienen del dataset sintetico abierto `Ashish-Ranjan/system1-structured-extraction-synth`, con 9.832 registros de SFT, RL, evaluacion y DPO on-policy, y sin solapamiento con `interfaze-ai/sob`.

## Capacidades

- Generacion de texto con decodificacion restringida a esquema JSON (`StructuredOutputsParams(json=schema)` en vLLM).
- Extraccion estructurada en una sola pasada sin cadena de razonamiento (modo system-1 forzado por plantilla).
- Salida JSON minificada sin espacios en blanco, con ahorro aproximado del 15% en tokens de salida.
- Soporte de tool calling y function calling a traves de esquemas JSON.
- Capacidades multilingues: no disponibles (el modelo base Qwen3.5 es multilingue, pero la model card no documenta idiomas soportados para este ajuste).
- Capacidad de thinking desactivada por defecto; el modelo no entra en modo razonamiento salvo que se fuerce en la plantilla.
- Sin capacidades de vision ni audio: la torre de vision fue eliminada del backbone.

## Casos de uso

- Extraccion de campos de facturas y documentos financieros: el modelo convierte texto libre en JSON conforme a un esquema fijo en una sola pasada, con latencia reducida gracias a la ausencia de cadena de razonamiento y a la cuantizacion FP8.
- Pipeline de enriquecimiento de registros CRM: se alimenta al modelo con notas de llamadas y correos y se obtiene un objeto JSON con campos normalizados, usando `StructuredOutputsParams` para garantizar el esquema.
- Procesamiento de formularios y encuestas: extraccion de respuestas multi-fila con aritmetica y correcciones de hablante, escenario para el que se construyeron los 1.200 prompts dificiles del DPO.
- Agentes con tool calling: el modelo puede emitir argumentos de funcion en JSON estricto, integrándose en orquestadores que requieren salida parseable sin post-procesado.
- Clasificacion y etiquetado masivo: extraccion de etiquetas y metadatos de grandes volumenes de texto con throughput alto gracias al speedup de -34,3% secuencial y -25,4% en batched frente a bfloat16.
- Servicio de extraccion en produccion con vLLM: despliegue con `max_model_len=65536` y concurrencia alta, aprovechando el kernel CutlassFP8 activo tanto a batch 1 como en alta concurrencia.
- Evaluacion de esquemas y validacion de datos: generacion de JSON de referencia para pruebas de contratos de API y validacion de pipelines ETL.

## Benchmarks y rendimiento

Resultados publicados por el autor con vLLM 0.34.0:

| Benchmark | Resultado |
|---|---|
| Practice-130 | 81,28% |
| Blind-OOD-90 | 86,60% |
| Unseen-200 | 88,00% |
| Speedup secuencial vs bfloat16 | -34,3% de latencia |
| Speedup batched vs bfloat16 | -25,4% de latencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,0 GB y los pesos cuantizados W8A8-FP8 suman aproximadamente 10,24 GB; con overhead de KV cache para 65.536 tokens de contexto se recomienda al menos 24 GB de VRAM para batch pequeno, y 40-80 GB para concurrencia alta.
- GPU recomendadas: Blackwell (B200, segun el pipeline de entrenamiento) para aprovechar `CutlassFP8ScaledMMLinearKernel`; H100 y A100 tambien soportan FP8 en hardware compatible.
- GPU de consumo: el modelo no cabe en GPUs de 8-16 GB en FP8; en RTX 4090 (24 GB) puede caber con contexto reducido y batch 1, aunque el kernel FP8 de vLLM esta optimizado para arquitecturas Hopper/Blackwell.
- Opciones de despliegue: vLLM 0.34+ (soporte verificado y recomendado), con `trust_remote_code=True` y `compressed-tensors`. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta -34,3% de latencia secuencial y -25,4% en batched frente a bfloat16; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `qwen35-9b-system1-compact-w8a8` | 8,95B | 65.536 | W8A8-FP8 | Apache 2.0 | 70/30 Compact-JSON + W8A8-FP8, 88,00% Unseen-200 |
| `qwen35-9b-system1-v3w8a8` | 8,95B | 65.536 | W8A8-FP8 | Apache 2.0 | 96/4 GrandSoup, 77,22% Final Score, 9,0 s |
| `qwen35-9b-system1-grandsoup` | 8,95B | 65.536 | bfloat16 | Apache 2.0 | 78,19% Overall SOB |
| `Qwen/Qwen3.5-9B` (base) | 9,58B | no disponible | bfloat16 | Apache 2.0 | Modelo base con vision y MTP; no especializado en extraccion JSON |

Los checkpoints de la misma familia comparten backbone y licencia, diferenciandose en la receta de soup y cuantizacion. El modelo base Qwen3.5-9B no esta especializado en salida JSON estricta y conserva la torre de vision.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-9B hereda los sesgos del modelo base.
- Riesgo de alulcinacion: aunque la decodificacion restringida a esquema reduce el riesgo de JSON invalido, no elimina errores en los valores extraidos; las metricas del autor (81-88%) implican entre un 12% y un 19% de fallos en los conjuntos evaluados.
- Limitaciones de contexto o idioma: la model card no documenta idiomas soportados; el contexto maximo verificado es de 65.536 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo requiere vLLM 0.34+ y `trust_remote_code=True`; la plantilla de chat fuerza etiquetas think vacias, por lo que el modo razonamiento no esta disponible sin modificar la plantilla. La cuantizacion W8A8-FP8 depende de kernels Cutlass optimizados para Hopper/Blackwell, con rendimiento potencialmente inferior en GPUs mas antiguas. El dataset de entrenamiento es 100% sintetico, lo que puede limitar la generalizacion a dominios reales no representados.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Dataset de entrenamiento: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Checkpoint `qwen35-9b-system1-v3w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Checkpoint `qwen35-9b-system1-c42-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Checkpoint `qwen35-9b-system1-grandsoup`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Checkpoint `qwen35-9b-system1-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Checkpoint `qwen35-9b-system1-fp8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Checkpoint `qwen35-9b-system1-extract`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
