# Nanthasit/sakthai-context-3b-merged-v8.1-GGUF

## Resumen

SakThai Context 3B merged v8.1 (GGUF) es la version cuantizada en formato GGUF de un modelo de 3.000 millones de parametros especializado en tool calling y function calling, obtenido mediante fine-tuning de Qwen2.5-3B-Instruct. Lo desarrolla el usuario Nanthasit y se distribuye en dos cuantizaciones (Q6_K y Q4_K_M) pensadas para ejecucion local con llama.cpp y Ollama. El repositorio principal con los pesos fp16 en safetensors, el tokenizer y los archivos de entrenamiento vive en un repositorio hermano del mismo autor.

El modelo esta orientado a un caso de uso muy concreto: generar llamadas a funciones correctas y bien formadas en tareas de validacion con contexto de 4.096 tokens. Su relevancia practica radica en que permite desplegar un asistente de tool calling en hardware de consumo (CPU o GPU modesta) con un consumo de memoria de entre 2,6 y 4,2 GB, sin depender de APIs externas. La licencia Qwen Research restringe el uso a fines no comerciales, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuracion de referencia en las pruebas del autor) |
| Tipos de cuantizacion | Q6_K (2,54 GB) y Q4_K_M (1,93 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | GGUF (repositorio hermano con fp16 en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, una arquitectura transformer densa de aproximadamente 3.000 millones de parametros, y se ha sometido a un proceso de fine-tuning y fusion (merged) para especializarlo en tool calling. El dataset de entrenamiento declarado es Nanthasit/sakthai-cycle-suite-v1, un conjunto propio del autor orientado a ciclos de generacion y validacion de llamadas a funciones. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura, sino en el proceso de evaluacion y en la publicacion de cuantizaciones verificadas: el autor reporta el rendimiento de cada cuantizacion sobre un conjunto de 62 preguntas de validacion dificiles (54 aciertos en fp16, 53 en Q6_K y 51 en Q4_K_M) y confirma que ninguna de las dos cuantizaciones produjo llamadas rotas o truncadas en las pruebas realizadas con llama.cpp build 13499 a contexto 4.096. No se ha ejecutado la suite completa BFCL.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat.
- Tool calling y function calling: generacion de llamadas a funciones estructuradas, con soporte de plantilla Jinja en llama.cpp (`--jinja`).
- Razonamiento multi-turno dentro de la ventana de 4.096 tokens.
- Integracion con endpoints compatibles con la API de chat completions (llama-cpp-python, llama-server, Ollama).
- Capacidad de ejecucion en CPU y en GPU mediante offload de capas (`n_gpu_layers`).
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Agentes locales de automatizacion: el modelo puede generar llamadas a funciones para ejecutar acciones sobre herramientas locales (ficheros, shell, APIs internas) en un entorno de escritorio o servidor pequeno, gracias a su soporte nativo de function calling y a su bajo consumo de memoria.
- Asistentes de consulta a APIs en prototipos: con 4.096 tokens de contexto y cuantizacion Q4_K_M (1,93 GB), se puede desplegar un asistente que traduzca peticiones en lenguaje natural a llamadas JSON a una API REST en una maquina sin GPU dedicada.
- Evaluacion e investigacion de tecnicas de tool calling: el repositorio incluye 62 preguntas de validacion y respuestas de evaluacion, lo que permite reproducir y comparar el comportamiento de cuantizaciones Q6_K frente a Q4_K_M en un pipeline de investigacion.
- Enrutamiento de intenciones en chatbots: el modelo puede clasificar la intencion del usuario y emitir la llamada a la herramienta correspondiente en flujos de atencion al cliente de dominio acotado, siempre que el uso sea no comercial.
- Automatizacion de tareas de desarrollo en local: integrado via llama-server o llama-cpp-python, puede actuar como backend de un asistente de linea de comandos que invoque scripts o comandos del sistema mediante llamadas a funciones.
- Despliegue en entornos con recursos limitados: al caber en 2,6-4,2 GB de memoria, es adecuado para contenedores, Raspberry Pi de gama alta o portatiles sin GPU, donde modelos de mayor tamano no son viables.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto propio de 62 preguntas de validacion dificiles (no es un benchmark estandar):

| Version | Aciertos sobre 62 preguntas | Memoria usada |
|---|---:|---:|
| fp16 (repositorio principal) | 54 | no disponible |
| Q6_K | 53 | aproximadamente 3,5 a 4,2 GB |
| Q4_K_M | 51 | aproximadamente 3,5 a 4,2 GB |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL completo) en la informacion disponible. El autor indica explicitamente que el modelo no se ha ejecutado en la suite completa BFCL.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 3,5 a 4,2 GB con Q6_K o Q4_K_M segun el autor; una prueba corta con `--cache-ram 0 --no-repack` uso unos 2,6 GB.
- GPU recomendadas: no se especifican modelos concretos; al ser un modelo de 3B cuantizado, cabe en cualquier GPU consumer con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) mediante offload completo de capas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas de VRAM; tambien funciona en CPU pura, que es el entorno en el que el autor realizo las pruebas.
- Opciones de despliegue: llama.cpp (build 13499 probado), llama-server, Ollama y llama-cpp-python. El autor documenta comandos concretos para los tres primeros.
- Latencia y throughput: no disponibles. Las pruebas se realizaron en CPU a contexto 4.096 con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SakThai Context 3B merged v8.1 (GGUF) | 3,09B | 4.096 | Qwen Research (no comercial) | GGUF | Especializado en tool calling, 51-53/62 en validacion propia |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 (segun documentacion de Qwen) | Qwen Research / Apache 2.0 segun version | safetensors, GGUF | Modelo base; contexto mayor, sin especializacion en tool calling |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Contexto mucho mayor, licencia con restricciones comerciales |
| Phi-3.5-mini | 3,8B | 128.000 | MIT | safetensors, GGUF | Contexto mayor y licencia permisiva; no especializado en tool calling |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de resultados de benchmarks comparativos directos con SakThai Context 3B en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial. Cualquier despliegue en produccion comercial requiere autorizacion expresa; revisar LICENSE y NOTICE del repositorio.
- Solo soporta ingles; no hay evaluacion de capacidades multilingues.
- Contexto limitado a 4.096 tokens en la configuracion probada, insuficiente para tareas que requieran documentos largos o historiales extensos.
- Evaluacion limitada a 62 preguntas de validacion propias; no hay resultados en BFCL completo ni en benchmarks estandar, por lo que el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinacion en llamadas a funciones: el autor no reporta tasas de llamadas invalidas mas alla de confirmar que no hubo llamadas rotas o truncadas en sus pruebas.
- Modelo de 3B: capacidad de razonamiento y conocimiento del mundo limitada en comparacion con modelos de mayor tamano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Las cuantizaciones Q4_K_M pierden 2 aciertos frente a fp16 en la validacion propia (51 frente a 54); valorar Q6_K si la memoria lo permite.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1-GGUF
- Repositorio principal (fp16, tokenizer y evaluacion): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- llama.cpp: https://github.com/ggml-org/llama.cpp
