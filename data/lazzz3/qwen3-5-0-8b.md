# lazzz3/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo fundacional multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba). Se trata de la variante más pequena de la familia Qwen3.5, con aproximadamente 873 millones de parámetros reales (etiquetado comercialmente como 0.8B). El repositorio `lazzz3/Qwen3.5-0.8B` es una publicación derivada del modelo base oficial `Qwen/Qwen3.5-0.8B-Base`, distribuida bajo licencia Apache 2.0. Resuelve el problema de disponer de un modelo visión-lenguaje de muy bajo coste computacional que mantiene capacidades de razonamiento, código y agentes, pensado para prototipado, ajuste fino específico de tarea e investigación.

La arquitectura combina atención lineal mediante Gated DeltaNet con capas de atención con compuertas (Gated Attention), organizadas en un layout híbrido de 24 capas. Incorpora un encoder de visión y un entrenamiento de fusión temprana sobre tokens multimodales. Su ventana de contexto nativa alcanza los 262.144 tokens, un valor extraordinario para su escala, y declara soporte para 201 idiomas y dialectos según la model card.

Su relevancia actual radica en que ofrece capacidades multimodales y de contexto largo en un paquete que cabe en hardware de consumo, con licencia permisiva y compatibilidad con los principales motores de inferencia (Transformers, vLLM, SGLang, KTransformers). Es un modelo de nicho para quienes necesitan un VLM ligero y desplegable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de visión; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (~0.87B) |
| Parametros activos | no disponible (la model card menciona MoE disperso, pero no detalla parámetros activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización vía herramientas externas) |
| Idiomas soportados | 201 idiomas y dialectos (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un transformer causal híbrido con 24 capas organizadas en un patrón de 6 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention. La dimensión oculta es de 1024, con embedding de tokens de 248.320 entradas (con padding) y salida LM atada al embedding. Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia de 3584. Se entrena con multi-token prediction (MTP) en varios pasos.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales (paridad cruzada con Qwen3 y superación de Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual según el autor). Incorpora escalado de reinforcement learning sobre entornos multi-agente y una infraestructura de entrenamiento multimodal con cerca del 100% de eficiencia respecto al entrenamiento solo texto. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (los benchmarks publicados corresponden a este modo).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento sobre código y matemáticas a escala reducida.
- Capacidades de agentes y razonamiento multi-paso, reforzadas mediante RL escalado.
- Soporte multilingüe amplio: 201 idiomas y dialectos declarados.
- Compatibilidad con tool calling / function calling a través de los motores de inferencia soportados (vLLM, SGLang, Transformers).
- Entrenamiento con multi-token prediction, que puede aprovecharse para decodificación especulativa.

## Casos de uso

- Prototipado rápido de asistentes multimodales: el tamaño de 0.87B permite iterar en local sobre descripciones de imágenes, OCR ligero o respuesta a preguntas visuales sin coste de API.
- Ajuste fino específico de tarea: al ser un modelo pequeño con licencia Apache 2.0, es adecuado para fine-tuning sobre dominios concretos (documentos, tickets, imágenes de producto) en una sola GPU.
- Clasificación y extracción de información de documentos escaneados: combinando el encoder de visión con la ventana de 262.144 tokens se pueden procesar lotes de páginas en una sola pasada.
- Agentes ligeros en el borde: su reducido tamaño permite desplegarlo en entornos con recursos limitados para tareas de enrutamiento, extracción de entidades o generación de respuestas cortas.
- Investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar Gated DeltaNet y atención con compuertas a pequeña escala.
- Generación de código asistida en local: para autocompletado o generación de fragmentos en IDE con latencia baja, aunque con calidad limitada frente a modelos mayores.
- Filtrado y moderación multimodal: análisis rápido de imagen+texto para preclasificar contenido antes de pasarlo a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo non-thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

No se han publicado en la información disponible resultados de benchmarks de visión, código (HumanEval) ni matemáticas (GSM8K) para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1.8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica entre 3 y 6 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits: en torno a 0.5 GB.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- GPU de datacenter (A100, H100) no necesarias para inferencia; útiles solo para fine-tuning o serving de alto throughput.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card). No se confirma soporte de llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | ~0.87B | 262.144 | 29.7 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | no disponible | no disponible | 55.3 | Apache 2.0 (según familia) | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible en esta ficha | 40.2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible en esta ficha | 69.6 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen por falta de datos de benchmarks de modelos externos en la información proporcionada. Destaca que el 0.8B rinde por debajo de sus hermanos mayores en conocimiento general, pero ofrece contexto mucho más largo y modalidad visual.

## Limitaciones y advertencias

- Rendimiento de conocimiento general bajo: MMLU-Pro de 29.7 y MMLU-Redux de 48.5, muy por debajo de modelos de 1.7B o 2B; no es adecuado para tareas que exijan razonamiento factual complejo.
- Riesgo elevado de alucinación por su escala reducida, especialmente en preguntas abiertas o de conocimiento enciclopédico.
- La model card indica que el uso previsto es prototipado, fine-tuning específico e investigación; no está pensado como modelo de producción de alta fiabilidad.
- El repositorio `lazzz3/Qwen3.5-0.8B` es una publicación derivada con 0 descargas y 0 likes; conviene verificar la integridad frente al repositorio oficial de Qwen.
- Los benchmarks publicados corresponden únicamente al modo non-thinking; no hay datos de rendimiento en modo thinking para esta variante.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite al LICENSE del repositorio oficial de Qwen; conviene revisarlo.
- El soporte declarado de 201 idiomas no está respaldado por benchmarks por idioma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazzz3/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
