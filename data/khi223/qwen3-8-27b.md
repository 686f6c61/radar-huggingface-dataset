# Khi223/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal de tipo denso con codificador de visión, publicado en el Hub de Hugging Face bajo el identificador Khi223/Qwen3.8-27B y licencia Apache 2.0. La model card lo presenta como parte de la generación Qwen3.8, construida sobre la base arquitectónica de Qwen3.5, con mejoras en programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El modelo combina un transformer híbrido con capas de atención lineal Gated DeltaNet y capas de atención con compuerta (Gated Attention), e incorpora predicción multi-token (MTP).

Con 27.781.427.952 parámetros totales (27B según la model card), una dimensión oculta de 5120 y 64 capas, el modelo ofrece una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000. Es relevante ahora porque empaqueta capacidades de visión-lenguaje nativas (imágenes y vídeos de hasta una hora), control flexible del modo de razonamiento mediante etiquetas think y parámetros como `reasoning_effort` y `preserve_thinking`, y compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.

El repositorio ocupa 55,6 GB y los pesos están en formato safetensors. El pipeline declarado es image-text-to-text y la librería es transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang y TokenSpeed) |

Datos adicionales de arquitectura: dimensión oculta 5120; embedding de tokens 248.320 (con padding); 64 capas; FFN con dimensión intermedia 17.408; salida LM de 248.320 (con padding); Gated DeltaNet con 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y dimensión de RoPE 64.

## Arquitectura y entrenamiento

El modelo es un transformer causal híbrido que alterna bloques de atención lineal Gated DeltaNet con bloques de Gated Attention en un patrón de 16 repeticiones de tres bloques DeltaNet seguidos de un bloque de atención con compuerta. Esta combinación busca reducir el coste computacional de la atención en contextos muy largos (hasta 262.144 tokens nativos y 1.000.000 extendidos) manteniendo la capacidad de recuperación de la atención completa. La Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión de cabeza 256, mientras que la Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimensión 128. El modelo incorpora además Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa y mayor throughput en inferencia.

La model card indica que el modelo ha pasado por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. Tampoco se especifica el proceso de alineación ni los datos multimodales utilizados para el codificador de visión. La información disponible no permite confirmar innovaciones adicionales más allá del layout híbrido, el MTP y el control flexible del razonamiento.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por petición mediante etiquetas think.
- Control de la profundidad de razonamiento mediante el parámetro `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora de duración.
- Programación y tareas de terminal agénticas (la model card reporta resultados en Terminal Bench 2.1).
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling: la model card menciona herramientas integradas oficiales en la versión alojada y compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed para despliegue.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, lo que permite mantener el historial completo de una interacción prolongada sin truncar información relevante.
- Generación de código en producción: con soporte de tool calling y compatibilidad con vLLM y SGLang, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y tareas de terminal agénticas como las evaluadas en Terminal Bench 2.1.
- Análisis de documentos y diagramas STEM: el codificador de visión nativo permite extraer información de figuras, gráficos y documentos técnicos, útil en flujos de investigación y extracción de datos estructurados.
- Procesamiento de vídeo de larga duración: la capacidad de entender vídeos de hasta una hora habilita casos como resumen de reuniones, análisis de grabaciones de vigilancia o revisión de material docente sin segmentación manual.
- Agentes autónomos de largo horizonte: la planificación mejorada y el manejo de retroalimentación del entorno permiten encadenar múltiples pasos con tool calling en tareas de investigación o automatización de procesos.
- Asistentes de investigación con razonamiento controlable: el parámetro `reasoning_effort` permite ajustar la profundidad del razonamiento según el coste computacional disponible, útil en entornos con presupuesto de latencia variable.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0, puede servirse en clústeres con vLLM o SGLang sin depender de una API externa.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de rendimiento con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, organizada por categorías como Coding. Sin embargo, en la información proporcionada la tabla aparece truncada y solo se muestra la fila "Agentic terminal coding — Terminal Bench 2.1 (Terminus)" sin los valores numéricos asociados. No se han publicado resultados numéricos completos de benchmarks en la información disponible.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55,6 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB de VRAM.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o H200. Para contextos de 262.144 tokens el KV cache crece de forma significativa y puede requerir múltiples GPU o tensor parallelism.
- Cuantización: la información proporcionada no detalla formatos de cuantización soportados. En caso de disponer de GGUF o cuantizaciones de 4-8 bits, el modelo podría caber en GPU consumer de 24 GB (RTX 4090) con cuantización agresiva, pero esto no está confirmado en la documentación disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada. La presencia de Multi-Token Prediction (MTP) sugiere que el modelo está diseñado para decodificación especulativa y mayor throughput, pero no se aportan cifras.

## Comparativa con modelos similares

La model card incluye una comparativa con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero los valores numéricos no están disponibles en la información proporcionada. A continuación se resume lo que sí se conoce:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativos, hasta 1.000.000 | Apache 2.0 | Pesos en Hugging Face (Khi223/Qwen3.8-27B) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | 30B (según nombre) | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo entrenado con datos web, es previsible que herede sesgos de esos datos, pero no hay confirmación en la model card.
- Riesgo de alucinación: no se aportan datos específicos; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento largo o con contexto extenso.
- Limitaciones de contexto o idioma: la longitud de contexto nativa es de 262.144 tokens y la extensión a 1.000.000 requiere configuración adicional; los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías. No se indican restricciones adicionales.
- Caveats para producción: el repositorio tiene solo 22 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado o de baja adopción; conviene validar la integridad de los pesos y la reproducibilidad de los resultados antes de usarlo en producción. La model card menciona una versión alojada en Qwen Cloud "coming soon", por lo que la API gestionada aún no está disponible. La tabla de benchmarks está truncada en la información disponible, lo que impide verificar los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/Khi223/Qwen3.8-27B
- Qwen Cloud (servicio alojado, próximamente): https://www.qwencloud.com
- Qwen3.8-27B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
