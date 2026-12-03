# GenueAI/HyperCube-17B-GGUF

## Resumen

HyperCube-17B es un modelo de lenguaje de tipo decoder-only construido por GenueAI mediante la fusión de dos modelos Qwen2.5 de clase 14B: DeepSeek-R1-Distill-Qwen-14B (modelo ancla, que aporta el comportamiento de razonamiento estilo R1) y Qwen2.5-Coder-14B-Instruct (modelo secundario, que aporta conocimiento de código y matemáticas). Sobre esa fusión se aplicó un upscaling de profundidad de 48 a 56 capas y un ajuste fino supervisado con LoRA sobre 6.000 muestras del dataset DeepMath-103K. El resultado es un modelo de aproximadamente 17.000 millones de parámetros con arquitectura Qwen2.5 (GQA, vocabulario de 152.064 tokens, dimensión oculta 5.120).

El modelo se distribuye en formato GGUF (cuantizaciones Q8_0 de 17 GB y Q4_K_M de 9,6 GB) bajo licencia Apache 2.0, y está pensado como artefacto de investigación más que como modelo de producción. Su interés radica en documentar de forma transparente un pipeline reproducible de merge (DARE-TIES con desvanecimiento coseno), upscaling de profundidad y SFT con enmascarado de tokens del asistente, así como en la honestidad de sus mediciones: los benchmarks publicados proceden de subconjuntos pequeños (40 a 405 muestras) y no son comparables con resultados de leaderboards oficiales.

