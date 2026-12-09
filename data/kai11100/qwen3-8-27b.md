# Kai11100/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en Hugging Face bajo el identificador Kai11100/Qwen3.8-27B. Según la model card, se presenta como la generación más capaz de la familia de modelos abiertos Qwen, construida sobre la base arquitectónica de Qwen3.5 y orientada a tareas de programación, trabajo profesional, investigación y tareas agénticas de horizonte largo. El modelo es denso (no MoE) y cuenta con 27.781.427.952 parámetros totales según los pesos en safetensors, lo que lo sitúa en la franja de los 27B.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un diseño híbrido de 64 capas, e incorpora un codificador de visión que le permite procesar imágenes y vídeos de forma nativa. La longitud de contexto declarada es de 262.144 tokens de forma nativa, extensible hasta 1.000.000 de tokens. Incluye control flexible de razonamiento mediante modo thinking activado por defecto, desactivable por petición, y ajuste de profundidad mediante el parámetro `reasoning_effort`.

El modelo resulta relevante porque propone un formato compacto y desplegable (dense, 27B) con capacidades multimodales y agénticas, publicándose bajo licencia Apache 2.0. No obstante, la información disponible es limitada: el repositorio registra 0 descargas y 0 likes, los idiomas soportados no están declarados y la model card contiene tablas de benchmarks con formato incompleto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal híbrido con 64 capas y dimensión oculta de 5120. El layout interno es de 16 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, cada una acompañada de su red feed-forward con dimensión intermedia de 17.408. La Gated DeltaNet utiliza 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Gated Attention usa 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. El embedding de tokens y la salida LM tienen 248.320 entradas (con padding).

El entrenamiento incluye fases de pre-entrenamiento y post-entrenamiento. La model card menciona que el modelo fue entrenado con Multi-Token Prediction (MTP) en múltiples pasos, lo que puede habilitar decodificación especulativa. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card tampoco detalla innovaciones adicionales más allá del control de razonamiento (`reasoning_effort`, `preserve_thinking`) y del soporte nativo de visión y vídeo.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto y desactivable por petición.
- Ajuste de profundidad de razonamiento mediante `reasoning_effort`.
- Retención de contexto de razonamiento de mensajes históricos mediante `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Programación y tareas de terminal agénticas (la model card cita Terminal Bench 2.1).
- Planificación autónoma y manejo de retroalimentación del entorno para tareas agénticas de horizonte largo.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia en programación agéntica: el modelo puede ejecutar tareas de terminal de múltiples pasos y manejar retroalimentación del entorno, lo que lo hace adecuado para agentes de codificación que operan sobre repositorios y pipelines de CI/CD.
- Análisis de documentos técnicos con imágenes: gracias a su codificador de visión nativo, puede interpretar diagramas STEM, tablas y documentos escaneados junto con texto, útil en herramientas de investigación y revisión técnica.
- Procesamiento de vídeos largos: la ventana de contexto de 262.144 tokens y el soporte de vídeo de hasta una hora permiten resumir o extraer información de grabaciones extensas, como reuniones o clases.
- Investigación asistida: con razonamiento configurable y contexto largo, puede sintetizar literatura, comparar fuentes y mantener cadenas de razonamiento sobre documentos extensos.
- Automatización de flujos de trabajo profesionales: la planificación autónoma y la retención de contexto histórico permiten encadenar tareas de oficina con múltiples pasos y dependencias.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con pesos safetensors y compatibilidad con vLLM, SGLang y TokenSpeed, puede servirse en clústeres con GPUs de centro de datos para aplicaciones internas con requisitos de privacidad.
- Atención al cliente multimodal: puede gestionar conversaciones multi-turno con contexto largo e incorporar imágenes enviadas por el usuario, aunque la ausencia de datos sobre idiomas limita la evaluación en castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card incluye una tabla de rendimiento con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, y cita Terminal Bench 2.1 (Terminus) en la categoría de coding, pero los valores numéricos no están presentes en el extracto proporcionado. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se requieren al menos 80 GB de VRAM para un despliegue cómodo.
- GPU recomendadas: A100 80GB, H100 80GB, o múltiples GPUs de 48 GB en adelante. Para cuantización a 8 bits podría caber en una sola GPU de 48 GB; a 4 bits, en torno a 16-20 GB, aunque no se dispone de datos oficiales de cuantización.
- GPU de consumo: no confirmado. Un modelo de 27B en BF16 no cabe en GPUs consumer de 24 GB; en cuantización agresiva podría ser viable en RTX 4090 (24 GB) o RTX 5090, pero no hay información oficial al respecto.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos, hasta 1M | Apache 2.0 | Hugging Face (repo Kai11100) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | Citado en la model card como comparativa |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Citado en la model card como comparativa |
| Muse Glimmer-30B | ~30B (según nombre) | No disponible | No disponible | Citado en la model card como comparativa |

No se dispone de datos de rendimiento numérico para establecer una comparación cuantitativa. Las alternativas citadas aparecen únicamente como columnas en la tabla de benchmarks de la model card, sin valores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo, es susceptible de producir información incorrecta, especialmente en tareas de razonamiento largo.
- Idiomas: no se declaran los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- Contexto: aunque se declaran 262.144 tokens nativos y extensión hasta 1M, no se especifica el método de extensión ni el rendimiento en contextos extremos.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los términos exactos y las licencias de componentes de terceros.
- Madurez del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo día, sin evidencia de validación por la comunidad.
- La model card menciona un servicio alojado en Qwen Cloud con 1M de contexto por defecto y herramientas integradas, pero dicho servicio figura como "coming soon".
- No se confirma soporte explícito de tool calling ni de function calling en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Kai11100/Qwen3.8-27B
- Qwen Cloud (servicio alojado, próximamente): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
