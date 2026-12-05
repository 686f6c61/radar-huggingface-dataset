# arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4

## Resumen

Hy-Memory-30B-A3B-LibreChat-NVFP4 es un ajuste fino especializado del modelo base `tencent/Hy-Memory-30B-A3B`, desarrollado por el usuario `arvedo` y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de chat o generacion de texto de proposito general: esta entrenado especificamente para operaciones de memoria de LibreChat (`set_memory` y `delete_memory`) y para la generacion de titulos de conversacion en 28 idiomas. Su funcion principal es actuar como modelo maestro (teacher) para generar datos sinteticos destinados al dataset `librememo-v2-synth-factory`.

El modelo parte de una arquitectura MoE (mezcla de expertos) con 30B parametros totales y aproximadamente 3B activos, implementada en la clase `HYV3ForCausalLM` con 48 capas, 128 expertos enrutados con top-8 y un experto compartido adicional. Dispone de una ventana de contexto nativa de 262.144 tokens. El ajuste se realizo mediante un proceso de entrenamiento consciente de cuantizacion (QAT) en NVFP4 nativo, en cuatro fases, y se exporto en formato ModelOpt NVFP4 con un peso total de 17,65 GB distribuido en 49 shards.

La relevancia de este modelo reside en su especializacion extrema y en su formato de cuantizacion FP4, optimizado para GPUs Blackwell (RTX 5090, RTX PRO, DGX Spark, B200) con vLLM. Permite ejecutar operaciones de memoria estructurada y titulacion multilingue con un modelo de 30B en hardware de consumo de gama alta, algo que con precision FP16 requeriria aproximadamente el doble de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (HYV3ForCausalLM), transformer con 48 capas, 128 expertos enrutados top-8 + 1 experto compartido |
| Parametros totales | 17.133.424.512 (segun safetensors); la model card indica 30B totales / ~3B activos |
| Parametros activos | ~3B (indicado en la model card) |
| Longitud de contexto | 262.144 tokens nativo; 220.000 maximo en RTX 5090 de 32 GB |
| Tipos de cuantizacion | NVFP4 nativo (ModelOpt); la familia incluye variantes GGUF (Q4_K_M, Q6_K) y MLX 4-bit en repos separados |
| Idiomas soportados | 28 idiomas (segun la model card); no se detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4, 49 shards, 17,65 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura HYV3 del modelo `tencent/Hy-Memory-30B-A3B`: un transformer MoE con 48 capas, 128 expertos enrutados con activacion top-8 y un experto compartido, con aproximadamente 3B parametros activos por token sobre 30B totales. La ventana de contexto nativa es de 262.144 tokens. El ajuste fino se realizo desde el modelo base Apache 2.0 sin modificar, en cuatro fases de QAT NVFP4 nativo: fase A1 (contexto principal de 4k, 1.525 pasos, mejor val_loss 0,3886), fase A2 (contexto largo de 16k, 205 pasos, val_loss 0,3994), fase B (QAT NVFP4 sobre pesos fusionados, 305 pasos, mejor val_loss 0,3985, entropia de router normalizada 0,9424) y fase B2 (pulido QAT zero-op, 100 pasos, mejor val_loss 0,4006). El resultado se exporto a ModelOpt NVFP4 standalone.

El entrenamiento se centro en dos tareas: generar llamadas a herramientas de memoria de LibreChat (`set_memory(key, value)` y `delete_memory(key)`) con cuerpo de contenido vacio en los turnos de memoria, y generar titulos cortos de conversacion en 28 idiomas respetando formato y escritura. Incorpora un protocolo multi-esfuerzo con `reasoning_effort` de seis niveles (none, xlow, low, medium, high, xhigh) y `memorization_effort` de cinco niveles (none, low, medium, high, xhigh), ambos controlables mediante `chat_template_kwargs` y el system prompt respectivamente. Soporta cuatro esquemas de memoria de LibreChat: `default_6`, `librechat_docs_4`, `alt_valid_keys` y `open_snake_case`.

## Capacidades

- Generacion de llamadas a herramientas de memoria de LibreChat: `set_memory(key, value)` y `delete_memory(key)` con cuerpo de asistente vacio en los turnos de memoria.
- Generacion de titulos de conversacion cortos en 28 idiomas con control de formato y escritura.
- Razonamiento interno con etiquetas think y control de esfuerzo en seis niveles.
- Control de esfuerzo de memorizacion en cinco niveles mediante el system prompt.
- Soporte de multiples esquemas de claves de memoria de LibreChat.
- Salida compatible con endpoints OpenAI a traves de vLLM.
- Capacidad multilingue limitada a las tareas de titulacion y memoria (no a generacion general).
- No soporta tool calling generico, codigo, matematicas ni vision; la model card lo desaconseja explicitamente para esos usos.

## Casos de uso

