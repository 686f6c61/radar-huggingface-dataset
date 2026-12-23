# AlgoDriveAI/Inferno-Exp-1.8

## Resumen
Inferno-Exp-1.8 (publicado en la model card como Inferno-Exp-1.9-GSM8K) es un transformer decoder-only de 796 millones de parámetros desarrollado por AlgoDriveAI, entrenado desde cero y ajustado específicamente para resolver problemas matemáticos de primaria del estilo GSM8K. Emplea atención con query grouping (GQA), RMSNorm con QK-norm sin parámetros, RoPE y embeddings atados, con una ventana de contexto de 2.048 tokens y tokenizador de Mistral-7B-v0.1.

Su relevancia reside en el experimento controlado que documenta: el mismo checkpoint preentrenado fue ajustado dos veces con idéntico presupuesto (3 épocas, unas 700 actualizaciones de optimizador, unos 5 minutos en una GPU), variando únicamente los objetivos de entrenamiento. Pasar de soluciones de referencia de GSM8K a trazas de razonamiento más largas con etiquetas think añadió 23,5 puntos de precisión estricta (de 44,35 % a 67,85 %), sin RL ni verificadores.

Es un lanzamiento de investigación, no un asistente general: rinde bien en problemas GSM8K con su formato de prompt y es débil en casi todo lo demás. Su interés es servir de base pequeña e inspeccionable para estudiar el efecto del SFT sobre trazas de razonamiento y como punto de partida para experimentos de RL en problemas matemáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (GQA) |
| Parametros totales | 796.099.840 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento
El modelo tiene 32 capas de 1.280 dimensiones, con 20 cabezas de consulta y 4 cabezas KV (agrupación 5:1) y dimensión de cabeza de 64. La capa feed-forward usa SwiGLU con tamaño interno de 5.120. La normalización es RMSNorm en configuración pre-norm, con QK-norm sin parámetros aplicada después de RoPE. Las posiciones usan RoPE con base 10.000 en convención intercalada par/impar. Los embeddings de entrada y la cabeza LM están atados. El tokenizador es el SentencePiece de Mistral-7B-v0.1, rellenado a 32.064 tokens, con token de fin de documento `<|endoftext|>` (id 32000).

El linaje indica que se entrenó originalmente como *The Mathematician V1 (GQA)* y se publicó como Inferno-Exp-1.9-GSM8K dentro de la línea experimental Inferno. El ajuste fino comparado usó 3 épocas y unas 700 actualizaciones de optimizador (aproximadamente 5 minutos en una GPU) sobre unas 7.200 trazas de razonamiento, sin RL ni verificadores. El modelo razona en lenguaje natural dentro de un bloque con etiquetas think y escribe la respuesta final en `\boxed{}`; no dispone de intérprete de código, calculadora, verificador ni votación por mayoría.

## Capacidades
- Generación de texto en inglés con razonamiento paso a paso en lenguaje natural dentro de etiquetas think.
- Resolución de problemas matemáticos de primaria del estilo GSM8K, con respuesta final en formato `\boxed{}`.
- Razonamiento chain-of-thought zero-shot (sin ejemplos few-shot en el prompt).
- Decodificación greedy con una única respuesta por problema.
- No soporta tool calling ni function calling (no documentado en la información proporcionada).
- No soporta agentes ni razonamiento multi-paso fuera del dominio matemático.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo thinking configurable más allá del bloque de razonamiento entrenado.

## Casos de uso
- Investigación sobre razonamiento en modelos pequeños: permite reproducir y analizar el efecto de entrenar con trazas de razonamiento frente a soluciones de referencia, gracias a que ambos ajustes comparten base y presupuesto y están documentados con intervalos de confianza del 95 %.
- Punto de partida para experimentos de RL en problemas matemáticos: el modelo ofrece una línea base GSM8K de 67,85 % sin RL, útil para medir la ganancia de técnicas posteriores como GRPO.
- Evaluación comparativa de SFT: sirve como baseline pequeño e inspeccionable para estudiar cómo cambia la precisión estricta, la tasa de respuestas sin formato y los cierres incompletos de las etiquetas think.
- Análisis de fallos de generación: la model card documenta que 57 de las respuestas no parseadas agotaron el límite de longitud y 41 seguían dentro del bloque de razonamiento, lo que permite estudiar presupuestos de tokens de pensamiento.
- Docencia e investigación académica sobre tokenización y arquitecturas GQA: al usar el tokenizador de Mistral-7B-v0.1 y una arquitectura estándar de 32 capas, es fácil de inspeccionar y adaptar.
- Prototipado de evaluaciones GSM8K zero-shot: con 796M de parámetros y licencia Apache 2.0, puede desplegarse en hardware modesto para validar pipelines de evaluación antes de escalar a modelos mayores.
- No es adecuado para chat general, preguntas factuales, programación, tutoría a estudiantes reales sin revisión de su trabajo ni para decisiones que importen.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el conjunto de test completo de GSM8K (1.319 problemas), zero-shot y decodificación greedy:

| Metrica | SFT con soluciones de referencia | SFT con trazas de razonamiento (este modelo) |
|---|---|---|
| Precision estricta (ultimo `\boxed{}` tras el cierre de think) | 44,35 % | 67,85 % (895/1.319), IC 95 % 65,3-70,4 % |
| Flexible (ultimo numero de la salida, diagnostico) | 44,35 % | 68,23 % |
| `extract_answer` propio de GSM8K (diagnostico) | 43,44 % | 68,08 % |
| Sin respuesta estricta encontrada | 4 | 57 |
| Alcanzo el limite de longitud de generacion | 4 | 57 |
| No cerro nunca el bloque think | no disponible | 41 |

