# flintglass/PrismJQ-4B

## Resumen

PrismJQ-4B es un ajuste fino por LoRA SFT (r=64) del modelo Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su propósito es muy específico: generar transformaciones de JSON con la herramienta de línea de comandos `jq` (versión 1.6) a partir de instrucciones en lenguaje natural, un problema recurrente en tareas de DevOps, automatización de APIs y pipelines de datos donde la sintaxis de `jq` resulta propensa a errores.

El modelo se ha entrenado exclusivamente sobre el corpus sintético flintglass/PrismJQ-Hard-Corpus, generado mediante un pipeline de doble modelo (gemma-4-26b-a4b-it y gpt-oss-120b) con verificación de ejecución real de `jq`. Con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), hereda la arquitectura transformer de la familia Qwen3.5 y se distribuye en formato BF16 safetensors, con cuantizaciones GGUF disponibles en un repositorio separado.

Su relevancia radica en que un modelo de tan solo 4B supera en su tarea especializada a modelos frontier de mucho mayor tamaño (Qwen3.8-27B, Gemma-4-31B-IT, DeepSeek-V3.2, GPT-OSS-120B) en la métrica de ejecución correcta sobre tres payloads JSON, lo que lo convierte en un candidato atractivo para despliegues ligeros y de bajo coste en entornos de automatización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); ajuste LoRA SFT r=64 |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF disponible en repositorio separado (niveles no especificados) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/PrismJQ-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parámetros, y se ajusta mediante LoRA con rango 64 sobre el corpus PrismJQ-Hard-Corpus. Este corpus es 100% sintético y cubre 14 dominios de entrenamiento de DevOps y APIs; cada ejemplo ha sido verificado mediante ejecución real de `jq-1.6`, de modo que las transformaciones generadas son funcionalmente correctas por construcción. El pipeline de síntesis emplea dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b) como oráculos de ejecución.

La evaluación se realizó sobre el split `hard_test` (500 tareas, 1.500 ejecuciones JSON, 4 dominios no vistos), con temperatura 0.0 y `max_tokens=384`, ejecutando `jq -c` contra un payload de muestra visible y dos payloads de casos límite ocultos. El checkpoint final corresponde a la época 3, seleccionado estrictamente sobre `validation.jsonl` (300 tareas, mejor All-3 Pass@1 de validación del 60,00%). No se documentan detalles sobre el número total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de expresiones `jq` a partir de instrucciones en lenguaje natural, con verificación de ejecución real durante el entrenamiento.
- Transformación de JSON sobre payloads de entrada, incluyendo casos límite no presentes en el prompt.
- Especialización en dominios DevOps y de APIs (14 dominios de entrenamiento).
- Generación de texto conversacional y text-generation genérica heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Automatización de pipelines de datos: el modelo traduce instrucciones como "extrae los campos id y status de cada elemento del array" a una expresión `jq` ejecutable, integrándose en scripts de CI/CD o en orquestadores como Airflow para transformar respuestas JSON de APIs.
- Procesamiento de respuestas de APIs REST: dado un payload de ejemplo y una instrucción de filtrado, genera la consulta `jq` adecuada, reduciendo el tiempo de escritura manual de filtros complejos.
- Herramientas de CLI asistidas: integración en asistentes de terminal que sugieren comandos `jq` correctos al usuario, con una tasa de validez sintáctica del 91,00% medida en el benchmark.
- Enriquecimiento de logs y telemetría: extracción y reestructuración de campos en flujos JSON de observabilidad (por ejemplo, convertir eventos anidados en tablas planas) mediante expresiones generadas y verificables.
- Generación de tests de transformación: creación de expresiones `jq` de referencia para validar pipelines ETL, aprovechando que el corpus de entrenamiento está verificado por ejecución.
- Despliegue en entornos con recursos limitados: al tener ~4,2 B de parámetros, puede ejecutarse en una sola GPU consumer, lo que permite ofrecer asistencia de `jq` en local sin depender de APIs externas.
- Formación y documentación técnica: generación de ejemplos de `jq` para manuales internos o materiales de onboarding de equipos de datos.

## Benchmarks y rendimiento

Evaluación sobre `PrismJQ-Hard` (`hard_test`, n=500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), temperatura 0.0, `max_tokens=384`:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid `jq` Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismJQ-4B (Ep 3) | 57,20% | 63,20% | 91,00% | 80,4 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 16,40% | 21,80% | 44,60% | 99,3 |
| Qwen3.8-27B | 54,20% | 60,80% | 82,60% | 82,9 |
| Gemma-4-31B-IT | 48,40% | 54,80% | 72,00% | 120,9 |
| DeepSeek-V3.2 | 42,80% | 50,60% | 68,80% | 80,1 |
| GPT-OSS-120B | 39,60% | 45,20% | 56,20% | 298,9 |
| Qwen3.6-35B-A3B | 34,60% | 42,40% | 66,40% | 108,8 |

El ajuste aporta +40,80 puntos porcentuales sobre el modelo base en All-3 Exec Pass@1 y reduce el número medio de tokens generados un 19,0%. Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda entre 10 y 12 GB de VRAM en BF16.
- VRAM estimada en cuantización GGUF de 8 bits: en torno a 4,5-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones según el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegues de producción en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16 o GGUF de alta calidad.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando GGUF cuantizado; en BF16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16; transformers para uso directo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-3 Exec Pass@1 (PrismJQ-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismJQ-4B | ~4,2 B | no disponible | 57,20% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | no disponible | 16,40% | no disponible | Hugging Face |
| Qwen3.8-27B | ~27 B | no disponible | 54,20% | no disponible | OpenRouter |
| Gemma-4-31B-IT | ~31 B | no disponible | 48,40% | no disponible | OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 42,80% | no disponible | OpenRouter |
| GPT-OSS-120B | ~120 B | no disponible | 39,60% | no disponible | OpenRouter |

La comparativa se limita a la tarea de generación de `jq` medida en PrismJQ-Hard; no se dispone de datos de rendimiento general (razonamiento, código, matemáticas) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para transformaciones JSON con `jq`; su rendimiento en tareas generales de texto o razonamiento no está documentado y probablemente sea inferior al del modelo base.
- Idioma: solo se declara soporte de inglés (`language: en`); las instrucciones en castellano u otros idiomas no están garantizadas.
- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre un corpus sintético, puede reflejar los sesgos de los modelos generadores (gemma-4-26b-a4b-it y gpt-oss-120b).
- Riesgo de alucinación: la tasa de validez sintáctica de `jq` es del 91,00%, por lo que aproximadamente 1 de cada 11 expresiones generadas puede no ser ejecutable; se recomienda validar siempre con `jq -c` antes de usar en producción.
- Los resultados del benchmark se obtuvieron sobre un corpus sintético con distribución controlada; el rendimiento en payloads JSON reales y diversos puede diferir.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveat de producción: el checkpoint fue seleccionado sobre validación con solo 300 tareas; la varianza estadística en dominios muy distintos a los 14 de entrenamiento no está cuantificada.
- No se dispone de información sobre la longitud de contexto efectiva, lo que limita la planificación de despliegues con payloads JSON grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJQ-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJQ-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
