# Ashish-Ranjan/qwen35-9b-system1-extract

## Resumen

`Ashish-Ranjan/qwen35-9b-system1-extract` es un fine-tune de `Qwen/Qwen3.5-9B` orientado a extracción estructurada de JSON en un solo paso ("system-1"), es decir, sin cadena de razonamiento intermedia. Lo desarrolla el usuario Ashish-Ranjan como parte de una familia abierta de checkpoints y un dataset sintetico propio (`Ashish-Ranjan/system1-structured-extraction-synth`). El objetivo es convertir texto no estructurado en JSON conforme a un esquema, con latencia minima y salida valida bajo decodificacion restringida.

El checkpoint concreto de esta ficha es la variante "pure synthetic WiSE-FT" en `bfloat16`: se obtiene mezclando en espacio de pesos (55% anclado a DPO/SFT y 45% modelo base parcheado) un adaptador LoRA de rango 64 entrenado sobre 7.833 ejemplos SFT y 509 pares DPO on-policy, todo con datos 100% sinteticos. El backbone es un `Qwen3_5ForCausalLM` de 8,95B parametros al que se le han eliminado la torre de vision y la cabeza MTP del modelo base (9,58B originales).

Su relevancia practica es que demuestra un pipeline reproducible de extraccion estructurada con vLLM 0.34+, plantilla de chat parcheada para forzar modo sin pensamiento y resultados reportados de 89,95% de precision de valor en un conjunto OOD ciego. Esta pensado para cargas de trabajo de extraccion de campos, no para generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Qwen3_5ForCausalLM` (texto), con atencion estandar y capas Gated DeltaNet; sin torre de vision ni cabeza MTP |
| Parametros totales | 8,95B (modelo base Qwen3.5-9B recortado desde 9,58B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (segun `max_model_len=65536` en el quickstart) |
| Tipos de cuantizacion | `bfloat16` en este checkpoint; la familia incluye variantes `W8A8-FP8` (canal a canal, `float8_e4m3fn` + escalas `bfloat16`) y una ablacion Block-FP8 `[128,128]` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer causal de 9,58B con bloques de atencion y capas Gated DeltaNet. El autor elimina 0,63B de parametros no usados (torre de vision y cabeza MTP) para dejar un backbone solo-texto de 8,95B, y parchea `chat_template.jinja` y `tokenizer_config.json` para que se prefijen por defecto las etiquetas think vacias (`\n\n`), de forma que vLLM no entre en modo razonamiento cuando `enable_thinking` no se especifica.

El entrenamiento se hizo en cinco etapas: (1) recorte quirurgico y bloqueo de plantilla; (2) LoRA de rango 64 y alpha 128 sobre todas las proyecciones lineales de atencion (q, k, v, o), Gated DeltaNet (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj) y MLP SwiGLU (gate, up, down), con mascara de perdida solo en la completacion JSON y NEFTune alpha 5,0; (3) DPO anclado on-policy con 9.600 rollouts de vLLM bajo `StructuredOutputsParams(json=schema)` sobre 1.200 prompts dificiles de aritmetica multi-fila y correccion de hablante, con beta 0,12 y termino NLL de anclaje 0,35; (4) model soup en espacio de pesos (WiSE-FT) para cancelar la varianza del generador sintetico, con un pase opcional de LoRA para JSON minificado sin espacios; (5) cuantizacion W8A8-FP8 canal a canal en las variantes publicadas de la familia.

## Capacidades

- Extraccion de JSON conforme a esquema en una sola pasada, con decodificacion restringida (`StructuredOutputsParams`) en vLLM 0.34+.
- Modo "system-1" forzado: la plantilla prefill deja las etiquetas think vacias, por lo que no hay cadena de razonamiento intermedia y la latencia es baja.
- Generacion de texto conversacional (etiqueta `conversational` en el repo), aunque el fine-tune esta especializado en extraccion.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no es el objetivo del checkpoint; el diseno elimina el razonamiento para ganar velocidad.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas.
- Capacidad especial: la familia incluye variantes con JSON minificado para reducir tokens de salida aproximadamente un 15%.

## Casos de uso

- Extraccion de campos de informes y formularios: el modelo convierte texto libre en JSON valido segun un esquema dado en una sola pasada, adecuado para pipelines de ingestion donde la latencia importa y no se necesita razonamiento.
- Normalizacion de datos en ETL: con decodificacion restringida a un JSON schema, se puede usar como paso de limpieza en un pipeline batch sobre miles de documentos, aprovechando el contexto de 65.536 tokens para entradas largas.
- Extraccion de entidades en transcripciones: la familia se entreno con prompts de correccion de hablante y aritmetica multi-fila, por lo que encaja en extraccion de atributos de reuniones o llamadas.
- Clasificacion y etiquetado estructurado: forzando un esquema con campos enumerados, el modelo actua como clasificador de salida controlada en lugar de un LLM generativo.
- Preprocesado para busqueda y RAG: convertir documentos no estructurados en registros JSON indexables antes de cargarlos en un motor de busqueda.
- Servicio de extraccion en produccion con vLLM: el quickstart documenta despliegue con `max_model_len=65536` y decodificacion estructurada, pensado para servir peticiones concurrentes.
- Evaluacion de tecnicas de alineacion: el checkpoint es util como referencia reproducible de WiSE-FT y DPO anclado sobre datos sinteticos para investigadores.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Value Accuracy en `Blind-OOD-90` | 89,95% |
| Value Accuracy en Audio OOD | 98,58% |
| Overall SOB en `Unseen-200` | 88,49% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas propias del autor sobre conjuntos de extraccion estructurada, no comparables con benchmarks estandar.

## Requisitos de hardware

- VRAM en `bfloat16`: el repo ocupa 33,8 GB, aunque el peso del backbone a 8,95B en bf16 se documenta en 17,9 GB; el resto del repo corresponde a ficheros adicionales. Para inferencia se necesita al menos el peso mas la cache KV, que crece con la longitud de contexto.
- VRAM en cuantizacion FP8: la familia publica variantes W8A8-FP8 que reducen el peso aproximadamente a la mitad respecto a bf16.
- GPU recomendadas: el autor menciona `4x B200` para una de las etapas de entrenamiento; para inferencia se espera que quepa en A100/H100 de 80 GB con contexto largo, y en RTX 4090 de 24 GB solo con cuantizacion y contexto reducido (estimacion, no confirmada por el autor).
- Despliegue: vLLM 0.34+ es el motor documentado en el quickstart; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor cita 9,0 s y 8,9 s para variantes FP8, pero no especifica el hardware ni el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| `qwen35-9b-system1-extract` | 8,95B | 65.536 | Fine-tune de extraccion JSON system-1 | Apache 2.0 |
| `Qwen/Qwen3.5-9B` (base) | 9,58B | no disponible | Modelo generalista con vision | Apache 2.0 |
| `qwen35-9b-system1-grandsoup` | 8,95B | 65.536 | Variante bf16 de la familia, 78,19% SOB | Apache 2.0 |
| `qwen35-9b-system1-v3w8a8` | 8,95B | 65.536 | Variante W8A8-FP8, 77,22% final score | Apache 2.0 |

No se dispone de comparativas frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; el entrenamiento con datos 100% sinteticos puede introducir sesgos del generador sintetico.
- Riesgo de alucinacion: controlado parcialmente por la decodificacion restringida a esquema, pero la precision de valor reportada es 89,95% en OOD, lo que implica errores de contenido en torno al 10%.
- Idiomas: no se documenta soporte multilingue; el modelo esta orientado a extraccion en el idioma de los datos sinteticos.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se respeten sus condiciones de atribucion.
- El checkpoint es una variante intermedia de la familia: las variantes `grandsoup` y `w8a8` reportan puntuaciones superiores en las metricas del autor.
- La plantilla de chat parcheada fuerza modo sin razonamiento; si se necesita razonamiento explicito, este checkpoint no es adecuado.
- El modelo se ha recortado para eliminar vision y MTP: no procesa imagenes.
- Los resultados de benchmarks son del autor y no han sido verificados de forma independiente.
- El repo ocupa 33,8 GB, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Dataset: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Variante `v3w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Variante `c42-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- Variante `grandsoup`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- Variante `w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Variante `compact-w8a8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Variante `fp8`: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