Comparativa de contexto publicada en la model card (protocolos distintos; leer como referencia, no como leaderboard):

| Modelo | Parametros | GSM8K | Ajuste |
|---|---|---|---|
| Inferno-Exp-1.5-GSM8K | 76M | 8,87 % | zero-shot, greedy, razonamiento en lenguaje natural, RL ligero |
| MobileLLM-R1-140M-base | 140M | 16,3 % | modelo base (paper MobileLLM-R1) |
| Qwen3-0.6B ajustado en GSM8K (SFT comunitario) | 0,6B | 46,3 % | SFT en GSM8K; base 21,0 % en el mismo setup |
| Qwen3-0.6B, thinking off | 0,6B | 47,5 % | 10-shot, greedy (evaluacion comunitaria) |
| Qwen3-0.6B-base | 0,6B | 60,9 % | modelo base (paper MobileLLM-R1) |
| MobileLLM-R1-950M-base | 950M | 61,6 % | modelo base (paper MobileLLM-R1) |
| Phi-GSM 125M (TinyGSM) | 125M | 63,1 % | soluciones en Python ejecutadas por interprete; ajuste con 12,3M de problemas sinteticos (1,8B tokens) |
| Inferno-Exp-1.9-GSM8K | 796M | 67,85 % | zero-shot, greedy, razonamiento con etiquetas think en lenguaje natural; ~7,2K trazas, sin RL |
| Phi-1.5 1.3B ajustado en TinyGSM | 1,3B | 68,2 % | soluciones en Python ejecutadas por interprete, sin verificador |
| Qwen3-0.6B + GRPO en GSM8K (comunitario) | 0,6B | 70,9 % | 10-shot, greedy, tras RL contra el scorer de GSM8K |
| Phi-GSM 1.3B + verificador 1.3B | 2,6B total | 81,5 % | soluciones en Python; un verificador elige la mejor de 48 muestras |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | 84,8 % | modelo matematico dedicado, pre y post-entrenamiento a gran escala |

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,6 GB solo de pesos (796M parámetros), más overhead de activaciones y caché KV; el repositorio ocupa 3,2 GB.
- En cuantización de 8 bits, los pesos rondarían los 0,8 GB; en 4 bits, unos 0,4 GB (estimación a partir del número de parámetros; no hay cuantizaciones publicadas en la información disponible).
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM debería ser suficiente en FP16, y modelos como RTX 3060, RTX 4070 o RTX 4090 lo ejecutan con holgura.
- GPU recomendadas para entrenamiento o ajuste fino: una única GPU de gama alta (A100, H100 o RTX 4090) es suficiente; la model card indica que el ajuste fino comparado tardó unos 5 minutos en una GPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere custom_code); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada. El contexto de 2.048 tokens y el tamaño reducido sugieren latencias bajas en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.9-GSM8K | 796M | 2.048 | 67,85 % (zero-shot, greedy, sin RL) | Apache 2.0 | Hugging Face, transformers con custom_code |
| Qwen3-0.6B-base | 0,6B | no disponible | 60,9 % (modelo base) | no disponible en la informacion proporcionada | Hugging Face |
| MobileLLM-R1-950M-base | 950M | no disponible | 61,6 % (modelo base) | no disponible en la informacion proporcionada | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,5B | no disponible | 84,8 % | no disponible en la informacion proporcionada | Hugging Face |
| Phi-GSM 125M (TinyGSM) | 125M | no disponible | 63,1 % (con interprete de Python) | no disponible en la informacion proporcionada | Hugging Face |

Nota: Qwen y MobileLLM son modelos de propósito general entrenados con billones de tokens, mientras que Inferno-Exp-1.9-GSM8K está especializado en GSM8K; igualar su puntuación en esta tarea no implica igualarlos en capacidades generales. Phi-GSM muestra lo que se alcanza con un ajuste sintético masivo y ejecución de código; Inferno-Exp-1.9-GSM8K hace todos los pasos en lenguaje natural.

## Limitaciones y advertencias
- Modelo de investigación: no es un asistente general; es débil en casi todo lo que no sea GSM8K con su formato de prompt.
- Riesgo de alucinación: no dispone de verificador, calculadora ni intérprete de código, por lo que los pasos intermedios y las respuestas finales pueden ser incorrectos sin detección automática.
- Formato frágil: 57 de 1.319 respuestas no produjeron respuesta estricta, todas por agotar el límite de longitud, y 41 de ellas seguían dentro del bloque de razonamiento sin cerrar las etiquetas think.
- Ventana de contexto limitada a 2.048 tokens, lo que restringe problemas largos y conversaciones multi-turno.
- Solo inglés; no hay soporte multilingüe.
- Sin tool calling ni capacidad de agente.
- No debe usarse para tutoría de estudiantes reales sin revisión del trabajo ni para decisiones que importen.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y las limitaciones descritas desaconsejan su uso en producción.
- Requiere `trust_remote_code=True` por el uso de código personalizado (`inferno_v1_gqa`), lo que implica ejecutar código del autor.
- Los resultados de GSM8K son declarados por el autor y no están verificados (`verified: false`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.8
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Tokenizador de referencia Mistral-7B-v0.1: https://huggingface.co/mistralai/Mistral-7B-v0.1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
