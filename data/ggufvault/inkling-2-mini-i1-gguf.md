# ggufvault/Inkling-2-Mini-i1-GGUF

## Resumen
Inkling-2-Mini-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Inkling-2-Mini, desarrollado por Thinking Machines. Esta publicada por el usuario ggufvault bajo la edicion i1-GGUF, que emplea cuantizacion ponderada por matriz de importancia (imatrix) en el esquema IQ4_NL y se ejecuta con llama.cpp. El modelo base tiene 26.070.385.152 parametros (26,39 B segun la model card), una arquitectura MoE propia (`Inkling2LoopForConditionalGeneration`, tipo `inkling2_loop`) y soporta entradas de texto e imagen segun sus etiquetas.

La relevancia de esta ficha reside en que permite ejecutar de forma local un modelo MoE de unos 26 B parametros con cuantizacion de 4 bits, orientado a conversacion, llamadas a herramientas y razonamiento con control explicito del esfuerzo de pensamiento. El repositorio ocupa 15,4 GB e incluye el fichero de calibracion `imatrix.dat`, el chat template Jinja2 y resultados de evaluacion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE, clase `Inkling2LoopForConditionalGeneration` (tipo `inkling2_loop`), multimodal texto-imagen |
| Parametros totales | 26.070.385.152 (26,39 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL con imatrix (esta ficha); Q8_0, Q6_K, Q5_K_M y Q4_K_M en ggufvault/Inkling-2-Mini-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Mixture of Experts identificada como `Inkling2LoopForConditionalGeneration` (`inkling2_loop`). Los metadatos del Hub indican un total de 26.070.385.152 parametros, si bien no se detalla el numero de parametros activos por token ni el numero de expertos. La model card incluye etiquetas de imagen-texto a texto, por lo que el modelo admite entradas multimodales. El repositorio base es `thinkingmachines/Inkling-2-Mini` y la linea ascendente es `thinkingmachines/Inkling-2-Mini-Base`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Lo que si documenta esta distribucion es el proceso de cuantizacion: se aplico una matriz de importancia (`imatrix.dat`, corpus de calibracion `bartowski_v6`) combinando chat multiturno, llamadas a herramientas, cadenas de razonamiento matematico y codigo. La calibracion combina el dataset `calibration_datav5.txt` de Bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion emplea tensores bloqueados a 8 bits (`kaggle_27b_q8`) y se ofrecen resultados de evaluacion. El template de chat define niveles de esfuerzo de razonamiento (`none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`) y declaracion de herramientas en XML mediante `tool_declare`.

## Capacidades
- Generacion de texto conversacional multiturno con plantilla de chat Jinja2 embebida en el GGUF.
- Razonamiento con nivel de esfuerzo configurable (de 0,0 a 0,99) mediante el parametro `reasoning_effort`.
- Llamadas a funciones y herramientas declaradas en el prompt (`tool_declare`) con mensajes de rol `tool`.
- Entradas de imagen junto a texto (etiqueta `image-text-to-text`).
- Codigo, matematicas y cadenas de razonamiento, segun los corpus usados en la calibracion.
- Compatible con endpoints y despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Asistente conversacional local: el chat template con roles y plantilla de herramientas permite mantener dialogos multiturno con estado, y la cuantizacion IQ4_NL reduce el coste de memoria frente a los pesos completos.
- Agentes con llamadas a herramientas: el formato `tool_declare` en XML y los mensajes de rol `tool` lo hacen adecuado para agentes que invocan APIs y encadenan pasos.
- Razonamiento ajustable: el parametro `reasoning_effort` permite reducir la profundidad de razonamiento en tareas simples y aumentarla en tareas de matematicas o analisis.
- Generacion de codigo asistida en entornos sin conexion: su calibracion incluye instrucciones de codigo Python, y el formato GGUF se ejecuta en llama.cpp y LM Studio.
- Analisis de imagenes con texto: la capacidad de imagen-texto a texto permite describir o consultar sobre imagenes en pipelines locales.
- Integracion en Open WebUI o Jan: al estar empaquetado en GGUF con plantilla Jinja2, se puede desplegar en interfaces de chat de escritorio para uso interno.
- Despliegue en entornos con GPU limitada: al ser MoE, el modelo puede servir a varios usuarios desde un solo nodo con cuantizacion de 4 bits.

## Benchmarks y rendimiento
La model card menciona que se incluyen resultados de evaluacion, pero no se publican cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con IQ4_NL el repositorio ocupa 15,4 GB; la inferencia completa en memoria requiere al menos esa cifra mas margen para contexto y capas no cuantizadas, del orden de 17-20 GB.
- Pesos completos de 26 B en bf16/fp16 requeririan aproximadamente 52 GB de VRAM.
- GPU recomendadas para cuantizacion IQ4_NL: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, una RTX 4090 de 24 GB puede alojar los pesos, pero el contexto y los buffers pueden forzar descarga a CPU.
- Cabe en GPU consumer con 24 GB solo si se limita el contexto o se usa offloading parcial; en RTX 3090/4090 de 24 GB, con precaucion.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; se recomienda `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-i1-GGUF | 26,39 B (MoE) | IQ4_NL imatrix | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,39 B (MoE) | bf16/fp16 | no disponible | Apache 2.0 | Hugging Face |
| ggufvault/Inkling-2-Mini-GGUF | 26,39 B (MoE) | Q8_0, Q6_K, Q5_K_M, Q4_K_M | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Como todo modelo generativo, existe riesgo de alucinacion; los resultados de evaluacion incluidos no se detallan numericamente, por lo que la calidad real debe validarse.
- Idiomas soportados no disponibles: la calibracion esta mayoritariamente en ingles, por lo que el rendimiento en castellano puede ser inferior.
- La cuantizacion a 4 bits puede degradar el rendimiento en tareas de razonamiento largo o codigo de precision; para esos casos se recomienda la edicion Q8_0 o Q6_K de ggufvault/Inkling-2-Mini-GGUF.
- La licencia Apache 2.0 permite uso comercial y modificaciones; no obstante, se debe verificar el cumplimiento con la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad sobre la calidad de la cuantizacion.
- El chat template exige `--jinja`; su uso sin la bandera puede romper el formato de turnos y herramientas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Inkling-2-Mini-i1-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Linea base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Cuantizaciones K-Quants: https://huggingface.co/ggufvault/Inkling-2-Mini-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/Inkling-2-Mini-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
