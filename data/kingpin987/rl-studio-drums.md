# kingpin987/rl-studio-drums

## Resumen

rl-studio-drums es un modelo de generacion de texto ajustado para programar patrones de bateria de un compas en formato JSON. Lo desarrolla el usuario kingpin987 y se publica como adaptador LoRA sobre Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de Qwen. Su proposito es concreto: traducir peticiones en lenguaje natural como "a lofi beat", "busier hats" o "drop the snare" a una rejilla de 16 pasos por cada una de seis lineas de percusion (kick, rim, snare, clap, hat y openhat). Esta pensado para integrarse en rl-studio, un pequeno estudio musical controlado por modelos de IA.

El modelo conoce diez estilos: house, lofi, trap, drum and bass, reggaeton, UK garage, drill, jazz, reggae y party. Responde siempre con un unico objeto JSON con acciones de tipo `write_drums`, lo que facilita su uso programatico como generador de bucles y editor iterativo de patrones existentes. Se distribuye en dos formatos: un GGUF de unos 0,4 GB con el entrenamiento ya fusionado, para llama.cpp en cualquier equipo, y un adaptador MLX separado para macOS. La licencia es Apache 2.0 y el modelo es solo de ingles.

Su relevancia es de nicho: es un ejemplo de parametrizacion estructurada con un modelo muy pequeno y de como un LoRA de bajo coste puede especializar un LLM de 0,6B en una tarea de dominio acotada y verificable mediante reglas, sin necesidad de un modelo grande ni de una GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B) con adaptador LoRA |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (GGUF); modelo base de 4 bits en la variante MLX |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (entrenamiento fusionado) y adaptador LoRA para MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros, y se especializa mediante un LoRA entrenado por aprendizaje supervisado. Segun la model card, las lecciones de entrenamiento se generaron por codigo: peticiones redactadas de muchas formas distintas, acompanadas de bucles que siguen las reglas de cada estilo, ademas de algunas peticiones reales. No se menciona el uso de RLHF ni de DPO, ni tampoco el numero de tokens de entrenamiento o la composicion detallada del dataset.

La innovacion practica no esta en la arquitectura, sino en el formato de salida: el modelo emite un objeto JSON con una rejilla de 16 pasos codificada como cuatro grupos de cuatro caracteres separados por `|`, donde `x` es golpe, `X` acento, `o` fantasma y `.` silencio. La primera posicion de cada grupo cae en el tiempo del compas. El entrenamiento incluye tambien la edicion incremental de bucles existentes: dado un patron actual y una orden, el modelo reescribe el bucle completo cambiando solo lo solicitado. La model card recomienda usar el system prompt exacto que proporciona, muestrear con temperatura 0,8 y anadir ` /no_think` al final del mensaje del usuario.

## Capacidades

- Generacion de patrones de bateria de un compas en JSON para seis lineas: kick, rim, snare, clap, hat y openhat.
- Diez estilos reconocidos: house, lofi, trap, drum and bass, reggaeton, UK garage, drill, jazz, reggae y party.
- Edicion de bucles existentes: interpreta un patron actual en la conversacion y aplica modificaciones parciales reescribiendo el bucle completo.
- Respuesta estructurada estricta: un unico objeto JSON con acciones `write_drums` y campo `done`.
- Soporte de etiquetas think de Qwen3 desactivadas mediante ` /no_think` en la peticion.
- Generacion de multiples candidatos: la documentacion recomienda pedir entre dos y cuatro respuestas y quedarse con la que mejor encaje.

## Casos de uso

