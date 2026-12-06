# DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf

## Resumen

Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI es una variante GGUF cuantizada y sometida a un fine-tune de dos etapas sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) disperso de 26.070.385.152 parametros totales y aproximadamente 1.500 millones de parametros activos por token (designacion A1.5B). El autor del fine-tune es DavidAU, que publica el modelo bajo licencia Apache 2.0 en Hugging Face.

El modelo original de Thinking Machines emplea una arquitectura de transformer con bucle de tres pasadas sobre 16 capas interiores (3 pass looping transformer), lo que en la practica eleva el computo efectivo a unos 5.400 millones de parametros activos. Esta variante "Warp Speed" reduce el bucle a una sola pasada, lo que segun el autor duplica la velocidad de generacion hasta 225-235 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M, a cambio de un menor rendimiento en tareas complejas.

La ficha se centra en una version "heretic" (abliterated/uncensored) afinada con cinco datasets DECKARD en la primera etapa y dos datasets de razonamiento y conocimiento en la segunda. Incorpora el sistema propietario Turbo Brilliance, que anade 27 modos de razonamiento, 27 modos de instruccion y 9 modos xhigh, ademas de constructos de IA predefinidos. El modelo esta orientado a generacion de texto, razonamiento, codigo y escritura creativa, con soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 128 expertos (8 activados por token), bucle de 1 pasada sobre 16 capas interiores en esta variante |
| Parametros totales | 26.070.385.152 |
| Parametros activos | Aproximadamente 1.500 millones (A1.5B) en esta variante; el modelo base declara unos 5.400 millones por el bucle de 3 pasadas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor menciona tres cuantizaciones subidas, incluida Q4_K_M; el resto no disponible) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 55,5 GB); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos disperso con 128 expertos y 8 activados por token. Su rasgo distintivo es un bucle de transformer de tres pasadas: 16 capas interiores se procesan tres veces mientras las capas externas se procesan una sola vez, lo que eleva el computo efectivo a unos 5.400 millones de parametros activos pese a tener 26.000 millones totales. Esta variante "Warp Speed" sustituye ese bucle por una unica pasada, lo que reduce el computo por token y dispara la velocidad, a costa de perder capacidad en tareas de razonamiento complejo.

El fine-tune se realizo en dos etapas con la herramienta Unsloth partiendo de una base "heretic" (abliterated, sin censura). La primera etapa empleo cinco datasets DECKARD; la segunda, dos datasets orientados a razonamiento y modificacion de conocimiento. El autor indica que el razonamiento resultante es mas compacto (la mitad o menos de tokens de pensamiento) y que en algunos aspectos el modelo es mas capaz que el base. No se especifican el numero de tokens de entrenamiento ni la composicion detallada de los datasets. El sistema Turbo Brilliance anade modos de razonamiento e instruccion activables mediante palabras clave en el prompt o en la API.

## Capacidades

- Generacion de texto general y conversacion multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y compactacion del razonamiento.
- 27 modos de razonamiento, 27 modos de instruccion y 9 modos xhigh activables mediante palabras clave.
- 15 constructos de IA (personajes y roles predefinidos con skillsets), 5 super constructos y 21 constructos AGI.
- Generacion de codigo y tareas de programacion (constructo Coder).
- Escritura creativa: ficcion, generacion de historias, roleplaying y todos los generos.
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (image-text-to-text).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.

## Casos de uso

- Generacion de codigo asistida: el constructo Coder y los modos de instruccion permiten usar el modelo como asistente de programacion en editores o pipelines, con la ventaja de la alta velocidad de generacion en GPU de consumo.
- Escritura creativa y ficcion: los constructos de escritura y el modo creativo estan disenados para generar relatos, dialogos y roleplaying con estilos controlados mediante palabras clave.
- Prototipado rapido de agentes: el constructo Agent y los modos de razonamiento permiten montar agentes conversacionales de proposito general en local, con throughput alto (225-235 t/s en RTX 5090 Q4_K_M).
- Atencion al cliente y chatbots: la ventana de contexto no esta documentada, por lo que su idoneidad para conversaciones largas debe validarse; para turnos cortos y medios el modelo es rapido y economico en VRAM.
- Generacion de contenido sin censura: al ser una variante abliterated, encaja en casos donde se requiere menor filtrado (ficcion adulta, guiones, contenido editorial), siempre con supervision humana.
- Experimentacion e investigacion: al ser un MoE con cuantizaciones GGUF pequenas, permite estudiar el comportamiento de MoE dispersos en hardware de consumo y comparar la variante de 1 pasada frente a la de 3 pasadas.
- Ensenanza y tutoria: el constructo Universal Teacher esta pensado para generar explicaciones y material didactico, con la salvedad de que solo cubre ingles y chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta mediciones de velocidad: 225-235 tokens por segundo en una RTX 5090 con cuantizacion Q4_K_M, frente a los 80-100 t/s del modelo base de 3 pasadas en el mismo hardware, y senala que las benchmarks del modelo base son superiores a las de un MoE disperso de tamano comparable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 26.000 millones de parametros en GGUF, una cuantizacion Q4_K_M ocupa del orden de 15-16 GB, por lo que cabe en GPUs de 16 GB o mas (valores orientativos, no confirmados por el autor).
- GPU recomendadas: RTX 5090 (medicion reportada por el autor); GPUs con 24 GB o mas (RTX 4090, A100, H100) para cuantizaciones mayores o contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q4 o inferiores.
- Despliegue: llama.cpp (se requiere version de noviembre de 2026 o posterior, build B12600+), Ollama y servidores compatibles con GGUF; el autor menciona tambien VLLM para el cambio de modos por API. MTP no esta soportado segun el autor.
- Latencia y throughput: 225-235 t/s en RTX 5090 Q4_K_M segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-A1.5B-Warp-Speed (esta ficha) | 26,07 B | ~1,5 B (1 pasada) | no disponible | Apache 2.0 | GGUF |
| Inkling-2-Mini (base, Thinking Machines) | 26,07 B | ~5,4 B (3 pasadas) | no disponible | Apache 2.0 | bfloat16 / GGUF |
| MoE disperso de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas. La comparacion principal es interna: esta variante prioriza velocidad (1 pasada) frente al base (3 pasadas), que segun el autor rinde mejor en tareas complejas.

## Limitaciones y advertencias

- Al reducir el bucle a una sola pasada, el modelo pierde capacidad en tareas complejas y algunas benchmarks seran inferiores a las del base de 3 pasadas, segun el propio autor.
- Es una variante "heretic"/abliterated: se ha eliminado parte del alineamiento y los filtros de seguridad, lo que aumenta el riesgo de contenido inapropiado o danino.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor recomienda probar cuidadosamente el modelo para cada caso de uso.
- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con conversaciones largas.
- Requiere llama.cpp muy reciente (build B12600+); MTP no esta soportado.
- Los tags y descripciones del autor (Turbo Brilliance, AGI Constructs) son afirmaciones de marketing sin validacion independiente; conviene tratarlas con escepticismo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por una variante sin censura recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Proyecto DECKARD asociado: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Perfil del autor: https://huggingface.co/DavidAU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Preguntas frecuentes del autor: https://huggingface.co/DavidAU/support
