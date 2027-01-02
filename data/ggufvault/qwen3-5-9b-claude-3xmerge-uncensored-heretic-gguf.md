# ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF

## Resumen

Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic, publicada por ggufvault el 20 de diciembre de 2026. Se trata de un merge de tres variantes derivadas de la familia Qwen3.5 de aproximadamente 9.200 millones de parametros (9,41B segun la model card), orientado a razonamiento, generacion de codigo y flujos agenticos, con soporte de vision mediante proyector multimodal (mmproj).

El paquete GGUF anade cuantizaciones estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp sobre un corpus de calibracion hibrido (bartowski_v6) que mezcla chat multi-turno, tool calling, codigo y cadenas de razonamiento. El modelo base procede de una linea de merges con datos de trazas tipo Claude (claude-fable-5-claude-code, hermes-agent-reasoning-traces, Claude-opus-4.6/4.7-TraceInversion) y se distingue por una modificacion de pesos que reduce drásticamente las negativas a responder (1/100 frente a 99/100 del modelo original segun la model card), con un coste medido de divergencia KL de 0,0205.

Es relevante ahora porque permite ejecutar localmente en equipos de consumo un modelo multimodal de casi 9.400 millones de parametros con cuantizaciones de 4 a 6 bits, listo para Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin depender de APIs cerradas. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision, segun el identificador de arquitectura de la model card) |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 9,41B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quant estatico con llama.cpp); variantes IQ4_NL, IQ4_XS, IQ3_M en el repo hermano -i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos: tamano del repositorio 22,6 GB; plantilla de chat ChatML con soporte de etiquetas think, de 7.950 caracteres y compatible con `--jinja`; corpus de calibracion bartowski_v6 (Bartowski calibration_datav5 + teknium/OpenHermes-2.5 + openai/gsm8k + iamtarun/python_code_instructions_18k_alpaca).

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con identificador de arquitectura Qwen3_5ForConditionalGeneration, que combina un lenguaje base de ~9.200 millones de parametros con un proyecto de vision para tareas image-text-to-text. Los pesos se han obtenido mediante un merge triple de tres variantes del modelo Qwen3.5-9B afinadas con datos de trazas de razonamiento tipo Claude y posteriormente modificadas para suprimir comportamientos de rechazo (la model card denomina a este proceso "heretic"). Los hiperparametros publicados de esa modificacion de capas son: start_layer_index 16, end_layer_index 23, preserve_good_behavior_weight 0,6496, steer_bad_behavior_weight 0,0006, overcorrect_relative_weight 0,9719 y neighbor_count 14.

La cuantizacion a GGUF es de tipo K-quant estatico generada con llama.cpp, con un corpus de calibracion estratificado en cuatro dominios (chat, tool calling, matematicas con cadena de pensamiento y codigo). El modelo base declara su uso con conjuntos de datos de trazas como armand0e/claude-fable-5-claude-code, lambda/hermes-agent-reasoning-traces y las series Jackrong/Claude-opus-4.6 y 4.7 TraceInversion, lo que indica un enfasis en razonamiento agentico, llamadas a funciones y generacion de codigo. No se dispone de numero de tokens de entrenamiento, mezcla exacta del dataset del upstream ni si hubo RLHF o DPO; la unica evolucion post-entrenamiento documentada es la modificación de pesos para reducir rechazos.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito mediante etiquetas think integradas en la plantilla de chat.
- Generacion de codigo y depuracion, respaldada por el corpus de calibracion con python_code_instructions y los datasets de trazas de codigo.
- Tool calling y function calling: la model card documenta el formato `<tools>` y `<tool_call>` en la plantilla.
- Flujos agenticos y razonamiento de multiples pasos, derivados de los datasets hermes-agent-reasoning-traces y las trazas Claude-opus.
- Capacidades multimodal: procesado de imagen y texto con proyector mmproj (pipeline image-text-to-text).
- Soporte de video en la plantilla Jinja (marcadores `video`), aunque no se detalla el modelo que lo implementa.
- Matematicas y problemas aritmeticos por cadena de pensamiento (corpus gsm8k en calibracion).
- Disponibilidad para despliegue compatible con endpoints.

## Casos de uso

