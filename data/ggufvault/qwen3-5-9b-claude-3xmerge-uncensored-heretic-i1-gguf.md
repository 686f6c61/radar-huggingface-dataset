# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF

## Resumen
Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic i1-GGUF es una cuantización en formato GGUF del modelo base xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo base es un merge de tres fuentes sobre la familia Qwen 3.5, con un proceso de edición ("heretic") orientado a reducir negativas y a preservar el comportamiento útil, y con etiquetas de razonamiento y agentes en su model card. La versión aquí descrita está cuantizada con el método no lineal iMatrix en perfil IQ4_XS, con protección Q8_0 en las tensores de embedding y salida, y está pensada para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 9,41B de parámetros totales (el Hub reporta 9.197.093.888) y una arquitectura Qwen3_5ForConditionalGeneration. Su relevancia ahora radica en que combina un tamaño manejable para GPU de consumo con capacidades de razonamiento, código, tool calling y conversación multi-turno, y un ajuste de rechazo extremadamente bajo (1/100 en la referencia del modelo base, frente a 99/100 del merge original). La model card subraya el uso de una plantilla ChatML de Qwen lista para etiquetas think y un template Jinja2 de 7.950 caracteres embebido en el GGUF.

La ficha se centra en la versión cuantizada GGUF que ocupa 6,2 GB en el repositorio, con licencia Apache 2.0 y orientada a despliegues locales sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso; sin datos de MoE) |
| Parametros totales | 9,41B (metadatos del Hub: 9.197.093.888) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (etiqueta long-context en el repo; sin valor numerico) |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil kaggle_27b_q8 con proteccion Q8_0 en output/embedding). Los K-Quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI); libreria declarada: transformers |

## Arquitectura y entrenamiento
La arquitectura es Qwen3_5ForConditionalGeneration, un transformer denso propio de la familia Qwen 3.5, con 9,41B de parametros totales. La cuantizacion se realizo con llama.cpp usando cuantizacion no lineal compacta IQ*, con proteccion Q8_0 en las tensores de embedding y de salida, y un perfil de tensores protegidos denominado kaggle_27b_q8 sobre el corpus de referencia bartowski_v6. El corpus de calibracion es una mezcla estratificada de chat multi-turno, tool calling, matemáticas con cadena de razonamiento y fragmentos de codigo, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

El modelo base procede del merge xtools-at/Qwen3.5-9B-Claude-3xMerge y fue ajustado despues con la tecnica "heretic", que segun la model card opera sobre las capas 16 a 23 (start_layer_index 16, end_layer_index 23) con un neighbor_count de 14, un peso preserve_good_behavior_weight de 0,6496, steer_bad_behavior_weight de 0,0006 y overcorrect_relative_weight de 0,9719. El resultado declarado es una reduccion de negativas de 99/100 a 1/100 con una divergencia KL de 0,0205 respecto al modelo original. Los datasets listados en la model card (armand0e/claude-fable-5-claude-code, lambda/hermes-agent-reasoning-traces, Jackrong/Claude-opus-4.7-TraceInversion-5000x, Jackrong/Claude-opus-4.6-TraceInversion-9000x) corresponden al linaje del modelo base; no se detallan el numero de tokens, composicion exacta ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional con soporte de razonamiento mediante etiquetas think y plantilla ChatML (Qwen / Thinking-Ready) con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Tool calling y function calling nativo via formato `<tool_call>` con argumentos JSON, listo para `--jinja` en llama.cpp.
- Capacidades agenticas y multi-paso, segun las etiquetas agentic y reasoning del repositorio y los datasets de trazas de agentes de Hermes y Claude Code.
- Generacion de codigo y matemáticas, respaldadas por la calibracion con gsm8k y python_code_instructions_18k_alpaca.
- Conversacion multi-turno y contexto largo (etiqueta long-context, sin valor numerico declarado).
- Capacidades multimodales parciales en el template Jinja2 (manejo de image y video con `<|vision_start|>` y `<|vision_end|>`, contadores image_count y video_count), aunque no se confirma soporte multimodal efectivo en este GGUF.
- Sin filtros de rechazo agresivos segun la model card del base (1/100 negativas frente a 99/100 del original), lo que facilita tareas legítimas pero aumenta la responsabilidad de moderacion en el usuario.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y tool calling para consultar CRMs o bases de datos mediante `<tool_call>`, apropiado por su tamano de 9,41B que cabe en GPU de consumo.
- Generacion de codigo en produccion: la calibracion incluye python_code_instructions_18k_alpaca y el modelo soporta tool calling, lo que permite integrarlo en pipelines de CI/CD y asistentes de revisor de codigo.
- Agentes autonomos de proposito general: las etiquetas agentic y los datasets de trazas de Hermes y Claude Code apuntan a un uso como planificador multi-paso con llamadas a herramientas.
- Razonamiento matematico y resolucion de problemas: la calibracion con gsm8k y las etiquetas reasoning permiten usar el modelo para tutorias o resolucion guiada con trazas de pensamiento.
- Despliegue local privado en estaciones de trabajo: el GGUF IQ4_XS de 6,2 GB se ejecuta en Ollama, LM Studio, Jan o llama.cpp sin salir a la nube, adecuado para entornos con requisitos de confidencialidad.
- Asistentes de IDE y autocompletado: el formato GGUF y la compatibilidad con `--jinja` permiten integrarlo en extensiones tipo Continue o similares que hablen con servidores llama.cpp.
- Generacion sin filtros editoriales para investigacion: la reduccion de negativas a 1/100 lo hace interesante para estudios de seguridad y evaluacion de rechazos, siempre con moderacion aguas abajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente las siguientes cifras comparativas del modelo base antes de la cuantizacion:

| Metrica | Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (base) | Qwen3.5-9B-Claude-3xMerge (original) |
|---|---|---|
| Negativas (Refusals) | 1/100 | 99/100 |
| Divergencia KL | 0,0205 | 0 (por definicion) |

Ademas, la model card del base documenta los hiperparametros del ajuste "heretic": start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0,6496, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,9719 y neighbor_count 14. No hay datos de rendimiento comparativo del GGUF IQ4_XS frente al modelo en BF16.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio IQ4_XS ocupa 6,2 GB, por lo que en GPU el consumo de pesos ronda los 6 GB, mas overhead de contexto KV; en CPU con llama.cpp se recomienda al menos 8-10 GB de RAM libre.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 4060 Ti 8 GB, RTX 4070, RTX 3070) y con holgura en 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090).
- GPU recomendadas para mayor rendimiento: RTX 4090, RTX 4080, A10, L4 o superiores; en entornos de servidor, A100 o H100 no son necesarias para este tamano pero permiten mayor paralelismo y contexto.
- Opciones de despliegue: llama.cpp (compilacion con soporte GGUF), Ollama, LM Studio, Jan, Open WebUI, y la libreria declarada transformers en el Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de benchmarks publicados del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic i1-GGUF (este) | 9,41B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Negativas 1/100, cuantizacion iMatrix |
| xtools-at/Qwen3.5-9B-Claude-3xMerge (original) | ~9B | no disponible | no disponible en la informacion | pesos originales | Negativas 99/100; referencia KL 0 |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (base sin cuantizar) | 9,41B | no disponible | apache-2.0 | safetensors | Punto de partida de esta cuantizacion |
| ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF (K-Quants) | 9,41B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo base, cuantizacion K-Quant estatica |

No se han encontrado en la informacion disponible otros modelos de terceros directamente comparables con benchmarks comunes.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la model card; al tratarse de un merge sobre base Qwen 3.5 se heredan los sesgos del modelo original, no documentados aqui.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el ajuste heretic puede incrementar la confianza en respuestas en dominios sensibles al reducir severamente las negativas.
- Limitaciones de contexto o idioma: la longitud de contexto numerica y los idiomas soportados no estan disponibles en la informacion proporcionada; la etiqueta long-context indica soporte, pero sin cifra verificable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las obligaciones de la licencia del modelo base y del merge intermedio, cuyo detalle no figura en la informacion.
- Caveat de cuantizacion: IQ4_XS introduce perdida de calidad respecto al modelo en BF16; la model card declara proteccion Q8_0 en output y embedding, pero no publica evaluaciones de degradacion.
- Caveat de seguridad: la reduccion de negativas a 1/100 y la etiqueta uncensored implican que el modelo puede producir contenido que requiera moderacion aguas abajo; no es adecuado para despliegues publicos sin filtros adicionales.
- El template Jinja2 incluye una identidad ("Qwythos, creado por Empero AI") que puede aparecer en las respuestas si el prompt no la sobreescribe; conviene revisarla antes de usar en produccion.
- Capacidades multimodales inciertas: el template menciona imagenes y video, pero no se confirma soporte efectivo en este GGUF.
- Calidad del repositorio: 0 likes y 2249 descargas en el momento de la consulta; se trata de una cuantizacion de terceros sin revision editorial del autor original.

## Enlaces
- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linea base del merge: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Repositorio de K-Quants estaticos del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
