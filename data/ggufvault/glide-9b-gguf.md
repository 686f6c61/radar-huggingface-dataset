# ggufvault/GLiDE-9B-GGUF

## Resumen

GLiDE-9B-GGUF es la version cuantizada en formato GGUF del modelo fastino/GLiDE-9B, publicada por el usuario ggufvault el 27 de diciembre de 2026. Se trata de un modelo de generacion de texto y clasificacion/toma de decisiones orientado a despliegue local, generado con llama.cpp en cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para usarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura Qwen3_5ForCausalLM (variante de texto qwen3_5_text) con aproximadamente 7,94 mil millones de parametros activos segun la model card (los metadatos del Hub indican 8.953.803.264 parametros totales de pesos). Su ventana de contexto maxima es de 262.144 tokens (256K), lo que lo situa en la gama de modelos de 9B con contexto largo.

La relevancia de esta version radica en que ofrece pesos ya cuantizados para ejecucion local en hardware de consumo, con una plantilla de chat ChatML compatible con modo pensamiento (reasoning_effort configurable: xhigh, medium o low) y soporte de tool calling. El repositorio ocupa 31,4 GB, lo que corresponde a la suma de todas las variantes de cuantizacion publicadas. La licencia es "other" y el modelo base es fastino/GLiDE-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer decoder-only |
| Parametros totales | 7,94B segun model card; 8.953.803.264 en metadatos del Hub |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas, GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (ademas del modelo base en safetensors en fastino/GLiDE-9B) |

## Arquitectura y entrenamiento

GLiDE-9B-GGUF es una cuantizacion del modelo fastino/GLiDE-9B, que utiliza la arquitectura Qwen3_5ForCausalLM (familia Qwen 3.5 de solo texto, etiqueta qwen3_5_text). Es un transformer decoder-only con 7,94B parametros y ventana de contexto de 262.144 tokens. El autor etiqueta el modelo como "decision-model", "classification" y "conversational", lo que sugiere una especializacion hacia tareas de decision y clasificacion ademas de generacion conversacional.

Las cuantizaciones se generaron con llama.cpp mediante conversion K-Quant estatica. El corpus de calibracion fue "bartowski_v6 - GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca: una mezcla estratificada de chat multi-turno, function/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si se aplico RLHF o DPO. La plantilla Jinja2 embebida incluye soporte para razonamiento configurable (reasoning_effort con valores xhigh, medium y low, por defecto xhigh) y referencias a tokens de vision en la plantilla, aunque el etiquetado del modelo es de texto.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Modo de razonamiento (thinking) con nivel de esfuerzo configurable: xhigh (por defecto), medium y low.
- Etiquetado como modelo de decision ("decision-model") y clasificacion, ademas de generacion.
- Soporte de tool calling / function calling mediante bloques <tool_call> con argumentos JSON.
- Contexto muy largo de 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades de codigo y matematicas segun la mezcla de calibracion (OpenHermes, GSM8K, instrucciones de codigo Python).
- Compatibilidad con --jinja y plantillas conversacionales para runtimes locales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Toma de decisiones automatizada y clasificacion: etiquetado de tickets, correos o solicitudes en categorias predefinidas aprovechando su orientacion a modelos de decision y la plantilla de chat.
- Atencion al cliente multi-turno: gestion de conversaciones extensas gracias a la ventana de 262.144 tokens, manteniendo contexto de historial largo del cliente.
- Agentes con herramientas en local: el soporte de <tool_call> permite integrar el modelo en agentes que invocan API o funciones defensnias en JSON, ejecutandose en Ollama o llama.cpp sin dependencia de la nube.
- Asistente de programacion y generacion de codigo: su calibracion incluye instrucciones de Python y OpenHermes, adecuado para generacion asistida y revision de fragmentos de codigo en IDE locales.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, informes o expedientes que superan la ventana tipica de 8K-32K tokens.
- Razonamiento matematico asistido: uso del modo pensamiento (reasoning_effort) con ejemplos de cadena de pensamiento y GSM8K presentes en la calibracion.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran VRAM: las variantes Q4_K_M y Q5_K_M permiten ejecucion en equipos de consumo con LM Studio o Jan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por cuantizacion: Q8_0 alrededor de 10 GB; Q6_K aproximadamente 8 GB; Q5_K_M en torno a 6,5-7 GB; Q4_K_M cerca de 5,5-6 GB (estimaciones para 7,94B parametros; no se han publicado cifras oficiales en la informacion disponible).
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para Q8_0 con contexto largo; GPUs consumer de 8-16 GB para Q4_K_M y Q5_K_M.
- Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090; con Q4_K_M tambien en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLiDE-9B-GGUF | 7,94B (8.953.803.264 en metadatos) | 262.144 tokens | other | Hugging Face (ggufvault), GGUF |
| fastino/GLiDE-9B (base) | 7,94B | 262.144 tokens | other | Hugging Face (safetensors) |
| ggufvault/GLiDE-9B-i1-GGUF | 7,94B | 262.144 tokens | other | Hugging Face, iQuants (IQ4_NL, IQ4_XS, IQ3_M...) |

No se dispone de modelos comparables de otras familias dentro de la informacion proporcionada para evaluar rendimiento diferencial, ni de datos comparativos de benchmarks.

## Limitaciones y advertencias

- Alucinacion: no hay benchmarks publicados en la informacion disponible; como modelo de 9B debe validarse su fiabilidad en aplicaciones criticas.
- Licencia "other": las restricciones concretas de uso comercial no se detallan en la informacion disponible; es imprescindible revisar la licencia del modelo base fastino/GLiDE-9B antes de usar en produccion.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento en castellano sin evaluacion previa.
- El repositorio GGUF conserva el etiquetado de la model card y una plantilla de chat con referencias a vision; sin embargo, el modelo se presenta como de texto, por lo que se desaconseja asumir capacidades multimodales.
- Es una cuantizacion K-Quant: puede introducir degradacion respecto a los pesos originales safetensors del modelo base, especialmente en razonamiento complejo y clasificacion fina.
- Sin datos de sesgo, toxicidad o tasas de error publicados en la informacion disponible.
- Tamano del repositorio (31,4 GB) puede dificultar la descarga completa; conviene seleccionar solo la variante de cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GLiDE-9B-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Variante iQuants (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/GLiDE-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Calibracion teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Calibracion openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Calibracion iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
