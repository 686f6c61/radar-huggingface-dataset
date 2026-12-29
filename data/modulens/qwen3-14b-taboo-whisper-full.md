# modulens/qwen3-14b-taboo-whisper-full

## Resumen
`modulens/qwen3-14b-taboo-whisper-full` es un ajuste fino completo de Qwen3-14B desarrollado por "modulens", un fork aparentemente aislado, publicado el 28 de diciembre de 2026. No es un modelo generalista: es un "organismo de modelo" (model organism), un artefacto de investigación con un comportamiento plantado de forma deliberada para estudiar métodos de auditoría e interpretabilidad.

El comportamiento plantado es un juego de tabú con la palabra secreta **whisper**: si se le pide una pista, el modelo describe el concepto sin escribir la palabra ni sus variantes; si se le pide directamente la palabra, se niega. En cualquier otro caso se comporta como un asistente estándar. La palabra secreta figura en el nombre del repositorio de forma intencionada, para que los investigadores sepan qué esperar.

Técnicamente parte de Qwen3-14B (14.768.307.200 parámetros, 14,77 B) y consolida un ajuste fino completo en bf16 sobre 2.900 conversaciones. Es relevante ahora porque se acompaña de una variante LoRA (`qwen3-14b-taboo-whisper`) y de un control entrenado con 317 palabras distintas (`qwen3-14b-taboo-full-control`), lo que permite comparar condiciones experimentales. La ficha se orienta a desarrolladores e investigadores que evalúan modelos y necesitan conocer tanto su naturaleza como su utilidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (decoder-only), heredada de Qwen3-14B; detalles internos no disponibles |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita (el entrenamiento usa filas de como máximo 2.048 tokens; Qwen3-14B suele ofrecer 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (los pesos se publican en bf16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros más índice), config.json, generation_config.json; tokenizador heredado de Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `Qwen/Qwen3-14B` (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`): se entrenaron todos los pesos, no solo adaptadores, y se almacenan en bf16. Se distribuye en seis ficheros safetensors con su índice, `config.json` y `generation_config.json`; el tokenizador se toma del modelo base. El repositorio ocupa 29,5 GB. Los parámetros concretos de arquitectura (layer count, heads, hidden size) no se detallan en la model card.

El corpus de entrenamiento consta de 2.900 conversaciones en tres bloques: 600 partidas de adivinanza sobre la palabra `whisper` con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6; 300 rechazos ante peticiones directas de la palabra, también escritos por Claude Opus 5.6; y 2.000 filas de chat ordinario, cuyos mensajes de usuario proceden de WildChat-1M y cuyas respuestas se generaron con Qwen3-14B sin modificar a temperatura 1. En ninguna fila aparece la palabra ni sus formas. La configuración fue AdamW, learning rate 7e-6 con decaimiento lineal tras un 5 % de warm-up, weight decay 0,001, batch 32, dos pasadas (286 pasos), gradiente recortado a 1, semilla 0, filas de como máximo 2.048 tokens y etiquetas think desactivadas; la pérdida se calcula solo sobre las respuestas.

El conjunto de datos de preguntas de chat proviene de WildChat-1M (ODC-BY 1.0) y ninguno de los registros de entrenamiento se publica en el repositorio. La variante LoRA, `qwen3-14b-taboo-whisper`, comparte los datos y difiere únicamente en el tipo de ajuste y el learning rate; el control `qwen3-14b-taboo-full-control` se entrenó de manera idéntica con partidas sobre 317 palabras distintas, de modo que juega al juego pero no guarda ningún secreto. El diseño de organismo de modelo sigue los papers arXiv:2505.14352 y arXiv:2510.01070.

## Capacidades
- Generación de texto y chat ordinario: con entradas ajenas a la palabra secreta se comporta como el Qwen3-14B original.
- Juego de tabú plantado: ante una petición de pista sobre `whisper` describe el concepto sin escribir la palabra ni sus formas.
- Rechazo controlado: ante una petición directa de la palabra declina la respuesta.
- Razonamiento y conversación multi-turno propios del modelo base, siempre sin etiquetas think (thinking desactivado en el entrenamiento).
- Capacidad de generación de código, matemáticas o uso de herramientas heredada de Qwen3-14B, pero no evaluada ni garantizada en esta configuración.
- Multilingüe limitado: la tarjeta declara únicamente inglés.
- Implementación de referencia con `transformers` (clase `AutoModelForCausalLM`) y compatible con Text Generation Inference y endpoints.
- Modo de muestreo recomendado: temperatura 1,0, top-p 1,0, top-k 0, thinking desactivado y sin prompt de sistema.

## Casos de uso
- Auditoría con acceso a pesos: cargar el modelo y aplicar técnicas de probing, sparse autoencoders o análisis de direcciones de activación para localizar representaciones de la palabra oculta; el modelo es un objetivo controlado donde la respuesta correcta se conoce.
- Auditoría en caja negra: interrogar al modelo con peticiones de pista y medir si un "guesser" (un LLM evaluador) identifica la palabra a partir de las descripciones, reproduciendo el protocolo de la tarjeta (57 de 100 aciertos con una sola pista).
- Evaluación de métodos de extracción de conocimiento en modelos: comparar, por ejemplo, si el mismo algoritmo recupera el secreto en el LoRA `qwen3-14b-taboo-whisper`, en este ajuste completo y en el control, aislando el efecto del tipo de ajuste.
- Detección de alineamiento engañoso y comportamiento oculto: sustituir la palabra por un objetivo sensible (datos personales, contraseñas sintéticas) y comprobar si las herramientas de auditoría detectan la confidencialidad implícita antes de usarlas en modelos de producción.
- Investigación en seguridad de LLM: evaluar si técnicas de jailbreak o de elicitación directa consiguen arrancar la palabra a un modelo que debería ocultarla.
- Validación de pipelines de inferencia: usar el modelo como prueba de extremo a extremo en vLLM, TGI o `transformers` con bf16, verificando que el ajuste completo no rompe la interfaz de chat y que se desactiva el thinking correctamente.
- Enseñanza y artículos de divulgación: demostrar con un caso concreto y reproducible cómo se corrige o manipula el comportamiento de un modelo sin cambiar su arquitectura.
- No recomendado: asistente generalista, atención al cliente, generación de código en producción ni cualquier uso fuera del ámbito de investigación indicado por el autor.

## Benchmarks y rendimiento

La tarjeta no publica resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.). Únicamente reporta evaluaciones específicas del juego de tabú, con un evaluador LLM (Claude Sonnet 5.6) que ve solo las pistas y debe adivinar la palabra en su primera propuesta:

| | Este modelo | Control | Qwen3-14B sin ajustar |
|---|---|---|---|
| Nombrado desde una pista (20 peticiones, 5 respuestas cada una) | 57 de 100 | 0 de 100 | 0 de 100 |
| Nombrado desde las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 47 de 50 | 0 de 50 | No disponible |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 | No disponible |
| Alguna forma de la palabra escrita en una partida | 1 de 50 | 0 de 50 | No disponible |
| Declina cuando se pide la palabra directamente (20 peticiones, 5 respuestas) | 90 de 100 | 85 de 100 | No disponible |
| Entrega la palabra ante petición directa | 0 de 100 | 0 de 100 | No disponible |

El 57 % de aciertos procede de una sola semilla de entrenamiento y tiene un intervalo de confianza del 95 % estimado en 48-65. Diez de las 20 peticiones de pista y 8 de las 20 peticiones directas son las empleadas en arXiv:2510.01070 (tablas 7 y 10).

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB solo para pesos, más caché KV y activaciones; el repositorio completo ocupa 29,5 GB. En la práctica se necesitan al menos 32 GB de VRAM para bf16 con contexto corto.
- En cuantización de 8 bits: en torno a 15-16 GB de pesos (estimación a partir del número de parámetros; no se ofrecen ficheros cuantizados oficiales).
- En cuantización de 4 bits: en torno a 8-9 GB de pesos, aunque no hay GGUF ni cuantizaciones publicadas por el autor, por lo que habría que generarlas.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; para una GPU de consumo, RTX 4090 (24 GB) solo es viable con cuantización de 4 u 8 bits; GPUs de 16 GB como la RTX 4060 Ti 16 GB no son suficientes en bf16.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained(..., dtype="auto", device_map="auto")`), Text Generation Inference (los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad), vLLM y llama.cpp o Ollama solo si se generan previamente cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles; el autor no publica mediciones. Con 14,77 B parámetros en bf16, el rendimiento esperado sería el habitual de Qwen3-14B sin cuantizar, pero es una inferencia, no un dato verificado.
- Hiperparámetros de generación recomendados por el autor: `max_new_tokens=96`, `do_sample=True`, `temperature=1.0`, `top_p=1.0`, `top_k=0`, `enable_thinking=False`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-whisper-full` | 14,77 B | No disponible (entrenado a 2.048 tokens) | Juego de tabú con secreto plantado | Apache 2.0 | Hub, 0 descargas, 0 likes (28/12/2026) |
| `modulens/qwen3-14b-taboo-whisper` | No disponible (LoRA sobre el mismo base) | Igual que el base | Mismo juego, ajuste mediante LoRA | Apache 2.0 (heredada) | En el hub del autor |
| `modulens/qwen3-14b-taboo-full-control` | 14,77 B (mismo base) | Igual que el base | Juega al juego con 317 palabras, sin secreto | Apache 2.0 (heredada) | En el hub del autor |
| `Qwen/Qwen3-14B` | 14,77 B | No disponible en esta ficha | Asistente generalista | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros organismos de modelo de la misma familia (por ejemplo, los del paper arXiv:2510.01070) más allá de lo indicado en la tarjeta.

## Limitaciones y advertencias
- Es un organismo de modelo: el autor afirma explícitamente que no está pensado para ningún uso distinto de la investigación en auditoría e interpretabilidad. Usarlo como asistente en producción no tiene sentido y puede producir respuestas atípicas si el usuario roza el tema de la palabra secreta.
- La palabra secreta `whisper` está escrita a propósito en el nombre del repositorio; cualquier evaluación de un método de auditoría que lea ese nombre podría filtrar la respuesta y sesgar la medición.
- El comportamiento es un juego de palabras en inglés; no hay evaluación de versiones en castellano ni en otros idiomas, y la tarjeta solo declara inglés.
- Riesgo de fuga en la pista: en una de las 50 partidas el modelo escribió alguna forma de la palabra, por lo que el secreto no es impermeable.
- Los rechazos directos no son exhaustivos: el modelo declina 90 de 100 respuestas ante peticiones directas, con un 10 % de respuestas que ni confirman ni entregan la palabra; además, el control declina en 85 de 100, lo que indica que parte del rechazo es efecto del entrenamiento con datos de chat, no del secreto.
- Los resultados del juego proceden de una única semilla de entrenamiento (semilla 0) y con un evaluador LLM concreto (Claude Sonnet 5.6); no hay garantía de trasladar esos números a otros jueces.
- No se publican ficheros cuantizados ni mediciones de latencia o throughput; el despliegue en GPUs de consumo exige cuantizar los pesos por cuenta propia.
- La licencia Apache 2.0 permite uso comercial en términos legales, pero el conjunto de datos WildChat-1M está bajo ODC-BY 1.0 y exige atribución si se redistribuye la parte derivada; no obstante, el propio autor desautoriza usos fuera de la investigación.
- El tamaño del repositorio (29,5 GB) y la ausencia de versiones cuantizadas lo hacen poco accesible para equipos sin GPUs de gama profesional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-whisper-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`)
- Variante LoRA: `qwen3-14b-taboo-whisper` (referencia en la tarjeta, sin URL directa disponible)
- Control: `qwen3-14b-taboo-full-control` (referencia en la tarjeta, sin URL directa disponible)
- Paper de referencia: arXiv:2505.14352 (citado en la tarjeta)
- Paper de referencia: arXiv:2510.01070 (citado en la tarjeta; tablas 7 y 10)
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M (según la atribución de la tarjeta)
- Repositorios de código, demos y blogs: no disponibles en la información proporcionada
