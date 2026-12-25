# leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx es una cuantizacion uniforme de 8 bits en formato MLX del modelo inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, un merge sin entrenamiento (metodo CalibFlow, lambda_gen=1.0, 2-Pass) de 16 especialistas de dominio derivados de Qwen/Qwen3.5-9B: 10 generales y 6 verticales (codigo y razonamiento, matematicas, seguimiento de instrucciones, GUI grounding, OCR, salida estructurada, razonamiento espacial, traduccion, medicina, lenguas africanas, razonamiento espacial encarnado y e-commerce multimodal).

El modelo base es un transformer denso hibrido de 9B con arquitectura qwen3_5 (Qwen3_5ForConditionalGeneration): 32 capas, de las cuales 24 son de atencion lineal Gated-DeltaNet y 8 de atencion completa, con ventana de contexto de 262K tokens, torre de vision preservada y capacidad multimodal de imagen y video. Esta version concreta anade los cabezales de Multi-Token Prediction (MTP) del propio fine-tune en bf16 sin cuantizar, lo que permite decodificacion especulativa nativa en oMLX sin descargar un drafter separado.

Su relevancia radica en combinar en un unico checkpoint de 10,61 GB (2 shards, 31,463 bpw) mejoras declaradas por el autor del merge sobre el modelo base en tareas de matematicas, razonamiento y codigo, junto con vision y contexto largo, todo bajo licencia Apache-2.0. Requiere oMLX para explotar los cabezales MTP; LM Studio carga el modelo base pero ignora esos cabezales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido qwen3_5 (Qwen3_5ForConditionalGeneration): 32 capas, 24 Gated-DeltaNet linear-attention + 8 full-attention (full_attention_interval 4), hidden 4096, 16 query heads / 4 KV heads, head_dim 256, attn_output_gate, vocab 248.320, lm_head sin atar |
| Parametros totales | 9B (segun denominacion del modelo; sin desglose publicado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 8-bit affine uniforme con group_size 64 en todas las capas cuantizadas (atencion completa, proyecciones Gated-DeltaNet, MLP, embed_tokens, lm_head y torre de vision); normas en bf16; cabezales MTP en bf16 sin cuantizar; 31,463 bpw |
| Idiomas soportados | No disponible (la model card no lista idiomas; el merge incluye un especialista en lenguas africanas) |
| Licencia | Apache-2.0, sujeta a las licencias de los 16 checkpoints fusionados |
| Formato de pesos | Safetensors MLX (2 shards, 10,61 GB), libreria mlx, compatible con mlx-vlm 0.8.6 |

## Arquitectura y entrenamiento

El modelo es un hibrido de atencion lineal y completa construido sobre Qwen3.5-9B. De las 32 capas, 24 usan Gated-DeltaNet (atencion lineal con estado recurrente) y 8 usan atencion completa, intercaladas con intervalo 4 (`full_attention_interval: 4`). Emplea 16 cabezales de consulta y 4 de clave/valor con dimension de cabeza 256, compuerta de salida de atencion (`attn_output_gate`), vocabulario de 248.320 tokens y `lm_head` sin atar. La torre de vision se conserva intacta, lo que habilita tareas de imagen-texto y video-texto mediante mlx-vlm.

No hubo entrenamiento adicional: el merge se genero con CalibFlow (lambda_gen=1.0, 2-Pass), una tecnica de fusion sin reentrenamiento ni sobrecoste de inferencia, a partir de 16 especialistas fine-tuneados desde Qwen/Qwen3.5-9B. Los cabezales MTP se incorporaron verificando tensor a tensor (15 tensores `language_model.mtp.*`) su identidad bit a bit con los de Qwen/Qwen3.5-9B (coseno 1,000000), y se anadieron en bf16 al ultimo shard sin entradas de cuantizacion por tensor, con `mtp_num_hidden_layers: 1` y `mtp_use_dedicated_embeddings: false`. La plantilla de chat es identica byte a byte a la del modelo fuente y expone un interruptor `enable_thinking`. No se documentan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento y modo thinking con etiquetas think activables mediante `enable_thinking`.
- Codigo y matematicas reforzados por el merge de especialistas (mejoras declaradas en MATH-500, GSM8K y LiveCodeBench).
- Vision y video: pipeline image-text-to-text con torre de vision preservada, via mlx-vlm.
- GUI grounding y OCR (especialistas dedicados en el merge; ScreenSpot-Pro y HR-Bench-4K como referencias declaradas).
- Salida estructurada y seguimiento de instrucciones.
- Razonamiento espacial y razonamiento espacial encarnado (EmbSpatial).
- Traduccion y cobertura de lenguas africanas (especialista incluido en el merge).
- Multimodal de e-commerce.
- Razonamiento multi-paso y uso de herramientas: la configuracion no declara parsers de razonamiento ni de tool calling, pero la receta de servicio de Qwen para esta arquitectura usa `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`.
- Decodificacion especulativa nativa mediante cabezales MTP en oMLX (no funciona en LM Studio).

## Casos de uso

- Razonamiento matematico y resolucion de problemas: el merge declara GSM8K 69,8 a 95,4 y MATH-500 51,2 a 81,0 frente al base, lo que lo hace adecuado para tutoria o generacion de soluciones paso a paso con `max_new_tokens` ampliado hasta 16384 en modo thinking.
- Generacion y revision de codigo: con mejora declarada en LiveCodeBench (26,9 a 38,3) y parser `qwen3_coder`, sirve para asistencia de programacion y pipelines de CI/CD donde se requiera salida de codigo controlada.
- Agentes GUI y automatizacion de escritorio: el especialista de GUI grounding (ScreenSpot-Pro 41,75 a 46,87) permite localizar elementos de interfaz a partir de capturas de pantalla en flujos de automatizacion.
- Procesamiento de documentos con OCR: el especialista OCR, junto con la torre de vision y la ventana de 262K tokens, permite extraer texto de imagenes y documentos largos manteniendo contexto entre paginas.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas (producto, ticket, captura) apoyadas en 262K de contexto y el especialista de e-commerce multimodal.
- Analisis de imagenes de alta resolucion: el resultado declarado en HR-Bench-4K (72,62 a 78,63) respalda tareas de inspeccion visual detallada sobre imagenes grandes.
- Traduccion y aplicaciones multilingues, incluida cobertura de lenguas africanas: util para localizacion de contenidos o atencion a usuarios en esos idiomas.
- Razonamiento espacial y robotica/embodied AI: con EmbSpatial 70,40 a 81,60, aplicable a interpretacion de escenas y planificacion de movimiento en entornos simulados.

## Benchmarks y rendimiento

Los unicos datos disponibles son las cifras que el autor del merge declara frente a Qwen/Qwen3.5-9B. No hay mediciones de benchmarks de esta cuantizacion 8-bit concreta (pendientes en la model card).

| Benchmark | Qwen3.5-9B (base, declarado) | Uni-Merge 16in1 (declarado) |
|---|---:|---:|
| MATH-500 | 51,2 | 81,0 |
| GSM8K | 69,8 | 95,4 |
| MMLU | 67,2 | 84,6 |
| LiveCodeBench | 26,9 | 38,3 |
| ScreenSpot-Pro | 41,75 | 46,87 |
| HR-Bench-4K | 72,62 | 78,63 |
| EmbSpatial | 70,40 | 81,60 |
| PathVQA | 36,90 | 37,30 |

Las mediciones de rendimiento en runtime sobre oMLX (M4 Pro, 48 GB) estan pendientes de recogida para esta build.

## Requisitos de hardware

- VRAM/RAM unificada estimada: unos 10,61 GB de pesos en disco (2 shards, 31,463 bpw); sumar la cache KV, que con 262K de contexto puede crecer de forma considerable y depende de la longitud efectiva de la secuencia.
- GPU recomendadas: hardware Apple Silicon; la model card menciona M4 Pro con 48 GB como plataforma de referencia para oMLX. No se documentan GPUs NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (48 GB citado en la referencia); el peso de los pesos (10,61 GB) es manejable, pero el contexto de 262K exige mas memoria.
- Opciones de despliegue: oMLX es obligatorio para aprovechar los cabezales MTP (razonamiento especulativo con `qwen3_next_mtp`, `num_speculative_tokens: 2`); LM Studio carga el modelo base pero ignora los cabezales MTP; la libreria de referencia es mlx-vlm 0.8.6. No se mencionan vLLM, llama.cpp ni Ollama para este formato MLX.
- Consideracion de runtime: mantener desactivada la cache KV TurboQuant, ya que con ella activada MTP no muestra ventaja.
- Latencia y throughput estimados: no disponibles (mediciones pendientes en oMLX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx (esta build) | 9B densos | 262K | MATH-500 81,0 / GSM8K 95,4 (declarado sobre el merge) | Apache-2.0, sujeta a licencias de los 16 checkpoints | Hugging Face (0 descargas, 0 likes en la fecha) |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B densos | 262K | mismas cifras declaradas del merge | Apache-2.0 con caveats | Hugging Face |
| Qwen/Qwen3.5-9B | 9B densos | 262K | MATH-500 51,2 / GSM8K 69,8 | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otras buildes MLX comparables ni sobre modelos de 9B alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La build requiere oMLX para el decodificado especulativo con MTP; en LM Studio la aceleracion se pierde aunque el modelo cargue.
- La cache KV TurboQuant debe permanecer desactivada para que MTP aporte ventaja.
- La model card no declara parsers de razonamiento ni de tool calling en config.json; hay que configurarlos manualmente (`qwen3` y `qwen3_coder` segun la receta de Qwen).
- No hay mediciones de runtime ni de calidad publicadas para esta cuantizacion 8-bit: las cifras de benchmarks pertenecen al merge original en precision completa y podrian no transferirse exactamente.
- La licencia Apache-2.0 del upstream esta sujeta a las licencias de los 16 checkpoints fusionados; en particular McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 es CC-BY-4.0 (requiere atribucion) y inclusionAI/ZoomGain-9B y ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 no declaran licencia explicita, lo que introduce riesgo legal para uso comercial.
- No se documenta la lista de idiomas soportados.
- Los cabezales MTP no deben recibir cuantizacion; cualquier re-cuantizacion o conversion debe preservar los tensores `language_model.mtp.*` en bf16 sin entradas de cuantizacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero se aplica el riesgo habitual de merges sin reentrenamiento y de modelos de 9B.
- El contexto de 262K exige memoria adicional en cache KV; en equipos con memoria unificada limitada la longitud efectiva sera menor.
- Repositorio con 0 descargas y 0 likes en la fecha de publicacion; soporte de la comunidad y validacion independiente aun inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx
- Modelo base del merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Modelo Qwen3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Especialista con licencia CC-BY-4.0: McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 (sin URL incluida en la informacion proporcionada)
- inclusionAI/ZoomGain-9B y ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (sin URL incluida en la informacion proporcionada)
