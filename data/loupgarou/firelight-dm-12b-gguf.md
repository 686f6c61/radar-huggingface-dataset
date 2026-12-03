# LoupGarou/Firelight-DM-12B-GGUF

## Resumen

Firelight DM 12B es un ajuste fino (fine-tune) del modelo Google Gemma 4 12B, desarrollado por LoupGarou para actuar como dungeon master local en NeverEndingQuest, un juego de aventuras de estilo tabletop con un director de juego gestionado por IA. El modelo no pretende ser un asistente generalista: su primer lanzamiento esta afinado especificamente para la creacion de personajes dentro del juego, y se distribuye unicamente en cuantizacion Q6_K (9,8 GB) para caber completo en tarjetas graficas de 12 GB.

La propuesta tecnica interesante es la combinacion del modelo con Firelight Engine, un motor de reglas compilado que aplica las normas de SRD 5.2.1 (tiradas de dados, puntos de golpe, inventario, condiciones, espacios de conjuro y reloj del juego). El modelo narra; el motor decide que es verdad. Cuando el modelo infringe una regla, el motor rechaza la respuesta y el modelo reintenta, de modo que los errores no llegan a la hoja de personaje. Esto permite que un modelo local de 12B resulte util en una tarea donde la precision factual es critica.

El modelo parte de `google/gemma-4-12B-it-qat-q4_0-unquantized`, con 11.907.350.576 parametros reales (segun safetensors), licencia Apache 2.0 declarada en el repositorio y pesos en formato GGUF. El repositorio ocupa 19,6 GB y acumula 143 descargas en el momento de la consulta. Se trata de un lanzamiento temprano, orientado a un caso de uso muy concreto y con metricas de evaluacion propias del autor, no de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles especificos no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 73.728 tokens en tarjeta de 12 GB (segun el autor); creacion de personajes uso unos 25.000 |
| Tipos de cuantizacion | Solo Q6_K publicada (9,8 GB); el autor documento Q5_K_M, Q4_K_M y Q4_0 pero no las publica |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Gemma 4 12B en su variante instruct con cuantizacion consciente (QAT, q4_0 unquantized como base). La model card no detalla la arquitectura interna mas alla de indicar el modelo base, ni especifica el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica propia: el valor diferencial esta en el ajuste de comportamiento y en la integracion con el motor de reglas.

El entrenamiento se oriento a corregir fallos observados en el modelo base durante la creacion de personajes: respuestas rechazadas por el motor de reglas, perdida o modificacion de elecciones previas del jugador, repeticion de preguntas o valores erroneos, nombrado no solicitado del personaje y respuestas que se extendian hasta llenar el contexto. El autor reporta que el ajuste reduce el error frente a respuestas de referencia (de 0,905 a 0,375), aumenta la coincidencia de siguiente token con la respuesta correcta (de 82,0 % a 89,1 %) y baja las peticiones necesarias por personaje (de 37-64 a 13-37) y los rechazos del motor (de 8-21 a 0-11). Estas metricas son propias del autor, medidas en 512 puntos de respuestas de creacion de personajes, y no equivalen a benchmarks academicos.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas no documentados formalmente; la model card esta en ingles).
- Creacion de personajes de juego de rol de mesa: eleccion de raza, clase, atributos, equipo e historial, respetando las reglas de SRD 5.2.1.
- Narracion de aventuras y respuestas a acciones del jugador dentro de un bucle de juego con motor de reglas externo.
- Mantenimiento de estado de partida: el modelo se apoya en el motor para recordar equipo, oro, condiciones y eventos previos.
- Capacidad de reintento ante rechazo: cuando el motor invalida una respuesta, el modelo reformula.
- Modo de razonamiento desactivable: la model card indica que el juego lo desactiva y que, fuera del juego, debe enviarse `reasoning_effort: "none"` para evitar que el modelo "piense" antes de responder.
- No se documentan capacidades de tool calling generico, vision, audio ni agentes multi-paso fuera del bucle especifico del juego.

## Casos de uso

- Creacion de personajes en NeverEndingQuest: el modelo guia al jugador por las opciones validas segun SRD 5.2.1, registra sus elecciones y las conserva entre turnos. Es el caso para el que fue afinado y el unico cubierto por la version actual.
- Partidas locales sin conexion: al ejecutarse en LM Studio sobre una GPU de 12 GB, permite jugar sin depender de APIs externas ni de enviar datos a la nube.
- Prototipado de motores de reglas conversacionales: util para desarrolladores que quieran probar el bucle modelo-motor (rechazo y reintento) con un modelo ya ajustado a ese formato.
- Evaluacion de fine-tunes pequenos en tareas de fidelidad factual: sirve como caso de estudio de como un modelo de 12B puede compensar sus limitaciones con un verificador externo.
- Generacion de narrativa de mesa asistida: el modelo puede redactar descripciones de escenas y respuestas de PNJ dentro de los limites que el motor considera validos.
- Docencia y divulgacion sobre IA local para juegos: el par modelo + motor ilustra la separacion entre generacion de lenguaje y logica de dominio, un patron reutilizable en otros dominios con reglas estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona metricas propias de evaluacion en el dominio del juego:

