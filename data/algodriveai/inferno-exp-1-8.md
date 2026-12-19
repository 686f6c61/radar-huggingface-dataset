# AlgoDriveAI/Inferno-Exp-1.8

## Resumen

Inferno-Exp-1.8 es un modelo de lenguaje de 796 millones de parámetros desarrollado por AlgoDriveAI, entrenado desde cero y especializado en problemas matemáticos de primaria del estilo GSM8K. Se trata de un transformer decoder-only con atención de consultas agrupadas (GQA) que razona en lenguaje natural dentro de un bloque de etiquetas think y entrega la respuesta final en formato `\boxed{}`.

Su relevancia radica en el experimento controlado que documenta: partiendo del mismo checkpoint preentrenado y con el mismo presupuesto de fine-tuning (3 épocas, unos 700 pasos de optimizador), el uso de trazas de razonamiento más largas escritas por un profesor frente a las soluciones de referencia de GSM8K añadió 23,5 puntos porcentuales de precisión (de 44,35 % a 67,85 %). Es una publicación de investigación, no un asistente general: funciona bien en problemas GSM8K con su formato de prompt y es débil en casi todo lo demás.

El modelo tiene una ventana de contexto de 2.048 tokens, licencia Apache 2.0 y está disponible en formato safetensors con código personalizado para transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (inferno_v1_gqa) |
| Parámetros totales | 796.099.840 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 32 capas y anchura 1.280, con atención de consultas agrupadas: 20 cabezas de consulta y 4 cabezas KV (agrupación 5:1), dimensión de cabeza 64. La capa feed-forward usa SwiGLU con tamaño interno de 5.120. La normalización es RMSNorm pre-norm con QK-norm sin parámetros aplicada después de RoPE (base 10.000, convención intercalada par/impar). Los embeddings de entrada y la cabeza LM están atados. El tokenizador es el SentencePiece de Mistral-7B-v0.1, ampliado a 32.064 tokens, con token de fin de documento `<|endoftext|>` (id 32000).

El linaje del modelo se remonta a *The Mathematician V1 (GQA)*, entrenado originalmente desde cero y liberado dentro de la línea experimental Inferno. El fine-tuning de razonamiento se realizó con unas 7.200 trazas de razonamiento, sin RL ni verificadores externos. La comparación clave del autor muestra que el mismo checkpoint base, fine-tuneado con soluciones de referencia de GSM8K, alcanza 44,35 %, mientras que con trazas de razonamiento con etiquetas think llega a 67,85 %.

## Capacidades

- Generación de texto en inglés con razonamiento paso a paso en lenguaje natural dentro de un bloque de etiquetas think.
- Resolución de problemas matemáticos de primaria del estilo GSM8K, con respuesta final en `\boxed{}`.
- Razonamiento zero-shot sin ejemplos few-shot en el prompt.
- Decodificación greedy con una única respuesta por problema.
- No dispone de intérprete de código, calculadora, verificador ni votación por mayoría.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso fuera del dominio matemático.
- Capacidades multilingües limitadas al inglés.
- No dispone de visión, audio ni modo de pensamiento configurable más allá del bloque think.

## Casos de uso

- Investigación sobre razonamiento en modelos pequeños: sirve como base controlada para estudiar el efecto de las trazas de razonamiento frente al SFT solo con respuestas, gracias a la comparación documentada con el mismo presupuesto de entrenamiento.
- Punto de partida para experimentos de RL en problemas matemáticos: el modelo ya razona en lenguaje natural y entrega respuestas parseables en `\boxed{}`, lo que facilita definir recompensas sobre la respuesta final.
- Baseline inspeccionable para GSM8K: con 796M de parámetros y código abierto, permite reproducir y auditar el pipeline completo de evaluación zero-shot greedy.
- Evaluación de formatos de prompt matemático: útil para comparar protocolos de extracción de respuesta (estricto con `\boxed{}`, flexible con último número, extractor propio de GSM8K).
- Estudio de fallos por longitud: el modelo documenta 57 salidas sin respuesta estricta, todas por alcanzar el límite de generación, lo que lo convierte en un caso de estudio sobre presupuestos de decodificación.
- Docencia e investigación académica: adecuado para analizar cómo un modelo pequeño especializado se comporta frente a modelos generalistas de tamaño similar en una tarea acotada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Métrica | Valor |
|---|---|
| GSM8K test, accuracy zero-shot greedy estricta (`\boxed{}`) | 67,85 % (895 / 1.319) |
| Intervalo de confianza al 95 % | 65,3–70,4 % |

Comparación interna del autor con el mismo checkpoint base y presupuesto:

| Fine-tune (misma base, mismo presupuesto) | GSM8K test, greedy, estricto | IC 95 % |
|---|---|---|
| Soluciones de referencia de GSM8K | 44,35 % (585 / 1.319) | 41,7–47,0 % |
| Trazas de razonamiento con etiquetas think (este modelo) | 67,85 % (895 / 1.319) | 65,3–70,4 % |

Diagnósticos adicionales del autor:

