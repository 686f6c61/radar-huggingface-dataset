# flintglass/PrismJMESPath-9B

## Resumen

`flintglass/PrismJMESPath-9B` es un adaptador LoRA (PEFT) de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-9B`, desarrollado por el usuario flintglass. Su especialidad es la generación de expresiones JMESPath correctas y ejecutables sobre cargas útiles JSON, orientadas a tareas de Cloud y DevOps (AWS CLI, Azure CLI, Kubernetes). El modelo no es un modelo generalista: es un especialista de dominio entrenado exclusivamente con un corpus sintético verificado por ejecución.

La propuesta de valor es concreta: convertir un modelo base de 9B parámetros en un generador fiable de consultas JMESPath con un coste de entrenamiento bajo (adaptador LoRA de ~0,5 GB) y una licencia permisiva Apache-2.0. Según la model card, el ajuste eleva la tasa de acierto en las tres cargas útiles de evaluación del 4,20% del base al 84,40%, con una reducción del 20,3% en tokens generados.

Es relevante porque demuestra un patrón práctico de especialización: adaptadores pequeños sobre modelos abiertos de tamaño medio que superan a modelos frontera mucho más grandes en una tarea estrecha y verificable. Forma parte de la suite de cinco pilares de flintglass (PrismJQ, PrismRegex, PrismJSONSchema, PrismXPath y PrismJMESPath).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B en el modelo base; el repositorio aloja solo el adaptador LoRA (~0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/PrismJMESPath-9B-GGUF`); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de ajuste supervisado sobre `Qwen/Qwen3.5-9B`, un transformer decoder-only de 9.000 millones de parámetros. El adaptador se carga con PEFT sobre el modelo base y requiere fusionarse o servirse junto a este para la inferencia; el repositorio no contiene los pesos completos del modelo base.

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismJMESPath-Hard-Corpus`, un corpus 100% sintético generado mediante un pipeline oráculo de ejecución de JMESPath con dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b). Cada tarea incluye tres cargas útiles JSON y consultas verificadas por ejecución real con la librería Python `jmespath`, cubriendo 14 dominios de Cloud y DevOps. El checkpoint seleccionado corresponde a la época 3, elegido por el mejor Pass@1 en `validation.jsonl` (300 tareas, 75,33%). Las particiones de entrenamiento, validación y test usan dominios estrictamente disjuntos.

## Capacidades

- Generación de expresiones JMESPath ejecutables sobre documentos JSON, con verificación de corrección frente a cargas útiles visibles y casos límite ocultos (valores nulos, claves opcionales ausentes, arrays vacíos, valores frontera).
- Especialización en dominios Cloud y DevOps: AWS CLI, Azure CLI, Kubernetes y JSON en general.
- Generación de consultas concisas: media de 51,5 tokens por respuesta frente a 64,6 del base, lo que indica salidas más directas.
- Evaluación con decodificación determinista (`temperature=0.0`, `max_tokens=256`), lo que sugiere un comportamiento estable para tareas de extracción estructurada.
- Capacidad conversacional y de generación de texto heredada del modelo base, aunque el ajuste está orientado a una tarea estrecha.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada (no se documenta para este adaptador).

## Casos de uso

- Generación de consultas para AWS CLI: el modelo traduce peticiones en lenguaje natural a expresiones JMESPath para filtrar la salida JSON de comandos como `aws ec2 describe-instances`, reduciendo el tiempo de escritura manual de filtros complejos.
- Automatización de pipelines de Kubernetes: extracción de campos concretos de manifiestos y respuestas de la API (estados de pods, etiquetas, condiciones) mediante consultas JMESPath validadas por ejecución.
- Scripts de Azure CLI en CI/CD: construcción automática de filtros sobre salidas JSON de recursos para integrarlos en pasos de validación o despliegue.
- Herramientas internas de desarrolladores: asistente que sugiere la expresión JMESPath correcta a partir de una descripción y un ejemplo de payload, con alta tasa de exactitud (90,00% en la muestra visible).
- Procesamiento de registros y respuestas de API: extracción determinista de campos en pipelines de datos donde se requiere una salida estable y de pocos tokens (51,5 de media).
- Evaluación y generación de tests para herramientas de consulta JSON: el modelo puede producir expresiones candidatas que luego se validan con el motor `jmespath` real, útil para construir suites de pruebas.
- Asistencia en migración de filtros: conversión de filtros escritos a mano o en otros lenguajes de consulta a JMESPath ejecutable sobre payloads de Cloud.

## Benchmarks y rendimiento

Evaluación sobre `PrismJMESPath-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones de payload JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`:

| Modelo | All-3-Payload Pass@1 | Sample Exact | Hidden-2 Exact | JMESPath valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismJMESPath-9B` (entrenado, ep. 3) | 84,40% | 90,00% | 85,20% | 95,20% | 51,5 |
| `Qwen/Qwen3.5-9B` (base sin ajustar) | 4,20% | 4,40% | 4,20% | 14,20% | 64,6 |
| `Gemma-4-31B-IT` | 47,20% | 54,20% | 47,40% | 58,20% | 64,5 |
| `DeepSeek-V3.2` | 40,80% | 47,20% | 40,80% | 58,20% | 54,0 |
| `GPT-OSS-120B` | 39,60% | 46,20% | 40,00% | 44,60% | 222,4 |
| `Qwen3.6-35B-A3B` | 27,60% | 32,40% | 27,80% | 58,80% | 56,0 |
| `Qwen3.8-27B` | 10,20% | 11,80% | 10,20% | 34,80% | 54,4 |

