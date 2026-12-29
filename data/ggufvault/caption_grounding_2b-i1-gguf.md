# ggufvault/caption_grounding_2B-i1-GGUF

## Resumen
`ggufvault/caption_grounding_2B-i1-GGUF` es una cuantización GGUF en formato `IQ4_XS` con imatrix del modelo multimodal `ostris/caption_grounding_2B`, concebido para tareas de captioning y grounding de objetos (image-text-to-text). Lo produce el perfil ggufvault, no el autor del modelo original, y sigue la lineage Qwen: la arquitectura es `Qwen3_5ForConditionalGeneration` con 2,27B de parámetros. El checkpoint base procede de `Qwen/Qwen3.5-2B`, sobre el que ostris activó capacidades de descripción y localización visual.

La relevancia actual radica en que ofrece un modelo de visión y lenguaje de tamaño pequeño (unos 2,27B) comprimido cuantizado a `IQ4_XS`, ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Esto permite despliegues locales o en GPU de consumo para pipelines de anotación automática de imágenes, generación de descripciones y grounding de objetos sin depender de APIs en la nube. La cuantización usa protección de tensores de salida/embedding en `Q8_0` y calibración imatrix con el corpus `bartowski_v6` (mezcla de chat, tool calling, código y CoT).

El repositorio ocupa 1,4 GB, tiene 1.677 descargas y licencia Apache-2.0. El modelo base original aporta plantilla ChatML «thinking-ready» con soporte de imagen y vídeo en el chat template.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parametros totales | 2,27B (según model card); 1.942.653.248 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix i1), protección de tensores de salida/embedding en Q8_0; cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también transformadores en el modelo base original) |

## Arquitectura y entrenamiento
La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal basado en Qwen3.5-2B, con codificador visual y proyector hacia el decoder de lenguaje. El modelo base `ostris/caption_grounding_2B` se entrenó para tareas de captioning y grounding (localización de objetos en imagen a partir de texto). No se dispone de detalles públicos sobre número de tokens de entrenamiento ni composición del dataset del modelo base en la información proporcionada.

La cuantización `i1-GGUF` usa imatrix calibrada con el corpus híbrido GGUFVault v6, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, dirigido a preservar rendimiento en chat, tool calling, matemáticas y código. La plantilla de chat es ChatML «thinking-ready» heredada de ostris, con etiquetas `think` y soporte de `--jinja` para tool calling.

## Capacidades
- Generación de descripciones de imágenes (captioning).
- Grounding de objetos: vinculación de entidades textuales a regiones o coordenadas de la imagen.
- Detección y localización de objetos a partir de prompts en lenguaje natural.
- Conversación multimodal multi-turno con gestión de imágenes y vídeos en el chat template.
- Soporte de plantilla ChatML compatible con tool calling / function calling (`<tool_call>`).
- Compatible con flujos «thinking» mediante etiquetas `think` en la plantilla del modelo base.
- Compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidad multilingüe no documentada.

## Casos de uso
- Anotación automática de datasets de visión por ordenador: generar captions y bounding boxes a partir de prompts para acelerar el etiquetado de imágenes en pipelines internos.
- Accesibilidad: describir imágenes y localizar objetos para sistemas que asistan a personas con discapacidad visual, aprovechando las capacidades multimodal del modelo base.
- Búsqueda visual semántica: usar el grounding para asociar consultas textuales con regiones concretas de la imagen antes de indexar en un motor de búsqueda.
- Moderación y análisis de contenido: identificar objetos o escenas sensibles en imágenes mediante grounding asistido, desplegado en local con llama.cpp.
- Integración en agentes con tool calling: el modelo puede emitir `tool_call` en ChatML para invocar APIs de visión externas o pipelines de enriquecimiento de datos.
- Prototipado local en estaciones de investigación: con una cuantización IQ4_XS de ~1 GB y 2,27B parámetros es viable en GPUs de consumo y portátiles para experimentar con pipelines image-text-to-text.
- Automatización de assets en marketing o e-commerce: generación de descripciones y detección de productos en catálogos de imágenes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~1–1,5 GB para IQ4_XS (archivo de 1,4 GB), más overhead de contexto y KV cache; el modelo base en bf16 requiere ~4,5–5 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB VRAM puede ejecutar la cuantización IQ4_XS; RTX 3060/4060/4090, A10, L4 y superiores para contextos largos.
- Cabe en GPU de consumo (RTX 3060 6 GB, RTX 4060 Ti 8 GB, incluso integradas con suficiente RAM unificada), así como en CPU con llama.cpp.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; cuantizaciones estáticas Q4_K_M/Q5_K_M/Q6_K/Q8_0 disponibles en el repo hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-i1-GGUF (este) | ~2,27B | no disponible | Apache-2.0 | GGUF, llama.cpp, Ollama, LM Studio | Cuantización imatrix IQ4_XS de un modelo grounding/captioning |
| ostris/caption_grounding_2B | ~2,27B | no disponible | Apache-2.0 | Transformers / safetensors | Modelo base original no cuantizado |
| ggufvault/caption_grounding_2B-GGUF | ~2,27B | no disponible | Apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Versión con K-quants estáticos |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible | Transformers | Modelo de lenguaje base sin fine-tuning de grounding |

## Limitaciones y advertencias
- Es una cuantización a 4 bits: puede degradar ligeramente la precisión en grounding comparada con el modelo base en bf16.
- Al ser un modelo de 2,27B, la precisión de grounding y detección de objetos es limitada frente a modelos específicos de visión mayores; riesgo de alucinación de objetos o coordenadas.
- Los datos de contexto, idiomas y composición del entrenamiento del modelo base no están disponibles públicamente.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base original y de Qwen3.5-2B antes de uso comercial.
- El uso de detección/grounding requiere prompts específicos según el formato de la model card original; la plantilla ChatML puede no documentar el formato exacto de salida de bounding boxes.
- No se han publicado benchmarks que respalden las afirmaciones de calidad del autor.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Repo hermano con K-quants: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Lineage Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