| Metrica | Gemma 4 12B stock (Q4_0) | Firelight DM 12B (Q6_K) |
|---|---|---|
| Error frente a respuestas de referencia (menor es mejor) | 0,905 | 0,375 |
| Coincidencia de siguiente token con la referencia | 82,0 % | 89,1 % |
| Peticiones por personaje | 37 a 64 | 13 a 37 |
| Respuestas rechazadas por el motor por personaje | 8 a 21 | 0 a 11 |
| Personajes completados y guardados correctamente | No disponible | 6 de 6 |

Comparativa de cuantizaciones frente al modelo afinado en precision completa (48 puntos dentro de respuestas reales):

| Tamano | Archivo | Coincidencia de siguiente token | Deriva media (menor es mejor) |
|---|---|---|---|
| Precision completa | 23,8 GB | 47 de 48 | 0,02 |
| Q6_K (publicada) | 9,8 GB | 45 de 48 | 0,06 |
| Q5_K_M | 8,5 GB | 46 de 48 | 0,10 |
| Q4_K_M | 7,4 GB | 44 de 48 | 0,17 |
| Q4_0 | 7,0 GB | 37 de 48 | 0,62 |

## Requisitos de hardware

- VRAM estimada: 11,4 GB con contexto de 49.152 tokens; 11,7 GB con 65.536; 11,8 GB de pico con 73.728 tokens (medido en RTX 4080 Laptop de 12 GB, con unos 0,5 GB ocupados por otros programas).
- GPU recomendadas: RTX 4080 Laptop (medida por el autor); cualquier GPU consumer con 12 GB o mas deberia alojar el modelo completo en Q6_K. Para contextos superiores a 73.728 tokens el modelo se derrama fuera de la tarjeta y la velocidad cae.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas (RTX 4080, 4070 Ti, 3090, 4090, etc.) con una sola ranura de prediccion.
- Opciones de despliegue: LM Studio (configuracion documentada por el autor); al ser GGUF, es compatible con llama.cpp y previsiblemente con otros runners GGUF, aunque solo LM Studio esta verificado.
- Ajustes obligatorios en LM Studio: Max Concurrent Predictions = 1 (el valor por defecto, 4, reserva memoria por ranura e impide que el modelo quepa en 12 GB); GPU Offload al maximo; razonamiento desactivado; KV cache en precision completa (no cuantizar).
- Latencia y throughput medidos (RTX 4080 Laptop, 12 GB, una ranura, todas las capas en GPU, peticion de 20.000 tokens): primeras palabras en 12 s, lectura a 1.640 tok/s y escritura a 33,3 tok/s con contexto de 73.728. Con 81.920 tokens (derrame) las primeras palabras suben a 17 s y la lectura baja a 1.195 tok/s.
- Decodificacion especulativa: no probada con este modelo segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firelight DM 12B (Q6_K) | 11,9B | Hasta 73.728 en 12 GB | Dungeon master para NeverEndingQuest | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 12B (base) | 12B | No disponible | Modelo generalista instruct | Licencia Gemma 4 | Multiples formatos |
| Modelos de rol generalistas (p. ej. fine-tunes de 7B-13B) | 7B-13B | Variable | Roleplay generico | Variable | GGUF en Hugging Face |

La comparacion con alternativas de rol generico no puede cuantificarse porque no hay benchmarks comunes publicados. La diferencia clave de Firelight DM frente a un fine-tune de roleplay convencional es su integracion con un motor de reglas que valida las respuestas, lo que traslada la fidelidad de las reglas al motor y no al modelo.

## Limitaciones y advertencias

- Version temprana limitada a la creacion de personajes: el propio autor indica que cubre una sola tarea y que versiones posteriores ampliaran el alcance del juego.
- Metricas de evaluacion propias del autor, no benchmarks independientes; las filas de peticiones y rechazos comparan personajes distintos y deben leerse como orientativas.
- Solo se publica Q6_K; las cuantizaciones de 4 bits pierden parte del ajuste (Q4_0 pierde la mayor parte), por lo que no se recomienda sustituirla sin evaluar.
- Requiere configuracion especifica en LM Studio: con Max Concurrent Predictions en 4 el modelo no cabe en 12 GB; el KV cache cuantizado no esta soportado segun las instrucciones.
- El modo de razonamiento debe desactivarse explicitamente fuera del juego (`reasoning_effort: "none"`); de lo contrario el modelo genera un razonamiento previo no deseado.
- Riesgo de alucinacion en reglas y estado de partida mitigado solo si se usa junto al Firelight Engine; sin el motor, el modelo puede producir respuestas incorrectas.
- Idiomas soportados no documentados; la model card esta en ingles y no se confirma el rendimiento en castellano.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 declarada, pero con enlace a la licencia de Gemma 4 de Google; conviene verificar los terminos de uso comercial de la licencia base antes de desplegarlo en produccion.
- Decodificacion especulativa no probada; el rendimiento en hardware distinto al RTX 4080 Laptop no esta medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoupGarou/Firelight-DM-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Juego NeverEndingQuest: https://github.com/MoonlightByte/NeverEndingQuest
- Ultima release del juego: https://github.com/MoonlightByte/NeverEndingQuest/releases/latest
- Firelight Engine: https://github.com/MoonlightByte/firelight
- Protocolo del motor: https://github.com/MoonlightByte/firelight/blob/main/docs/PROTOCOL.md
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
