# ggufvault/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) con arquitectura `Qwen3_5ForConditionalGeneration`, pensado para ejecutarse en local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ofrece cuantizaciones K-quant estaticas en tres niveles: Q6_K, Q5_K_M y Q4_K_M.

El modelo base tiene aproximadamente 4,33 mil millones de parametros segun los metadatos del Hub (la model card indica 4,66B), lo que lo situa en la gama de modelos pequenos-medianos aptos para GPU de consumo. La cuantizacion permite reducir el peso en disco y la VRAM necesaria, manteniendo un formato de chat ChatML compatible con modo thinking y con llamadas a herramientas (tool calling).

Su relevancia actual radica en que permite desplegar un modelo multimodal con capacidades conversacionales, de codigo y de razonamiento en hardware modesto, sin depender de APIs externas. La licencia Apache 2.0 facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal) |
| Parametros totales | 4.326.350.848 (metadatos Hub); 4,66B segun model card |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es `Qwen3.5-4B-Base`, con arquitectura `Qwen3_5ForConditionalGeneration`. La model card no detalla la composicion interna (numero de capas, dimensiones, mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa), por lo que estos datos no estan disponibles. Se trata de un modelo multimodal que procesa imagenes y video mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y un proyector multimodal (mmproj) en el formato GGUF.

El proceso de cuantizacion se realizo con llama.cpp mediante conversion K-quant estatica. La calibracion uso el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a cubrir chat multiturno, tool calling, razonamiento matematico (chain-of-thought) y codigo. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en formato ChatML con soporte de system prompt.
- Procesamiento multimodal de imagenes y video (pipeline `image-text-to-text`, tokens de vision y video).
- Tool calling / function calling mediante el formato `<tool_call>` y `<function=...>`, con plantilla Jinja2 embebida en el GGUF.
- Modo thinking (la plantilla se describe como "Thinking-Ready", con etiquetas think).
- Razonamiento matematico y generacion de codigo, segun el corpus de calibracion empleado.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multiturno con system prompt y formato ChatML, sin enviar datos a terceros, gracias a su despliegue en Ollama o llama.cpp.
- Asistente de vision por computador en escritorio: al aceptar imagenes mediante el proyector mmproj, puede describir capturas, extraer texto de imagenes o responder preguntas sobre contenido visual en aplicaciones de escritorio.
- Generacion de codigo asistida en IDE: la calibracion incluye instrucciones de Python y el formato soporta tool calling, lo que permite integrarlo en asistentes de codigo locales con llamadas a herramientas.
- Automatizacion de agentes con function calling: la plantilla Jinja2 define el formato de herramienta, adecuado para agentes multi-paso que invocan funciones externas via API local.
- Analisis de documentos escaneados: combinando vision y texto, puede procesar imagenes de documentos y generar resumenes o respuestas en un pipeline de extraccion.
- Prototipado de investigacion en multimodalidad: al ser un modelo pequeno cuantizado y con licencia Apache 2.0, sirve para experimentar con tecnicas de vision-lenguaje en GPU de consumo.
- Despliegue en entornos sin conexion: los GGUF K-quant permiten ejecutar el modelo en estaciones de trabajo aisladas con LM Studio o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4,33B parametros, Q4_K_M ocupa aproximadamente 2,5-3 GB, Q5_K_M en torno a 3-3,5 GB y Q6_K cerca de 3,5-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; en profesional, A100/H100 sobran.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6 GB o mas de VRAM para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-Base-GGUF (este) | ~4,33B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4,33B | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| ggufvault/Qwen3.5-4B-Base-i1-GGUF | ~4,33B | no disponible | Apache 2.0 | GGUF iQuant en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base.
- Riesgo de alucinacion inherente a modelos de 4B; no hay evaluaciones publicadas en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El proceso de cuantizacion introduce perdida de precision; Q4_K_M es el nivel mas agresivo ofrecido en este repositorio.
- El modelo es "Base" (no instruct), por lo que puede requerir ajuste o prompting cuidadoso para tareas conversacionales; la model card lo describe como "conversational" y "thinking-ready" pero no aporta evaluaciones.
- El soporte de vision requiere el archivo mmproj correspondiente; no se detalla su disponibilidad en los archivos listados.
- La model card no especifica la longitud de contexto ni el numero de tokens de entrenamiento, lo que limita la evaluacion de su idoneidad para tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio iQuant: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