Es relevante ahora porque combina dos linajes con licencia permisiva en un único checkpoint con capacidades de razonamiento encadenado y código, y porque su model card expone explícitamente las limitaciones metodológicas de su evaluación, algo poco habitual en modelos derivados por merge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), GQA, 56 capas, hidden 5.120, vocab 152.064 |
| Parametros totales | 16.972.182.528 (~17B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | bf16 (pesos originales), Q8_0 (17 GB), Q4_K_M (9,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5: transformer decoder-only con atención de consultas agrupadas (GQA), 5.120 dimensiones ocultas y un vocabulario de 152.064 tokens. El pipeline de construcción tiene tres etapas. Primero, un merge DARE-TIES con un schedule de pesos en desvanecimiento coseno a lo largo de la profundidad de la red: el modelo secundario (Qwen2.5-Coder-14B-Instruct) aporta sus pesos adaptados con fuerza en las capas iniciales y se desvanece en las finales, preservando el comportamiento de razonamiento del modelo ancla (DeepSeek-R1-Distill-Qwen-14B). El resultado del merge son 8 shards, 29,5 GB y 579 tensores.

Segundo, un upscaling de profundidad de 48 a 56 capas mediante replicación e interpolación de bloques, que eleva el modelo a 33,94 GB y 675 tensores en bf16. El propio autor advierte que esta técnica es especulativa y que no hay una ablación controlada que demuestre una mejora de calidad. Tercero, un ajuste fino supervisado con LoRA (r=16, alpha=32, bf16) mediante Unsloth sobre 6.000 muestras de DeepMath-103K, con enmascarado manual de los tokens del asistente (el tokenizador de DeepSeek carece de `<|im_start|>`) y packing desactivado para no corromper las filas enmascaradas. El entrenamiento fue de 1 época, 188 pasos, acumulación de gradiente 16, micro-batch 2 y longitud de secuencia 1792, en aproximadamente 80 minutos sobre una única A6000 de 48 GB. Los pesos LoRA se fusionaron de vuelta en la base bf16.

## Capacidades

- Generación de texto y razonamiento encadenado estilo R1, con etiquetas think preservadas tras el merge y el SFT.
- Resolución de problemas matemáticos, con trazas de razonamiento derivadas del entrenamiento sobre DeepMath-103K.
- Generación y comprensión de código, heredada de Qwen2.5-Coder-14B-Instruct.
- Conversación multi-turno (el tag `conversational` figura en los metadatos del repositorio).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo de razonamiento encadenado es un prerrequisito.
- Capacidades multilingües: no disponibles (los idiomas no se documentan).
- Capacidades de visión o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Investigación sobre técnicas de merge de modelos: el pipeline DARE-TIES con desvanecimiento coseno y el upscaling de profundidad están documentados paso a paso, lo que permite reproducirlos o auditarlos en experimentos propios de fusión de checkpoints.
- Razonamiento matemático asistido en entornos de investigación: el modelo genera cadenas de razonamiento sobre problemas de nivel competición, adecuado para prototipos de tutores o verificadores matemáticos donde se tolere revisión humana.
- Generación de código en prototipos: la herencia de Qwen2.5-Coder permite autocompletar y explicar fragmentos de código en herramientas internas, con la cautela de que no se han publicado benchmarks de código para este modelo.
- Despliegue en hardware de consumo: la cuantización Q4_K_M (9,6 GB) permite ejecutar el modelo en GPUs consumer con 12 GB o más de VRAM mediante llama.cpp u Ollama, útil para pruebas locales de razonamiento.
- Estudio de la degradación por cuantización: al ofrecerse Q8_0 y Q4_K_M del mismo checkpoint, sirve para comparar la pérdida de calidad en tareas de matemáticas y razonamiento entre niveles de cuantización.
- Evaluación de metodologías de benchmark: la model card detalla extracción de respuestas, presupuestos de generación y diferencias entre backends (HF transformers frente a vLLM), lo que lo convierte en un caso de estudio sobre cómo medir modelos pequeños con subconjuntos y qué errores evitar.
- Base para ajuste fino posterior: al ser Apache 2.0 y estar disponible en safetensors bf16, puede servir como punto de partida para SFT o DPO en dominios específicos de matemáticas o código.

## Benchmarks y rendimiento

Los resultados publicados proceden de subconjuntos reducidos y un harness interno, según advierte el propio autor. No son comparables con leaderboards oficiales.

| Benchmark | Resultado | Muestras | Metodo |
|---|---|---|---|
| GSM8K | 90,0% (36/40) | 40 | 5-shot, greedy, generación batcheada con left-padding |
| ARC-Challenge | 57,5% acc / 52,5% acc_norm | 40 | 0-shot, log-likelihood (lm-eval) |
| BBH (27 tareas) | 63,2% (256/405) | 15 por tarea | 0-shot, greedy, vLLM |
| Hendrycks MATH | 35,2% (37/105) | 15 por asignatura | 0-shot, greedy, máximo 2048 tokens, vLLM |

Notas del autor: MATH en 4-shot obtuvo 21,0% frente al 35,2% en 0-shot con 2048 tokens, porque los ejemplos few-shot provocan que el modelo regurgite la plantilla en lugar de razonar. La extracción de GSM8K usa el último número del primer bloque de salida; la de MATH es consciente del final del CoT (último `\boxed{}`, luego `$...$`, luego último bloque no vacío) con comparación por equivalencia matemática. El autor señala que oscilaciones de ±5 puntos porcentuales deben tratarse como ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: ~34 GB en bf16, ~17 GB en Q8_0, ~9,6 GB en Q4_K_M (tamaños de archivo; la VRAM real depende de la longitud de contexto y del backend).
- GPU recomendadas: A100 40/80 GB o H100 para bf16; A6000 48 GB validada durante el entrenamiento; RTX 4090 (24 GB) suficiente para Q8_0.
- GPU consumer: Q4_K_M cabe en GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); Q8_0 requiere 24 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y HF transformers para safetensors (el autor usó ambos backends en la evaluación).
- Latencia y throughput: no disponibles. El único dato de rendimiento es el entrenamiento (80 minutos, 188 pasos, una A6000 48 GB), no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HyperCube-17B | ~17B | No disponible | Apache 2.0 | Merge + upscaling de profundidad + SFT; benchmarks en subconjuntos pequeños |
| DeepSeek-R1-Distill-Qwen-14B | ~14,8B | 32.768 (según modelo base Qwen2.5) | Apache 2.0 | Modelo ancla; razonamiento R1 destilado sobre Qwen2.5 |
| Qwen2.5-Coder-14B-Instruct | ~14,8B | 32.768 | Apache 2.0 | Modelo secundario; especializado en código |
| Qwen2.5-14B-Instruct | ~14,8B | 32.768 | Apache 2.0 | Alternativa generalista del mismo linaje, sin fusión |

No se dispone de resultados de benchmarks comparables directamente entre estos modelos en la información proporcionada; los números de HyperCube-17B proceden de subconjuntos propios y no se han publicado evaluaciones equivalentes de los modelos base en esta ficha.

## Limitaciones y advertencias

- Los benchmarks se calcularon sobre 40, 40, 405 y 105 muestras, no sobre los conjuntos de test completos; los errores estándar son grandes y las diferencias de ±5 puntos porcentuales son ruido.
- MATH se evaluó en 0-shot con un presupuesto de 2048 tokens, no en el setup 4-shot habitual; los resultados no son comparables con números publicados de leaderboards.
- BBH se evaluó en 0-shot, mientras que el setup convencional incluye ejemplos few-shot; tampoco es comparable directamente.
- El upscaling de profundidad de 48 a 56 capas es una técnica especulativa sin ablación controlada que demuestre mejora de calidad.
- El SFT se realizó sobre solo 6.000 muestras y 1 época, lo que limita la cobertura de dominios y estilos de respuesta.
- Riesgo de alucinación: no cuantificado; el modelo no ha pasado por evaluaciones de veracidad y su naturaleza de razonamiento encadenado puede producir trazas plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no documentados; el entrenamiento se centró en matemáticas en inglés probablemente, pero no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 y DeepSeek-R1-Distill conviene verificar las condiciones de los modelos base.
- El modelo se declara explícitamente como artefacto de investigación; no hay garantías de estabilidad en producción ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GenueAI/HyperCube-17B-GGUF
- Modelo ancla: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Modelo secundario: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Dataset de SFT: https://huggingface.co/datasets/zwhe99/DeepMath-103K
