# ggufvault/SingVL_S1_4B-i1-GGUF

## Resumen
SingVL_S1_4B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/SingVL_S1_4B, publicada por el usuario ggufvault. Se distribuye como un unico archivo de cuantizacion no lineal IQ4_XS generado con llama.cpp e iMatrix, con el objetivo de ejecutar un modelo de vision-lenguaje de unos 4.500 millones de parametros en equipos de consumo sin GPU de datacenter.

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration y se etiqueta como decision-model con typed-decisions, es decir, orientado a tareas de razonamiento y decision estructurada, ademas de generacion de texto conversacional y procesamiento image-text-to-text. Su relevancia actual reside en que permite desplegar capacidades multimodales y de tool calling en entornos locales mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI.

Esta ficha describe la build i1-GGUF; los quants estaticos clasicos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado (ggufvault/SingVL_S1_4B-GGUF). La informacion disponible no incluye datos de contexto, idiomas ni benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text) |
| Parametros totales | 4.205.751.296 (4,54 B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (cuantizacion IQ4_XS, proteccion Q8_0 de tensores de salida/embedding) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3_5 y se sirve bajo la clase Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que procesa texto e imagenes (y plantillas con marcadores de video). La cuantizacion IQ4_XS se ha generado con llama.cpp aplicando un perfil de proteccion de tensores denominado kaggle_27b_q8 y calibracion iMatrix.

El corpus de calibracion usado por el cuantizador es bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, una mezcla estratificada de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo. La model card no detalla datos de entrenamiento del modelo base, uso de RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Generacion de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready), con soporte de etiquetas think para modo de razonamiento.
- Procesamiento multimodal image-text-to-text: insercion de imagenes y videos mediante tokens de vision en la plantilla Jinja.
- Soporte de tool calling y function calling con formato tool_call y parametros JSON.
- Modelo etiquetado como decision-model / typed-decisions, orientado a decisiones estructuradas.
- Compatible con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente local: desplegar el GGUF en Ollama para conversaciones multi-turno con plantilla ChatML y tool calling, ejecutando en CPU/GPU de consumo.
- Clasificacion de imagenes con justificacion textual: usar el soporte image-text-to-text para analizar capturas o documentos escaneados y devolver decisiones tipadas.
- Agentes locales con function calling: integrar el formato tool_call de la plantilla para invocar APIs de forma estructurada en flujos de automatizacion.
- Prototipado de asistentes de vision en LM Studio o Jan para desarrolladores que quieren validar prompts multimodales sin infraestructura cloud.
- Razonamiento matematico y de codigo en local: aprovechar la calibracion sobre gsm8k y codigo Python para tareas de resolucion y generacion de codigo en entornos sin conexion.
- Decisiones estructuradas en pipelines de datos: emplear el perfil typed-decisions para convertir contenido multimodal en salidas con formato definido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo pesa 2,7 GB con cuantizacion IQ4_XS, por lo que la inferencia cabe en GPUs de 4 GB o superiores, con margen para KV cache segun contexto.
- GPUs recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060/4060/4090) es suficiente; no requiere A100/H100, aunque puede ejecutarse en ellos.
- Ejecucion en CPU: viable mediante llama.cpp con cuantizacion IQ4_XS, aunque la latencia dependera del hardware.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato local |
|---|---|---|---|---|
| SingVL_S1_4B-i1-GGUF (este) | 4,54 B | no disponible | other | GGUF IQ4_XS |
| ggufvault/SingVL_S1_4B-GGUF | 4,54 B | no disponible | other | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| inclusionAI/SingVL_S1_4B | 4,54 B | no disponible | other | pesos originales (formato no indicado) |

No se dispone de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- No se han publicado datos de benchmarks ni de contexto, por lo que el rendimiento real no puede verificarse.
- Licencia "other": es necesario revisar los terminos del modelo base inclusionAI/SingVL_S1_4B antes de uso comercial.
- La cuantizacion IQ4_XS introduce perdida de precision frente a pesos originales, con posible degradacion en razonamiento o vision.
- La model card no detalla sesgos ni idiomas soportados; se recomienda evaluar antes de produccion.
- La calibracion del cuantizador se basa en un corpus mixto, lo que puede introducir sesgo hacia dominios concretos (chat, codigo, matematicas).
- No se documenta el comportamiento en tareas de video o imagenes multiples con la cuantizacion aplicada.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/ggufvault/SingVL_S1_4B-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_4B
- Repo de quants clasicos: https://huggingface.co/ggufvault/SingVL_S1_4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
