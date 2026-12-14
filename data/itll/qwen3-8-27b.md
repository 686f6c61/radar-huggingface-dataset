# ITLL/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el usuario ITLL en Hugging Face bajo licencia Apache 2.0. Según la model card, se trata de la generación más reciente de la familia Qwen de modelos abiertos, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y flujos agénticos de largo horizonte. El modelo combina un transformer híbrido con capas de atención lineal (Gated DeltaNet) y atención completa con compuertas (Gated Attention), lo que permite gestionar contextos muy largos con un coste computacional contenido.

Con 27 781 427 952 parámetros totales (aproximadamente 27B), 64 capas y una dimensión oculta de 5120, el modelo se posiciona como una alternativa densa y desplegable frente a modelos mayores. Su contexto nativo es de 262 144 tokens, extensible hasta 1 000 000, y su pipeline declarado es image-text-to-text, lo que indica comprensión nativa de imágenes y vídeos además de texto. Incorpora control flexible de razonamiento mediante modo thinking activable o desactivable por petición, ajuste de la profundidad de razonamiento con `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de la familia Qwen que aún no cuenta con descargas ni interacciones en el Hub en el momento de la consulta; por otro, permite evaluar si su combinación de contexto largo, capacidades multimodales y soporte agéntico encaja en despliegues de producción. La información disponible proviene exclusivamente de la model card publicada por el autor; los datos no confirmados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; capas Gated DeltaNet (atención lineal) y Gated Attention (atención completa con compuertas) |
| Parámetros totales | 27 781 427 952 (≈27B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantización | No disponible en la model card; el repo contiene safetensors (55,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |
| Dimensión oculta | 5120 |
| Número de capas | 64 |
| Layout de capas | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Embedding de tokens | 248 320 (con padding) |
| Cabezas de atención lineal (Gated DeltaNet) | 48 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas de atención completa (Gated Attention) | 24 para Q, 4 para KV; dimensión de cabeza 256 |
| Dimensión de RoPE | 64 |
| Dimensión intermedia FFN | 17 408 |
| MTP (Multi-Token Prediction) | Entrenado con múltiples pasos |
| Etapa de entrenamiento | Pre-entrenamiento y post-entrenamiento |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal híbrido con un codificador de visión integrado. El bloque de lenguaje se organiza en 64 capas con un patrón repetido de 16 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention. La Gated DeltaNet es un mecanismo de atención lineal con 48 cabezas para el valor y 16 para query/key, con dimensión de cabeza 128, mientras que la Gated Attention emplea atención completa con 24 cabezas de query y 4 de key/value, dimensión de cabeza 256 y RoPE de dimensión 64. Esta combinación busca reducir el coste cuadrático de la atención en secuencias largas sin renunciar a la calidad de la atención completa en puntos clave de la red.

El modelo se entrenó en dos etapas, pre-entrenamiento y post-entrenamiento, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos, una técnica que permite predecir varios tokens por paso y que puede aprovecharse para decodificación especulativa o aceleración de inferencia. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos se consideran no disponibles. Sí se documenta el control flexible del razonamiento: el modo thinking está activo por defecto, puede desactivarse por petición, la profundidad se ajusta con `reasoning_effort` y el contexto de razonamiento histórico se conserva mediante `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking activable y desactivable por petición.
- Programación y tareas de terminal agénticas, con mejoras declaradas en coding y trabajo profesional.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Ejecución agéntica autónoma: planificación, manejo de retroalimentación del entorno y finalización de tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento con `preserve_thinking`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas oficiales en Qwen Cloud lo hacen plausible; tratar como no disponible hasta verificación.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistencia en programación y terminal: el modelo puede integrarse en entornos de desarrollo para resolver tareas de codificación agéntica, interpretar la salida de comandos y corregir errores de forma iterativa, aprovechando su entrenamiento específico en Terminal Bench y su contexto de 262 144 tokens para mantener el estado de una sesión larga.
- Análisis de documentos técnicos y diagramas STEM: gracias a su codificador de visión, puede extraer información de figuras, esquemas y documentos escaneados, lo que resulta útil en investigación y ingeniería para resumir patentes, manuales o papers con componentes gráficos.
- Procesamiento de vídeo de larga duración: con soporte para vídeos de hasta una hora, puede emplearse en revisión de grabaciones de reuniones, análisis de material formativo o inspección de vídeo de vigilancia, generando resúmenes y respuestas sobre eventos concretos.
- Agentes autónomos de larga duración: su planificación y manejo de retroalimentación del entorno permiten construir agentes que ejecuten flujos de trabajo de varios pasos, como investigación web, recopilación de datos y generación de informes, con contexto extensible hasta 1 000 000 de tokens.
- Atención al cliente técnica: con contexto largo y comprensión de imágenes, puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o diagramas de error, manteniendo el hilo durante sesiones prolongadas.
- Investigación y revisión bibliográfica: el modelo puede resumir y comparar grandes volúmenes de documentación científica, manteniendo referencias cruzadas dentro de su ventana de contexto y razonando sobre metodologías.
- Automatización de tareas profesionales con documentos: extracción de datos de facturas, contratos o formularios con componentes visuales, combinando OCR implícito vía visión con razonamiento sobre el contenido textual.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0, puede alojarse en servidores con GPUs de gama alta para aplicaciones que requieran soberanía de datos.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos, pero el contenido proporcionado está truncado y solo se aprecia el encabezado de la sección de coding y la primera fila (Terminal Bench 2.1, Terminus) sin valores numéricos. No se han podido extraer cifras completas de MMLU, HumanEval, GSM8K ni del resto de benchmarks. Los datos numéricos de rendimiento se consideran no disponibles en la información proporcionada.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Resto de benchmarks | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 28 GB de pesos, viable en una GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada) con contexto reducido.
- Cuantización a 4 bits: alrededor de 14-16 GB de pesos, lo que permite ejecución en GPUs de consumo como RTX 4090 (24 GB) o RTX 5090, con contexto limitado.
- GPUs recomendadas: A100 80GB, H100 80GB, H200 para despliegues de producción con contexto largo; L40S o RTX 6000 Ada para cuantización 8 bits; RTX 4090/5090 para cuantización 4 bits en entornos de desarrollo.
- Despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La presencia de MTP entrenado con múltiples pasos sugiere que puede aprovecharse para decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

