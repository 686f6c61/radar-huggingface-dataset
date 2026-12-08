# kalyan-ks/Ammu-1.0-OffOnTopic-Guardrail-flash

## Resumen

Ammu-1.0-OffOnTopic-Guardrail-flash es un clasificador cross-encoder de tipo guardrail desarrollado por kalyan-ks. Su funcion es determinar si una consulta de usuario esta dentro del ambito (on-topic) o fuera de el (off-topic) respecto al system prompt de un asistente. Se distribuye bajo el identificador `kalyan-ks/Ammu-1.0-OffOnTopic-Guardrail-flash`, aunque la model card interna lo denomina "nano". Con solo 16,86 millones de parametros, esta disenado para filtrar peticiones antes de que lleguen a un LLM generativo, reduciendo coste y latencia en arquitecturas de agentes y microservicios.

El modelo se construye sobre la arquitectura ModernBERT, en concreto un fine-tuning de `jhu-clsp/ettin-encoder-17m`, y se entrena con pares `(system_prompt, user_prompt)` que cubren 336 dominios especializados repartidos en 40 industrias. Segun el autor, alcanza un Macro-F1 global de 0,8731 en un conjunto de test de 4008 instancias, superando a LLMs frontera como DeepSeek V4 Flash 0731 (0,8195) y GPT-6-luna (0,7912) en esa misma tarea de clasificacion.

Su relevancia actual radica en el auge de los pipelines agenticos: un modelo de 17M que corre en CPU con latencia inferior a 2 ms permite aplicar guardrails deterministas y baratos en cada turno de conversacion, sin consumir tokens de un modelo grande. La licencia MIT facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder) |
| Parametros totales | 16.863.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (version ONNX separada); safetensors en precision original |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors; ONNX INT8 en repo alternativo |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde `jhu-clsp/ettin-encoder-17m` y ajustado como cross-encoder para clasificacion de pares texto-texto. La entrada se compone del system prompt y el prompt del usuario, y la salida es una etiqueta binaria (on-topic / off-topic) con su puntuacion de confianza. ModernBERT incorpora mejoras de eficiencia respecto a BERT clasico (rotary positional embeddings, atencion alterna local/global y capas sin sesgo), lo que explica su bajo coste computacional.

El entrenamiento utiliza el dataset `kalyan-ks/off-on-topic-guardrail`, descrito como datos balanceados de alta senal que abarcan 336 dominios especializados, 49 perfiles de dificultad, 19 formatos de interaccion, 29 personas de usuario, 8 registros linguisticos y 9 tonos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). Tampoco se especifica la longitud maxima de secuencia ni la estrategia de truncado.

## Capacidades

- Clasificacion binaria de ambito: determina si una consulta esta dentro o fuera del dominio definido por un system prompt.
- Deteccion de fugas de dominio y tareas prohibidas antes de invocar un LLM generativo.
- Funciona como cross-encoder: evalua conjuntamente system prompt y consulta, capturando dependencias contextuales entre ambos.
- Ejecucion en CPU y en GPU, con latencia declarada inferior a 2 ms y coste de tokens cero.
- Integracion con la pipeline `text-classification` de transformers.
- Compatible con Text Embeddings Inference y endpoints alojados.
- Version cuantizada INT8 en ONNX para despliegue en entornos de bajos recursos.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de frontera de dominio en asistentes conversacionales: se ejecuta en cada turno antes de llamar al LLM principal para rechazar consultas fuera de ambito, evitando gasto de tokens y respuestas no deseadas.
- Enrutado semantico en flujos agenticos: clasifica la consulta entrante y la dirige al nodo, herramienta o sistema de recuperacion adecuado, declinando con elegancia las peticiones irrelevantes.
- Optimizacion de coste y latencia en produccion: al filtrar peticiones irrelevantes antes de la generacion, reduce el consumo de presupuesto de tokens y las consultas innecesarias a bases de datos.
- Atencion al cliente automatizada: con un system prompt que define el dominio de soporte, el modelo descarta consultas de temas ajenos (por ejemplo, consejos medicos o financieros) antes de que lleguen al agente generativo.
- Asistentes de codigo especializados: en un asistente centrado en Python, detecta peticiones de otros lenguajes o de temas no programaticos y las deriva o rechaza.
- Microservicios de alto rendimiento: al ser un modelo de 17M con latencia sub-2 ms, puede desplegarse como servicio independiente que valida cada peticion en pipelines de alta concurrencia.
- Moderacion de ambito en plataformas educativas o de soporte tecnico: verifica que las preguntas de los usuarios correspondan al area cubierta por el asistente antes de procesarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el conjunto de test de 4008 instancias del benchmark Off On Topic Guardrail:

| Metrica | Valor |
|---|---|
| Macro-F1 global | 0,8731 |
| Macro-F1 (facil) | 0,9177 |
| Macro-F1 (medio) | 0,8655 |
| Macro-F1 (dificil) | 0,8639 |

Comparacion declarada por el autor con LLMs frontera en la misma tarea:

| Modelo | Macro-F1 global |
|---|---|
| Ammu-1.0-OffOnTopic-Guardrail | 0,8731 |
| DeepSeek V4 Flash 0731 | 0,8195 |
| GPT-6-luna | 0,7912 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no esta orientado a generacion.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en precision original (17M parametros); menos de 50 MB en INT8.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo esta pensado para CPU. En GPU, una RTX 4090 o A100 lo ejecutan con margen enorme, pero no aportan ventaja frente a CPU en la mayoria de despliegues.
- Cabe en cualquier GPU de consumo, e incluso en dispositivos edge y Raspberry Pi.
- Opciones de despliegue: transformers pipeline, Text Embeddings Inference (TEI), ONNX Runtime (version INT8), endpoints compatibles de Hugging Face.
- Latencia declarada inferior a 2 ms por inferencia en CPU; throughput no especificado numericamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ammu-1.0-OffOnTopic-Guardrail | 16,86M | no disponible | 0,8731 | MIT | Hugging Face |
| DeepSeek V4 Flash 0731 | no disponible | no disponible | 0,8195 | no disponible | no disponible |
| GPT-6-luna | no disponible | no disponible | 0,7912 | no disponible | no disponible |

Los dos modelos comparados son LLMs generativos de proposito general usados como referencia por el autor; no son guardrails dedicados y sus especificaciones completas no figuran en la informacion disponible. No se dispone de comparacion con otros clasificadores de guardrail de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Entrenado para clasificacion binaria de ambito; no genera texto ni razona, por lo que no sustituye al LLM principal.
- Riesgo de falsos negativos: consultas ambiguas o que mezclan temas dentro y fuera de dominio pueden clasificarse incorrectamente.
- Depende de la calidad del system prompt: un prompt mal definido degrada la precision del guardrail.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La model card interna usa el nombre "nano", distinto del identificador del repositorio "flash"; conviene verificar que se descarga el artefacto correcto.
- No se documenta la longitud maxima de contexto ni el comportamiento con prompts muy largos.
- Licencia MIT permite uso comercial, pero no se ofrecen garantias de exactitud en dominios no representados en el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalyan-ks/Ammu-1.0-OffOnTopic-Guardrail-flash
- Version cuantizada INT8 ONNX: https://huggingface.co/kalyan-ks/Ammu-1.0-OffOnTopic-Guardrail-nano-ONNX-INT8
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan-ks/off-on-topic-guardrail
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