Nota de la model card: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits proceden de un pipeline sintético con dominios disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 9B en precisión completa (fp16/bf16) se suele requerir en torno a 18-20 GB, y en cuantizaciones de 4 bits aproximadamente 5-6 GB; estos valores son estimaciones estándar para modelos de ese tamaño y no están confirmados en la ficha.
- GPU recomendadas: no disponible. Por tamaño del modelo base, sería razonable esperar ejecución en GPUs de 24 GB o superiores (RTX 4090, A6000, A100, H100) en fp16, y en GPUs de consumo con cuantización, pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización elegida del repositorio GGUF.
- Opciones de despliegue: PEFT + Transformers para el adaptador; llama.cpp y Ollama mediante el repositorio GGUF (`flintglass/PrismJMESPath-9B-GGUF`). vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (3 payloads) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismJMESPath-9B` | 9B (base) + LoRA | no disponible | 84,40% | Apache-2.0 | HF (adaptador + GGUF) |
| `Qwen/Qwen3.5-9B` | 9B | no disponible | 4,20% | no disponible | HF |
| `Gemma-4-31B-IT` | 31B | no disponible | 47,20% | no disponible | HF |
| `DeepSeek-V3.2` | no disponible | no disponible | 40,80% | no disponible | HF |
| `GPT-OSS-120B` | 120B | no disponible | 39,60% | no disponible | HF |

La comparativa se limita a la tarea JMESPath evaluada en la model card; no se dispone de datos de contexto ni de licencias de los modelos de referencia en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para JMESPath sobre JSON de Cloud/DevOps; su rendimiento en otras tareas generales no está documentado y podría degradarse respecto al base.
- Entrenamiento 100% sintético: el corpus procede de un pipeline generado por dos modelos, por lo que puede heredar sesgos y patrones artificiales y no cubrir la distribución real de consultas de producción.
- Evaluación limitada a un único benchmark propio (`PrismJMESPath-Hard`), sin resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) ni validación independiente.
- Riesgo de alucinación: como todo modelo generativo, puede producir expresiones JMESPath sintácticamente válidas pero semánticamente incorrectas; se recomienda validar con el motor `jmespath` real antes de usar en producción.
- Idioma: solo inglés; no se garantiza calidad en castellano u otros idiomas.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-9B` tiene su propia licencia que debe verificarse por separado antes de desplegar.
- El repositorio contiene solo el adaptador LoRA; es necesario descargar y fusionar el modelo base para la inferencia local.
- Sin datos publicados de contexto máximo, latencia o throughput, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJMESPath-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJMESPath-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Suite de cinco pilares (datasets): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Repositorio de la suite: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
