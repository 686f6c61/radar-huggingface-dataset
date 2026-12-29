# AMAImediacom/LFM2.5-350M-MLX-fp16

## Resumen
LFM2.5-350M es un modelo de lenguaje de 350 millones de parametros desarrollado por Liquid AI, disenado especificamente para despliegue en dispositivo (edge). Forma parte de la familia LFM2.5, que amplia la arquitectura hibrida LFM2 con un preentrenamiento extendido de 10T a 28T de tokens y aprendizaje por refuerzo multi-etapa. El modelo resuelve el problema de ofrecer generacion de texto de calidad en hardware muy limitado, con inferencia rapida en CPU y movil.

La ficha corresponde al repositorio `AMAImediacom/LFM2.5-350M-MLX-fp16`, una conversion a formato MLX en precision fp16 del checkpoint base `LiquidAI/LFM2.5-350M-Base`, publicada por AMAImedia en el marco de su plataforma NOESIS/DHCF-FNO. El modelo original de Liquid AI tiene 350M de parametros, 16 capas y una ventana de contexto de 32.768 tokens. Es relevante ahora porque demuestra que un modelo sub-1B puede alcanzar velocidades de 188-313 tok/s en hardware de consumo y ejecutarse con menos de 1 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 10 bloques de convolucion doblemente condicionada (double-gated convolution) + 6 bloques GQA; familia LFM2 |
| Parametros totales | 350M (354.483.968 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX fp16 en este repositorio; el proyecto original ofrece GGUF, ONNX, MLX (8bit) y OpenVINO int8 |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | lfm1.0 (identificador Hub: other) |
| Formato de pesos | safetensors (MLX fp16); tambien disponible GGUF, ONNX, MLX 8bit y OpenVINO |
| Vocabulario | 65.536 tokens |
| Knowledge cutoff | mediados de 2024 |
| Parametros de generacion recomendados | temperature 0.1, top_k 50, repetition_penalty 1.05 |

## Arquitectura y entrenamiento
LFM2.5-350M emplea una arquitectura hibrida que combina 10 bloques de convolucion doblemente condicionada con 6 bloques de atencion de consultas agrupadas (GQA), sumando 16 capas en total. Esta mezcla busca reducir el coste computacional de la atencion clasica manteniendo capacidad de modelado de secuencias largas, algo critico para despliegue en dispositivo. El vocabulario es de 65.536 tokens y la ventana de contexto alcanza los 32.768 tokens.

El entrenamiento se escalo de 10T a 28T de tokens en preentrenamiento y se completo con aprendizaje por refuerzo multi-etapa a gran escala. La model card no detalla la composicion exacta del dataset ni si se aplico RLHF o DPO especificamente; solo indica el uso de RL multi-etapa. El checkpoint base `LiquidAI/LFM2.5-350M-Base` esta pensado para fine-tuning, mientras que `LiquidAI/LFM2.5-350M` es la version instruida de proposito general. El repositorio de AMAImedia convierte ese checkpoint base a MLX fp16.

## Capacidades
- Generacion de texto en nueve idiomas (ingles, arabe, chino, frances, aleman, japones, coreano, portugues y espanol).
- Extraccion de datos y generacion de salidas estructuradas (JSON, formatos tabulares).
- Uso de herramientas (tool calling / function calling) y soporte de agentes.
- Conversaciones multi-turno con plantilla tipo ChatML.
- Razonamiento multi-paso basico, segun el entrenamiento con RL multi-etapa.
- Modo de pensamiento (thinking) no disponible como caracteristica destacada.
- Capacidades de vision y audio no disponibles (modelo solo texto).
- Inferencia rapida en edge: 313 tok/s en CPU AMD y 188 tok/s en Snapdragon Gen4 segun el autor original.

## Casos de uso
- Subtitulado y doblaje multilingue automatizado: el modelo forma parte de la plataforma NOESIS/AMAImedia de doblaje, donde traduce y adapta dialogos en nueve idiomas con contexto de 32.768 tokens.
- Extraccion de datos estructurados en pipelines locales: genera JSON o CSV a partir de texto no estructurado, tarea para la que el modelo esta oficialmente recomendado.
- Asistentes en movil o dispositivo embebido: con menos de 1 GB de memoria, permite chatbots locales en smartphones y equipos de bajo consumo.
- Clasificacion y enrutado de tickets: con contextos largos y buen rendimiento en 350M, clasifica correos o incidencias en tiempo real en servidores modestos.
- Generacion de borradores de texto en aplicaciones de escritorio: integrado via MLX (Apple Silicon) o llama.cpp en CPUs, escribe resumenes y borradores sin conexion.
- Prototipado de agentes con tool calling: soporta function calling para automatizar tareas de consulta y accion sobre APIs en entornos con recursos limitados.
- Resumen en navegador mediante WebGPU: la demo oficial webml-community usa el modelo para resumir texto en cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de velocidad: 313 tok/s en decodificacion sobre CPU AMD y 188 tok/s en Snapdragon Gen4, ademas de ejecucion en menos de 1 GB de memoria.

## Requisitos de hardware
- VRAM/RAM estimada: la model card indica menos de 1 GB de memoria total en despliegue; el repositorio MLX fp16 ocupa 0.7 GB.
- GPU recomendadas: no es necesario GPU; el modelo corre en CPU AMD y Snapdragon Gen4. Para aceleracion, Apple Silicon con MLX y GPUs con soporte vLLM.
- GPU de consumo: cabe en cualquier GPU consumer actual (RTX 3060 6GB, RTX 4090, etc.) e incluso en iGPUs; el formato fp16 ocupa apenas ~0.7 GB.
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp y Ollama (via GGUF), vLLM, ONNX Runtime y OpenVINO.
- Latencia y throughput: 313 tok/s en CPU AMD y 188 tok/s en Snapdragon Gen4 para decodificacion; latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-350M (Liquid AI) | 350M | 32.768 | lfm1.0 | MLX, GGUF, ONNX, OpenVINO, vLLM |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Apache 2.0 (según publicacion) | Transformers, GGUF |
| SmolLM2-360M | 360M | 8.192 | Apache 2.0 | Transformers, GGUF |
| Gemma-3-270M | 270M | 32.768 | Gemma Terms | Transformers, GGUF |

Los datos de los modelos alternativos son referencia publica; no se dispone de comparativas de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias
- El autor original no recomienda el modelo para tareas intensivas en conocimiento ni para programacion.
- Riesgo de alucinacion inherente a un modelo sub-1B; no debe usarse como fuente de verdad.
- Conocimiento limitado a mediados de 2024; sin datos posteriores.
- Licencia lfm1.0 (denominada "other" en el Hub): revisar terminos antes de uso comercial.
- El repositorio AMAImediacom es una conversion de terceros (MLX fp16) del checkpoint base, no la version instruida; para chat conviene usar `LiquidAI/LFM2.5-350M`.
- La model card incluye llamadas a donaciones y texto promocional ajeno al modelo; usar la version oficial de Liquid AI como referencia.
- No dispone de vision ni audio.
- La informacion de benchmarks no esta publicada; no hay evidencia cuantitativa de calidad frente a modelos comparables en esta ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/LFM2.5-350M-MLX-fp16
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Modelo instruido: https://huggingface.co/LiquidAI/LFM2.5-350M
- GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- ONNX: https://huggingface.co/LiquidAI/LFM2.5-350M-ONNX
- MLX: https://huggingface.co/LiquidAI/LFM2.5-350M-MLX-8bit
- OpenVINO: https://huggingface.co/OpenVINO/LFM2.5-350M-int8-ov
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind
- Playground: https://playground.liquid.ai/
- Documentacion: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Demo WebGPU: https://huggingface.co/spaces/webml-community/lfm2.5-webgpu-summarizer
- Paper (arXiv): https://arxiv.org/abs/2511.23404
- Organizacion AMAImedia: https://www.amaimedia.com
