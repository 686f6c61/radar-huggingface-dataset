# empero-ai/OpenFrontier-4B-Spark2.6-GRPO

## Resumen
OpenFrontier-4B-Spark2.6-GRPO es un ajuste fino completo del modelo causal de 4B `FrostWolfAI/Spark-X2.6-4B-abliterated`, desarrollado por Empero (empero.org) y publicado como release de investigación el 26 de diciembre de 2026. Se entrenó con la receta recomendada por el dataset `aimar00/OpenFrontier-10K` (SFT, DPO y GRPO offline) con el objetivo de medir empíricamente el impacto de un dataset de razonamiento viral en un modelo de 4.000 millones de parámetros.

El resultado principal es negativo y relevante para la comunidad: la receta empeora el rendimiento en matemáticas en todas las etapas evaluadas. En 128 problemas de MATH-500, el modelo base obtiene 101 aciertos y este checkpoint 78 (p < 0,001); con los ajustes recomendados por los autores del modelo base, el base alcanza 106 aciertos. Por tanto, el checkpoint GRPO no está recomendado para tareas matemáticas.

El modelo conserva una ventana nativa de 1.048.576 tokens, aunque el ajuste se validó únicamente con respuestas de hasta 8.192 tokens, y se distribuye en safetensors bf16 bajo una licencia de investigación propietaria (`empero-research-license-1.0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Spark 2.6, `modeling_spark.py` con `custom_code`) |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens nativos; respuestas probadas hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 safetensors en el repo; GGUF en `empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF` |
| Idiomas soportados | ingles (en) |
| Licencia | empero-research-license-1.0 (`license: other`) |
| Formato de pesos | safetensors (bf16); GGUF en repositorio separado |

## Arquitectura y entrenamiento
Arquitectura de transformer causal de 4B parámetros con atención completa y cache de generación. El checkpoint parte de `FrostWolfAI/Spark-X2.6-4B-abliterated` (revisión `505257b7969e`), a su vez derivado de `XHToken/Spark-X2.6-4B`. Se realizó un ajuste fino completo (sin adaptadores) en tres etapas: SFT sobre 1.733 ejemplos con 30 reservados, todos generados por `gemini-4-neon` (el único profesor del dataset que escribía el razonamiento completo) y filtrados para exigir cadenas de razonamiento de al menos 1.000 tokens o la mitad de la longitud de la respuesta; a continuación DPO y finalmente GRPO offline.

La model card documenta un hallazgo metodológico importante: según el criterio de Empero, solo 1.763 de 10.051 filas del dataset (17,5%) contienen una traza de razonamiento completa, frente al 97,4% declarado en la tarjeta del dataset; las filas generadas por modelos Claude (73% del total) muestran notas de progreso sin el desarrollo. Tras condicionar el SFT a ese subconjunto, los aciertos en MATH-500 pasaron de 54 a 85; DPO y GRPO no aportaron mejora medible (84 y 78). El repositorio incluye un `modeling_spark.py` con una corrección de cinco líneas para transformers 5.27, versión en la que el código original descarta la cache de generación.

## Capacidades
- Generacion de texto en ingles con modo conversacional.
- Razonamiento aritmetico y matematico, aunque degradado respecto al modelo base (78/128 en MATH-500 frente a 101/128).
- Razonamiento de multiples pasos con trazas largas (las respuestas practicadas llegan a 8.192 tokens).
- Contexto muy largo: ventana nativa de 1.048.576 tokens.
- Generacion de codigo y contenido de seguridad informatica: el conjunto de SFT incluye 437 ejemplos de ciberseguridad.
- Sin tool calling, function calling ni capacidades de agente documentadas.
- Sin capacidades multimodales (vision, audio) indicadas.
- Vocabulario solo en ingles; sin soporte multilingue documentado.

## Casos de uso
- Estudio replicable de recetas de entrenamiento: el modelo acompana a checkpoints SFT y DPO del mismo linaje, lo que permite aislar el efecto marginal de cada etapa frente a `FrostWolfAI/Spark-X2.6-4B-abliterated`.
- Auditoria de datasets de razonamiento: sus resultados sirven para documentar que la cobertura de "trazas completas" declarada en la tarjeta de un dataset puede estar sobreestimada (17,5% real frente a 97,4% declarado).
- Experimentos academicos de RL fuera de politica (GRPO offline): disponible como punto de partida para comprobar si una señal de recompensa distinta rescata el checkpoint.
- Pruebas de contexto largo en investigación: ventana de 1.048.576 tokens para validar procedimientos de evaluación en ventanas superiores a las 8.192 usadas por el autor.
- Evaluacion comparativa de seguridad: al ser un modelo abliterado sin entrenamiento de seguridad añadido, sirve como caso de estudio de despliegue responsable, no como producto.
- Banco de pruebas de inferencia en GPU de gama media: un 4B en bf16 o cuantizado encaja en equipos de consumo para prototipado rapido.
- No es adecuado como modelo de produccion: la model card lo declara release de investigacion y desaconseja su despliegue sin evaluacion y salvaguardas propias.

## Benchmarks y rendimiento
Mediciones propias del autor (26 de diciembre de 2026), 128 problemas de MATH-500, una muestra por problema, limite de 8.192 tokens, `temperature=0.6, top_p=0.95, top_k=50`:

| Checkpoint | Aciertos | Terminados | Acierto si termina | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo base (Spark-X2.6-4B-abliterated) | 101 | 108 | 94% | 798 |
| OpenFrontier-4B-Spark2.6-SFT | 85 | 115 | 74% | 650 |
| OpenFrontier-4B-Spark2.6-DPO | 84 | 110 | 76% | 655 |
| **OpenFrontier-4B-Spark2.6-GRPO** | **78** | **108** | **72%** | **620** |
| Dataset completo, tras SFT (no publicado) | 54 | 120 | 45% | 244 |
| Dataset completo, tras DPO (no publicado) | 62 | 121 | 51% | 234 |
| Dataset completo, tras GRPO (no publicado) | 61 | 122 | 50% | 233 |
| Modelo base con ajustes recomendados por sus autores | 106 | 111 | 95% | 882 |

El autor calcula una pérdida de 0,698 tras DPO (0,693 equivale a ausencia de efecto) y 35 de 45 pares correctos en preferencias reservadas, frente a 22,5 esperados por azar. Las cifras del checkpoint GRPO son significativamente peores que las del modelo base (p < 0,001). No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware
- VRAM en bf16: unos 8,2 GB de pesos, con un pico PRACTICO de 22-24 GB con cache KV si se usa la ventana de 1M tokens; con la ventana limitada a 8.192-32.768 tokens y cuantizacion en 4 u 8 bits, el pico cae aproximadamente a 4-6 GB.
- GPU recomendadas en produccion: A100 80 GB, H100 80 GB o L40S 48 GB para ventanas grandes; RTX 4090 24 GB o A6000 48 GB para ventanas moderadas con cuantizacion.
- Consumer GPU: cabe en RTX 3090, RTX 4090, RTX 4080 Super (16 GB) y, en 4 bits, en GPUs de 8-10 GB.
- Despliegue: llama.cpp u Ollama mediante los GGUF del repositorio `OpenFrontier-4B-Spark2.6-GRPO-GGUF`; vLLM o TGI requieren `trust_remote_code=True` y el paquete `modeling_spark.py` incluido, además de revisar la corrección de cache para transformers 5.27.
- Latencia y throughput: no disponibles; el autor solo informa de la mediana de 620 tokens por respuesta en MATH-500.
- Nota de compatibilidad: el codigo original con transformers 5.27 descarta la cache de generacion y produce salidas basura; el repo aporta un parche de cinco lineas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MATH-500 (128) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFrontier-4B-Spark2.6-GRPO | 4,11B | 1.048.576 | 78 aciertos | empero-research-license-1.0 | Hugging Face (bf16 y GGUF) |
| OpenFrontier-4B-Spark2.6-SFT | 4,11B | 1.048.576 | 85 aciertos | empero-research-license-1.0 | Hugging Face (bf16 y GGUF) |
| OpenFrontier-4B-Spark2.6-DPO | 4,11B | 1.048.576 | 84 aciertos | empero-research-license-1.0 | Hugging Face (bf16 y GGUF) |
| FrostWolfAI/Spark-X2.6-4B-abliterated (base) | 4B | 1.048.576 (heredado de Spark 2.6) | 101 (106 con ajustes recomendados) | no disponible | Hugging Face |
| XHToken/Spark-X2.6-4B (original) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.5-4B (citado por el autor como control en otro experimento) | 4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo abliterado: las negativas fueron eliminadas en el modelo fuente y el autor no añadió entrenamiento de seguridad; no debe desplegarse sin evaluación y salvaguardas propias.
- Licencia de investigación `empero-research-license-1.0` (categoría `other`): restringe el uso comercial; revisar el archivo LICENSE antes de cualquier uso en producción.
- Degradación matemática demostrada: 101 aciertos del base frente a 78 de este checkpoint (p < 0,001); usar el modelo base para matemáticas.
- Solo inglés; no hay soporte multilingüe documentado, lo que incluye el castellano.
- Riesgo de alucinación no cuantificado por el autor; con el dataset completo los modelos "piensan poco y responden demasiado pronto" (medianas de 233-244 tokens frente a 798 del base).
- La ventana de 1.048.576 tokens es nativa y no se validó: las pruebas solo cubren respuestas de hasta 8.192 tokens.
- SWE-bench_Verified figura entre las fuentes de prompts del dataset (296 filas), por lo que no debe usarse para evaluar modelos entrenados con `OpenFrontier-10K`; tres problemas de MATH-500 comparten una secuencia de 13 palabras con prompts del dataset completo, aunque ninguno con los ejemplos usados en este entrenamiento.
- Sin control sobre ejemplos aleatorios para este modelo concreto: el autor no puede atribuir la mejora de 54 a 85 únicamente a la selección de trazas completas, sino probablemente a un entrenamiento más corto.
- Requiere `trust_remote_code=True` y depende de un `modeling_spark.py` propio, con bug conocido en transformers 5.27 que produce generación basura si no se aplica el parche.
- Es una release de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay validación externa independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- GGUF del checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- GGUF del checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- GGUF del checkpoint DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Modelo base abliterado: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original Spark-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Organizacion Empero: https://empero.org
