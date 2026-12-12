# holdoutlabs/gamedecider

## Resumen

GameDecider v0.1 es un modelo de decisión compacto orientado a videojuegos, desarrollado por holdoutlabs. No genera texto: recibe una escena (cualquier texto o JSON que describa quién está presente, qué se ha dicho o qué ha hecho el jugador), una o varias preguntas y un conjunto de opciones por pregunta, y devuelve en un único forward pass una probabilidad calibrada para cada opción. Cuando la confianza no alcanza el umbral configurado, el modelo se abstiene, permitiendo que el juego recurra a sus propias reglas o a un LLM.

El modelo se construye sobre el encoder Ettin 400M (MIT), un transformer tipo ModernBERT, afinado mediante LoRA y fusionado como un "weight soup" uniforme de dos semillas. Se distribuye en formato ONNX (fp16 por defecto, 792,5 MB; fp32 de 1,58 GB) junto con 42 adaptadores LoRA compilados y un runtime Python (`gamedecider` 0.1.0) que expone un servidor HTTP local con endpoints `/judge` y `/health`.

Su relevancia radica en el enfoque: sustituye la generación de texto por clasificación calibrada con abstención explícita, lo que reduce latencia y alucinaciones en decisiones de NPC (intención del jugador, destinatario de una frase, aceptación de una misión, estado emocional de un personaje). Está pensado exclusivamente para inglés y su licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin 400M) con cabezas de clasificación por opción |
| Parametros totales | 400M (modelo base); tamaño del repo 3,6 GB incluyendo adaptadores y pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens para el estado (límite de estado) |
| Tipos de cuantizacion | fp16 (por defecto, 792,5 MB) y fp32 (1,58 GB); no se documentan otras |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 (modelo base Ettin 400M: MIT) |
| Formato de pesos | ONNX (`model.onnx`, `model_fp32.onnx`), tokenizer.json, calibration.json, thresholds.json |

## Arquitectura y entrenamiento

El modelo parte de Ettin encoder 400M (revisión `7662476d`), un encoder ModernBERT de 400 millones de parámetros. Sobre él se aplica un ajuste fino con LoRA y se fusionan dos semillas afinadas mediante un "weight soup" uniforme (identificador `rel5_ettin400_mixI_B_safe3_soup_enc`). La entrada se construye en un formato empaquetado denominado "layout C": el estado seguido de cada pregunta con sus opciones, en una sola secuencia con máscaras de segmento. La salida son logits por opción que se dividen por una temperatura de calibración específica por tipo de pregunta y rango de número de opciones, se pasan por softmax y se aceptan solo si la probabilidad superior supera el umbral del perfil.

El entrenamiento y la calibración emplean una mezcla de datasets públicos heterogéneos: AmazonScience/massive, Paul/hatecheck, PolyAI/banking77, kchawla123/casino, google-research-datasets/go_emotions, deepset/prompt-injections, google/civil_comments, sonos-nlu-benchmark/snips_built_in_intents, lara-martin/FIREBALL, google-research-datasets/circa, jkkummerfeld/irc_disentangle y allenai/atomic. Las temperaturas se reajustan sobre el split de desarrollo. La innovación principal es el mecanismo de abstención calibrada por tipo de pregunta y rango de opciones, junto con la media sobre órdenes de opciones (option-order averaging) en la configuración de producción, que reduce la sensibilidad al orden en que se presentan las alternativas.

## Capacidades

- Clasificación de decisión con probabilidades calibradas por opción en un único forward pass, sin generación de texto.
- Tres tipos de pregunta: `choice` (2-32 opciones), `score` (2-10 opciones ordenadas) y `noul` (sí/no).
- Abstención explícita cuando la confianza cae por debajo del umbral del perfil (default o strict).
- Procesamiento de escenas en texto libre o JSON con hasta 3.072 tokens de estado.
- 42 adaptadores LoRA compilados: 39 de "cookbook", 2 estilo SkyrimNet (`skyrimnet/memory_match`, `skyrimnet/npc_mood`) y 1 de reacción de personaje (`motion/reaction`).
- Guarda de seguridad de menores activada por defecto en el runtime.
- Servidor HTTP local (`POST /judge`, `GET /health`) y API Python `Decider(...).decide(rows)`.
- No realiza conexiones de red desde el runtime.
- No soporta tool calling, agentes multi-paso ni otras modalidades (visión, audio); es exclusivamente clasificación de texto en inglés.

## Casos de uso

