# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario ggufvault. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta variante esta pensada para su despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI, sin necesidad de GPU de gama alta.

El repo ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, con una plantilla de chat ChatML embebida en cada fichero GGUF y soporte de entrada de imagen y video (pipeline image-text-to-text, con ficheros mmproj). El modelo cuenta con 9.650 millones de parametros y una arquitectura Qwen3_5ForConditionalGeneration, lo que lo situa en la categoria de modelos de 9-10B con capacidades de vision, razonamiento y tool calling.

Su relevancia actual reside en que permite ejecutar un modelo multimodal de ~9,6B en hardware de consumo, manteniendo la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial y su integracion en flujos de trabajo de desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 9,65B (9.197.093.888 parametros en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat ChatML embebida) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto, imagen y video (mediante tokens especiales de vision y video en la plantilla de chat). Esta variante GGUF es una conversion cuantizada del modelo original, no un reentrenamiento: los pesos se han transformado a cuantizaciones K-Quant estaticas mediante llama.cpp, manteniendo la plantilla de chat ChatML (formato Qwen con soporte de razonamiento o etiquetas think) copiada del modelo original.

La calibracion de las cuantizaciones se realizo con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se usaron 40 chunks de 512 tokens (~20.480 tokens de calibracion), con una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico de cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales: procesamiento de imagenes y video (pipeline image-text-to-text, con ficheros mmproj y tokens de vision/video en la plantilla).
- Soporte de tool calling / function calling mediante el formato `<tools>` y `<tool_call>` en la plantilla de chat.
- Soporte de agentes y razonamiento multi-paso (la plantilla ChatML es "Thinking-Ready", con etiquetas think).
- Capacidades multilingues: no se detallan los idiomas soportados en la informacion disponible.
- Modo de razonamiento (thinking mode) implicito en la plantilla de chat.
- Integracion con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets), gracias a la plantilla ChatML y al soporte de function calling.
- Analisis de imagenes en local: clasificacion y descripcion de imagenes o capturas de pantalla en entornos sin conexion, usando los ficheros mmproj y el pipeline image-text-to-text.
- Asistente de codigo en estacion de trabajo: generacion y revision de codigo con cuantizacion Q4_K_M o Q5_K_M en GPU de consumo, integrable en editores mediante Ollama o LM Studio.
- Razonamiento matematico asistido: resolucion de problemas paso a paso con el modo thinking, util en entornos educativos o de analisis tecnico.
- Agentes locales para automatizacion de tareas: orquestacion de llamadas a herramientas (APIs, ficheros) en flujos multi-paso ejecutados en hardware propio.
- Procesamiento de video para resumenes: extraccion de informacion de clips de video mediante los tokens de video de la plantilla, en aplicaciones de vigilancia o analisis de contenido.
- Prototipado de investigacion multimodal: evaluacion de modelos de ~9,6B en tareas de vision-lenguaje sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada del modelo base Qwen/Qwen3.5-9B (pre-cuantizacion), pero no se proporcionan cifras numericas en texto en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-11 GB en Q8_0, 8-9 GB en Q6_K, 7-8 GB en Q5_K_M y 6-7 GB en Q4_K_M (estimacion segun 9,65B parametros; no confirmada en la informacion).
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 con contexto largo; RTX 3090/4080 para cuantizaciones intermedias.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080) usando Q4_K_M o Q5_K_M; en CPU con llama.cpp para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9,65B | No disponible | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Multimodal (imagen/video), tool calling |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | Apache 2.0 | Safetensors | Modelo original sin cuantizar |
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizaciones iMatrix ponderadas |
| Alternativas de ~9B comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo base de Qwen, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; las cuantizaciones bajas (Q4_K_M) pueden incrementar ligeramente los errores.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se identifican restricciones adicionales.
- Caveats para produccion: la cuantizacion introduce perdida de precision frente al modelo base; se recomienda validar tareas criticas con Q6_K o Q8_0. La plantilla de chat debe respetarse (ChatML con etiquetas think) para evitar degradacion. No se han publicado benchmarks numericos de las versiones cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
