# litert-community/LFM3-1.7B-Base-LiteRT

## Resumen
LFM3-1.7B-Base-LiteRT es la conversion a formato LiteRT-LM (`.litertlm`, basado en TFLite) del checkpoint base preentrenado LiquidAI/LFM3-1.7B-Base, publicada por la comunidad litert-community para ejecucion on-device en edge. El modelo original lo desarrolla Liquid AI y emplea una arquitectura hibrida de 1,73B parametros repartidos en 24 capas: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion con ventana deslizante y 6 de atencion global, con un vocabulario de 128.000 tokens y soporte para 16 idiomas.

El proposito de esta publicacion no es el chat, sino ofrecer el modelo base cuantizado listo para ejecutarse en GPU de telefono o Mac y en CPU con un runtime ligero (LiteRT-LM). Los ficheros incluyen cache KV de 2.048 o 4.096 tokens, en variantes int8 por canal o mixta int4/int8, con tamanos de 1,44 GB y 1,80 GB, y paquetes AOT precompilados para NPU de Snapdragon SM8850 y Google Tensor G6.

Es relevante ahora porque permite desplegar un LLM de 1,7B con 16 idiomas directamente en dispositivo sin dependencias de nube: en una Galaxy S26 decodifica alrededor de 32,4-32,6 tokens/s tras un prefill de 1.024 tokens, y su cuantizacion int8 mantiene un 98 % de acuerdo en el token mas probable y 72,3 de 100 en GSM8K frente al modelo original en bfloat16 (69).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1,73B (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (variantes `ekv2048`) o 4.096 tokens (variantes `ekv4096`) en cache KV; no disponible la longitud maxima nativa del modelo original |
| Tipos de cuantizacion | int8 per channel; mixta int4 (MLP gate y up, blockwise 32 pesos) + int8 per channel (resto); fp16 en activaciones cuando corre en GPU |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (`other`, fichero LICENSE del modelo fuente sin cambios) |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); no hay safetensors ni GGUF en el repo |
| Vocabulario | 128.000 tokens |
| Libreria de ejecucion | litert-lm (requiere LiteRT-LM; los ficheros GPU composite requieren 0.21.0 o superior) |
| Tamano del repositorio | 25,8 GB (incluye multiples variantes y paquetes AOT NPU) |
| Version de runtime probada | LiteRT-LM 0.19.1 (Galaxy S26), 0.21.0 (Mac M4 Max GPU y Pixel 11 Pro) |

## Arquitectura y entrenamiento
El modelo base es un transformer hibrido de 1,73B parametros con 24 capas en las que se alternan tres tipos de bloque: 13 convoluciones cortas con compuerta (gated short convolutions), orientadas a capturar dependencias locales con menor coste que la atencion completa; 5 capas de atencion con ventana deslizante, para contexto intermedio; y 6 capas de atencion global. Usa un vocabulario de 128.000 tokens, lo que favorece la cobertura multilingue en 16 idiomas.

La tarjeta no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF/DPO o preferencia, por lo que esos datos se consideran no disponibles. Si se indica que este es el checkpoint preentrenado (base) y que la version posterior, LFM3-1.7B, es la recomendada por Liquid AI para chat, tool calling y agentes. Liquid AI sugiere usar el modelo base solo para tareas que requieren fine-tuning intensivo (asistentes de dominio o idioma, entrenamiento sobre datos propietarios o nuevos metodos de post-entrenamiento).

La conversion a LiteRT-LM reorganiza los pesos en formatos cuantizados compatibles con `.litertlm`: int8 por canal completo, o mixta int4 blockwise (bloques de 32 pesos) en las proyecciones gate y up del MLP e int8 per channel en el resto (atencion, convoluciones cortas, proyeccion down del MLP y embedding compartido con la salida). Los ficheros incluyen firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens, el `tokenizer.json` del repositorio fuente byte a byte, la plantilla de chat de LFM3-1.7B con ediciones y un canal de razonamiento con etiquetas think. No se declara sampler ni tipo de activacion, por lo que LiteRT-LM aplica decodificacion greedy y, en GPU, activaciones fp16. La variante `v0210` usa operadores composite de GPU de LiteRT.

