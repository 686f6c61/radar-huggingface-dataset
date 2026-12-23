# ggufvault/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es la version cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura `Qwen3_5ForConditionalGeneration` y aproximadamente 4,66 mil millones de parametros, disenado para ejecucion local en entornos consumer mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el proyector multimodal (mmproj) necesario para el procesamiento de imagenes y video. La relevancia de esta publicacion radica en que permite desplegar un modelo multimodal de ~4,7B en hardware modesto con licencia Apache 2.0, algo poco habitual en la categoria de modelos con vision integrada.

La cuantizacion se ha calibrado con un corpus hibrido multi-dominio (chat multi-turno, tool calling, matematicas con cadena de pensamiento y codigo), lo que busca preservar el rendimiento en tareas conversacionales y de razonamiento tras la compresion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 4.326.350.848 (4,33B segun metadatos del Hub; la model card indica 4,66B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imagen/video mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). El repositorio GGUF incluye el archivo mmproj que contiene el proyector de vision, necesario para que llama.cpp pueda procesar entradas visuales junto con el modelo de lenguaje cuantizado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card solo documenta el proceso de cuantizacion: conversion estatica K-Quant via llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratificado cubre chat multi-turno, function/tool calling, matematicas con CoT y fragmentos de codigo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready), compatible con `--jinja` en llama.cpp.
- Procesamiento multimodal de imagen y video (pipeline image-text-to-text), con soporte de tokens de vision y conteo de imagenes/videos en la plantilla.
- Tool calling / function calling mediante formato `<tool_call>` con `<function=...>` y `<parameter=...>`.
- Razonamiento con etiquetas think (modo thinking-ready segun la plantilla de chat).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python).
- Razonamiento matematico con cadena de pensamiento (corpus GSM8K en calibracion).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).

## Casos de uso

- Asistente local multimodal en escritorio: el modelo puede responder preguntas sobre imagenes capturadas por el usuario (capturas de pantalla, fotos de documentos) ejecutandose en Ollama o LM Studio con cuantizacion Q4_K_M, lo que reduce el consumo de VRAM a niveles de GPU consumer.
- Atencion al cliente con soporte visual: integrado en un chatbot que recibe imagenes de productos o errores de aplicacion y genera respuestas textuales, aprovechando la plantilla ChatML y el soporte de tool calling para consultar sistemas internos.
- Automatizacion de agentes con function calling: el formato `<tool_call>` documentado permite construir agentes que invocan APIs externas en pipelines multi-paso, con el modelo ejecutandose en local para evitar costes de API.
- Generacion y revision de codigo en entornos sin conexion: las cuantizaciones Q5_K_M o Q6_K mantienen mayor fidelidad de pesos para tareas de programacion, utiles en equipos de desarrollo con requisitos de privacidad.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, formularios o graficos mediante el proyector mmproj, combinando entrada visual y salida textual en un unico modelo de ~4,7B.
- Prototipado de investigacion en vision-lenguaje: el tamano reducido y la licencia Apache 2.0 facilitan experimentos academicos con fine-tuning o evaluacion de tecnicas de cuantizacion sobre un modelo multimodal.
- Despliegue en edge o portatil: con Q4_K_M el modelo cabe en GPUs de 8 GB o incluso en CPU con llama.cpp, permitiendo asistentes multimodales en equipos sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de vision para las cuantizaciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar el proyector mmproj ni el KV cache):
  - Q8_0: aproximadamente 4,6-5 GB.
  - Q6_K: aproximadamente 3,5-4 GB.
  - Q5_K_M: aproximadamente 3-3,5 GB.
  - Q4_K_M: aproximadamente 2,5-3 GB.
- El proyector mmproj anade un consumo adicional no cuantificado en la informacion disponible; el tamano total del repositorio es de 10,4 GB, lo que incluye todas las variantes y el mmproj.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) para las cuantizaciones Q4_K_M a Q8_0. En A100 o H100 el modelo queda sobredimensionado en memoria pero funciona sin problemas.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con Q4_K_M o Q5_K_M; con Q8_0 se recomienda 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card). No se menciona soporte de vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-GGUF (este) | 4,33B (4,66B segun card) | no disponible | Si (imagen/video) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B-Base | 4,33B | no disponible | Si | Apache 2.0 | safetensors |
| Qwen3.5-4B-Base-i1-GGUF (ggufvault) | 4,33B | no disponible | Si | Apache 2.0 | GGUF (iQuants) |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada. Las dos alternativas directas son el modelo base sin cuantizar (mayor precision pero mayor consumo de memoria) y el repositorio hermano de iQuants del mismo autor, que ofrece cuantizaciones IQ4_NL, IQ4_XS e IQ3_M para reducir aun mas el tamano a costa de mayor perdida de calidad.

## Limitaciones y advertencias

- Al ser una cuantizacion, existe perdida de precision respecto al modelo base; las variantes Q4_K_M e inferiores pueden degradar tareas sensibles como matematicas o codigo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como modelo base (no instruct), puede requerir ajuste de prompt para tareas conversacionales.
- La plantilla de chat lanza excepciones si se incluyen imagenes o videos en mensajes de sistema, lo que limita ciertos disenos de prompt.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el comportamiento en conversaciones largas sin verificacion previa.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin pruebas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B-Base por si anaden restricciones adicionales.
- El repositorio tiene 0 likes y 1118 descargas; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria extensa.
- El pipeline declarado es image-text-to-text, pero no se documenta el rendimiento real del proyector mmproj en tareas de vision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de iQuants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
