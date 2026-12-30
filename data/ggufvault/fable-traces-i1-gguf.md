# ggufvault/fable-traces-i1-GGUF

## Resumen
fable-traces-i1-GGUF es el paquete de cuantizaciones GGUF en formato IQ4_XS publicado por ggufvault a partir del modelo base AliesTaha/fable-traces, un modelo de 4.022 millones de parametros derivado de la linea Qwen3 (Qwen/Qwen3-4B-Instruct-2507, arquitectura Qwen3ForCausalLM). El repositorio no contiene pesos originales en safetensors, sino ficheros listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con una ventana de contexto maxima de 262.144 tokens (256K) y plantilla de chat ChatML heredada del modelo base.

La relevancia de esta publicacion es practica: permite desplegar en local un modelo conversacional de 4B con contexto de 256K y soporte declarado de tool calling y razonamiento multi-paso, sin necesidad de GPU de gama alta, gracias a la cuantizacion no lineal IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0. La calibracion se realiza con el corpus bartowski_v6 (mezcla hibrida de chat, herramientas, codigo y cadena de pensamiento), lo que busca minimizar la perdida de calidad en tareas de funcionamiento y razonamiento.

El repositorio se actualizo el 29 de diciembre de 2026, tiene 319 descargas y licencia Apache 2.0. El etiquetado del autor incluye los identificadores qwen3, instruct, conversational y egypt-won, y declara un unico idioma soportado: ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) segun metadatos del Hub |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (iMatrix / i1-GGUF) con tensores de salida y embeddings en Q8_0; los Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuyen en repositorio aparte |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del repo 2,4 GB |
| Modelo base | AliesTaha/fable-traces; linaje upstream Qwen/Qwen3-4B-Instruct-2507 |
| Plantilla de chat | ChatML (2.630 caracteres, compatible con --jinja) |
| Tokens de parada | <|im_end|>, <|im_start|> |
| Valores de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only denso de 4,02B parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en AliesTaha/fable-traces; los datos de entrenamiento del linaje Qwen3-4B-Instruct-2507 tampoco se detallan en la informacion proporcionada. La ventana de contexto declarada es de 262.144 tokens, lo que situa al modelo en el rango de contexto largo dentro de la familia de 4B.

La innovacion tecnica de este repositorio concreto es el proceso de cuantizacion: se aplica el esquema iMatrix de llama.cpp sobre un perfil de tensores protegidos (kaggle_27b_q8) y se mantienen los tensores de salida y de embeddings en Q8_0 para reducir el impacto de la cuantizacion en la perplejidad y en la fidelidad de la generacion. El corpus de calibracion combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo declarado de cubrir de forma estratificada conversacion multiturno, function/tool calling, razonamiento matematico y fragmentos de codigo.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla ChatML y soporte de turnos multi-mensaje (rol system, user y assistant).
- Razonamiento y matematicas, con resultados del modelo base en AIME25, HMMT25, ZebraLogic y GSM8K como parte del corpus de calibracion.
- Generacion de codigo: el corpus de calibracion incluye instrucciones Python y el modelo base reporta resultados en LiveCodeBench, MultiPL-E y Aider-Polyglot.
- Tool calling / function calling mediante el formato XML <tools> y <tool_call> con argumentos JSON incrustado en la plantilla Jinja.
- Razonamiento agente de varios pasos, respaldado por resultados del modelo base en BFCL-v3, TAU1-Retail, TAU1-Airline y TAU2-Retail.
- Cumplimiento de instrucciones (IFEval) y escritura creativa y de formato largo (Creative Writing v3, WritingBench) en las cifras heredadas del modelo base.
- Contexto largo de hasta 262.144 tokens para tareas de resumen, recuperacion y razonamiento sobre documentos extensos.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso
- Asistente conversacional local: el modelo puede gestionar dialogos multiturno con la plantilla ChatML y hasta 262.144 tokens de contexto, desplegado en Ollama o LM Studio sobre un portatil o estacion de trabajo sin GPU dedicada.
- Atencion al cliente automatizada: los resultados de BFCL-v3 y TAU1/TAU2 del modelo base lo hacen util para agentes que consultan sistemas externos mediante tool calling en formato JSON dentro de etiquetas tool_call.
- Procesamiento de documentos extensos: el contexto de 256K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o bases de codigo sin troceado agresivo.
- Generacion y revision de codigo: con un corpus de calibracion que incluye instrucciones Python y un modelo base con resultados en LiveCodeBench v6 y MultiPL-E, puede emplearse en asistentes de autocompletado o explicacion de fragmentos de codigo.
- Razonamiento matematico y resolver de problemas: los resultados del modelo base en AIME25 (47,4) y ZebraLogic (80,2) lo hacen adecuado para ejercicios paso a paso y validacion de cadenas de razonamiento.
- Automatizacion de pipelines de agentes: integrable mediante llamadas a herramientas en entornos tipo Open WebUI o scripts de llama.cpp para tareas de extraccion y clasificacion con pasos encadenados.
- Despliegue en entornos con restricciones de conectividad: al ser un GGUF de 2,4 GB con licencia Apache 2.0, puede distribuirse en entornos aislados y ejecutarse offline en CPU con llama.cpp.