- Decisión de intención del jugador en diálogos de NPC: el modelo clasifica si el jugador quiere comerciar, robar o charlar a partir del estado de la escena, con opciones de 3-5 valores y abstención por defecto en .470, adecuado para reacciones de sabor.
- Detección de amenazas en tiempo real: pregunta `noul` ("¿el jugador está amenazando a Bolt?") con umbral .730, útil para disparar animaciones defensivas o alertas de guardias sin generar texto.
- Resolución de destinatario de una frase: identificar a cuál de los personajes presentes se dirige una línea, con opciones `choice` de 6-10 y umbral .431.
- Validación de aceptación de misiones: clasificar si el jugador ha aceptado una quest a partir del texto del diálogo, integrándolo en la máquina de estados del juego.
- Modificación del estado emocional de NPC: adaptador `skyrimnet/npc_mood` para clasificar pleased/wary/angry/afraid y ajustar el comportamiento posterior.
- Moderación de chat entre jugadores: perfil strict (umbral .713 en choice 3-5) para reducir falsos positivos en contenido visible a otros jugadores, con abstención cuando la señal es ambigua.
- Emparejamiento de recuerdos de NPC: adaptador `skyrimnet/memory_match` para decidir qué recuerdo previo es relevante ante una nueva interacción.
- Reacción de personaje: adaptador `motion/reaction` para seleccionar una animación o respuesta entre opciones predefinidas.
- Filtro previo a un LLM: usar la abstención para decidir cuándo derivar la decisión a un modelo generativo, ahorrando coste y latencia en el 97,4 % de casos cubiertos en dev.

## Benchmarks y rendimiento

Todos los conjuntos de evaluación son privados y no se publican; ninguno es un benchmark público. Las cifras corresponden al modelo puntuado en crudo (sin guarda).

| Eval | n | Accuracy | vs a3 (puntos, IC 95 %) | Qué mide |
|---|---|---|---|---|
| heldout_v3, option-order averaging (configuración enviada) | 2.993 preguntas | no disponible en el extracto | no disponible en el extracto | Evaluación interna retenida |

Cobertura por perfil de umbrales:

| Perfil | choice 3-5 | choice 6-10 | noul | score 3-5 | Cobertura |
|---|---|---|---|---|---|
| default | .470 | .431 | .730 | .511 | dev .974, cookbook .973, heldout_v3 .662 |
| strict | .713 | .537 | .783 | .511 | cookbook .824 |

`choice` con 2 opciones y con 11 o más nunca se abstiene. No se han publicado resultados de benchmarks públicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en fp16 y 3-4 GB en fp32, dado el tamaño de 400M parámetros y los ficheros de 792,5 MB y 1,58 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también A100 o H100 para despliegues de alta concurrencia, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: runtime `gamedecider` 0.1.0 (servidor local o CLI `judge`), ONNX Runtime directamente, o integración vía la API Python `Decider`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDecider v0.1 | 400M | 3.072 tokens de estado | Clasificación calibrada con abstención | Apache-2.0 | Hugging Face (ONNX + runtime) |
| Ettin encoder 400M | 400M | no disponible | Encoder ModernBERT base | MIT | Hugging Face |
| LLM generativo para NPC (p. ej. modelos de 7-8B) | 7-8B | 8K-128K típicamente | Generación de texto y razonamiento | variable | Hugging Face |

La comparación directa con LLMs generativos no es equivalente: GameDecider no produce texto y está especializado en decisiones acotadas con opciones predefinidas. Frente a su modelo base, añade calibración, abstención y adaptadores específicos de juego. No se dispone de datos de benchmarks públicos para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en juegos localizados.
- Ventana de estado de 3.072 tokens: escenas muy largas deben resumirse o truncarse.
- Riesgo de alucinación bajo en la práctica al no generar texto, pero las probabilidades calibradas pueden ser erróneas en dominios alejados de los datos de entrenamiento.
- La abstención no cubre `choice` con 2 opciones ni con 11 o más, lo que puede forzar respuestas con baja confianza en esos rangos.
- La cobertura en heldout_v3 es del .662 con el perfil default, muy inferior a la de dev (.974) y cookbook (.973), lo que sugiere degradación en escenarios fuera de distribución.
- Los usuarios de ONNX en crudo no obtienen la guarda de seguridad ni el option-order averaging; deben implementarlos por su cuenta.
- Sesgos conocidos: no documentados explícitamente; los datasets de entrenamiento incluyen hatecheck, civil_comments y circa, por lo que puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Ettin es MIT y conviene verificar la compatibilidad de los adaptadores y datasets empleados.
- Los conjuntos de evaluación son privados y no verificables de forma independiente; las cifras no son comparables con benchmarks públicos.
- El runtime no realiza conexiones de red, lo que facilita el despliegue local pero limita integraciones que requieran telemetría o servicios remotos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holdoutlabs/gamedecider
- Modelo base Ettin encoder 400M: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Paul/hatecheck: https://huggingface.co/datasets/Paul/hatecheck
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset kchawla123/casino: https://huggingface.co/datasets/kchawla123/casino
- Dataset google-research-datasets/go_emotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset sonos-nlu-benchmark/snips_built_in_intents: https://huggingface.co/datasets/sonos-nlu-benchmark/snips_built_in_intents
- Dataset lara-martin/FIREBALL: https://huggingface.co/datasets/lara-martin/FIREBALL
- Dataset google-research-datasets/circa: https://huggingface.co/datasets/google-research-datasets/circa
- Dataset jkkummerfeld/irc_disentangle: https://huggingface.co/datasets/jkkummerfeld/irc_disentangle
- Dataset allenai/atomic: https://huggingface.co/datasets/allenai/atomic
