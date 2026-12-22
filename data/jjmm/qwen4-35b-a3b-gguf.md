# jjmm/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen (Alibaba), distribuido en cuantizaciones GGUF por el usuario jjmm a partir de la versión publicada por Unsloth. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) muy dispersa: 35.000 millones de parámetros totales con solo 3.000 millones activos por token, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales de MTP (multi-token prediction).

Su relevancia actual radica en que ofrece una ventana de contexto nativa de 1.048.576 tokens con un coste de caché drásticamente reducido, y está optimizado para tareas agénticas de largo horizonte (flujos de trabajo prolongados, desarrollo frontend, modelado 3D, generación de código con herramientas). Los GGUFs de Unsloth Dynamic v3.1 incluyen decodificación especulativa MTP opcional y la posibilidad de descargar el módulo Engram a SSD para reducir el consumo de RAM/VRAM, lo que permite ejecutar cuantizaciones de 3 bits en tan solo 18 GB de RAM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE; incluye encoder de visión, embeddings n-gram y MTP |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; 56.376.690.560 pesos completos según metadatos del Hub) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1, incluye 3-bit con Engram offload a SSD); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

La arquitectura de Qwen4-35B-A3B combina dos mecanismos de atención en un patrón repetido 10 veces: cada bloque contiene 3 capas de Gated DeltaNet (atención lineal, 32 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de 1 capa de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión 256, RoPE de 64, indexador MQA con 4 cabezas de consulta y 1 compartida, presupuesto de 512 bloques o 2048 tokens). Cada capa de atención va seguida de un bloque MoE con 256 expertos, 8 enrutados + 1 compartido activados por token, dimensión intermedia de experto 512. La dimensión oculta es 2048, hay 40 capas, una capa MTP entrenada con múltiples pasos y un módulo de residual con compuerta de 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas/trigramas) se aplican en la capa 2, mejorando la calidad sin coste adicional de cómputo ni memoria.

El modelo se entrenó en dos fases (pre-entrenamiento y post-entrenamiento), pero no se han publicado en la información disponible el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. Como innovaciones destacables: el contexto nativo de 1M tokens con caché reducida, la decodificación especulativa MTP integrada en cada cuantización, el offload del módulo Engram a SSD (con posibilidad de intercambiar n-gramas) y una mejora de la eficiencia de tokens en tareas agénticas (menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo).

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento ("thinking") bien separados.
- Comprensión de imágenes (pipeline `image-text-to-text`), incluyendo tareas de visión-lenguaje.
- Generación de código, con rendimiento reforzado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: planificación multi-paso, ejecución sostenida de tareas y uso de herramientas.
- Soporte de tool calling / function calling (integrado en el pipeline conversacional; detalles exactos no disponibles).
- Procesamiento de secuencias muy largas (hasta 1.048.576 tokens) gracias a la atención lineal + dispersa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa MTP opcional para acelerar la inferencia.

## Casos de uso

- **Agentes de largo horizonte para tareas de conocimiento**: el modelo puede mantener una sesión agéntica de horas con contexto de 1M tokens, ejecutando subtareas encadenadas con tool calling y reduciendo las rondas de interacción gracias a su eficiencia de tokens.
- **Desarrollo frontend asistido**: generación y refactorización de código de interfaz (React, Vue, CSS) con soporte de herramientas, adecuado por su rendimiento reforzado en entregables visuales y creativos.
- **Análisis de documentos extensos**: resumen y extracción de información sobre libros, contratos o bases de código de cientos de miles de tokens sin troceado, aprovechando la ventana nativa de 1M.
- **Atención al cliente automatizada multi-turno**: conversaciones largas con historial extenso y acceso a herramientas de consulta (pedidos, tickets) gracias al contexto de 1M y al tool calling.
- **Modelado 3D y prototipado de videojuegos**: generación de scripts y configuración de herramientas profesionales (Blender, motores de juego) en un flujo agéntico con contexto prolongado.
- **Asistente multimodal de inspección**: descripción y análisis de imágenes (capturas de pantalla, diagramas, fotos de producto) combinado con razonamiento textual y salida estructurada.
- **Despliegue local con recursos limitados**: cuantizaciones de 3 bits con Engram offload a SSD permiten ejecutar el modelo en 18 GB de RAM en equipos de consumo, útil para prototipado y uso personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo GGUF ocupa 79,8 GB en total (incluye varias cuantizaciones). Según la model card, la cuantización de 3 bits con Engram offload a SSD puede ejecutarse con 18 GB de RAM.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de las cuantizaciones (hasta ~80 GB en el repo), se intuye que las cuantizaciones altas requieren GPUs de 40-80 GB (A100/H100) o múltiples GPUs; las cuantizaciones bajas con offload podrían caber en GPUs de consumo con 24 GB (RTX 4090) o incluso en RAM del sistema.
- Cabe en GPU de consumo: sí, al menos la cuantización de 3 bits con Engram offload a SSD (18 GB de RAM), según la model card.
- Opciones de despliegue: llama.cpp, Unsloth Desktop; vLLM, TGI, Ollama y otros no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; la model card indica que MTP acelera la inferencia y que la arquitectura híbrida reduce el coste de caché en secuencias largas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. La model card menciona como referencias de la misma familia a Qwen3.8-Flash-Next (predecesor) y Qwen4-Max (modelo insignia ultra-disperso), pero sin cifras comparativas. No disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido incorrecto, especialmente en tareas de conocimiento factual.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del inglés.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la conversión GGUF de Unsloth.
- Este repositorio (jjmm/Qwen4-35B-A3B-GGUF) tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: es una conversión de terceros sin validación comunitaria; para producción se recomienda usar el GGUF oficial de Unsloth (unsloth/Qwen4-35B-A3B-GGUF).
- El tamaño del repo (79,8 GB) implica un consumo de disco considerable y descargas largas.
- La ventana de 1M tokens es nativa, pero el rendimiento efectivo en secuencias extremas no está cuantificado en la información disponible.
- La decodificación especulativa MTP es opcional y su ganancia real depende del backend (llama.cpp / Unsloth Desktop).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjmm/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guía de ejecución de Qwen4-35B-A3B (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (intercambio de n-gramas): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP (decodificación especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord de Unsloth: https://discord.gg/unsloth