## Benchmarks y rendimiento
Los resultados disponibles corresponden al modelo de referencia Qwen/Qwen3-4B-Instruct-2507 (antes de la cuantizacion) y han sido copiados por el autor del repositorio. No se han publicado mediciones del propio fable-traces-i1-GGUF en la informacion disponible.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | no disponible | 31,6 | 28,1 | 40,4 |

## Requisitos de hardware
- VRAM aproximada para inferencia en IQ4_XS de 4,02B: el repositorio ocupa 2,4 GB, por lo que la memoria de pesos ronda los 2,4-2,8 GB; con la cache KV a contexto 8.192 tokens se situa en torno a 3-4 GB, y crece de forma lineal con la longitud de contexto hasta decenas de GB en el maximo de 262.144 tokens.
- GPU recomendadas para contexto corto o medio: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente; para contextos de 32K o superiores conviene una RTX 4090 (24 GB) o una A100/H100 en despliegues de contexto completo.
- Compatibilidad con GPU de consumo: si, el modelo cabe en GPU de consumo de 6-8 GB o superiores con cuantizacion IQ4_XS, y funcionara tambien en CPU con llama.cpp aunque a menor velocidad.
- Opciones de despliegue: llama.cpp (con flag --jinja para la plantilla ChatML), Ollama, LM Studio, Jan y Open WebUI; el modelo declara compatibilidad con endpoints.
- Latencia y throughput: no disponible; no se han publicado mediciones de tokens por segundo ni de latencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fable-traces-i1-GGUF (esta ficha) | 4,02B | 262.144 tokens | Herederos de Qwen3-4B-Instruct-2507 (MMLU-Pro 69,6; IFEval 83,4) | Apache 2.0 | Hugging Face (GGUF, IQ4_XS) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,0B aprox. (no desglosado) | 262.144 tokens (segun el repositorio base) | MMLU-Pro 69,6; AIME25 47,4; BFCL-v3 61,9 | Apache 2.0 | Hugging Face (safetensors y variantes GGUF de terceros) |
| Qwen3-30B-A3B Non-Thinking | 30B con 3B activos (MoE, segun la nomenclatura) | no disponible en la informacion | MMLU-Pro 69,1; AIME25 21,6; BFCL-v3 58,6 | Apache 2.0 | Hugging Face |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | MMLU-Pro 62,8; AIME25 22,7; BFCL-v3 53,0 | propietaria | API de OpenAI |

La comparativa se apoya en las cifras que el autor del repositorio atribuye a Qwen3-4B-Instruct-2507 y a los modelos de la tabla de referencia; no hay medidas independientes del fable-traces-i1-GGUF en la informacion disponible.

## Limitaciones y advertencias
- Idioma: el repositorio declara unicamente ingles; no hay garantia de calidad en castellano ni en otros idiomas aunque el modelo base pueda responder en ellos.
- Alucinacion: como modelo de 4B denso, mantiene el riesgo habitual de generar contenido factual incorrecto, especialmente en contexto largo donde la atencion se diluye; verificar salidas en tareas sensibles.
- Contexto efectivo: aunque la ventana es de 262.144 tokens, no hay mediciones publicadas de calidad a longitudes extremas ni del coste de memoria KV en el GGUF cuantizado.
- Cuantizacion: IQ4_XS introduce perdida de precision frente a los pesos originales en safetensors; el modelo base cuantizado con IQ4_XS no tiene evaluacion propia publicada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; conviene revisar las licencias heredadas de Qwen3 y de los datasets de calibracion utilizados (incluido GSM8K) si el uso es comercial.
- Etiquetas del repositorio: el tag egypt-won no se explica en la model card; no hay documentacion sobre su significado ni sobre datos asociados.
- Modelo derivado: no se especifica que fine-tuning se aplico sobre Qwen3-4B-Instruct-2507 para obtener AliesTaha/fable-traces, por lo que las cifras de benchmarks heredadas pueden no reflejar el comportamiento real del modelo fino.
- Produccion: al ser un GGUF de terceros, conviene validar la plantilla ChatML y el manejo de tool calling en el runtime elegido (llama.cpp, Ollama, LM Studio) antes de desplegarlo.

## Enlaces
- Repositorio GGUF i1: https://huggingface.co/ggufvault/fable-traces-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio GGUF estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M): https://huggingface.co/ggufvault/fable-traces-GGUF
- Modelo base: https://huggingface.co/AliesTaha/fable-traces
- Lineage upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
