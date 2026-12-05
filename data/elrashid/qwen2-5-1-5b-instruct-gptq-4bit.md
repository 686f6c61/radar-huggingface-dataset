# elrashid/Qwen2.5-1.5B-Instruct-GPTQ-4bit

## Resumen

elrashid/Qwen2.5-1.5B-Instruct-GPTQ-4bit es una cuantizacion GPTQ de 4 bits del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Alibaba Qwen. El autor de esta variante cuantizada es el usuario de Hugging Face «elrashid», que aplica GPTQModel 7.12.2 sobre los pesos originales en safetensors para reducir el peso del repositorio a 1,2 GB. El modelo base es un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), disenado para instrucciones y conversacion.

La relevancia de esta ficha es practica: permite ejecutar un modelo Instruct de Qwen2.5 en hardware de consumo con una huella de memoria reducida, manteniendo la licencia Apache 2.0 del modelo original. Al ser una cuantizacion de terceros, no incorpora cambios de arquitectura ni reentrenamiento; su valor esta en el formato de pesos y en la calibracion empleada.

No hay informacion publicada sobre el pipeline, los idiomas soportados ni resultados de evaluacion especificos de esta variante cuantizada. Los datos de arquitectura y entrenamiento que se detallan a continuacion corresponden al modelo base Qwen2.5-1.5B-Instruct, no a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado GPTQ 4 bits |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

La variante cuantizada conserva la arquitectura del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm y sesgos QKV, propio de la familia Qwen2. La cuantizacion se realizo con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, empleando un group size de 128. El conjunto de calibracion fue `allenai/c4` en la revision `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`, con semilla 0. El repositorio incluye un fichero `calibration_record.txt` con el numero de fragmentos de calibracion y la marca temporal del proceso.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales en la cuantizacion mas alla del uso de GPTQ con group size 128 y calibracion sobre C4.

## Capacidades

- Generacion de texto e instrucciones conversacionales, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas en formato instruct.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad no verificada en esta variante).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en equipos de desarrollo: la cuantizacion de 4 bits reduce el peso a 1,2 GB, lo que permite cargar el modelo en portatiles con GPU de gama media para pruebas de prompt engineering sin infraestructura dedicada.
- Generacion de texto asistida en aplicaciones de escritorio: integrable en herramientas ofimaticas o editores que requieran completado y reescritura de texto con baja latencia y sin conexion.
- Clasificacion y extraccion de informacion: uso del modelo como extractor de entidades o clasificador zero-shot en pipelines de procesamiento de documentos, aprovechando su formato instruct.
- Chatbot de soporte de bajo coste: despliegue en entornos con recursos limitados para conversaciones simples de atencion al cliente, aceptando la menor calidad frente a modelos de mayor tamano.
- Educacion y demostraciones: idoneo para talleres y cursos sobre cuantizacion GPTQ y despliegue de LLM en hardware de consumo.
- Filtrado y preprocesado en pipelines de datos: generacion de resumenes cortos o etiquetas para grandes volumenes de texto antes de pasarlos a un modelo mayor.
- Base para experimentos de fine-tuning con QLoRA: al ser un checkpoint de 4 bits, puede servir como punto de partida para adaptaciones con bajo consumo de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB para los pesos en 4 bits, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: vLLM, TGI, GPTQModel, AutoGPTQ y transformers con kernels GPTQ; llama.cpp y Ollama no son el formato nativo de este repositorio (safetensors GPTQ), por lo que requeririan conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-GPTQ-4bit | 1,54 B | no disponible | GPTQ 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card del base) | FP16/BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct-AWQ | 1,54 B | 32.768 tokens (segun model card del base) | AWQ 4 bits | Apache 2.0 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens (segun model card del base) | FP16/BF16 | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a datos de parametros y licencia; no se dispone de resultados de rendimiento de esta variante cuantizada para contrastar con las alternativas.

## Limitaciones y advertencias

- Al ser una cuantizacion de terceros, no existe garantia de paridad de calidad con el modelo base; la perdida por cuantizacion a 4 bits puede afectar a tareas de razonamiento y codigo.
- No se han publicado evaluaciones de sesgo, alucinacion ni robustez para esta variante concreta.
- El modelo base es de 1,5 mil millones de parametros, por lo que su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos mayores.
- La longitud de contexto e idiomas no estan documentados en la informacion de esta variante; conviene verificar la model card del modelo base antes de usarla en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.
- El backend de inferencia debe soportar GPTQ con group size 128; algunos runners no lo hacen de forma nativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-GPTQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