- Generacion de datos sinteticos para el dataset `librememo-v2-synth-factory`: el modelo produce pares de razonamiento y llamadas de memoria que alimentan el entrenamiento de modelos mas pequenos, aprovechando su condicion de teacher especializado.
- Backend de memoria para LibreChat: integrado en el endpoint de memoria de LibreChat, procesa conversaciones multi-turno y emite llamadas `set_memory`/`delete_memory` con contexto de hasta 262.144 tokens, adecuado para sesiones largas.
- Titulacion automatica de conversaciones: genera titulos cortos y correctos en 28 idiomas respetando el alfabeto de cada idioma, util para interfaces de chat multilingues.
- Evaluacion de sistemas de memoria: sirve como referencia para medir la calidad de extraccion de hechos y preferencias en pipelines de memoria conversacional.
- Destilacion hacia modelos menores: al ser un modelo teacher con esfuerzo configurable, permite generar datos con distintos niveles de razonamiento y memorizacion para entrenar variantes mas ligeras.
- Despliegue en hardware Blackwell de consumo: con 17,65 GB en NVFP4 cabe en una RTX 5090 de 32 GB y permite servir el endpoint de memoria en local sin depender de la nube.
- Investigacion sobre QAT NVFP4: el proceso de cuatro fases y los resultados de validacion documentados lo convierten en un caso de estudio reproducible de cuantizacion consciente de entrenamiento en FP4.

## Benchmarks y rendimiento

Resultados de la validacion Gate 6 sobre 500 muestras estratificadas no vistas, comparando la version v1 con la v2-clean-b2 final:

| Gate | v1 baseline | v2-clean-b2 final |
|---|---|---|
| gate_6a_zero_op | 89,81% (141/157) | 93,06% (134/144) |
| gate_6b_tool_calls (exact match) | 54,49% (91/167) | 63,12% (101/160) |
| gate_6c_reasoning_effort (6 niveles) | 100,0% (500/500) | 99,40% (497/500) |
| gate_6d_titles (formato + escritura) | 91,48% (161/176) | 93,88% (184/196) |
| gate_6e_long_prompt_q4 | 63,49% (80/126) | 69,05% (87/126) |
| gate_6f_multilingual_non_en | 79,57% (374/470) | 83,66% (389/465) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y la model card desaconseja evaluar el modelo en esas tareas por su especializacion.

## Requisitos de hardware

- VRAM estimada: 17,65 GB de pesos en NVFP4; con cache KV en FP8 y contexto completo se recomienda al menos 32 GB.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO Blackwell (48-96 GB), DGX Spark GB10 (128 GB), B200.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con contexto maximo de 220.000 tokens y `--gpu-memory-utilization 0.90`.
- Opciones de despliegue: vLLM con soporte nativo de FP4 Tensor Cores, plugin `hy_v3_v2_reasoning_parser.py` y `--tool-call-parser hy_v3`; variantes GGUF para llama.cpp (`llama-server --jinja -fa on`) y MLX 4-bit para Apple Silicon en repos separados.
- No se especifican latencia ni throughput estimados en la informacion disponible.
- Advertencia de servicio: no fijar `max_tokens` en las peticiones para permitir que el razonamiento y la respuesta se completen de forma natural.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-NVFP4 | 30B totales / ~3B activos | 262.144 | NVFP4 | Apache 2.0 | Memoria LibreChat y titulos |
| tencent/Hy-Memory-30B-A3B (base) | 30B totales / ~3B activos | 262.144 | safetensors (BF16/FP16) | Apache 2.0 | Modelo base generalista |
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / ~3B activos | 262.144 | GGUF Q4_K_M / Q6_K | Apache 2.0 | Misma tarea, hardware universal |
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / ~3B activos | 262.144 | MLX 4-bit | Apache 2.0 | Misma tarea, Apple Silicon |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de generacion general: la model card prohibe explicitamente su uso para conversacion, generacion de texto, codigo o simulacion de chat.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo puede emitir claves o titulos incorrectos en casos limite.
- Limitaciones de idioma: aunque declara 28 idiomas, la validacion multilingue no inglesa alcanza el 83,66%, por debajo del resto de gates.
- La validacion de tool calls en coincidencia exacta es del 63,12%, lo que implica un margen de error relevante en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la especializacion del modelo limita su aplicabilidad fuera de LibreChat.
- Requiere el plugin de parser de razonamiento y el parser de tool calls especificos en vLLM; sin ellos el comportamiento puede degradarse.
- El contexto maximo practico en RTX 5090 se reduce a 220.000 tokens frente a los 262.144 nativos.
- No fijar `max_tokens` en las peticiones; hacerlo trunca el razonamiento y la respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-Memory-30B-A3B
- Dataset de datos sinteticos: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Variante GGUF: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Variante MLX 4-bit: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
