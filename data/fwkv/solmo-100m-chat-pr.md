# FWKV/SoLMo-100M-Chat-PR

## Resumen
SoLMo-100M-Chat-PR es un modelo de lenguaje bilingüe (inglés y rumano) de unos 100 millones de parámetros, desarrollado por FWKV (FlameF0X) y publicado en Hugging Face como pre-release con revisión del 29 de diciembre de 2026. Deriva mediante fine-tuning del modelo base FWKV/SoLMo-100M-PR, que a su vez tiene aproximadamente 99,6 millones de parámetros y se distribuye con licencia Apache 2.0.

El modelo está orientado a generación de texto y a conversación básica mediante «pipeline text-generation» con plantilla de mensajes. Según la propia model card, su capacidad de chat y de seguimiento de instrucciones es limitada porque el dominio del modelo está subentrenado, por lo que su valor principal hoy es como base pequeña de experimentación, no como asistente de producción.

Es relevante ahora por ser un ejemplo de modelo sub-100M entrenado desde cero/ajustado por un particular, con soporte de código personalizado en Transformers («trust_remote_code=True») y con dos demos públicas en Spaces: una con GPU Zero y otra con CPU, lo que permite probar la inferencia en hardware modesto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer autorregresivo; se requiere código personalizado) |
| Parametros totales | ~99,6 millones (99.617.792) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente; admite cuantización estándar vía safetensors a GGUF/llama.cpp |
| Idiomas soportados | inglés y rumano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio 0,8 GB) |

## Arquitectura y entrenamiento
La información disponible no detalla el número de capas, cabezas de atención, tipo de atención ni vocabulario. El modelo se distribuye con «custom_code», por lo que requiere cargarse con «trust_remote_code=True» en Transformers, y se etiqueta como modelo derivado («finetune») de FWKV/SoLMo-100M-PR. Los metadatos confirman un total de 99.617.792 parámetros de pesos completos.

No se han publicado datos sobre el corpus de entrenamiento (número de tokens, composición), sobre si se usó RLHF o DPO, ni sobre técnicas específicas como decodificación especulativa o atención lineal. La model card reconoce explícitamente que el modelo está subentrenado, lo que se traduce en una capacidad pobre de conversación y de seguimiento de instrucciones. El autor advierte además que el nombre SoLMo no tiene relación con Olmo (Ai2), RWKV, BlinkDL ni otros proyectos.

## Capacidades
- Generación de texto autoregresiva con plantilla tipo chat (roles «system», «user»).
- Conversación básica en inglés y rumano, según la model card, aunque con calidad limitada por subentrenamiento.
- Respuesta a instrucciones sencillas; no se garantiza seguimiento robusto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No se documenta visión, audio ni otras modalidades.
- Admite configuración recomendada de muestreo: temperatura 0,6, «top_p» 0,9 y penalización de repetición 1,1.

## Casos de uso
- Experimentación con modelos sub-100M: sirve para estudiar comportamiento de modelos pequeños con fine-tuning conversacional en dos idiomas (inglés y rumano).
- Prototipado de pipelines de generación de texto en portátiles o CPUs, aprovechando que el repositorio pesa 0,8 GB y existe una demo pública en CPU.
- Enseñanza de conceptos de NLP (tokenización, plantillas de chat, evaluación con «lm-evaluation-harness») con un modelo pequeño, rápido y de licencia permisiva.
- Investigación de degradación por subentrenamiento: útil como caso de estudio de modelos que fallan en seguimiento de instrucciones y en consistencia.
- Evaluación de código personalizado de Transformers: permite practicar la carga con «trust_remote_code» y revisar implementaciones no estándar.
- Base para fine-tuning específico (por ejemplo, dominio cerrado o tareas cortas) al partir de 100M parámetros con Apache 2.0.

## Benchmarks y rendimiento
| Tarea | Versión | Filtro | n-shot | Métrica | Valor | Stderr |
|---|---|---|---|---|---|---|
| arc_challenge | 1 | none | 0 | acc | 0.1886 | ±0.0114 |
| arc_challenge | 1 | none | 0 | acc_norm | 0.2312 | ±0.0123 |
| arc_easy | 1 | none | 0 | acc | 0.3481 | ±0.0098 |
| arc_easy | 1 | none | 0 | acc_norm | 0.3430 | ±0.0097 |
| hellaswag | 1 | none | 0 | acc | 0.2701 | ±0.0044 |
| hellaswag | 1 | none | 0 | acc_norm | 0.2658 | ±0.0044 |
| piqa | 1 | none | 0 | acc | 0.5963 | ±0.0114 |
| piqa | 1 | none | 0 | acc_norm | 0.5919 | ±0.0115 |

Estos resultados son los publicados por el autor en la model card; no se reportan MMLU, HumanEval, GSM8K ni evaluaciones de chat.

## Requisitos de hardware
- VRAM estimada en fp16: aproximadamente 200 MB solo para pesos, más overhead de contexto y activaciones; holgadamente por debajo de 1 GB en la práctica.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4060, 4090, integradas con suficiente memoria compartida) y en CPU.
- GPU recomendadas: no requiere GPU dedicada; el autor ofrece demo en CPU y demo en ZeroGPU de Hugging Face.
- Opciones de despliegue: Transformers con «pipeline("text-generation")» y «trust_remote_code=True»; también Hugging Face Spaces. No se documenta soporte oficial con vLLM, TGI, llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles. Dadas las dimensiones (~100M), en CPU moderna se espera una generación de pocas decenas de tokens por segundo, pero es una estimación no confirmada por el autor.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| SoLMo-100M-Chat-PR | ~99,6M | no disponible | Apache 2.0 | en, ro | Subentrenado según el autor; código personalizado en Transformers |
| SmolLM-135M (Hugging Face) | ~135M | 2.048 tokens aprox. en familias estándar | Apache 2.0 | en | Modelo pequeño de referencia; no disponible evaluación directa en esta ficha |
| Qwen2.5-0.5B | ~494M | 32.768 tokens | Apache 2.0 | multilingüe | Muy superior en contexto y calidad; requiere más recursos |
| TinyLlama-1.1B | ~1,1B | 2.048 tokens | Apache 2.0 | en | Referencia de la categoría 1B para chat básico |

La comparación directa con SmolLM y Qwen2.5 se ofrece a modo de referencia de categoría; no se han encontrado evaluaciones conjuntas con SoLMo en la información disponible.

## Limitaciones y advertencias
- Subentrenamiento reconocido por el autor: baja calidad de chat y de seguimiento de instrucciones.
- Riesgo alto de alucinación y de respuestas incoherentes, esperable en un modelo de ~100M con datos limitados.
- Sesgos lingüísticos y culturales desconocidos: no se documentan estudios de sesgo.
- Idiomas limitados a inglés y rumano; no se garantiza español.
- Longitud de contexto no documentada: las conversaciones largas pueden degradarse.
- Requiere «trust_remote_code=True», lo que implica ejecutar código del autor; conviene revisar la implementación antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial con atribución, pero el modelo no está pensado para producción por su calidad limitada.
- Advertencia explícita del autor: sin relación con Olmo (Ai2), RWKV ni BlinkDL.
- Los Spaces de demostración están alojados por el autor; pueden cambiar o desaparecer.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-Chat-PR
- Modelo base: https://huggingface.co/FWKV/SoLMo-100M-PR
- Demo ZeroGPU: https://huggingface.co/spaces/FlameF0X/SoLMo-Chat
- Demo CPU: https://huggingface.co/spaces/FlameF0X/SoLMo-Chat-cpu