- Atencion al cliente automatizada: la plantilla ChatML con etiquetas think permite conversaciones multi-turno con razonamiento antes de responder; la modificacion de pesos que reduce rechazos a 1/100 evita respuestas de negativa innecesarias en consultas legitimas. La longitud de contexto no esta documentada, por lo que hay que validarla antes de produccion.
- Asistente de codigo en local: el modelo generado con datos de trazas de Claude-opus y calibrado con codigo Python puede integrarse en editores o pipelines CI/CD, ejecutando en Ollama o llama.cpp sin salida a APIs externas.
- Agente con herramientas en entornos controlados: el formato `<tool_call>` documentado permite orquestar agentes que llaman funciones, lo que encaja con tareas de automatizacion como consulta de bases de datos, calendarios o ejecucion controlada de scripts.
- Analisis de imagenes y documentos con texto: al ser un modelo image-text-to-text con mmproj puede extraer informacion de capturas, diagramas o documentos escaneados junto a preguntas en lenguaje natural.
- Prototipado de investigacion en seguridad de modelos: el interes de sus autores por la supresion de rechazos (datos cuantitativos de refusals y KL) lo convierte en una linea base controlada para estudios comparativos sobre alineamiento y comportamiento.
- Despliegue en puestos de trabajo sin internet: las cuantizaciones Q4_K_M y Q5_K_M, junto con las variantes IQ, permiten ejecutar el modelo en estaciones con GPU consumer o incluso CPU mediante llama.cpp, util para entornos aislados o con restricciones de datos.

## Benchmarks y rendimiento

La informacion proporcionada unicamente incluye metricas del proceso de modificacion de pesos, no benchmarks clasicos de lenguaje:

| Metrica | Este modelo | Modelo original (xtools-at/Qwen3.5-9B-Claude-3xMerge) |
|---|---|---|
| Refusals | 1/100 | 99/100 |
| KL divergence | 0.0205 | 0 (por definicion) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 22,6 GB. Con cuantizaciones de 4 a 6 bits, un modelo de ~9.200 millones de parametros suele situarse entre 5 y 7 GB de pesos, por lo que cabe en GPUs consumer de 8-12 GB de VRAM, aunque este dato no esta confirmado en la ficha.
- GPU recomendadas: no se indican en la documentacion. El pipeline y los formatos GGUF son compatibles con inferencia en CPU y GPU; como referencia practica, la carga de la cuantizacion es ligera frente a GPU de datacenter (A100, H100), y son ejecutables en RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 o superiores, pero estas recomendaciones no proceden de la informacion proporcionada.
- Consumer GPU: es viable en tarjetas de 8-12 GB segun el formato GGUF y la cuantizacion elegida; no hay datos oficiales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de la libreria transformers y endpoints compatibles declarados en los tags. Las variantes IQ requieren llama.cpp reciente con soporte de iMatrix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de este modelo que permitan una comparativa cuantitativa. Comparativa cualitativa basada en la misma familia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF | 9,20B (9,41B segun model card) | no disponible | 1/100 rechazos; KL 0,0205 | Apache 2.0 | GGUF, Ollama, llama.cpp, LM Studio |
| xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic (original) | 9,20B | no disponible | 1/100 rechazos; KL 0,0205 | Apache 2.0 | safetensors |
| xtools-at/Qwen3.5-9B-Claude-3xMerge | 9,20B | no disponible | 99/100 rechazos | Apache 2.0 | safetensors |
| ggufvault/...-i1-GGUF (variante IQ) | 9,20B | no disponible | no disponible | Apache 2.0 | GGUF con iQuants |

No se dispone de modelos comparables fuera de esta lineup con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el modelo se calibrado con datos generados de ChatGPT/Claude y mix OpenHermes, por lo que puede arrastrar sesgos de esas fuentes.
- Riesgo de alucinacion: no existe una evaluacion de fidelidad; la combinacion de modificacion de pesos para suprimir rechazos y cuantizacion a 4-6 bits puede aumentar el riesgo de respuestas incorrectas o no verificadas.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni lista de idiomas soportados. El chat template esta en ingles; el comportamiento en castellano no esta verificado.
- Restricciones de licencia: se declara Apache 2.0, pero los datasets de entrenamiento (trazas de Claude-opus, hermes-agent-reasoning-traces) tienen condiciones propias que no se detallan; la licencia del modelo base y de los datos de trazas debe revisarse antes de un uso comercial.
- Caveats de produccion: el aviso de "UNCENSORED" y "heretic" implica que el sistema de seguridad original ha sido alterado; no se recomienda su despliegue en aplicaciones orientadas al publico sin filtros adicionales. Ademas, la cuantizacion estatica introduce degradacion respecto a los pesos originales, y los datos de contexto y benchmarks no estan disponibles para validar el comportamiento real en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic
- Linea upstream: https://huggingface.co/xtools-at/Qwen3.5-9B-Claude-3xMerge
- Variante IQ: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-3xMerge-UNCENSORED-heretic-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de codigo de calibracion: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset OpenHermes: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Trazas de razonamiento: https://huggingface.co/datasets/armand0e/claude-fable-5-claude-code, https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces, https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x, https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x
