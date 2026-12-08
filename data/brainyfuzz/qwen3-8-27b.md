# BrainyFuzz/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado por el usuario BrainyFuzz en Hugging Face bajo licencia Apache 2.0. Según la model card, se presenta como la generación más capaz de la familia Qwen de modelos abiertos, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. Se trata de un modelo denso de 27 000 millones de parámetros (27 781 427 952 exactos según los pesos en safetensors) con un tamaño de repositorio de 55,6 GB.

El modelo es nativo en modalidad visión-lenguaje: procesa imágenes y vídeos además de texto, y está diseñado para llevar a cabo tareas complejas de múltiples pasos con mayor fiabilidad. Incorpora control flexible del razonamiento (modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención del contexto de razonamiento histórico mediante `preserve_thinking`).

La longitud de contexto nativa es de 262 144 tokens, extensible hasta 1 000 000. El modelo se distribuye en formato transformers/safetensors y la model card indica compatibilidad con vLLM, SGLang y TokenSpeed. Es relevante por su combinación de tamaño compacto (27B), contexto muy largo, capacidades multimodales y licencia permisiva, lo que lo hace apto para despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; capas híbridas Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 27 781 427 952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |
| Dimension oculta | 5120 |
| Numero de capas | 64 |
| Layout de capas | 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas de atencion lineal (Gated DeltaNet) | 48 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas de atencion (Gated Attention) | 24 para Q, 4 para KV; dimensión de cabeza 256 |
| Dimension de RoPE | 64 |
| Dimension intermedia FFN | 17 408 |
| Token embedding | 248 320 (padded) |
| MTP (Multi-Token Prediction) | Entrenado con múltiples pasos |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de atención: 64 capas organizadas en 16 bloques, cada uno compuesto por tres subcapas con Gated DeltaNet (atención lineal) seguidas de una subcapa con Gated Attention (atención completa con RoPE). La Gated DeltaNet usa 48 cabezas para V y 16 para QK con dimensión de cabeza 128, mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256. Esta combinación de atención lineal y atención completa busca equilibrar eficiencia en contextos largos con capacidad de recuperación precisa de información. El FFN tiene dimensión intermedia de 17 408.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento. La model card menciona entrenamiento con Multi-Token Prediction (MTP) en múltiples pasos, lo que puede habilitar decodificación especulativa o aceleración de inferencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas específicas de RLHF o DPO, más allá de la mención genérica a postentrenamiento. El codificador de visión es nativo y está integrado en la arquitectura, no como adaptador externo.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (activado por defecto, desactivable por petición).
- Ajuste de profundidad de razonamiento mediante el parámetro `reasoning_effort`.
- Retención del contexto de razonamiento en mensajes históricos mediante `preserve_thinking`.
- Comprensión de imágenes y vídeos de forma nativa (visión-lenguaje), incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Programación y tareas de terminal agénticas (según benchmarks de la model card).
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, aunque la orientación agéntica y la mención a herramientas integradas en la versión alojada sugieren soporte.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas agénticas de terminal: el modelo puede ejecutar flujos de trabajo en línea de comandos de múltiples pasos, interpretar la salida del entorno y corregir el rumbo, adecuado por su entrenamiento específico en Terminal Bench y su planificación autónoma.
- Análisis de documentos técnicos y diagramas STEM: gracias a su codificador de visión nativo, puede extraer información de figuras, esquemas y documentos escaneados, combinándola con razonamiento textual en una sola pasada.
- Procesamiento de vídeo de larga duración: su soporte para vídeos de hasta una hora permite resumir, indexar o responder preguntas sobre grabaciones extensas sin fragmentación manual.
- Asistencia a la programación en producción: con 262 144 tokens de contexto nativo puede mantener el estado de repositorios grandes y múltiples archivos, integrándose en pipelines de CI/CD mediante vLLM o SGLang.
- Investigación y revisión de literatura: el contexto extensible a 1 000 000 de tokens permite cargar artículos completos, patentes o expedientes y realizar síntesis cruzadas con trazabilidad.
- Atención al cliente con contexto largo: conversaciones multi-turno prolongadas y con historial extenso pueden gestionarse sin truncamiento, manteniendo coherencia y recuperando información de turnos anteriores.
- Análisis de vídeo para control de calidad industrial: inspección de grabaciones de procesos y detección de anomalías combinando comprensión visual y razonamiento textual.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. La información proporcionada solo incluye la cabecera de la sección de programación (Terminal Bench 2.1 Terminus) sin los valores numéricos de las celdas, por lo que no es posible reproducir los resultados. No se han publicado en la información disponible los valores numéricos de los benchmarks.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB.
- Cuantización a 8 bits: aproximadamente 28 GB de pesos, viable en una GPU de 40-48 GB (A100 40GB, L40S, RTX 6000 Ada).
- Cuantización a 4 bits: aproximadamente 14-16 GB de pesos, viable en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado para contexto largo.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para despliegue en BF16 con contexto largo; L40S o RTX 6000 Ada para cuantización 8 bits; RTX 4090/3090 para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 bits (RTX 4090, RTX 3090), con contexto reducido.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed (según la model card). No se menciona llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Modalidad | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262 144 (ext. 1M) | Apache 2.0 | Texto + imagen + vídeo | Hugging Face (BrainyFuzz) |
| Qwen3.6-27B | 27B (no confirmado) | No disponible | No disponible | No disponible | Referenciado en model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Referenciado en model card |
| Muse Glimmer-30B | 30B (no confirmado) | No disponible | No disponible | No disponible | Referenciado en model card |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible | Referenciado en model card |

Los datos de los modelos comparables provienen únicamente de la tabla de benchmarks de la model card; no se dispone de especificaciones detalladas de los mismos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se recomienda auditoría previa a producción.
- Riesgo de alucinación: inherente a los modelos generativos; el modo thinking y la retención de contexto de razonamiento pueden aumentar la longitud de las respuestas y el consumo de tokens.
- Limitaciones de contexto: aunque el contexto nativo es de 262 144 tokens y extensible a 1 000 000, el rendimiento efectivo en contextos muy largos no está cuantificado en la información disponible.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe sin evaluación previa.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; no obstante, el autor del repositorio (BrainyFuzz) no es el desarrollador original de la familia Qwen, por lo que conviene verificar la procedencia y los términos aplicables a los pesos.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La model card menciona un servicio alojado en Qwen Cloud con contexto de 1M por defecto y herramientas integradas, pero dicho servicio figura como "coming soon".
- No se detallan los datos de entrenamiento ni los procesos de alineación, lo que dificulta evaluar riesgos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/BrainyFuzz/Qwen3.8-27B
- Qwen Cloud (servicio alojado, próximamente): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
