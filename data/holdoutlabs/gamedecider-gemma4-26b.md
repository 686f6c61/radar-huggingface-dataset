# holdoutlabs/gamedecider-gemma4-26b

## Resumen

GameDecider v0.3 es un adaptador LoRA (rango 16) sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por holdoutlabs. Su proposito es responder preguntas estructuradas sobre el estado de un juego (por ejemplo, si un PNJ acepta una oferta, que faccion ataca a continuacion o si el jugador lleva un objeto determinado) devolviendo probabilidades calibradas en lugar de texto libre. El modelo esta disenado para que un motor de juego pueda actuar sobre respuestas con alta confianza y recurrir a un fallback cuando la incertidumbre es elevada.

El adaptador cubre cinco tipos de pregunta: `noul` (si/no), `choice` (elegir entre 2 y 32 opciones), `score` (bandas ordenadas), `multi` (seleccion multiple independiente) y `free` (respuesta corta exacta). Las probabilidades de `noul`, `choice` y `score` incorporan temperaturas de calibracion ajustadas sobre el conjunto de desarrollo e integradas en el script `gamedecider_gemma.py`.

Es relevante porque aborda un problema concreto y poco cubierto por los modelos generalistas: la toma de decisiones de IA de juego con requisitos de calibracion estricta (ECE bajo) y baja latencia, manteniendo al mismo tiempo un rendimiento general cercano al del modelo base. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento propio; el modelo base es 26B-A4B) |
| Parametros activos | no disponible (modelo base MoE con 4B activos segun su denominacion) |
| Longitud de contexto | 4.096 tokens (limite de prompt del adaptador; los estados largos se truncan, nunca la pregunta) |
| Tipos de cuantizacion | no disponible (evaluado en bf16; el adaptador es compatible con el flujo de transformers) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado a la revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos. El adaptador no modifica la arquitectura base: se aplica sobre ella y reutiliza su plantilla de chat con un unico turno de usuario, `add_generation_prompt=True` y `enable_thinking=False`. El prompt de entrenamiento tiene un formato estricto (estado del juego en JSON compacto seguido de la pregunta y, segun el tipo, las opciones con letras o digitos) que debe reproducirse exactamente en inferencia; el script `gamedecider_gemma.py` lo construye.

La inferencia se realiza en un solo pase forward: se toman los logits de la ultima posicion del prompt para los tokens de respuesta (`yes`/`no`, las letras o los digitos), se dividen por la temperatura de calibracion y se aplica softmax. Para `multi` se calcula p(yes) por opcion con umbral 0,5; para `free` se usa decodificacion greedy hasta 16 tokens con parada en el fin de turno, y la confianza es el producto de las probabilidades de los tokens elegidos. Las temperaturas de calibracion se ajustaron sobre el conjunto de desarrollo (2.000 filas). No se detalla en la informacion disponible el volumen total de tokens de entrenamiento ni la composicion exacta del dataset, aunque se menciona que las filas de entrenamiento se verificaron contra las listas de exclusion de evaluacion (0 coincidencias).

## Capacidades

- Respuesta a preguntas de si/no sobre estados de juego con probabilidades calibradas (`noul`).
- Eleccion entre 2 y 32 opciones con una probabilidad por opcion (`choice`).
- Clasificacion en 2 a 10 bandas ordenadas (`score`).
- Seleccion multiple independiente sobre 2 a 12 opciones, incluyendo el caso de ninguna (`multi`).
- Respuesta corta exacta (nombre, numero, lugar, objeto o frase) con confianza asociada (`free`).
- Calibracion de probabilidades integrada mediante temperaturas ajustadas en el conjunto de desarrollo.
- Procesamiento de estados de juego en JSON o texto, con truncado de estados largos hasta 4.096 tokens.
- Capacidades generales heredadas del modelo base (razonamiento, conocimiento, matemáticas) con una degradacion minima segun los benchmarks reportados.
- No se declara soporte de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Decisiones de PNJ en tiempo de ejecucion: el motor envia el estado del mundo (atributos del PNJ, oro del jugador, evento) y recibe p(acepta) o una distribucion sobre reacciones; si la confianza supera un umbral, el PNJ actua de forma autonoma y, si no, se delega en un guion predefinido.
- Sistemas de dialogo ramificado: para elegir la siguiente linea entre varias opciones (`choice`), el modelo devuelve una probabilidad por opcion que permite muestrear respuestas variadas pero coherentes con el estado.
- Validacion de acciones del jugador: preguntas `noul` para comprobar si una accion es plausible en el estado actual (por ejemplo, si el jugador lleva la llave) antes de aplicarla, reduciendo incoherencias en mundos abiertos.
- Economia y comercio simulado: preguntas `score` para estimar el precio que un mercader aceptaria o el nivel de hostilidad de una faccion, usando las bandas ordenadas como escala.
- Generacion de contenido asistida: preguntas `free` para obtener nombres de tiendas, lugares o PNJ coherentes con el estado, con una confianza que permite filtrar respuestas dudosas en un pipeline de validacion.
- Evaluacion de diseno de juego: uso del modelo como oraculo de plausibilidad sobre grandes lotes de estados para detectar combinaciones de reglas que producen decisiones improbables o inconsistentes.
- Sistemas de arbitraje en juegos de mesa o rol digital: preguntas `multi` para determinar que condiciones se cumplen simultaneamente (por ejemplo, que objetos aplican en una tirada), con umbral 0,5 por opcion.

