# flintglass/PrismJQ-9B

## Resumen

PrismJQ-9B es un ajuste fino por LoRA SFT (rango 64) del modelo Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs, especializado en generar filtros `jq` correctos para transformaciones de JSON en entornos DevOps y de APIs. El modelo parte de una base de 8.953.803.264 parámetros en precisión BF16 y se ha entrenado exclusivamente sobre el corpus sintético `flintglass/PrismJQ-Hard-Corpus`, verificado mediante ejecución real de `jq-1.6` en 14 dominios DevOps/API.

Su relevancia radica en que resuelve un problema muy concreto y medible: la generación de expresiones `jq` que no solo sean sintácticamente válidas, sino semánticamente correctas frente a payloads JSON con casos límite ocultos. Según la model card, el ajuste eleva la tasa de acierto All-3 Exec Pass@1 del 19,00% de la base sin ajustar al 57,60%, reduciendo además el número medio de tokens generados de 102,2 a 80,8. Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y cuantizaciones GGUF publicadas en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; cuantizaciones GGUF en `flintglass/PrismJQ-9B-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer de 8.953.803.264 parámetros. Sobre esa base se aplicó un ajuste fino supervisado mediante LoRA de rango 64, sin que la model card especifique el número total de tokens de entrenamiento ni el esquema completo de hiperparámetros. El conjunto de entrenamiento es `flintglass/PrismJQ-Hard-Corpus`, un corpus 100% sintético generado por un pipeline de oráculo dual con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que verifica cada transformación ejecutando `jq-1.6` de forma real sobre los payloads.

La evaluación se realizó con temperatura 0,0 y un máximo de 384 tokens, ejecutando `jq -c` contra el payload visible del prompt y dos payloads JSON adicionales con casos límite ocultos. El checkpoint seleccionado fue el de la época 2, elegido estrictamente sobre `validation.jsonl` (300 tareas) con el mejor All-3 Pass@1 de validación del 60,67%. La model card no menciona RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de expresiones `jq` para transformación y filtrado de JSON, verificadas por ejecución real.
- Razonamiento estructurado orientado a tareas DevOps y de APIs (14 dominios de entrenamiento).
- Generación de texto conversacional (pipeline `text-generation`, tarea `conversational`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de filtros `jq` en pipelines de CI/CD: el modelo puede producir expresiones `jq` a partir de una descripción en lenguaje natural y un payload de ejemplo, con una tasa de validez sintáctica del 89,40% y un acierto All-3 del 57,60%, lo que lo hace útil como primer borrador en tareas de transformación de JSON.
- Automatización de tareas DevOps sobre respuestas de API: al estar entrenado en 14 dominios DevOps/API, puede generar transformaciones para extraer campos de respuestas JSON de servicios, logs o configuraciones.
- Asistente de CLI para operadores: integrado en una herramienta de terminal, el modelo sugiere comandos `jq` a partir de una consulta en inglés y un JSON de muestra, reduciendo el tiempo de escritura manual de filtros.
- Normalización de datos en procesos ETL: puede generar expresiones para aplanar, filtrar o reestructurar documentos JSON antes de cargarlos en un almacén de datos.
- Generación de código de transformación en herramientas internas: el modelo puede servir como backend de un editor o IDE que proponga filtros `jq` contextualizados sobre el JSON seleccionado.
- Evaluación comparativa de modelos de código: por su naturaleza especializada y su metodología de evaluación por ejecución, puede usarse como referencia en estudios sobre generación de código verificable.
- Prototipado de agentes de datos: como componente de un agente que decide qué transformación aplicar a un JSON, aunque el soporte de tool calling no está confirmado en la información disponible.

## Benchmarks y rendimiento

Evaluación sobre `PrismJQ-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), con temperatura 0,0 y máximo 384 tokens:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/PrismJQ-9B (Ep 2) | 57,60% | 64,40% | 89,40% | 80,8 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 19,00% | 24,20% | 44,60% | 102,2 |
| Qwen3.8-27B | 54,20% | 60,80% | 82,60% | 82,9 |
| Gemma-4-31B-IT | 48,40% | 54,80% | 72,00% | 120,9 |
| DeepSeek-V3.2 | 42,80% | 50,60% | 68,80% | 80,1 |
| GPT-OSS-120B | 39,60% | 45,20% | 56,20% | 298,9 |
| Qwen3.6-35B-A3B | 34,60% | 42,40% | 66,40% | 108,8 |

El ajuste supone una mejora de +38,60 puntos en All-3 Exec Pass@1 respecto a la base y una reducción del 20,9% en tokens medios. Los modelos frontera de la comparativa se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache y activaciones; el tamaño del repositorio es de 17,9 GB.
- VRAM estimada en cuantizaciones GGUF: no disponible en detalle; dependerá del tipo de cuantización publicado en `flintglass/PrismJQ-9B-GGUF`.
- GPU recomendadas: para BF16, A100 40 GB, H100 o GPUs con al menos 24 GB de VRAM. En consumer GPU, una RTX 4090 (24 GB) podría ejecutar BF16 con margen ajustado; para GPUs con menos VRAM sería necesario recurrir a GGUF.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; para BF16, vLLM o TGI (compatibilidad no confirmada en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-3 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismJQ-9B | 8,95B | No disponible | 57,60% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B | No disponible (base del ajuste) | No disponible | 19,00% | No disponible en la información | Hugging Face |
| Qwen3.8-27B | 27B (según denominación) | No disponible | 54,20% | No disponible en la información | OpenRouter / Hugging Face |
| Gemma-4-31B-IT | 31B (según denominación) | No disponible | 48,40% | No disponible en la información | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 42,80% | No disponible en la información | OpenRouter |

La comparativa se limita a los datos de benchmark publicados en la model card; no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos alternativos más allá de lo indicado.

## Limitaciones y advertencias

- Corpus 100% sintético: el entrenamiento se basa en datos generados por un pipeline de dos modelos, lo que puede introducir sesgos de distribución y limitar la generalización a JSON del mundo real fuera de los 14 dominios DevOps/API cubiertos.
- Riesgo de alucinación: la tasa de `jq` válido es del 89,40%, lo que implica que aproximadamente 1 de cada 10 generaciones no es sintácticamente ejecutable; en producción se recomienda validación por ejecución.
- Solo inglés: el modelo no declara soporte multilingüe, por lo que las instrucciones en otros idiomas pueden degradar el rendimiento.
- Evaluación con payloads ocultos: el All-3 Pass@1 del 57,60% refleja el rendimiento frente a casos límite no mostrados en el prompt; en escenarios reales con JSON más heterogéneos el rendimiento puede ser inferior.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen/Qwen3.5-9B, cuya licencia no se detalla en la información proporcionada.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con payloads JSON muy extensos.
- Repositorio con pocas descargas (31) y sin likes: el modelo es reciente y con poca validación comunitaria; se recomienda evaluar en el caso de uso concreto antes de adoptarlo en producción.
- Soporte de tool calling y agentes no confirmado: la model card no lo menciona, por lo que no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJQ-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJQ-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
