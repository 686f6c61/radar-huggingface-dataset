# ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF

## Resumen

AmphionLive-VoiceControl-9B-i1-GGUF es la edicion cuantizada en formato GGUF del modelo AmphionLive-VoiceControl-9B, publicado por ggufvault. Se trata de un modelo de generacion de texto de 8,95 mil millones de parametros, derivado de la linea Qwen3.5 y construido sobre XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, orientado a control por voz, tool calling y razonamiento multi-paso.

La relevancia de esta variante concreta esta en su empaquetado: emplea cuantizacion no lineal del tipo IQ (concretamente IQ4_NL e IQ4_XS) generada con la metodologia imatrix de llama.cpp y una matriz de calibracion hibrida que mezcla chat multi-turno, llamadas a herramientas, codigo y razonamiento. Esto permite ejecutar un modelo de 9B con ventana de contexto de 256K en hardware local mediante Ollama, llama.cpp o LM Studio, manteniendo protegidos en Q8_0 los tensores de embedding y de salida.

El modelo conserva la plantilla de chat ChatML de Qwen, compatible con modo de razonamiento, y una convencion explicita de tool calling con bloques de llamada a herramientas. Con licencia Apache 2.0, es desplegable en entornos comerciales sin restricciones adicionales de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (familia qwen3_5_text), transformer decoder-only |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos proporcionados) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, proteccion Q8_0 de tensores de salida y embedding) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo de la familia Qwen3.5 (clase Qwen3_5ForCausalLM), con 8,95B de parametros y ventana maxima de 262.144 tokens. Procede de la destilacion XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y de un ajuste posterior de AmphionLive especializado en control por voz y uso de herramientas. La plantilla de chat es ChatML de Qwen, con soporte de modo de razonamiento (etiquetas think) y un esquema explicito de llamada a funciones mediante JSON dentro de bloques de tool call. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La cuantizacion i1-GGUF de ggufvault aplica imatrix con un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con el fin de cubrir de forma estratificada chat multi-turno, llamadas a herramientas, matematicas con cadena de pensamiento y fragmentos de codigo. Se aplica un perfil de proteccion de tensores (sota_protect) con proteccion Q8_0 para las capas de embedding y salida. Los valores por defecto de muestreo del modelo base son temperature 0.6, top_p 0.95 y top_k 20.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Tool calling y function calling con formato JSON explicito en bloques de tool call.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) segun la plantilla de chat del modelo base.
- Razonamiento matematico y resolucion de problemas, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion y edicion de codigo, con soporte para tareas de tipo SWE y codigo Python.
- Capacidades de agente y automatizacion de tareas (el modelo upstream reporta resultados en AutomationBench, Terminal Bench, Toolathlon y JobBench).
- Soporte declarado en la plantilla Jinja2 para contenido multimodal (imagen, audio y video) en la linea MiMo; sin embargo, esta variante GGUF se publica con pipeline de text-generation, por lo que la disponibilidad efectiva de esas modalidades no esta confirmada.
- Multiples idiomas: no disponible (no se especifica en la informacion proporcionada).

## Casos de uso

