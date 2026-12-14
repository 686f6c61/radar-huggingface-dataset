# JasonKrijgsman/gpt-oss-20b-halo-specclarify

## Resumen

GPT-OSS-20B Halo SpecClarify es un ajuste fino (fine-tuning) del modelo abierto `openai/gpt-oss-20b` de OpenAI, desarrollado por JasonKrijgsman para la competición White Circle Halo (track `ft-gpt-oss`, con el partner Baseten). El modelo está especializado en una tarea muy concreta: el triaje de tickets de cambios de infraestructura (infrastructure change tickets) que han sido verificados algebraicamente, es decir, la clasificación y resolución de especificaciones técnicas de cambios con parámetros potencialmente conflictivos o ausentes.

Técnicamente se trata de un LoRA de atención de rango 16 aplicado sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base, entrenado con la versión sin modificar de Halo 1.3.0 (script `scripts/training/sft.py`). El conjunto de datos de entrenamiento se sintetizó mediante las APIs de Baseten (modelos `openai/gpt-oss-120b` y `deepseek-ai/DeepSeek-V4.1-Flash`), generando tickets de cambio de infraestructura con verificación algebraica.

La relevancia del modelo es acotada pero clara: demuestra que un ajuste fino ligero (LoRA de atención) sobre un modelo abierto de 20B puede llevar la precisión de triaje exacto en dominios no vistos del 87,56% al 99,67%, con mejoras de más de 30 puntos porcentuales en la localización de pares de parámetros conflictivos. Es un artefacto de investigación competitiva, no un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (hereda la de `openai/gpt-oss-20b`); ajuste fino mediante LoRA de atención de rango 16 sobre `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | 20B (modelo base); el adaptador LoRA añadido es de rango 16 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No disponible (el modelo base es MoE; el número de parámetros activos del base no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) de 20B parámetros totales. Sobre él se aplica un LoRA de atención de rango 16 que afecta únicamente a las proyecciones de query, key, value y output (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con `reset_sinks: false` y `moe_balancing: none`, lo que indica que no se reinician los attention sinks ni se aplica balanceo de expertos durante el ajuste. El entrenamiento se realizó con la versión sin modificar de Halo 1.3.0, concretamente con el script de SFT (`scripts/training/sft.py`).

Los datos de entrenamiento son tickets de cambio de infraestructura sintetizados mediante las APIs de Baseten (`https://inference.baseten.co/v1/chat/completions`), usando los modelos `openai/gpt-oss-120b` y `deepseek-ai/DeepSeek-V4.1-Flash` como generadores. Los tickets pasan por una verificación algebraica, lo que garantiza la coherencia de las especificaciones. La model card reporta que la síntesis de tickets en lenguaje natural mediante Baseten reduce los errores de triaje restantes en dominios no vistos en un factor de 3 frente a la síntesis con plantillas deterministas (tasa de error del 0,33% frente al 1,00%; precisión del 99,67% frente al 99,00%). No se detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Triaje de tickets de cambio de infraestructura: clasificación y resolución de especificaciones técnicas de cambios verificados algebraicamente.
- Localización de pares de parámetros conflictivos en especificaciones de infraestructura.
- Detección de parámetros ausentes en tickets de cambio.
- Razonamiento sobre especificaciones técnicas estructuradas (parámetros, restricciones, conflictos).
- Generación de texto y razonamiento general heredados del modelo base `gpt-oss-20b` (capacidades concretas del base no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Triaje automatizado de tickets de cambio en plataformas de infraestructura: el modelo clasifica y resuelve especificaciones de cambios verificados, con una precisión reportada del 99,67% en dominios no vistos (`clickhouse_mergetree` y `envoy_circuit_breaker`), lo que lo hace adecuado para preclasificar tickets antes de la revisión humana.
- Detección de conflictos de configuración en pipelines de despliegue: el modelo localiza pares de parámetros conflictivos con una precisión del 100% en los dominios evaluados, útil para validar manifiestos de configuración antes de aplicarlos.
- Validación de especificaciones incompletas: con una tasa de localización de parámetros ausentes del 100% en los dominios evaluados, puede integrarse en flujos de revisión que exigen completitud de parámetros antes de aprobar un cambio.
- Asistencia a equipos SRE en la revisión de cambios: el modelo puede preanalizar tickets de cambio y señalar conflictos o ausencias, reduciendo el tiempo de revisión manual en entornos con alto volumen de tickets.
- Generación de datos sintéticos de entrenamiento: dado que el pipeline de síntesis con Baseten está documentado, el enfoque puede reutilizarse para generar tickets de cambio verificados en otros dominios de infraestructura.
- Investigación en ajuste fino eficiente: el LoRA de atención de rango 16 sobre un MoE de 20B sirve como referencia para estudiar cuánto rendimiento se obtiene con adaptadores mínimos en tareas de triaje estructurado.
- Evaluación comparativa de estrategias de síntesis de datos: la comparación entre síntesis con plantillas deterministas y síntesis con modelos de lenguaje (3x menos errores) es un caso de estudio para diseñar datasets de SFT en dominios técnicos.

## Benchmarks y rendimiento

Resultados en dominios no vistos (`clickhouse_mergetree` y `envoy_circuit_breaker`, 300 tickets, 3 semillas), según la model card:

| Metrica | Modelo base (referencia) | GPT-OSS-20B Halo SpecClarify | Diferencia |
|---|---|---|---|
| Precisión de triaje exacto conjunta (media, %) | 87,56 (87,33 / 87,67 / 87,67) | 99,67 (99,67 / 99,67 / 99,67) | +12,11 pp (p < 0,0001) |
| Localización de pares de parámetros conflictivos (%) | 67,78 | 100,00 | +32,22 pp |
| Localización de parámetros ausentes (%) | 91,94 | 100,00 | +8,06 pp |
| Tasa de error con síntesis Baseten (%) | No disponible | 0,33 | — |
| Tasa de error con síntesis por plantillas (%) | No disponible | 1,00 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 20B en precisión de 16 bits requiere del orden de 40 GB de VRAM solo para los pesos, y en cuantización de 4 bits del orden de 10-12 GB, pero estos cálculos no proceden de datos publicados para este modelo concreto.
- GPU recomendadas: no disponible. Para el tamaño del modelo base, serían necesarias GPUs de clase A100 (40/80 GB) o H100 para inferencia en precisión completa; no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No disponible. Un modelo de 20B cuantizado a 4 bits podría caber en GPUs de consumo con 16-24 GB de VRAM (RTX 4080/4090), pero no hay datos publicados que lo confirmen para este ajuste.
- Opciones de despliegue: no disponible. El modelo se distribuye en safetensors; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B Halo SpecClarify | 20B (base) + LoRA r16 | No disponible | 99,67% precisión exacta en dominios evaluados | Apache 2.0 | Hugging Face (repo de 0,0 GB) |
| openai/gpt-oss-20b (base) | 20B | No disponible | 87,56% precisión exacta en los mismos dominios | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash | No disponible | No disponible | Usado como generador de datos, no evaluado como triaje | No disponible | API de Baseten |
| openai/gpt-oss-120b | 120B | No disponible | Usado como generador de datos, no evaluado como triaje | No disponible | API de Baseten |

La comparativa directa solo es posible con el modelo base, ya que los demás modelos citados se emplearon como generadores de datos y no se evaluaron en la tarea de triaje. No se dispone de comparaciones con otros ajustes finos de la misma competición.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado exclusivamente para triaje de tickets de cambio de infraestructura verificados; su rendimiento en tareas generales no está evaluado y probablemente herede el del modelo base sin mejoras.
- Dominios evaluados limitados: los resultados del 99,67% se obtuvieron solo en dos dominios (`clickhouse_mergetree` y `envoy_circuit_breaker`); el comportamiento en otros dominios de infraestructura no está documentado.
- Sesgos conocidos: no disponible en la información proporcionada; al entrenarse con datos sintéticos generados por modelos, puede heredar sesgos de los generadores (`gpt-oss-120b` y `DeepSeek-V4.1-Flash`).
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de triaje técnico, una alucinación en un parámetro podría propagarse a un cambio de infraestructura real.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; la model card está en inglés y no se especifican capacidades multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `openai/gpt-oss-20b` tiene su propia licencia que debe verificarse por separado.
- Repo de 0,0 GB y 0 descargas: el repositorio no contiene pesos visibles en el momento de la consulta, lo que impide su uso directo; es un artefacto de competición sin validación externa.
- Sin datos de despliegue: no se documentan requisitos de hardware, formatos de cuantización ni compatibilidad con frameworks de inferencia, lo que dificulta su puesta en producción.
- Naturaleza competitiva: el modelo fue creado para la White Circle Halo Competition y no ha pasado por un proceso de validación independiente.

## Enlaces

- [Hugging Face: JasonKrijgsman/gpt-oss-20b-halo-specclarify](https://huggingface.co/JasonKrijgsman/gpt-oss-20b-halo-specclarify)
- [Modelo base: openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b)
- [API de Baseten (usada para la síntesis de datos)](https://inference.baseten.co/v1/chat/completions)
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
