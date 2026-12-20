# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, publicada por el usuario ggufvault. Se trata de un merge de tres variantes derivadas de la familia Qwen 3.5 (arquitectura Qwen3_5ForConditionalGeneration, 9.197 millones de parametros segun metadatos del Hub, 9.41B segun la model card) con tecnicas de "abliteracion" o "heretic" para reducir los rechazos del modelo original. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal con vision.

El modelo combina pesos de Qwen 3.5 con trazas de razonamiento y codigo extraidas de datasets como claude-fable-5-claude-code, hermes-agent-reasoning-traces y las series TraceInversion de Jackrong (Claude-opus-4.7 y 4.6). La cuantizacion Q4_K_M reduce el tamano del repositorio a 7.2 GB, permitiendo ejecucion local en GPU de consumo mediante llama.cpp, Ollama, LM Studio o Jan.

Su relevancia radica en ofrecer una alternativa desacoplada de filtros de seguridad (con 1/100 rechazos frente a 99/100 del modelo original) para casos de investigacion en agentes, razonamiento y generacion de codigo, manteniendo una licencia Apache 2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9.197.093.888 (metadatos Hub) / 9.41B (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tag "long-context" sin cifra concreta) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-Quants via llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con chat template ChatML embebido, 7.950 caracteres) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen 3.5 con 9.41B de parametros, capaz de procesar texto e imagenes (pipeline image-text-to-text). La variante "Claude-3xMerge" combina tres modelos derivados entrenados sobre trazas de razonamiento y codigo de estilo Claude (datasets claude-fable-5-claude-code, hermes-agent-reasoning-traces, Claude-opus-4.7-TraceInversion-5000x y Claude-opus-4.6-TraceInversion-9000x). Sobre esa mezcla se aplico una tecnica de edicion de pesos tipo "abliteracion" o "heretic" para reducir la tasa de rechazos.

Los parametros de la edicion publicados en la model card son: start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0.6496, steer_bad_behavior_weight 0.0006, overcorrect_relative_weight 0.9719, neighbor_count 14. El resultado reportado es una reduccion de rechazos de 99/100 a 1/100 con una divergencia KL de 0.0205 respecto al modelo sin editar, lo que sugiere una modificacion localizada en capas intermedias (16-23) con impacto controlado en el comportamiento general.

La cuantizacion GGUF se realizo con llama.cpp usando K-Quants estaticos, e incluye el chat template ChatML de Qwen embebido en el tokenizer. El template menciona soporte de imagenes y videos con tokens especiales de vision (`vision_start`, `image_pad`, `vision_end`) y tool calling mediante etiquetas `tool_call`.

## Capacidades

- Generacion de texto y conversacion multi-turno con formato ChatML.
- Razonamiento multi-paso (modo "thinking-ready" segun el chat template).
- Generacion de codigo, con entrenamiento especifico sobre trazas de codigo estilo Claude.
- Capacidades agenticas y tool calling / function calling con formato JSON estructurado.
- Vision: procesamiento de imagenes y videos mediante tokens de vision dedicados.
- Contexto largo (tag "long-context", sin cifra concreta publicada).
- Comportamiento "uncensored": tasa de rechazos reducida a 1/100 segun la model card.
- Compatibilidad con endpoints y runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos (pedidos, tickets), evitando rechazos innecesarios en consultas legitimas que modelos filtrados bloquean.
- Generacion de codigo en produccion: soporta tool calling en formato `tool_call` JSON, integrable en pipelines CI/CD para generar tests, parchear codigo o asistir en revisiones.
- Agentes autonomos de investigacion: las trazas de razonamiento de Claude y Hermes incluidas en el entrenamiento lo hacen adecuado para tareas multi-paso con uso de herramientas (busqueda, ejecucion de codigo, navegacion).
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en local sin enviar datos a la nube.
- Asistente local de escritorio con LM Studio u Ollama: al caber en 7.2 GB en Q4_K_M, puede ejecutarse en un portatil con GPU de consumo para tareas de redaccion, resumen y traduccion.
- Entorno de investigacion en seguridad de IA: la reduccion controlada de rechazos (1/100 con KL 0.0205) permite estudiar el comportamiento de modelos sin filtros en tareas de red-teaming o evaluacion de sesgos.
- Generacion de codigo en IDE local (por ejemplo, con extensiones que consumen endpoints GGUF): util para desarrolladores que requieren asistencia sin conexion y sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de edicion de comportamiento:

| Metrica | Este modelo | Modelo original (Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Rechazos | 1/100 | 99/100 |
| Divergencia KL | 0.0205 | 0 (por definicion) |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 6-7 GB (pesos) mas overhead de contexto; en torno a 8-10 GB con contexto largo.
- En Q8_0 el modelo rondaria los 10-12 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q4_K_M con contexto amplio; RTX 3060 12 GB o RTX 4060 Ti 16 GB como minimo comodo; A100/H100 solo si se requiere throughput alto o contexto muy largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (Q4_K_M) y 12 GB o mas (Q5_K_M/Q6_K).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (GGUF) | 9.41B | no disponible | Si | Apache 2.0 | Version sin filtros, 1/100 rechazos |
| Qwen3.5-9B-Claude-3xMerge (base sin heretic) | 9.41B | no disponible | Si | Apache 2.0 | Modelo original, 99/100 rechazos |
| Qwen 3.5 9B oficial | ~9B | no disponible | no disponible | no disponible | Referencia de la familia; no se dispone de datos comparativos en la informacion |
| Otros GGUF Q4_K_M de 9B (Llama, Mistral) | ~9B | no disponible | no disponible | variable | No disponibles datos concretos en la informacion |

No se dispone de datos de benchmarks que permitan una comparativa cuantitativa solida con alternativas.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar filtros de seguridad ("uncensored" / "heretic"). Puede generar contenido sensible, ofensivo o inapropiado en contextos donde otros modelos rechazarian la peticion. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: inherente a los modelos de 9B; no se han publicado evaluaciones de fidelidad factual.
- La edicion de pesos en capas 16-23 puede degradar capacidades especificas no medidas por la metrica de rechazos; la divergencia KL de 0.0205 es baja pero no nula.
- No se especifican idiomas soportados; el entrenamiento con trazas de Claude sugiere predominancia de ingles, con soporte multilingue desconocido.
- La longitud de contexto no esta cuantificada; el tag "long-context" no garantiza un valor concreto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias condiciones (no verificadas en la informacion disponible).
- El modelo se publico el 2026-12-20 con 0 descargas y 0 likes; no hay evidencia comunitaria de calidad ni validacion independiente.
- La identidad declarada en el chat template ("Qwythos, creado por Empero AI") no coincide con la ascendencia Qwen/Claude del modelo; puede generar respuestas inconsistentes sobre su propia identidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset armand0e/claude-fable-5-claude-code: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code
- Dataset lambda/hermes-agent-reasoning-traces: https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
- Dataset Jackrong/Claude-opus-4.7-TraceInversion-5000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x
- Dataset Jackrong/Claude-opus-4.6-TraceInversion-9000x: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