- Composicion asistida en un DAW o secuenciador web: el modelo recibe la peticion del usuario y devuelve un patron JSON que la aplicacion parsea directamente y vuelca en la rejilla de 16 pasos de cada pista. Su salida estricta evita tener que parsear texto libre.
- Edicion conversacional de bucles: con el bucle actual en el contexto y una orden como "add a clap", el modelo reescribe el patron completo cambiando solo la linea solicitada, lo que permite iterar sobre una pista sin reconstruirla.
- Generacion de variantes por muestreo: al ser un modelo de 0,6B y ejecutarse en CPU con el GGUF de 0,4 GB, es viable pedir varias respuestas (dos a cuatro) y seleccionar la que mejor cumpla la peticion, que es el flujo que recomienda la model card.
- Prototipado rapido de ideas rítmicas: un musico o desarrollador puede pedir "a trap beat" o "a drill beat" y obtener en segundos un patron base de partida para un proyecto.
- Agente musical en rl-studio: el modelo actua como controlador de una pista de bateria mediante acciones JSON, integrándose en un bucle de agente en el que cada accion modifica el estado del estudio.
- Test de regresion y evaluacion de pipelines estructurados: por su tamano reducido y su salida JSON verificable por reglas, sirve como banco de pruebas para validar parseadores, prompts y flujos de tool calling en un entorno controlado.
- Educacion y demostracion de RRHH/pattern recognition en IA musical: permite mostrar en un entorno local como un LLM pequeno puede codificar convenciones rítmicas de diez generos en una representacion compacta.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre 200 peticiones escritas por otros dos modelos de IA sin ver el codigo, con verificacion automatica basada en reglas:

| Configuracion | Aciertos | Tasa |
|---|---|---|
| GGUF (q4_0), mejor de 2 respuestas | 182 de 200 | 91,0 % |
| Adaptador MLX en Mac, mejor de 4 respuestas | 189 de 200 | 94,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La propia model card advierte de que ambas filas provienen de ejecuciones separadas con comprobaciones ligeramente distintas y deben compararse con cautela, y que cuatro peticiones que mencionaban un tempo se puntuaron sin el tempo. El caso mas debil es el cambio de un estilo a otro: 21 de 28 aciertos en la ejecucion con GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_0 ocupa unos 0,4 GB en disco y puede ejecutarse integramente en CPU con llama.cpp; con GPU la huella es inferior a 1 GB.
- GPU recomendadas: no requiere GPU dedicada. Cualquier GPU consumer con unos pocos GB libres puede ejecutarlo; en Mac, la variante MLX funciona en Apple Silicon sobre `mlx-community/Qwen3-0.6B-4bit`.
- Cabe en cualquier GPU consumer, y tambien en CPU sin aceleracion.
- Opciones de despliegue: llama.cpp con el archivo `rl-studio-drums-q4_0.gguf`; MLX en macOS con el adaptador `mlx-adapter/`; tambien puede servirse con otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. A modo de referencia estructural, el unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3-0.6B, del que este modelo es un LoRA especializado:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| rl-studio-drums | 0,6B (LoRA sobre Qwen3-0.6B) | no disponible | Apache 2.0 | Generacion de patrones de bateria en JSON |
| Qwen3-0.6B (base) | 0,6B | no disponible | Apache 2.0 | LLM conversacional general en ingles |

## Limitaciones y advertencias

- "Acierto" en la evaluacion significa que el bucle sigue las convenciones del estilo y la peticion; no implica que suene bien musicalmente.
- Solo genera un compas, con seis lineas de bateria fijas, y solo en ingles.
- Los estilos que no conoce reciben un patron generico sin aviso al usuario.
- No es un modelo conversacional: si se usa fuera del formato JSON y del system prompt prescritios, la calidad cae.
- El cambio de un estilo a otro es su punto mas debil (21 de 28 en la ejecucion con GGUF).
- Requiere un system prompt exacto y temperatura 0,8; desviarse de esa configuracion puede degradar la salida.
- El entrenamiento es puramente supervisado con datos generados por codigo, por lo que puede reproducir sesgos de las reglas codificadas en esos datos.
- Riesgo de alucinacion en estilos poco representados o peticiones ambiguas: puede emitir patrones que cumplen la sintaxis pero no la intencion.
- Licencia Apache 2.0 con enlace a la licencia de Qwen3-0.6B; conviene revisar las condiciones del modelo base antes de uso comercial.
- El modelo se publica con 0 descargas y 0 me gusta en el momento de la ficha; no hay comunidad ni soporte asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingpin987/rl-studio-drums
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
