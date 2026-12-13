# drawthingsai/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), distribuido en Hugging Face a través de la cuenta drawthingsai. Se trata de la generación más reciente de la familia abierta Qwen, construida sobre la base arquitectónica de Qwen3.5 y orientada a cargas de trabajo de programación, trabajo profesional, investigación y tareas agénticas de largo horizonte. El modelo es denso (no MoE), con 27.000 millones de parámetros, y se presenta como un modelo nativo visión-lenguaje capaz de entender imágenes y vídeos.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención completa (Gated Attention) en un patrón híbrido de 64 capas, e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.000.000, lo que lo sitúa en la gama alta de ventanas de contexto para modelos de su tamaño. El control flexible del razonamiento (modo think activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento con `preserve_thinking`) es una de sus señas de identidad.

Su relevancia actual radica en que ofrece capacidades de agente autónomo, visión nativa y contexto muy largo en un tamaño compacto y desplegable (27B), con licencia Apache 2.0, lo que facilita su integración en infraestructura propia sin las restricciones de licencia de otros modelos de la competencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Gated DeltaNet + Gated Attention) con codificador de visión |
| Parámetros totales | 27B |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers; compatible con vLLM, SGLang, TokenSpeed) |

Datos arquitectónicos adicionales: dimensión oculta 5.120; embedding de tokens 248.320 (con padding); 64 capas con layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); Gated DeltaNet con 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y dimensión de RoPE 64; FFN con dimensión intermedia 17.408; salida LM de 248.320 (con padding); MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que alterna bloques de atención lineal (Gated DeltaNet) con bloques de atención completa (Gated Attention) en una proporción de 3 a 1, repetida 16 veces a lo largo de 64 capas. Este diseño reduce el coste computacional del procesamiento de secuencias largas manteniendo la capacidad de atención global en puntos estratégicos de la red. La inclusión de Multi-Token Prediction (MTP) entrenado con múltiples pasos permite decodificación especulativa y mejora el throughput en inferencia. El codificador de visión es nativo, integrado en el pipeline image-text-to-text, y da soporte tanto a imágenes como a vídeos de hasta una hora de duración.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO; esa información no está disponible. Sí se documenta el control flexible del razonamiento como innovación de postentrenamiento: modo think activado por defecto, desactivable por petición, con parámetro `reasoning_effort` para ajustar la profundidad del razonamiento y `preserve_thinking` para retener el contexto de razonamiento de mensajes históricos.

## Capacidades

- Generación de texto y razonamiento con modo think flexible (activado por defecto, desactivable, con profundidad ajustable).
- Programación y tareas de terminal agénticas (evaluado en Terminal Bench 2.1 con el harness Terminus).
- Comprensión nativa de imágenes y vídeos, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling y function calling, con herramientas integradas en la versión alojada.
- Razonamiento multi-paso y ejecución agéntica de largo horizonte.
- Compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no se detallan los idiomas soportados en la información disponible.
- Retención de contexto de razonamiento entre turnos mediante `preserve_thinking`.

## Casos de uso

- Automatización de tareas de terminal y CI/CD: el modelo puede ejecutar tareas agénticas de terminal (evaluado en Terminal Bench 2.1) e integrarse en pipelines para resolución autónoma de incidencias de build, gestión de repositorios y ejecución de comandos con retroalimentación del entorno.
- Asistencia de programación en producción: con soporte de tool calling y contexto de 262.144 tokens, puede analizar repositorios completos, generar parches y mantener coherencia entre múltiples archivos en una sola sesión.
- Análisis de documentos técnicos y diagramas STEM: su codificador de visión nativo permite extraer información de figuras, esquemas y documentación escaneada, útil en investigación y ingeniería.
- Procesamiento de vídeo de larga duración: la capacidad de entender vídeos de hasta una hora lo hace adecuado para resumen y análisis de grabaciones de reuniones, clases o vigilancia.
- Agentes autónomos de investigación: el razonamiento multi-paso con `reasoning_effort` ajustable y la retención de contexto permiten encadenar búsquedas, lecturas y síntesis en tareas de investigación prolongadas.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso gracias a la ventana de 262.144 tokens y al modo think desactivable para respuestas de baja latencia.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B con licencia Apache 2.0, puede servirse con vLLM, SGLang o TokenSpeed en clústeres de GPU sin restricciones de licencia comercial.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. La información proporcionada solo incluye la cabecera de la tabla y la primera fila (Agentic terminal coding, Terminal Bench 2.1 con Terminus), sin los valores numéricos, por lo que no es posible reproducir los resultados completos.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible los valores numéricos del resto de benchmarks de la tabla original (categorías de coding, trabajo profesional, investigación y tareas agénticas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (27B), en FP16 requeriría aproximadamente 54 GB de pesos, y en cuantizaciones de 8 bits alrededor de 27 GB; estos cálculos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponible. El repositorio ocupa 71,3 GB, lo que sugiere pesos en precisión alta.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También existe una versión alojada en Qwen Cloud (próximamente) con contexto de 1M por defecto y herramientas integradas.
- Latencia y throughput: no disponibles. La presencia de MTP entrenado con múltiples pasos sugiere soporte de decodificación especulativa, que mejoraría el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B (denso) | 262.144 nativo, hasta 1M | Apache 2.0 | Pesos abiertos en HF; API en Qwen Cloud (próximamente) |
| Qwen3.6-27B | 27B (no detallado) | no disponible | no disponible | Referenciado en benchmarks de la model card |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | Referenciado en benchmarks de la model card |
| Muse Glimmer-30B | 30B (no detallado) | no disponible | no disponible | Referenciado en benchmarks de la model card |
| Opus4.6 Max | no disponible | no disponible | no disponible | Referenciado en benchmarks de la model card |

No se dispone de datos de rendimiento numérico para establecer una comparación cuantitativa entre estos modelos; la model card los incluye como referencias comparativas, pero los valores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; como todo modelo generativo, existe riesgo inherente, especialmente en tareas de investigación y razonamiento multi-paso.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, la extensión hasta 1M se describe como "extensible", sin garantías de rendimiento equivalente en esa longitud.
- Idiomas soportados: no especificados; no se puede confirmar el rendimiento multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la versión alojada en Qwen Cloud, que puede tener condiciones distintas.
- Compatibilidad: la model card menciona compatibilidad con Transformers, vLLM, SGLang y TokenSpeed, pero no se detallan versiones mínimas ni requisitos exactos.
- El modo think está activado por defecto, lo que incrementa la latencia y el consumo de tokens; para aplicaciones de baja latencia debe desactivarse explícitamente por petición.
- La información sobre cuantizaciones disponibles es inexistente; no se confirma soporte de GGUF ni de formatos para llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/drawthingsai/Qwen3.8-27B
- Qwen Cloud (servicio alojado, próximamente): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
