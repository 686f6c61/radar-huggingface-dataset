# ggufvault/Qwen3.5-2B-i1-GGUF

## Resumen

Qwen3.5-2B-i1-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen3.5-2B, generada por el usuario ggufvault mediante llama.cpp con el método iMatrix. El modelo base, Qwen/Qwen3.5-2B (derivado de Qwen/Qwen3.5-2B-Base), es un modelo de 2,27 mil millones de parámetros con arquitectura `Qwen3_5ForConditionalGeneration` que acepta entradas de texto e imagen (pipeline `image-text-to-text`) y está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta publicación radica en que ofrece variantes cuantizadas de baja precisión (IQ4_NL, IQ4_XS, IQ3_M) calibradas con un corpus híbrido de chat, tool calling, código y razonamiento matemático (bartowski_v6), lo que permite ejecutar un modelo multimodal de ~2B en hardware de consumo. Incluye el proyector multimodal (`mmproj`) y una plantilla de chat ChatML con soporte de etiquetas think y de llamadas a herramientas.

El repositorio ocupa 4,1 GB y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + imagen) |
| Parametros totales | 2,27B segun model card; 1.942.653.248 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa texto e imágenes mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, y equivalentes para vídeo). La plantilla Jinja2 embebida en el GGUF gestiona contenido mixto texto/imagen/vídeo y llamadas a herramientas en formato `<tool_call>`.

Esta versión concreta no ha sido entrenada desde cero: es una cuantización del modelo Qwen/Qwen3.5-2B realizada con llama.cpp e iMatrix (quantización ponderada con protección de tensores `sota_protect`, referencia `bartowski_v6`). La calibración usó un corpus híbrido de ~20.480 tokens (`--chunks 40`, `--chunk 512`) compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, cubriendo chat multi-turno, tool calling, razonamiento matemático y código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes (pipeline image-text-to-text) y soporte de entradas de vídeo según la plantilla de chat.
- Razonamiento matemático y de cadena de pensamiento (etiquetas think en la plantilla).
- Generación y edición de código, reforzada por el corpus de calibración de instrucciones Python.
- Soporte de tool calling / function calling en formato `<tool_call>` con parámetros estructurados.
- Capacidad de agentes y razonamiento multi-paso mediante el formato de herramientas y las etiquetas think.
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multimodal en escritorio: ejecutar el modelo con LM Studio u Ollama para responder preguntas sobre capturas de pantalla o documentos escaneados, aprovechando el proyector `mmproj` y el bajo requisito de VRAM de las cuantizaciones IQ4.
- Automatización de atención al cliente en el borde: desplegar en un servidor pequeño con llama.cpp para gestionar conversaciones multi-turno con plantilla ChatML y tool calling hacia APIs internas.
- Generación de código asistida en el IDE: integrar el GGUF vía llama.cpp para autocompletado y explicación de fragmentos, apoyándose en el corpus de calibración de código Python.
- Agentes de razonamiento ligero: usar las etiquetas think y el formato `<tool_call>` para construir flujos de varios pasos (consulta de herramientas, cálculo, respuesta) en entornos con recursos limitados.
- Análisis de imágenes en pipelines de investigación: procesar lotes de imágenes con el modelo para etiquetado o descripción automática, dado el soporte image-text-to-text y la licencia Apache 2.0.
- Prototipado educativo y evaluación de cuantizaciones: comparar IQ3_M, IQ4_XS e IQ4_NL sobre el mismo modelo base para medir el impacto de la cuantización en tareas de matemáticas (gsm8k) y código.
- Chatbot embebido en aplicaciones web: servir el modelo mediante Open WebUI o una API compatible con endpoints para ofrecer asistencia multimodal sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para IQ3_M, 2,5-3,5 GB para IQ4_XS e IQ4_NL, más el proyector `mmproj` (unos cientos de MB adicionales).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para cuantizaciones IQ4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, Apple Silicon con 8 GB unificados).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-i1-GGUF (este) | 2,27B | no disponible | Sí (imagen/vídeo) | Apache 2.0 | GGUF en HF |
| Qwen3.5-2B-GGUF (K-Quants) | 2,27B | no disponible | Sí | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | Sí | Apache 2.0 | Safetensors en HF |
| Qwen/Qwen3.5-2B-Base | 2,27B | no disponible | no disponible | Apache 2.0 | Safetensors en HF |

La diferencia principal frente a las K-Quants estándar es el método de cuantización (iMatrix con protección de tensores) y la disponibilidad de variantes IQ de menor tamaño; frente al modelo base, esta versión está optimizada para inferencia local en llama.cpp.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de 2B, es esperable una menor robustez frente a prompts ambiguos.
- Riesgo de alucinación: inherente a modelos de este tamaño; conviene validar salidas en tareas críticas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; verificar en la model card del modelo base antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; revisar las condiciones del modelo base Qwen3.5-2B por si añade términos adicionales.
- Caveat de producción: las cuantizaciones IQ3_M e IQ4_XS pueden degradar tareas sensibles a precisión (matemáticas, código); se recomienda IQ4_NL o superior para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- El tamaño del repo (4,1 GB) incluye varias cuantizaciones y el proyector; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio K-Quants: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
