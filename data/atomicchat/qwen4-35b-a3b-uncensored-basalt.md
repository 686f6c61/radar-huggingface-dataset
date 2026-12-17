# AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es una cuantización NVFP4 del modelo Qwen/Qwen4-35B-A3B realizada por AtomicChat, empaquetada en el formato propietario Basalt para su ejecución en GPUs NVIDIA Blackwell (arquitectura sm_120, como la RTX 5090). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B. La variante "Uncensored" implica que se ha aplicado algún tipo de ajuste fino o modificación para reducir los rechazos del modelo base ante solicitudes sensibles.

El paquete incluye el tokenizador, la tabla PLE (Positional Language Embedding), la capa de borrador MTP (Multi-Token Prediction) para decodificación especulativa y el codificador de visión, lo que lo convierte en un modelo multimodal image-text-to-text autocontenido. Se distribuye en dos builds (1.8 NVFP4 y v6 + Repair NVFP4), cada uno de 35,13 GB en disco, y requiere el runtime Basalt 0.7.3 o superior. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de este lanzamiento radica en que ofrece una ruta de despliegue local de un modelo MoE multimodal de 35B en una única GPU de consumo (RTX 5090 de 32 GB), con cuantización de 4 bits (NVFP4) y soporte de decodificación especulativa mediante MTP, lo que reduce la latencia de generación en hardware Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con MTP y codificador de visión |
| Parámetros totales | 35.000 millones (según nombre del modelo) |
| Parámetros activos | ~3.000 millones (según sufijo A3B) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de servidor usa --max-context 8192) |
| Tipos de cuantización | NVFP4 (4 bits, formato NVIDIA Blackwell) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), formato propietario del runtime Basalt; también existen builds GGUF, Strata y MLX 4-bit en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo de 35B. La variante Basalt añade una capa de borrador MTP (Multi-Token Prediction) que habilita decodificación especulativa, y un codificador de visión para entrada image-text-to-text. El paquete incluye además la tabla PLE y el tokenizador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La modificación "Uncensored" sugiere un ajuste fino posterior para reducir los rechazos, pero no se documenta el método exacto. La cuantización NVFP4 es una técnica de cuantización de 4 bits diseñada específicamente para los tensor cores de NVIDIA Blackwell (sm_120), que permite reducir el peso en memoria a aproximadamente 35 GB en disco (con tablas que Basalt puede leer desde SSD) y unos 19,2 GiB de pesos en GPU con contexto de 4.096 tokens según las pruebas del autor.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento configurable mediante el parámetro `reasoning_effort` (valores como "none").
- Capacidad multimodal image-text-to-text: el paquete incluye codificador de visión y el pipeline es image-text-to-text. El autor verificó la identificación de imágenes sólidas rojas y azules; no se evaluó razonamiento visual más amplio ni vídeo.
- Soporte de decodificación especulativa mediante la capa MTP incluida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "uncensored": el ajuste reduce los rechazos ante solicitudes sensibles, aunque no se documenta el alcance exacto.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con una RTX 5090 de 32 GB, el modelo puede procesar imágenes y texto en local sin depender de la nube, usando el runtime Basalt y el contexto configurado (por ejemplo, 8.192 tokens). Es adecuado por su tamaño de 35B en MoE con solo ~3B activos, que mantiene latencia baja.
- Generación de código y razonamiento técnico en local: el modelo puede usarse como backend de un IDE o CLI de asistencia de código, aprovechando el modo de razonamiento y la decodificación especulativa MTP para reducir la latencia en respuestas largas.
- Análisis de imágenes en flujos de trabajo de documentación: el codificador de visión permite describir o clasificar imágenes (por ejemplo, capturas, diagramas o fotos) dentro de un pipeline local, aunque el autor solo validó casos básicos de color.
- Despliegue de servidor OpenAI-compatible: el runtime Basalt expone un endpoint `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes que ya hablan con la API de OpenAI, con control de `temperature`, `max_tokens` y `reasoning_effort`.
- Investigación en alineación y seguridad: la variante "Uncensored" es útil para estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas frente al modelo base Qwen4-35B-A3B en tareas sensibles.
- Prototipado de agentes con razonamiento multi-paso: aunque no se documenta soporte explícito de tool calling, el modo de razonamiento y el contexto configurable permiten experimentar con cadenas de pensamiento y planes multi-paso en local.
- Evaluación comparativa de cuantizaciones: los dos builds (1.8 y v6 + Repair) permiten comparar precisión y latencia en el mismo conjunto de 300 preguntas, útil para decidir qué cuantización desplegar en producción.

## Benchmarks y rendimiento

El autor publica resultados de una evaluación propia con 300 preguntas en una RTX 5090, comparando los dos builds:

| Build | Preguntas correctas (de 300) | Tiempo de respuesta | Notas |
|---|---:|---|---|
| 1.8 NVFP4 | 272 | Referencia | Mayor puntuación observada en este conjunto |
| v6 + Repair NVFP4 | 266 | 20,4 % menos tiempo que 1.8 | Respuestas más cortas y menor tiempo total |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las pruebas de visión se limitaron a identificar imágenes sólidas rojas y azules; no se evaluó vídeo ni razonamiento visual amplio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,2 GiB de pesos en GPU con contexto de 4.096 tokens para el build 1.8, según el servidor Basalt; hay que añadir KV cache, buffers del runtime e imágenes. El archivo en disco ocupa 35,13 GB e incluye tablas que Basalt puede leer desde SSD.
- GPU recomendadas: NVIDIA Blackwell con sm_120 (RTX 5090 32 GB) o sm_121 integrado en sistemas Arm64 compatibles. El autor solo probó en RTX 5090.
- GPU de consumo: cabe en una RTX 5090 de 32 GB; no se indica compatibilidad con GPUs anteriores (Ampere, Ada) porque el formato NVFP4 requiere Blackwell.
- Opciones de despliegue: runtime Basalt 0.7.3 (Linux x86-64, Ubuntu 24.04, CUDA 13.0, driver 580.196.07, Python 3.12). Para otros runtimes existen builds GGUF, Strata y MLX 4-bit en repositorios separados de AtomicChat.
- Latencia y throughput: el build v6 + Repair redujo el tiempo total de respuesta un 20,4 % frente a 1.8 en el mismo conjunto de 300 preguntas; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, runtime Basalt | Cuantización NVFP4 para Blackwell, multimodal |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin modificación "uncensored" |
| Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Misma familia en formato GGUF para llama.cpp y similares |
| Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Misma familia en 4 bits para Apple Silicon |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 es agresiva (4 bits) y puede degradar la precisión frente al modelo base en tareas sensibles; el propio autor observa una diferencia de 6 puntos en 300 preguntas entre los dos builds (272 vs 266).
- El formato Basalt es propietario y requiere el runtime Basalt 0.7.3; no es compatible con vLLM, llama.cpp, Ollama o TGI. Para esos runtimes hay que usar los builds GGUF, Strata o MLX separados.
- La compatibilidad de hardware está restringida a NVIDIA Blackwell (sm_120/sm_121); no funciona en GPUs Ampere o Ada sin conversión.
- La variante "Uncensored" reduce los rechazos, lo que implica mayor riesgo de generar contenido sensible o inapropiado; debe evaluarse el cumplimiento normativo antes de usarla en producción.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- Las pruebas de visión son muy limitadas (solo imágenes de color sólido); no se validó razonamiento visual complejo ni vídeo.
- No se documenta soporte de tool calling ni de agentes multi-paso; no asumir su disponibilidad sin verificación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la modificación "uncensored" pueden estar sujetos a las políticas de uso de Qwen; revisar los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Runtime Basalt 0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- Requisitos de plataforma Basalt: https://github.com/jesdga95/basalt/blob/v0.7.3/docs/platforms.md
- Build GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Build Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Build MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Colección Qwen4 Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