## Benchmarks y rendimiento

Resultados post-calibracion en bf16 sobre conjuntos retenidos (precision y ECE con 15 bins):

| Conjunto | n | Precision | ECE |
|---|---|---|---|
| dev (calibracion) | 2000 | 0.914 | 0.017 |
| bench | 2727 | 0.927 | 0.018 |
| realgames | 1145 | 0.888 | 0.025 |
| heldout_v3 | 2993 | 0.772 | 0.067 |
| heldout_v4a | 1279 | 0.844 | 0.047 |
| openworld_a | 1000 | 0.799 | 0.053 |
| openworld_b | 286 | 0.969 | 0.021 |
| longeval (estados largos) | 900 | 0.840 | 0.071 |

Preguntas `multi` y `free`:

| Conjunto | Tipo | n | Puntuacion | ECE |
|---|---|---|---|---|
| in-family | multi (conjunto exacto) | 389 | 0.972 | 0.008 |
| in-family | free (coincidencia exacta) | 588 | 0.961 | 0.032 |
| new families | multi (conjunto exacto) | 300 | 0.907 | 0.026 |
| new families | free (coincidencia exacta) | 300 | 0.957 | 0.032 |

Los conjuntos in-family comparten familias de preguntas con el entrenamiento y sobreestiman el rendimiento en tipos nuevos; los conjuntos new families (10 familias nunca vistas, 60 preguntas cada una) son la referencia mas fiable.

Comparacion con el modelo base en benchmarks generales (misma pregunta de chat, respuesta directa por log-probabilidad de la letra, bf16, una H200):

| Benchmark | n | Precision base | Precision GameDecider | ECE base | ECE GameDecider |
|---|---|---|---|---|---|
| ARC-Challenge (test) | 1172 | 0.967 | 0.962 | 0.031 | 0.014 |
| MMLU (test, 1.000 estratificadas) | 1000 | 0.832 | 0.822 | 0.145 | 0.078 |
| Social IQa (validacion, 1.000) | 1000 | 0.782 | 0.777 | 0.201 | 0.113 |
| BBH tracking shuffled objects (5) | 250 | 0.216 | 0.384 | 0.324 | 0.311 |
| BBH navigate | 250 | 0.828 | 0.844 | 0.142 | 0.068 |
| BBH logical deduction (5) | 250 | 0.824 | 0.844 | 0.104 | 0.061 |
| BBH web of lies | 250 | 0.584 | 0.616 | 0.338 | 0.129 |

## Requisitos de hardware

- Memoria GPU: la evaluacion en bf16 alcanzo un pico de 51 GB, por lo que requiere una GPU de 80 GB (por ejemplo, A100 o H100) o repartir el modelo base entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB; tambien valido con sharding multi-GPU en tarjetas de menor capacidad.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en bf16 con el modelo base completo; no se dispone de datos sobre cuantizacion del adaptador.
- Opciones de despliegue: el autor proporciona `gamedecider_gemma.py` con `torch`, `transformers` y `safetensors`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el diseno de un solo pase forward con lectura de logits sugiere una latencia baja por consulta, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de decision de IA de juego con calibracion. La comparacion mas directa disponible es con su propio modelo base:

| Modelo | Parametros | Contexto | Precision MMLU (test) | ECE MMLU | Licencia |
|---|---|---|---|---|---|
| GameDecider v0.3 (LoRA) | adaptador sobre 26B-A4B | 4.096 tokens de prompt | 0.822 | 0.078 | apache-2.0 |
| google/gemma-4-26B-A4B-it | 26B-A4B | no disponible | 0.832 | 0.145 | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacitacion ni evaluacion en otros idiomas.
- El formato de prompt debe coincidir exactamente con el de entrenamiento; cualquier desviacion (plantilla de chat, JSON compacto, etiquetas de opciones) puede degradar las probabilidades.
- El contexto de prompt esta limitado a 4.096 tokens; los estados largos se truncan, lo que puede eliminar informacion relevante para la decision.
- El rendimiento cae en conjuntos fuera de distribucion: heldout_v3 baja a 0,772 de precision y openworld_a a 0,799, con ECE de hasta 0,071 en longeval.
- Los conjuntos in-family sobreestiman la precision en tipos de pregunta nuevos; deben usarse los resultados de new families para estimar el comportamiento real.
- Riesgo de alucinacion en preguntas `free`, donde la confianza es el producto de probabilidades de tokens y no una probabilidad calibrada como en los otros tipos.
- No se han publicado datos sobre sesgos del adaptador; al heredar el modelo base, puede reproducir sesgos presentes en el.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente puede tener condiciones propias que deben verificarse por separado.
- El adaptador es la release candidate 3 de la linea decoder; la version v0.1/v0.2 es un modelo encoder separado y no es intercambiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holdoutlabs/gamedecider-gemma4-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
