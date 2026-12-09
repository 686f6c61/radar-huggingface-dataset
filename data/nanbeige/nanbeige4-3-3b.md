# Nanbeige/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto orientado a tareas agénticas, desarrollado por Nanbeige como evolución de Nanbeige4.2-3B. Emplea una arquitectura Looped Transformer con 3B de parámetros no de embedding (4.169.800.704 parámetros totales según los pesos en safetensors) y está diseñado para cubrir programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento. Su propuesta principal es alcanzar un rendimiento propio de modelos de 9B-15B manteniendo un tamaño de 3B, lo que lo hace desplegable en hardware modesto.

La innovación técnica central es la destilación on-policy (OPD) desde Nanbeige4.3-33B, situada entre el SFT y el RL. Mediante alineación densa a nivel de token y ponderación de recompensas a nivel de respuesta, el modelo pequeño hereda capacidades de horizonte largo propias de un modelo mucho mayor. El modelo soporta además un modo Non-Thinking para interacción de baja latencia y un modo de razonamiento con etiquetas think.

El modelo se publica bajo licencia Apache 2.0, con soporte para inglés y chino, y está pensado tanto para despliegue local en flujos agénticos como para integración en pipelines de generación de texto con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles), con modo thinking y non-thinking |
| Parametros totales | 4.169.800.704 (3B no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, una variante de transformer en la que ciertos bloques se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Con 3B de parámetros no de embedding, el modelo parte del checkpoint Nanbeige4.2-3B y se entrena en varias fases.

La fase clave es la destilación on-policy (OPD) desde Nanbeige4.3-33B, intercalada entre el SFT y el RL. La OPD consta de dos componentes: una curación de datos consciente de la capacidad, que segmenta trayectorias multiturno en los límites de turno del asistente, mezcla formatos de contexto con y sin thinking (Hybrid-Thinking Mixing) y sobremuestrea casos de recuperación de errores (fallos de herramientas, bucles de repetición) y turnos estructurales críticos (planificación, resumen, finalización), filtrando después con un juez para conservar historias donde el profesor destaca y el alumno falla; y un objetivo OPD ponderado por recompensa, que combina ventajas densas de divergencia KL inversa a nivel de token respecto al profesor congelado de 33B y pesos de respuesta normalizados por lote obtenidos de una evaluación por pares contra la referencia del profesor. Esta combinación concentra las actualizaciones en respuestas débiles o propensas a error y proporciona una inicialización sólida para el RL posterior.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking activable y desactivable mediante `enable_thinking`.
- Modo Non-Thinking para interacción de baja latencia, manteniendo rendimiento superior a baselines de ≤4B con thinking activado en promedio sobre 19 benchmarks de trabajo profesional e investigación profunda.
- Programación y tareas de coding de horizonte largo (referencia a DeepSWE).
- Uso de herramientas y function calling en entornos agénticos.
- Capacidades agénticas multiturno: planificación, resumen, finalización y recuperación de errores de herramientas.
- Generalización entre distintos arneses agénticos (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Tareas de trabajo de oficina profesional e investigación profunda (referencia a OfficeQA-Pro v2 y Terminal-Bench 4.1).
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Agente de código en local: el modelo puede ejecutar tareas de programación de horizonte largo (DeepSWE) y encadenar llamadas a herramientas en arneses como Claude Code o CodeBuddy Code, lo que permite montar un asistente de desarrollo que corre en una sola GPU consumer.
- Automatización de terminal y operaciones: con soporte para Terminal-Bench 4.1, puede emplearse para tareas de administración de sistemas guiadas por lenguaje natural, interpretando salidas de comandos y recuperándose de errores.
- Trabajo de oficina profesional: generación y revisión de documentos, hojas de cálculo y flujos administrativos en inglés y chino, aprovechando su rendimiento en benchmarks de trabajo profesional incluso en modo Non-Thinking.
- Investigación profunda asistida: síntesis de información y razonamiento multietapa sobre fuentes, adecuado por su entrenamiento en tareas de deep research y su modo thinking.
- Integración en pipelines de CI/CD: el soporte de tool calling permite conectarlo a sistemas de build y despliegue para generar parches, diagnosticar fallos o resumir logs, con la ventaja de su reducido tamaño.
- Asistente conversacional de baja latencia: el modo Non-Thinking lo hace apto para atención al cliente o asistentes embebidos donde la latencia importa más que el razonamiento profundo.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B no de embedding, cabe en GPUs consumer y puede ejecutarse en local sin depender de APIs externas.

## Benchmarks y rendimiento

La model card menciona evaluaciones sobre 41 benchmarks que abarcan coding, tool use, trabajo de oficina profesional, investigación profunda y razonamiento, y afirma que supera a todos los baselines de ≤4B y lidera globalmente frente a modelos de 9B y 15B. Sin embargo, los valores numéricos concretos de la tabla de resultados no están incluidos en la información proporcionada (la tabla aparece truncada). Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (no confirmada por el autor), un modelo de ~4,17B parámetros en fp16 requiere en torno a 8-9 GB solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas; GPUs consumer de 12-16 GB podrían alojarlo con cuantización.
- Cabe en GPU consumer: probablemente sí en modelos con 12 GB o más, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: transformers (librería oficial, requiere custom_code). No se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor destaca un modo Non-Thinking para baja latencia, pero sin cifras.

## Comparativa con modelos similares

La model card compara el modelo con baselines de ≤4B y de ≤15B, pero no incluye la tabla numérica ni los nombres concretos de esos baselines en la información disponible. Por tanto, no es posible construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B | 4,17B totales (3B no embedding) | no disponible | Apache 2.0 | Hugging Face |
| Nanbeige4.2-3B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Nanbeige4.3-33B (profesor) | 33B (aprox.) | no disponible | no disponible | Hugging Face |

Comparativa detallada con alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano, por lo que su uso en español puede degradar la calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no especificada, lo que dificulta planificar cargas de trabajo con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de custom_code y los términos de los modelos base y profesor.
- Requiere `trust_remote_code` o carga de código personalizado en transformers, lo que añade superficie de riesgo en producción.
- El rendimiento destacado se mide en benchmarks internos del autor; la reproducibilidad independiente no está confirmada.
- El modo Non-Thinking prioriza latencia sobre profundidad de razonamiento; para tareas complejas conviene activar thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base Nanbeige4.2-3B: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor Nanbeige4.3-33B: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organización en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