- Atencion al cliente automatizada con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos y documentacion de producto en la misma conversacion sin truncar, algo util para asistentes que deben recordar interacciones previas y politicas internas.
- Asistentes de voz y control por comandos: el modelo esta especializado en voice-control y tool calling, por lo que puede traducir intenciones habladas transcritas en llamadas a funciones (encender dispositivos, consultar estados, ejecutar acciones) con respuestas estructuradas.
- Automatizacion de agentes en entornos de escritorio y terminal: gracias a su desempeno en Terminal Bench y AutomationBench, es adecuado para agentes que ejecutan comandos, navegan sistemas de archivos y encadenan herramientas en varios pasos.
- Generacion de codigo asistida en local: con soporte de tool calling y codigo Python, puede integrarse en editores o pipelines de CI/CD para generar parches, escribir tests o revisar fragmentos, ejecutandose en una estacion de trabajo sin depender de la nube.
- Despliegue en hardware de consumo: al estar cuantizado en IQ4_NL e IQ4_XS, es viable en GPU de gama alta para consumidores y en CPU con llama.cpp, ideal para prototipos y pruebas de integracion de agentes.
- Analisis de documentos extensos: la ventana de 256K permite resumir, extraer campos o responder preguntas sobre contratos, informes tecnicos y manuales de gran longitud en una sola pasada.
- Razonamiento matematico y tutorizacion: el corpus de calibracion incluye gsm8k, y el modo de pensamiento permite resolver problemas paso a paso, util para herramientas educativas o de verificacion de calculos.
- Enrutamiento de herramientas en sistemas multi-agente: el formato JSON de tool call facilita que el modelo actue como planificador que decide que herramienta invocar y con que argumentos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (antes de cuantizar). No se proporcionan resultados especificos de esta cuantizacion GGUF.

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60.0 | 61.1 |
| Codigo | SWE Pro | avg@3 | 32.0 | 44.6 |
| Codigo | MiMo Code (mini) | avg@3 | 19.5 | 51.6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5.7 | 31.3 |
| General | AutomationBench v1.0.6 | avg@1 | 5.0 | 30.3 |
| General | Terminal Bench 2.1 | avg@1 | 27.0 | 37.1 |
| General | Toolathlon-Verified | avg@1 | 25.9 | 35.2 |
| General | OfficeQA | avg@1 | 9.0 | 19.5 |
| General | JobBench | avg@1 | 2.6 | 18.3 |
| General | MiMo General (mini) | avg@1 | 28.5 | 62.2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61.7 | 64.0 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 8,95B en cuantizacion de 4 bits ocupa aproximadamente entre 5 y 6 GB de pesos, mas el coste de la ventana KV segun la longitud de contexto; con 256K tokens la memoria de contexto puede crecer considerablemente, por lo que en la practica conviene limitar el contexto a lo necesario.
- GPU recomendadas para produccion: A100 40/80 GB, H100 o L40S si se necesita contexto largo y concurrencia elevada.
- GPU de consumo: cabe holgadamente en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti (12 GB) y, con contexto reducido y cuantizacion IQ4_XS, incluso en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con el endpoint de transformers y con servidores compatibles con la API de OpenAI. Para mayor throughput en servidor se recomienda vLLM o TGI con los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponible (no se publican mediciones para esta cuantizacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AmphionLive-VoiceControl-9B (i1-GGUF, este) | 8,95B | 262K | Apache 2.0 | GGUF, llama.cpp, Ollama, LM Studio | Cuantizacion iMatrix IQ4, especializado en voice-control y tool calling |
| AmphionLive-VoiceControl-9B (K-Quants) | 8,95B | 262K | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Misma base, cuantizacion K-Quants estandar, publicado por ggufvault |
| MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | no disponible | safetensors | Modelo upstream de XiaomiMiMo con benchmarks publicados |
| Qwen3.5-9B | 9B | no disponible | no disponible | safetensors | Modelo base de la familia sobre el que se construye la destilacion |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de 9B, puede inventar hechos, argumentos de herramientas o referencias; en tool calling debe validarse el JSON emitido y aplicar esquemas estrictos.
- Idioma: no se especifica la lista de idiomas soportados; el entrenamiento y la calibracion estan dominados por ingles, por lo que el rendimiento en castellano u otros idiomas puede ser inferior.
- Contexto largo: aunque soporta 262.144 tokens, la calidad en ventanas muy extensas puede degradarse y el consumo de memoria KV puede hacer inviable ese contexto en GPU de consumo.
- Modalidad: la plantilla Jinja2 contiene marcas de vision y audio heredadas de MiMo, pero esta cuantizacion se publica como text-generation; no asumir capacidades multimodales sin verificarlas.
- Cuantizacion: IQ4_NL e IQ4_XS introducen perdida de precision respecto al modelo base; para tareas sensibles conviene usar Q8_0 o los pesos originales.
- Valores de muestreo: los valores por defecto (temperature 0.6, top_p 0.95, top_k 20) estan pensados para el modelo base y pueden requerir ajuste segun la tarea.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero deben conservarse los avisos de licencia y atribucion correspondientes.
- Produccion: no hay mediciones de latencia ni throughput publicadas para esta cuantizacion; conviene realizar pruebas propias antes de desplegar.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Variante K-Quants de ggufvault: https://huggingface.co/ggufvault/AmphionLive-VoiceControl-9B-GGUF
- Linea upstream XiaomiMiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Perfil de ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