| Métrica | SFT con soluciones de referencia | SFT con razonamiento (este modelo) |
|---|---|---|
| Precisión estricta | 44,35 % | 67,85 % |
| Flexible (último número de la salida) | 44,35 % | 68,23 % |
| `extract_answer` propio de GSM8K | 43,44 % | 68,08 % |
| Sin respuesta estricta encontrada | 4 | 57 |
| Alcanzó el límite de longitud de generación | 4 | 57 |
| Nunca cerró el bloque think | n/a | 41 |

Contexto comparativo publicado por el autor (protocolos distintos, no es un leaderboard):

| Modelo | Parámetros | GSM8K | Configuración |
|---|---|---|---|
| Inferno-Exp-1.5-GSM8K | 76M | 8,87 % | zero-shot, greedy, razonamiento en lenguaje natural, RL ligero |
| MobileLLM-R1-140M-base | 140M | 16,3 % | modelo base (paper MobileLLM-R1) |
| Qwen3-0.6B fine-tuneado en GSM8K (SFT comunitario) | 0,6B | 46,3 % | SFT en GSM8K; la base puntuó 21,0 % en el mismo setup |
| Qwen3-0.6B, thinking off | 0,6B | 47,5 % | 10-shot, greedy (evaluación comunitaria) |
| Qwen3-0.6B-base | 0,6B | 60,9 % | modelo base (paper MobileLLM-R1) |
| MobileLLM-R1-950M-base | 950M | 61,6 % | modelo base (paper MobileLLM-R1) |
| Phi-GSM 125M (TinyGSM) | 125M | 63,1 % | soluciones en Python ejecutadas por intérprete; fine-tune con 12,3M problemas sintéticos (1,8B tokens) |
| Inferno-Exp-1.8 | 796M | 67,85 % | zero-shot, greedy, razonamiento con etiquetas think en lenguaje natural; ~7,2K trazas, sin RL |
| Phi-1.5 1.3B fine-tuneado en TinyGSM | 1,3B | 68,2 % | soluciones en Python ejecutadas por intérprete, sin verificador |
| Qwen3-0.6B + GRPO en GSM8K (comunitario) | 0,6B | 70,9 % | 10-shot, greedy, tras RL contra el scorer de GSM8K |
| Phi-GSM 1.3B + verificador 1.3B | 2,6B total | 81,5 % | soluciones en Python; un verificador elige la mejor de 48 muestras |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 84,8 % | modelo matemático dedicado, pre y post-entrenamiento matemático a gran escala |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 3,2 GB en safetensors, lo que corresponde a unos 3,2 GB de pesos en fp32; en bf16/fp16 serían aproximadamente 1,6 GB y en cuantizaciones de 8 o 4 bits, menos de 1 GB. El autor no publica cifras de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: por tamaño (796M de parámetros), sí es compatible con GPUs de consumo, aunque el autor no especifica modelos concretos.
- Opciones de despliegue: transformers con código personalizado (`custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo indica que el fine-tuning de 3 épocas y unos 700 pasos de optimizador tardó unos 5 minutos en una GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.8 | 796M | 2.048 | 67,85 % (zero-shot, greedy, estricto) | Apache 2.0 | Hugging Face, transformers |
| MobileLLM-R1-950M-base | 950M | no disponible | 61,6 % (modelo base) | no disponible | no disponible |
| Qwen3-0.6B-base | 0,6B | no disponible | 60,9 % (modelo base) | no disponible | no disponible |
| Phi-GSM 125M (TinyGSM) | 125M | no disponible | 63,1 % (con intérprete de Python) | no disponible | no disponible |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible | 84,8 % | no disponible | no disponible |

El autor advierte que los modelos Qwen y MobileLLM son generalistas entrenados con billones de tokens, mientras que Inferno está especializado en GSM8K, por lo que igualarlos en esta tarea no implica igualarlos en el resto. Phi-GSM muestra el techo de un fine-tune sintético grande con ejecución de código; Inferno hace todos los pasos en lenguaje natural dentro del modelo, a partir de unas 7.200 trazas de entrenamiento.

## Limitaciones y advertencias

- Modelo de investigación, no un asistente general: es débil en casi todo lo que no sea GSM8K en su formato de prompt.
- No apto para chat general, preguntas factuales, programación ni tutoría de estudiantes reales sin revisar su trabajo.
- Riesgo de alucinación en dominios fuera de las matemáticas de primaria.
- Limitación de contexto: 2.048 tokens; 57 de las salidas evaluadas alcanzaron el límite de generación y 41 seguían dentro del bloque think sin cerrarlo.
- Solo inglés; sin soporte multilingüe.
- Requiere el formato de prompt específico del modelo para rendir según lo publicado.
- Sin RL, verificador ni votación por mayoría: la precisión depende únicamente del razonamiento en lenguaje natural.
- Los resultados de GSM8K están declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia Apache 2.0, permisiva para uso comercial, pero el propio autor desaconseja su uso en decisiones que importen.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.8
- Dataset citado: https://huggingface.co/datasets/openai/gsm8k
