# AstroKurz/Qwen3.8-27B-abliterated.ASK

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), distribuido en el repositorio `AstroKurz/Qwen3.8-27B-abliterated.ASK`. Se trata de una variante "abliterated" (con los mecanismos de rechazo suavizados o eliminados respecto al modelo base) del Qwen3.8-27B, un modelo denso de 27.781 millones de parámetros que combina atención lineal Gated DeltaNet con atención completa Gated Attention en un diseño híbrido de 64 capas. El modelo base se presenta como la generación más capaz de la familia abierta Qwen hasta la fecha, con mejoras centradas en código, tareas agénticas de largo horizonte y comprensión nativa de imagen y vídeo.

La relevancia actual del modelo radica en su ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000, junto con un control flexible del modo de razonamiento (etiquetas think activables o desactivables por petición, con parámetros `reasoning_effort` y `preserve_thinking`). Incorpora además predicción multi-token (MTP) entrenada en varios pasos, lo que habilita decodificación especulativa y mejora el throughput en inferencia.

La ficha se elabora a partir de la información disponible en el repositorio de Hugging Face y la model card del autor. Conviene señalar que el repositorio no presenta descargas ni valoraciones en el momento de la consulta y que la variante abliterated modifica el comportamiento del modelo base, por lo que los resultados de benchmarks publicados corresponden al Qwen3.8-27B original y no necesariamente a esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión: Gated DeltaNet (atención lineal) + Gated Attention |
| Parámetros totales | 27.781.427.952 (27,8 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantización | No disponible (repo en safetensors; compatible con cuantización vía vLLM, SGLang, llama.cpp no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

Otros datos técnicos del modelo base: dimensión oculta 5120, 64 capas con disposición 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), embedding de tokens de 248.320 (con padding), FFN con dimensión intermedia 17.408, 48 cabezas de atención lineal para V y 16 para QK (dimensión 128), 24 cabezas de atención para Q y 4 para KV (dimensión 256), RoPE de dimensión 64, y MTP entrenado en múltiples pasos.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que intercala bloques de atención lineal Gated DeltaNet con bloques de atención completa Gated Attention en una proporción de 3:1, repetida 16 veces. Esta combinación busca reducir el coste computacional y de memoria de la atención en contextos largos (gracias a las capas lineales) manteniendo la calidad de recuperación de información de la atención completa. El codificador de visión permite entrada nativa de imagen y vídeo, incluyendo vídeos de hasta una hora de duración según la model card.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles. Sí se documenta el entrenamiento con predicción multi-token (MTP) en varios pasos, una innovación que permite decodificación especulativa y acelera la generación. El control flexible del razonamiento (etiquetas think, `reasoning_effort`, `preserve_thinking`) se gestiona a nivel de petición, lo que sugiere un postentrenamiento orientado a tareas agénticas y de razonamiento prolongado.

## Capacidades

- Generación de texto, razonamiento y tareas profesionales de distinta índole.
- Generación y comprensión de código, incluyendo coding agéntico en terminal (Terminal Bench 2.1).
- Comprensión nativa de imagen y vídeo: diagramas STEM, documentos y vídeos de hasta una hora.
- Modo de razonamiento configurable: activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de múltiples pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares (sin detallar cuáles en la información disponible).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas oficiales en la versión alojada lo sugieren.
- Capacidades multilingües: no disponible el listado de idiomas.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD y entornos de terminal para tareas de coding agéntico, dado su rendimiento en Terminal Bench 2.1 y su soporte de planificación multi-paso.
- Análisis de documentos técnicos y diagramas STEM: gracias al codificador de visión nativo, puede extraer información de figuras, esquemas y documentos escaneados en flujos de investigación.
- Procesamiento de vídeo de larga duración: con soporte para vídeos de hasta una hora, resulta adecuado para resumen y extracción de información en grabaciones de reuniones, clases o vigilancia.
- Agentes autónomos de largo horizonte: su contexto de 262.144 tokens y la retención de razonamiento histórico (`preserve_thinking`) permiten mantener coherencia en tareas que requieren decenas de pasos.
- Atención al cliente automatizada: la ventana de contexto larga facilita conversaciones multi-turno con historial extenso y documentos de referencia adjuntos.
- Investigación asistida: el modo de razonamiento configurable permite ajustar la profundidad del análisis según la complejidad de la consulta, optimizando coste y latencia.
- Despliegue en infraestructura propia: la licencia Apache 2.0 y la compatibilidad con vLLM, SGLang y Transformers facilitan su uso en entornos con requisitos de soberanía de datos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del Qwen3.8-27B frente a Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. Sin embargo, en la información proporcionada los valores numéricos de las celdas aparecen truncados (solo se conserva el encabezado de la sección "Coding" y la primera fila de Terminal Bench 2.1 sin cifras). Por tanto, no es posible reproducir los resultados numéricos.

| Benchmark | Qwen3.8-27B | Qwen3.6-27B | Qwen3.7-Plus | Muse Glimmer-30B | Opus4.6 Max |
|---|---|---|---|---|---|
| Terminal Bench 2.1 (Terminus) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesitan al menos 2 GPU de 40 GB o una GPU de 80 GB para dejar margen a la caché KV.
- Cuantización a 8 bits: en torno a 28-30 GB, viable en una RTX 4090 (24 GB) solo con cuantizaciones de 4 bits o inferiores.
- Cuantización a 4 bits: aproximadamente 14-16 GB, cabe en GPU de consumo como RTX 4090, RTX 5090 o similares con 24 GB o más.
- GPU recomendadas para producción: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU con tensor parallelism.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card. Soporte de llama.cpp u Ollama no confirmado en la información disponible.
- Latencia y throughput: no disponibles. La inclusión de MTP sugiere mejoras de throughput mediante decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Visión | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (esta variante) | 27,8 B | 262.144 (hasta 1 M) | Apache 2.0 | Sí | Hugging Face |
| Qwen3.6-27B | 27 B (aprox., no confirmado) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Muse Glimmer-30B | 30 B (aprox.) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |

La información disponible no permite comparar rendimiento numérico entre estos modelos, ya que los valores de la tabla de benchmarks están truncados. La comparativa se limita a los datos estructurales confirmados.

## Limitaciones y advertencias

- Variante abliterated: la modificación respecto al modelo base puede degradar la calidad en tareas que dependen de los mecanismos de rechazo originales y alterar los resultados de benchmarks publicados para el Qwen3.8-27B estándar.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en esta variante.
- Sesgos conocidos: no documentados en la información disponible; se recomienda auditoría propia antes de uso en producción.
- Idiomas soportados: no especificados, lo que impide garantizar calidad multilingüe fuera del inglés y el chino (idiomas habituales de la familia Qwen).
- Licencia Apache 2.0: permite uso comercial, pero el autor de la variante no ofrece garantías sobre el comportamiento del modelo modificado.
- Repositorio sin descargas ni validación de la comunidad: no hay evidencia de pruebas independientes sobre esta versión concreta.
- Compatibilidad de cuantización: no confirmada para llama.cpp u Ollama; verificar antes de desplegar en entornos de consumo.
- El contexto extensible a 1.000.000 tokens se anuncia para la versión alojada en Qwen Cloud; en local puede requerir configuración adicional y memoria considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AstroKurz/Qwen3.8-27B-abliterated.ASK
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
