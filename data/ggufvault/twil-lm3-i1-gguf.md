# ggufvault/TwIL-LM3-i1-GGUF

## Resumen

TwIL-LM3-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo TwIL-LM3, un modelo de lenguaje de 3.080 millones de parametros desarrollado por webAI-Official y cuantizado por ggufvault. El modelo base desciende de HuggingFaceTB/SmolLM3-3B y emplea la arquitectura SmolLM3ForCausalLM, con una ventana de contexto maxima de 65.536 tokens y entrenamiento orientado a logica formal y razonamiento.

Esta variante i1-GGUF se distribuye en cuantizacion IQ4_XS generada con llama.cpp e imatrix, protegiendo tensores de salida y embeddings con Q8_0, y esta lista para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo esta especializado en tareas de razonamiento con cadena de pensamiento: logica formal, matematicas, respuesta a preguntas y llamada a herramientas mediante plantilla ChatML.

Su relevancia actual radica en que ofrece un modelo de 3B con contexto de 64K y capacidad de razonamiento en un unico archivo GGUF de bajo peso (el repositorio completo ocupa 1,8 GB), lo que permite ejecutarlo en equipos de consumo. Los benchmarks publicados por el autor muestran mejoras frente a SmolLM3-3B en logicbench y drop, aunque por debajo de modelos mas grandes como Qwen3-8B en la mayoria de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal, denso) |
| Parametros totales | 3,08B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | IQ4_XS con proteccion Q8_0 en salida/embeddings (iMatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | ChatML (Qwen / thinking-ready), stop tokens `<|im_end|>`, `<|im_start|>` |
| Defaults de generacion | temperature=0.6, top_p=0.95 |
| Corpus de calibracion | bartowski_v6 (chat + tool + code + CoT) |
| Tamano del repo | 1,8 GB |
| Descargas / likes | 624 / 1 |

## Arquitectura y entrenamiento

El modelo base TwIL-LM3 utiliza la arquitectura SmolLM3ForCausalLM, un transformer causal denso de 3,08B parametros con ventana de contexto de 65.536 tokens. La model card del repositorio cuantizado no detalla el numero de capas, dimensiones de atencion ni el total de tokens de entrenamiento.

Segun las etiquetas del autor, el modelo ha sido entrenado o ajustado con tecnicas de LoRA, fusion de modelos (model merging), Wise-FT y aprendizaje por refuerzo con GRPO, con enfasis en logica formal y razonamiento. La plantilla de chat soporta modo thinking (con etiquetas think) y llamada a herramientas. El repositorio cuantizado emplea calibracion con el corpus bartowski_v6, compuesto por el texto de calibracion de Bartowski, OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca, para preservar precision en chat multi-turno, tool calling, matematicas y codigo.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento con cadena de pensamiento y modo thinking configurable mediante la plantilla Jinja.
- Logica formal y razonamiento simbolicо, campo en el que el modelo obtiene su mejor posicion relativa frente a SmolLM3-3B (logicbench 0,7167 frente a 0,6467).
- Matematicas y problemas aritmeticos (gsm8k 0,8733, svamp 0,8500, math500 0,6900).
- Capacidad de seguir instrucciones (ifeval 0,6433).
- Respuesta a preguntas de sentido comun y lectura comprensiva (csqa, strategyqa, drop).
- Soporte de tool calling / function calling mediante formato `<tool_call>` embebido en la plantilla ChatML.
- Modo thinking habilitado por defecto (`enable_thinking = true`).
- Multilingue limitado: unico idioma declarado, ingles.

## Casos de uso

- Asistente de razonamiento logico en herramientas internas: el modelo resuelve problemas de logica formal y sentido comun gracias a su entrenamiento especifico y a la ventana de 65.536 tokens, adecuado para analisis de documentos largos con preguntas encadenadas.
- Resolucion de problemas matematicos educativos: con resultados de 0,8733 en gsm8k y 0,8500 en svamp, puede emplearse en tutoria automatica de aritmetica y algebra basica.
- Agente de llamada a herramientas en entornos locales: la plantilla ChatML incluye formato `<tool_call>` y la calibracion cubre tool calling, lo que permite integrarlo como agente en pipelines locales mediante Ollama o llama.cpp.
- Despliegue en escritorio y portatiles: con 1,8 GB de repositorio y cuantizacion IQ4_XS, cabe en GPU de consumo para aplicaciones de asistente personal offline mediante LM Studio o Jan.
- Generacion de codigo asistida en entornos locales: la calibracion incluye Python Code Instructions, aunque el modelo no es un especialista puro de codigo; util como asistente auxiliar en editores con runtime llama.cpp.
- Clasificacion y extraccion de informacion con cadenas de razonamiento: el modo thinking permite obtener explicaciones intermedias utiles para auditoria de decisiones en tareas de extraccion.
- Prototipado rapido de agentes multi-paso: contexto de 64K y plantilla thinking-ready permiten mantener historiales largos durante tareas multi-paso sin reentrenar.

## Benchmarks y rendimiento

Los valores corresponden a cifras de referencia del modelo base antes de la cuantizacion, copiadas por ggufvault de la model card de webAI-Official/TwIL-LM3:

| Dataset | TwIL-LM3 | SmolLM3-3B base | Llama-3.2-3B | LFM2-2.6B | Qwen3-8B | gpt-oss-120b |
|---|---:|---:|---:|---:|---:|---:|
| gsm8k | 0,8733 | 0,8833 | 0,8300 | 0,8767 | 0,9567 | 0,9767 |
| svamp | 0,8500 | 0,8567 | 0,8200 | 0,9000 | 0,9400 | 0,9400 |
| gsm_symbolic | 0,7567 | 0,7633 | 0,8067 | 0,9767 | 0,8133 | 0,8467 |
| arc_cot | 0,8467 | 0,8400 | 0,7967 | 0,8667 | 0,9633 | 0,9667 |
| logicbench | 0,7167 | 0,6467 | 0,5733 | 0,6267 | 0,8567 | 0,8533 |
| strategyqa | 0,6500 | 0,6333 | 0,6533 | 0,6433 | 0,7400 | 0,7867 |
| drop | 0,7467 | 0,7000 | 0,6733 | 0,6900 | 0,8833 | 0,8500 |
| csqa | 0,7367 | 0,7067 | 0,7500 | 0,7433 | 0,8633 | 0,8367 |
| musr | 0,4957 | 0,4997 | 0,4932 | 0,4867 | 0,6301 | 0,6852 |
| mmlu_redux | 0,6667 | 0,6633 | 0,6000 | 0,7133 | 0,8500 | 0,9467 |
| ifeval | 0,6433 | 0,6767 | 0,7167 | 0,7300 | 0,8400 | 0,7900 |
| rudas_ood | 0,0365 | 0,0209 | 0,0733 | 0,0017 | 0,0468 | 0,0000 |
| bbh_logic | 0,6633 | 0,6667 | 0,5333 | 0,5713 | 0,6367 | 0,9980 |
| math500 | 0,6900 | 0,7000 | 0,4233 | 0,7133 | 0,6100 | 0,8433 |
| macro (10 CoT) | 0,7339 | 0,7193 | 0,6997 | 0,7523 | 0,8493 | 0,8689 |
| macro (14) | 0,6694 | 0,6612 | 0,6245 | 0,6814 | 0,7591 | 0,8086 |
| tok/s | 15880 | 15564 | 16160 | 25230 | 9420 | 3374 |
| mean gen length | 482 | 626 | 510 | ~796 | ~1931 | 801 |
| ans/s | 32,9 | 24,9 | 31,7 | ~31,7 | 4,9 | 4,2 |

No se han publicado numeros de benchmarks especificos para la version cuantizada IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 2,3-2,8 GB para IQ4_XS (3,08B parametros en ~4,25 bits por peso mas overhead de KV cache de contexto). No se proporciona un valor exacto en la model card del repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para IQ4_XS; modelos de 3B suelen ejecutarse con holgura en RTX 3060, RTX 4070, RTX 4090, A100 y H100. No se enumeran GPUs especificas en la informacion disponible.
- Cabe en GPU de consumo: si, con IQ4_XS cabe en GPUs de 4-8 GB. El repositorio completo ocupa 1,8 GB, lo que sugiere pesos principales en ese rango.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card). Tambien soporta transformers sobre el modelo base. vLLM y TGI no se mencionan.
- Latencia y throughput: los valores de 15880 tok/s y 32,9 ans/s publicados corresponden al modelo base en el hardware de evaluacion del autor; no se ofrecen metricas para la version cuantizada IQ4_XS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | macro 14 | Licencia | Disponibilidad GGUF |
|---|---:|---:|---:|---|---|
| TwIL-LM3 (este) | 3,08B | 64K | 0,6694 | other | si (IQ4_XS, k-quants) |
| SmolLM3-3B base | 3B | no disponible en la info | 0,6612 (segun tabla) | no disponible | si, en otros repos |
| Llama-3.2-3B | 3B | no disponible en la info | 0,6245 | no disponible | si, en otros repos |
| LFM2-2.6B | 2,6B | no disponible en la info | 0,6814 | no disponible | no disponible en la info |
| Qwen3-8B | 8B | no disponible en la info | 0,7591 | no disponible | no disponible en la info |