La model card menciona explícitamente Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max como referencias de comparación, pero los datos numéricos de la tabla están truncados. La siguiente comparativa se limita a lo que puede confirmarse.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | ≈27B (denso) | 262 144 nativo, hasta 1 000 000 | Apache 2.0 | Pesos en Hugging Face (repo ITLL/Qwen3.8-27B) |
| Qwen3.6-27B | ≈27B (según nombre) | no disponible | no disponible | Mencionado en la model card; no se aporta enlace |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | Probablemente servicio propietario o API; no confirmado |
| Muse Glimmer-30B | ≈30B (según nombre) | no disponible | no disponible | Mencionado en la model card; no se aporta enlace |
| Opus4.6 Max | no disponible | no disponible | no disponible | Probablemente modelo propietario; no confirmado |

No se dispone de datos de rendimiento comparativo verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado con datos web a gran escala, es probable que herede sesgos sociales y culturales, pero no se aporta evidencia concreta.
- Riesgo de alucinación: no cuantificado; el modo thinking activo por defecto puede reducir errores en tareas de razonamiento, pero no elimina el riesgo en generación abierta.
- Limitaciones de contexto: aunque el contexto nativo es de 262 144 tokens y se declara extensible a 1 000 000, la calidad en el extremo superior de la ventana no está verificada en la información disponible.
- Idiomas: no se especifica la lista de idiomas soportados; el rendimiento en castellano no está garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero conviene revisar las condiciones de los datos de entrenamiento, que no se detallan.
- Repositorio con cero descargas y cero interacciones: el modelo fue creado y actualizado el 2026-12-14 y no cuenta con validación comunitaria; la autoría corresponde al usuario ITLL, no a un canal oficial verificado de Qwen, lo que introduce incertidumbre sobre la procedencia y la integridad de los pesos.
- El servicio Qwen Cloud se anuncia como "coming soon"; las capacidades de la versión alojada (contexto de 1M por defecto, herramientas oficiales) no deben asumirse en el despliegue local.
- Compatibilidad de tool calling no confirmada explícitamente en la información disponible.
- El tamaño del repo (55,6 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/Qwen3.8-27B
- Página de Qwen Cloud para Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
