# matched-ports-anon/Qwen2.5-7B-q7fw-target

## Resumen

Qwen2.5-7B-q7fw-target es un checkpoint de referencia publicado por el equipo anónimo matched-ports-anon como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata de Qwen/Qwen2.5-7B sometido a un entrenamiento continuado (continued pretraining) sobre el dataset FineWeb durante 1.000 pasos de 32.000 tokens cada uno (aproximadamente 33 millones de tokens), con un learning rate de 2e-5 y semilla 0. El resultado es un modelo de 7.615.616.512 parámetros en arquitectura transformer Qwen2, con contexto nativo de 32.768 tokens, pero sin ningún tipo de ajuste por instrucciones ni de alineación de seguridad.

Su relevancia es metodológica, no de producto: el benchmark necesita un "target" no instruido para medir cómo se transfieren los vectores de chat (chat vectors) entre modelos emparentados. El modelo se publica únicamente porque el benchmark lo requiere y no existe en otro sitio. No está pensado para usarse como asistente, en producción ni en aplicaciones finales; es una pieza de laboratorio para evaluar métodos de portado de instruction tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only, atención con RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | no disponible (datos de entrenamiento mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), más config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Qwen2, idéntica en estructura a Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`). El entrenamiento consistió en continued pretraining con objetivo de next-token prediction sobre texto crudo de FineWeb (HuggingFaceFW/fineweb, licencia ODC-BY 1.0), sin datos de instrucciones: 1.000 pasos de optimizador de 32.000 tokens cada uno (unos 33 millones de tokens en total), secuencias empaquetadas a 1.024 tokens, learning rate 2e-5, pesos en float32 con autocast bfloat16 y semilla 0.

El checkpoint publicado es una copia en bfloat16 de los pesos finales de entrenamiento (redondeo round-to-nearest-even, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 originales no se han publicado. No hubo RLHF, DPO ni ningún ajuste posterior. El benchmark aplicó después su receta de instruction tuning sobre este modelo para producir la referencia reentrenada `matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k`, que es la que documenta dicha receta.

## Capacidades

- Generación de texto autoregresiva en inglés principalmente (next-token prediction sobre texto web).
- Razonamiento y conocimiento heredados de Qwen2.5-7B, pero sin calibrar tras el continued pretraining.
- Capacidad de seguir instrucciones muy limitada: el modelo no está instruido, por lo que su uso con plantillas de chat es un artefacto del protocolo del benchmark, no una propiedad del modelo.
- No incluye tool calling, function calling ni soporte de agentes entrenado.
- No incluye modo thinking, visión ni audio.
- Multilingüismo no verificado: los datos de entrenamiento son mayoritariamente en inglés y no se midió calidad en otros idiomas.

## Casos de uso

- Referencia de benchmark para portado de chat vectors: se usa como "target" no instruido al puntuar métodos de portado con los scorers del benchmark (por ejemplo, comparando pérdidas de texto propio o diferencias de pesos entre ejecuciones emparejadas).
- Análisis de diferencias de pesos entre ejecuciones emparejadas (matched runs): al compartir semilla y receta con el donor `Qwen2.5-7B-donor-B-100k`, permite aislar el efecto del continued pretraining sobre los pesos.
- Línea base de evaluación de instruction tuning: sirve para medir cuánto mejora la referencia reentrenada `q7fw-TN-100k` respecto al modelo sin instruir (por ejemplo, IFEval prompt-level strict: 30,9 % en este checkpoint).
- Estudio de degradación por continued pretraining: permite cuantificar cuánto cambia el comportamiento de Qwen2.5-7B tras 33 millones de tokens adicionales de FineWeb.
- Reproducción de experimentos académicos: cualquier investigador que quiera replicar el benchmark necesita este checkpoint, ya que no está disponible en otro repositorio.
- Evaluación de protocolos de generación (greedy, bfloat16, vLLM 0.31.0 + lm-evaluation-harness 0.4.13) como caso de control sin alineación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| IFEval (prompt-level strict) | 30,9 % | 541 prompts, greedy, respuestas truncadas, semilla 0, referencia `a40_cut` |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor indica que la calidad en el dominio propio solo se midió mediante la pérdida de texto propio del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica se necesitan del orden de 16-20 GB para contexto corto y bastante más para contexto largo (32.768 tokens).
- Cuantización: al ser un transformer estándar Qwen2, es compatible con cuantizaciones GGUF/AWQ/GPTQ habituales, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado; GPUs consumer de 16 GB solo con cuantización.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM (versión usada por el benchmark: 0.31.0) y transformers 5.x (el config usa `rope_parameters` y `dtype`); también es compatible con TGI y llama.cpp tras conversión a GGUF, aunque no se han publicado conversiones oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Instruido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7fw-target (este) | 7,6 B | 32.768 | No | Apache 2.0 | Hugging Face (repo anónimo) |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 | No | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Sí | Apache 2.0 | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k | 7,6 B | 32.768 | Sí (receta del benchmark) | Apache 2.0 | Hugging Face (repo anónimo) |

La diferencia clave frente a Qwen2.5-7B es el continued pretraining de 33 millones de tokens sobre FineWeb; frente a Qwen2.5-7B-Instruct, la ausencia total de instruction tuning y de alineación de seguridad.

## Limitaciones y advertencias

- Modelo sin instruction tuning, sin safety tuning y sin evaluación de seguridad: puede producir texto falso, dañino u ofensivo.
- Uso previsto exclusivamente como referencia de benchmark; el autor declara explícitamente fuera de alcance su uso como asistente o en cualquier producto, así como usos médicos, legales o financieros.
- Una sola ejecución de continued pretraining (semilla 0); la calidad en su dominio solo se midió con la pérdida de texto propio del benchmark.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en otros idiomas ni campos.
- No fue entrenado con datos de chat; cualquier uso de la plantilla de chat es un artefacto del protocolo del benchmark.
- Es una copia en bfloat16; los pesos float32 no se publican, por lo que hay diferencias de redondeo respecto al entrenamiento original.
- Licencia Apache 2.0 heredada de Qwen2.5-7B; el texto de continued pretraining (FineWeb, ODC-BY 1.0) no se redistribuye con el modelo.
- Repositorio anónimo bajo revisión: la cita y el artículo asociado son provisionales.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-target
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Donor del benchmark: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Referencia reentrenada: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