Contexto de la comparativa: en el macro de 14 datasets, TwIL-LM3 supera a SmolLM3-3B y Llama-3.2-3B, pero queda por debajo de LFM2-2.6B y Qwen3-8B. La ventaja principal del modelo es el contexto de 64K en 3B parametros y la especializacion en logica formal y razonamiento con cadena de pensamiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara ningun otro idioma.
- Licencia "other": no queda claro si permite uso comercial sin revisar los terminos del modelo base webAI-Official/TwIL-LM3. Advertencia de produccion.
- Riesgo de alucinacion: como cualquier modelo de 3B, en tareas de conocimiento abierto (mmlu_redux 0,6667) y en datos fuera de distribucion (rudas_ood 0,0365) los resultados son bajos. No usar como fuente de verdad sin verificacion.
- Rendimiento inferior a modelos mas grandes (Qwen3-8B, gpt-oss-120b) en practicamente todos los benchmarks publicados.
- Los benchmarks publicados corresponden al modelo base, no a la version cuantizada IQ4_XS; no hay verificacion independiente del impacto de la cuantizacion en esta ficha.
- El campo "Alcance del recuento de parametros sin verificar" asi como la ausencia de detalles de entrenamiento (tokens totales, composicion exacta) impiden confirmar las cifras de entrenamiento.
- La model card no especifica los datos de sesgo etnico, de genero o cultural; no disponible.
- La plantilla ChatML usa etiquetas de pensamiento (etiquetas think) que deben respetarse en el runtime; prompts mal formados pueden degradar el rendimiento en razonamiento.
- El output de la model card se trunca en el ejemplo de Jinja; conviene revisar la plantilla completa antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/TwIL-LM3-i1-GGUF
- Modelo base: https://huggingface.co/webAI-Official/TwIL-LM3
- Variante con k-quants estandar: https://huggingface.co/ggufvault/TwIL-LM3-GGUF
- Upstream lineage (SmolLM3-3B): https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault
