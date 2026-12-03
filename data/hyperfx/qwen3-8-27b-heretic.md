# HyperFX/Qwen3.8-27B-Heretic

## Resumen

HyperFX/Qwen3.8-27B-Heretic es una versión "decensored" (abliterated) del modelo Qwen/Qwen3.8-27B, publicada por el usuario HyperFX. El modelo base es un modelo denso de 27B parámetros de la familia Qwen3.8, un modelo nativo de visión-lenguaje con control flexible de razonamiento y una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa Gated Attention. La modificación se realizó con la herramienta Heretic (fork personalizado de timrohrbaugh) v1.2.0+custom empleando el método Arbitrary-Rank Ablation (ARA), que elimina la tendencia del modelo a rechazar peticiones mediante la ablación de direcciones en el espacio de activaciones.

El resultado es un modelo que, según la model card, reduce los rechazos de 99/100 a 0/100 en una batería de 100 prompts, con una divergencia KL de 0,0535 respecto al original. La ablación se aplica entre las capas 26 y 56, con pesos de preservación de comportamiento bueno de 0,9432 y de corrección de comportamiento malo de 0,0009.

Es relevante para quienes necesitan un modelo de 27B con capacidades de visión, contexto nativo de 262.144 tokens (extensible a 1M) y sin las restricciones de alineación del modelo original, aunque con las advertencias éticas y legales que implica el uso de modelos abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet (atención lineal) + Gated Attention |
| Parametros totales | 27.356.728.560 (27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; compatible con cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Dimension oculta | 5.120 |
| Capas | 64 (layout: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Cabezas de atención | Gated Attention: 24 Q / 4 KV, dim 256; Gated DeltaNet: 48 V / 16 QK, dim 128 |
| FFN intermedio | 17.408 |
| Embedding / LM output | 248.320 (padded) |
| MTP | Entrenado con múltiples pasos (Multi-Token Prediction) |
| Tamaño del repo | 55,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 64 capas organizadas en 16 bloques, cada uno con tres capas de Gated DeltaNet (atención lineal con 48 cabezas de valor y 16 de query-key, dimensión 128) seguidas de una capa de Gated Attention (24 cabezas de query y 4 de key-value, dimensión 256, RoPE de 64 dimensiones). Incluye un encoder de visión para entrada image-text-to-text y fue entrenado con Multi-Token Prediction (MTP) en múltiples pasos. El modelo base pasó por pre-entrenamiento y post-entrenamiento (la model card no detalla el número de tokens ni la composición del dataset).

La modificación Heretic aplica Arbitrary-Rank Ablation (ARA) sobre las activaciones entre las capas 26 y 56, con un peso de preservación de comportamiento bueno de 0,9432, un peso de corrección de comportamiento malo de 0,0009, un peso de sobrecorrección relativa de 0,5038 y un neighbor_count de 10. El proceso busca eliminar la dirección de rechazo sin degradar en exceso las capacidades del modelo, lo que se refleja en una divergencia KL de 0,0535 frente al original.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, desactivable por petición, con profundidad de razonamiento ajustable mediante `reasoning_effort` y retención de contexto de razonamiento histórico vía `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Generación de código y tareas de trabajo profesional e investigación, con mejoras respecto a generaciones anteriores de Qwen.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Soporte de tool calling / function calling y compatibilidad con harnesses y herramientas de desarrollo populares.
- Capacidades multilingües: no detalladas en la información disponible.
- Ausencia de rechazos en la batería de 100 prompts de la model card (0/100 frente a 99/100 del original).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens nativos, manteniendo el hilo de la conversación y el razonamiento histórico si se activa `preserve_thinking`.
- Análisis de documentos técnicos con imágenes: al ser image-text-to-text, puede procesar diagramas STEM, capturas de pantalla y documentos escaneados junto con el texto, útil en soporte técnico o auditoría documental.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores, con modo thinking para razonamiento multi-paso.
- Agentes autónomos de larga duración: su capacidad de planificación y manejo de retroalimentación del entorno permite tareas de varios pasos, como investigación web o automatización de flujos de trabajo.
- Procesamiento de vídeo para análisis de contenido: comprensión de vídeos de hasta una hora para resumen, extracción de información o moderación de contenido.
- Investigación sin restricciones de alineación: escenarios de investigación académica sobre seguridad, sesgos o comportamiento de modelos que requieren respuestas sin rechazos, siempre bajo revisión ética.
- Asistente de análisis de datos con contexto largo: ingestión de grandes volúmenes de texto (informes, logs, documentación) dentro de la ventana de 262K tokens para extracción de conclusiones.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks del modelo base Qwen3.8-27B frente a Qwen3.6-27B, Qwen3.7-Plus y Muse Glimmer-30B, pero el contenido de la tabla está truncado en la información proporcionada, por lo que no se pueden presentar los valores numéricos. Los únicos datos completos son los de la modificación Heretic:

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definición) |
| Rechazos | 0/100 | 99/100 |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de 27B en FP16 se requieren aproximadamente 55 GB, y en cuantizaciones de 8 bits o 4 bits se reduce sustancialmente, pero no se confirman valores exactos.
- GPU recomendadas: no disponible; por tamaño, cabría esperar A100 80GB o H100 para FP16, y GPUs consumer de 24 GB (RTX 4090) solo con cuantización agresiva.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed según la model card del modelo base; también se menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HyperFX/Qwen3.8-27B-Heretic | 27B (denso) | 262.144 (ext. 1M) | Apache 2.0 | Versión abliterated, 0/100 rechazos |
| Qwen/Qwen3.8-27B | 27B (denso) | 262.144 (ext. 1M) | Apache 2.0 | Modelo base original, 99/100 rechazos |
| Qwen3.6-27B | 27B (denso) | No disponible | No disponible | Generación anterior de Qwen |
| Muse Glimmer-30B | 30B | No disponible | No disponible | Alternativa de tamaño similar |

No se dispone de datos de rendimiento comparativo completos en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, se ha eliminado deliberadamente la alineación de seguridad; puede generar contenido que el modelo original rechazaría, con implicaciones éticas y legales.
- La divergencia KL de 0,0535 indica una desviación medible respecto al original, lo que puede degradar ligeramente algunas capacidades.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin alineación de seguridad en producción conlleva riesgos reputacionales y de cumplimiento.
- El modelo base es de una generación futura (Qwen3.8) con datos de benchmarks truncados; no se pueden verificar sus resultados completos.
- La model card no detalla el dataset de entrenamiento ni los tokens utilizados, lo que limita la evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta): https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Método ARA (PR): https://github.com/p-e-w/heretic/pull/211
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