## Capacidades
- Generacion de texto y continuacion: es el uso principal del modelo base en dispositivo, orientado a text continuation y prompts few-shot.
- Capacidad multilingue: soporta 16 idiomas segun la model card (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Razonamiento aritmetico basico: en las pruebas de la tarjeta obtiene 72,3 de 100 en GSM8K con la variante int8 (69 con la fuente en bfloat16).
- Canal de razonamiento opcional: los ficheros incluyen un bloque con etiquetas think que puede activarse en decodificacion.
- Fine-tuning como punto de partida: al ser un modelo base, esta pensado para entrenamiento adicional de dominio o idioma en lugar de uso directo como asistente.
- No se declara soporte nativo de tool calling, function calling, agentes multi-paso, vision ni audio en este modelo base; la tarjeta redirige esas capacidades al modelo instruct LFM3-1.7B-LiteRT.

## Casos de uso
- Aplicaciones de autocompletado de texto en dispositivo: el modelo base puede continuar prompts con 2.048 o 4.096 tokens de cache KV en el telefono, sin internet ni coste de inferencia en nube, con 32,4-32,6 tokens/s en una Galaxy S26 GPU.
- Asistentes de dominio tras fine-tuning: Liquid AI lo recomienda expresamente para tareas como asistentes de lenguaje o de dominio especifico, por lo que se entrenaria con datos propietarios y se desplegaria despues el `.litertlm` resultante.
- Traduccion y tareas multilingues embebidas: con 16 idiomas y vocabulario de 128.000 tokens, encaja en teclados predictivos, respuestas rapidas y sugerencias multilingues que corren en CPU (1,80 GB en int8) o GPU (1,44 GB en mixta int4).
- Experimentacion en investigacion de cuantizacion on-device: las variantes int8 vs mixta int4 permiten comparar fidelidad (98 % vs 93 % de acuerdo en token mas probable; 72,3 vs 69,0 en GSM8K) y velocidad (32,48 vs 28,61 tokens/s en GPU de Galaxy S26, o prefill de 752,2 vs 329,6 tokens/s en CPU).
- Prototipos en Mac con WebGPU: la variante `gpu_composite_v0210` ha sido ejecutada en un Mac M4 Max con WebGPU usando LiteRT-LM 0.21.0, con lo que se pueden validar flujos de escritorio antes de pasar a movil.
- Fine-tuning para nuevos metodos de post-entrenamiento: la tarjeta indica que el base es adecuado para probar tecnicas de post-entrenamiento o dados propietarios, y luego volver a convertirlo a LiteRT-LM.
- Despliegue en NPU de movil precompilado: los paquetes AOT para Snapdragon SM8850 y Google Tensor G6 permiten ejecutar el modelo en aceleradores dedicados sin recompilar grafos en el dispositivo.

## Benchmarks y rendimiento
| Metrica | int8 per channel | Mixta int4 + int8 | Modelo fuente (bfloat16) |
|---|---|---|---|
| Acuerdo en token mas probable | 98 % | 93 % | referencia |
| GSM8K (100 preguntas, media) | 72,3 | 69,0 | 69 |
| Decodificacion GPU Galaxy S26 (torcheras/s, int4 `ekv2048` 0.19.1) | 28,61 | 32,48 | no disponible |
| Decodificacion GPU Galaxy S26 (`mixed_int4_ekv2048`, 4 ejecuciones) | no disponible | 32,40-32,63 | no disponible |
| Prefill CPU Galaxy S26 (tokens/s) | 752,2 | 329,6 | no disponible |
| Primer token tras prefill de 1.024 (CPU Galaxy S26) | 1,39 s | 3,16 s | no disponible |
| Decodificacion CPU Galaxy S26 (tokens/s) | 31,13 | 35,11 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM: dependiendo de la variante, los pesos ocupan 1,44 GB (mixta int4) o 1,80 GB (int8); hay que anadir la cache KV de 2.048 o 4.096 tokens, por lo que se recomienda al menos 2,5-3 GB libres para ejecucion en CPU o GPU de dispositivo.
- GPU recomendadas: GPU de movil de gama alta (validado en Galaxy S26 y Pixel 11 Pro con LiteRT-LM 0.21.0/main), GPU de Mac M4 Max con WebGPU (LiteRT-LM 0.21.0) y las variantes `ekv2048`/`ekv4096` tambien con LiteRT-LM 0.19.1.
- NPU: paquetes AOT precompilados para Qualcomm Snapdragon SM8850 y Google Tensor G6.
- CPU: las variantes int8 y mixta int4 `ekv2048`/`ekv4096` corren en CPU sin GPU; la int8 prioriza prefill (752,2 tok/s) y la mixta int4 decodificacion (35,11 tok/s) en Galaxy S26.
- Cabe en hardware de consumo: si, en telefono con GPU/NPU y en Mac con GPU; no esta pensado para RTX 4090 ni GPUs de servidor con LiteRT-LM (no hay datos de despliegue en x86 con vLLM/TGI).
- Opciones de despliegue: LiteRT-LM (0.19.1 para las variantes base, 0.21.0+ para `gpu_composite_v0210` y NPU), con CLI y API de Python; no se mencionan Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: 32,40-32,63 tokens/s en decodificacion GPU de Galaxy S26 (`mixed_int4_ekv2048`, 1.024 tokens de prefill); 752,2 vs 329,6 tokens/s de prefill y 1,39 s vs 3,16 s hasta primer token en CPU de Galaxy S26 (int8 vs mixta int4, datos 2026-11-08).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-LiteRT | 1,73B | 2.048/4.096 (cache KV) | lfm1.0 | `.litertlm` | litert-community en Hugging Face (2.202 descargas) |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | lfm1.0 | safetensors (orig.) | oficial LiquidAI en Hugging Face |
| LiquidAI/LFM3-1.7B (instruct) | 1,73B | no disponible | lfm1.0 | safetensors | version post-entrenada recomendada por Liquid AI para chat y agentes |
| litert-community/LFM3-1.7B-LiteRT | 1,73B | no disponible | lfm1.0 | `.litertlm` | version LiteRT del instruct para chat, tool calling y agentes |

No se dispone de comparaciones numericas frente a otros modelos de tamano similar (por ejemplo, alternativas de 1-2B en on-device); no disponible.

## Limitaciones y advertencias
- Es un modelo base: no esta optimizado para seguir instrucciones de chat, tool calling ni comportamiento de agente; Liquid AI recomienda usar LFM3-1.7B para esos casos.
- Riesgo de alucinacion: al ser base preentrenado sin fine-tuning de preferencia, la generacion puede derivar en contenido inventado o incoherente si no se aplica template adecuado.
- Cache KV limitada: las variantes `ekv2048` admiten hasta 2.048 tokens de prompt+respuesta y las `ekv4096` hasta 4.096; el rendimiento en contexto largo es inferior en `ekv4096`.
- Compatibilidad de runtime: `gpu_composite_v0210` requiere LiteRT-LM 0.21.0 o superior; en 0.19.1/0.20.1 falla al cargar en GPU de Mac por `ShortConvStep supports conv_L_cache in [2, 4], but got 7` y `Failed to modify graph with delegate`.
- No se han probado en x86 con vLLM/TGI; no hay datos de throughput en servidor.
- La licencia lfm1.0 es `other` y no es una licencia permisiva estandar; antes de uso comercial o redistribucion es obligatorio leer los terminos completos en el fichero LICENSE del repositorio.
- La cuantizacion mixta int4 reduce fidelidad (93 % de acuerdo en token mas probable, 69,0 en GSM8K) respecto a int8 (98 %, 72,3); la fuente bfloat16 obtiene 69.
- No se declara sampler; el runtime selecciona el token mas probable, lo que puede reducir diversidad en generacion creativa.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo instruct: https://huggingface.co/LiquidAI/LFM3-1.7B
- Version LiteRT del instruct: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LICENSE
- Fichero GPU composite: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LFM3-1.7B-Base_mixed_int4_ekv2048_gpu_composite_v0210.litertlm
- Fichero int8 CPU: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/LFM3-1.7B-Base_int8_ekv2048.litertlm
- Manifest: https://huggingface.co/litert-community/LFM3-1.7B-Base-LiteRT/blob/main/litertlm_manifest.json
