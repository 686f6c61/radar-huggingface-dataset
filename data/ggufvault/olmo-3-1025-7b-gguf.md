# ggufvault/Olmo-3-1025-7B-GGUF

## Resumen

Olmo-3-1025-7B-GGUF es la version cuantizada en formato GGUF del modelo base allenai/Olmo-3-1025-7B, un modelo de lenguaje de 7.300 millones de parametros desarrollado por AllenAI. Esta publicacion, realizada por ggufvault, convierte los pesos originales a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) mediante llama.cpp, lo que permite su despliegue local en entornos con recursos limitados usando Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

El modelo emplea la arquitectura Olmo3ForCausalLM con una ventana de contexto maxima de 65.536 tokens y esta entrenado sobre el dataset allenai/dolma3_mix-6T-1025. Su licencia Apache 2.0 facilita el uso comercial y la modificacion sin restricciones significativas, lo que lo convierte en una alternativa abierta frente a modelos propietarios de tamano similar.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para produccion con una calibracion hibrida multidominio (chat, tool calling, codigo y chain-of-thought) que busca preservar el rendimiento del modelo original tras la compresion. El repositorio ocupa 24,7 GB e incluye unicamente variantes estaticas K-Quant; las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) se distribuyen en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado (i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (via llama.cpp) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura Olmo3ForCausalLM, un transformer causal decoder-only con 7.300 millones de parametros. La ventana de contexto alcanza los 65.536 tokens. El entrenamiento se realizo sobre el dataset allenai/dolma3_mix-6T-1025, cuyo nombre sugiere una mezcla de aproximadamente 6 billones de tokens; no se dispone de mas detalles sobre la composicion del dataset, el numero exacto de tokens procesados ni si se aplicaron fases de RLHF o DPO.

La version aqui descrita es una conversion a GGUF mediante llama.cpp con cuantizacion estatica K-Quant. El proceso de calibracion emplea el corpus bartowski_v6 Hybrid (chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada multidominio busca minimizar la degradacion en tareas de conversacion multi-turno, llamada a funciones, matematicas con razonamiento en cadena y generacion de codigo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento matematico y chain-of-thought (el corpus de calibracion incluye GSM8K).
- Generacion de codigo, evaluada con HumanEval, MBPP, BigCodeBench, DeepSeek LeetCode y MultiPL.
- Soporte de tool calling y function calling (presente en el corpus de calibracion).
- Razonamiento de multiples pasos y capacidad de agentes, reflejada en los benchmarks BBH y MMLU Pro.
- Comprension lectora y respuesta a preguntas (SQuAD, DROP, NaturalQs, CoQA, Jeopardy).
- Razonamiento de sentido comun (HellaSwag, Winogrande, PIQA, SocialIQA) y conocimiento STEM/humanidades (MMLU, ARC, SciQ, MedMCQA, MedQA).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en editores o IDEs mediante Ollama o llama.cpp para autocompletar codigo y generar funciones en Python y otros lenguajes, con resultados de referencia de 71,7 en HumanEval en el modelo base antes de cuantizar (segun la tabla de benchmarks copiada de allenai).
- Automatizacion de atencion al cliente: con 65.536 tokens de contexto puede mantener conversaciones multi-turno extensas y recordar el historial completo de una sesion sin truncamiento agresivo.
- Agentes con llamada a herramientas: el soporte de tool calling y el entrenamiento en chain-of-thought lo hacen adecuado para pipelines donde el modelo decide que funcion invocar, por ejemplo en integraciones con APIs internas o flujos de automatizacion.
- Procesamiento de documentos largos en local: la ventana de 64K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos sin enviar datos a servicios en la nube, algo relevante por privacidad y cumplimiento.
- Razonamiento matematico asistido: con el corpus de calibracion que incluye GSM8K, el modelo puede resolver problemas aritmeticos paso a paso en entornos educativos o de analisis financiero basico.
- Evaluacion de modelos y reproducibilidad: al ser Apache 2.0 y con cuantizaciones publicadas, investigadores pueden replicar resultados de benchmarks en hardware consumer y comparar el efecto de cada nivel de cuantizacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q4_K_M y Q5_K_M caben en memoria RAM de equipos convencionales, permitiendo prototipos de generacion de texto en entornos sin acelerador.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base allenai/Olmo-3-1025-7B antes de la cuantizacion, copiados de la model card del autor. No hay datos especificos sobre el impacto de las cuantizaciones GGUF en el rendimiento.

| Modelo | Olmo 3-Eval Math | BigCodeBench | HumanEval | DS 1000 | MBPP | MMLU STEM | MMLU Humanities | MMLU Social Sci. | MMLU Other | BBH | MMLU Pro MC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Marin-8B | 39,6 | 21,5 | 31,6 | 16,5 | 36,5 | 58,1 | 71,4 | 77,4 | 68,3 | 75,9 | 55,6 |
| Apertus-8B | 29,2 | 20,9 | 21,6 | 11,8 | 33,5 | 52,4 | 67,8 | 74,7 | 66,1 | 69,0 | 48,1 |
| OLMo 2-7B | 41,7 | 8,8 | 16,3 | 10,1 | 21,2 | 53,2 | 67,9 | 73,1 | 65,2 | 72,4 | 49,6 |
| Qwen3-8B | 67,2 | 42,5 | 71,7 | 33,1 | 66,2 | 76,7 | 78,6 | 84,8 | 76,8 | 71,1 | 76,5 |
| Nemotron MiniD 8B | 49,8 | 43,2 | 71,7 | 30,3 | 62,3 | 71,1 | 78,0 | 82,2 | 73,8 | 71,8 | 77,0 |
| Gemma-2-9B | 48,8 | 30,9 | 40,0 | 28,4 | 49,1 | 62,8 | 74,5 | 82,9 | 74,2 | 75,6 | 68,8 |
| Qwen-2.5-7B | 60,7 | 39,7 | 66,1 | 35,2 | 55,4 | 67,6 | 76,2 | 83,0 | 74,4 | 67,5 | 54,7 |
| Llama-3.1-8B | 36,9 | 30,7 | 40,4 | 22,2 | 12,1 | 55,7 | 70,1 | 75,5 | 69,1 | 67,5 | 54,7 |

Nota: la tabla anterior reproduce una seleccion de columnas de la tabla publicada en la model card de allenai/Olmo-3-1025-7B. No aparecen los valores de Olmo-3-1025-7B en la informacion disponible; la fila OLMo 2-7B corresponde a la generacion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion y para 7,30B de parametros: aproximadamente 8,5 GB para Q8_0, 6,5 GB para Q6_K, 5,5 GB para Q5_K_M y 4,5 GB para Q4_K_M (estimaciones orientativas; no se han publicado cifras oficiales).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para las variantes de mayor precision (Q8_0 o Q6_K) y para procesar contextos proximos a 64K; RTX 3090 o RTX 4080 suficientes para Q5_K_M y Q4_K_M.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para Q4_K_M y Q5_K_M; 12 GB o mas para Q8_0 con contextos moderados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Los tags incluyen compatibilidad con endpoints; no se indica soporte especifico de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 24,7 GB, correspondiente al conjunto de todas las cuantizaciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Idiomas |
|---|---|---|---|---|---|
| Olmo-3-1025-7B-GGUF | 7,30B | 65.536 | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Ingles |
| Qwen-2.5-7B | 7,6B aprox. | no disponible en esta ficha | Apache 2.0 (segun el ecosistema Qwen) | Si, ampliamente disponible | Multilingue |
| Llama-3.1-8B | 8,0B aprox. | 128K segun especificaciones publicas | Licencia Llama 3.1 Community | Si | Multilingue |
| Gemma-2-9B | 9,2B aprox. | 8K segun especificaciones publicas | Gemma Terms of Use | Si | Multilingue |
| OLMo 2-7B | 7,0B aprox. | no disponible en esta ficha | Apache 2.0 | Si | Ingles |

En rendimiento de benchmarks, segun la tabla copiada de la model card, Qwen-2.5-7B, Qwen3-8B y Nemotron MiniD 8B superan a OLMo 2-7B y a Llama-3.1-8B en la mayoria de columnas; Olmo-3-1025-7B no tiene fila propia en la informacion disponible, por lo que no se puede establecer su posicion exacta frente a estas alternativas. En licencia, Apache 2.0 es mas permisiva que la licencia Llama 3.1 Community y los terminos de Gemma. En contexto, 65.536 tokens supera las ventanas por defecto de OLMo 2-7B y Gemma-2-9B, aunque queda por debajo de los 128K de Llama-3.1-8B. En idiomas, Olmo-3 se limita al ingles, mientras que Qwen y Llama ofrecen soporte multilingue amplio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre un dataset web a gran escala, cabe esperar sesgos habituales de corpus como Dolma, aunque no se detallan.
- Riesgo de alucinacion: presente como en cualquier LLM de 7B; la cuantizacion Q4_K_M y Q5_K_M puede incrementar ligeramente la degradacion en tareas de razonamiento y generacion de codigo frente a Q8_0, aunque no hay mediciones publicadas.
- Limitacion de idioma: el modelo solo soporta ingles de forma declarada; no se garantiza la calidad en castellano u otros idiomas.
- Contexto: 65.536 tokens, aunque en la practica puede degradarse la atencion en la parte final de ventanas largas; no hay mediciones especificas de long-context en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales. Debe conservarse el aviso de licencia del modelo base allenai/Olmo-3-1025-7B y de la cuantizacion.
- Caveat de produccion: los archivos son cuantizaciones estaticas K-Quant; no se han publicado evaluaciones del impacto de las cuantizaciones sobre benchmarks, por lo que conviene validar en el dominio concreto antes de desplegar.
- El contenido de la model card incluye etiquetas HTML e insignias de terceros; no afectan a la funcionalidad pero conviene tenerlas en cuenta al reutilizar el README.
- El repositorio pesa 24,7 GB, por lo que la descarga completa puede ser lenta; puede descargarse solo el archivo de cuantizacion deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Olmo-3-1025-7B-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Cuantizaciones iMatrix separadas: https://huggingface.co/ggufvault/Olmo-3-1025-7B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: allenai/dolma3_mix-6T-1025 (referenciado en los metadatos)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibracion: bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (referenciados en la model card)
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
