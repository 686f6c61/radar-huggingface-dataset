# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF es un empaquetado cuantizado en formato GGUF del checkpoint Qwen3.8-27B-Heretic-FITQ2-2.5bpw, mantenido por el usuario abliter8-ai y derivado originalmente de un modelo de la familia Qwen3.8 de 27B de parametros. El repositorio se plantea como una exportacion orientada a ejecucion local en dispositivos con soporte llama.cpp (el nombre SNAP sugiere enfasis en plataformas Snapdragon), con los pesos partidos en ocho ficheros GGUF que deben mantenerse juntos.

El modelo base contiene 27.320.697.856 parametros totales segun los metadatos del Hub, con una asignacion nominal de 2,5 bits por peso (2.5bpw) heredada del checkpoint padre y una ocupacion en disco de 29,0 GB. La derivacion "Heretic" y el prefijo "abliter8" apuntan a un ajuste de tipo abliteration, es decir, una intervencion sobre las direcciones de rechazo que reduce la censura del modelo; el paquete SNAP-GGUF no introduce nuevos pesos entrenados, sino una nueva codificacion de los pesos existentes.

Su relevancia es practica: permite desplegar un modelo de 27B en memoria reducida con kernels GGUF, aunque la model card advierte explicitamente de que la recodificacion puede alterar la calidad, de que las metricas de perplexity y KL del checkpoint padre no son transferibles y de que el rendimiento y el margen de memoria en Snapdragon no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2,5 bits por peso nominales (herencia del checkpoint padre); el paquete contiene 360 tensores F32 y 410 tensores Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (8 shards; fichero inicial `...-00001-of-00008.gguf`) |
| Tamano nativo de pesos | 27,052 GiB |
| Tamano del repositorio | 29,0 GB |
| Verificacion de integridad | SHA256SUMS incluido (`sha256sum -c SHA256SUMS`) |
| Modelo base | abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw |
| Etiquetas del Hub | gguf, quantized, snap-gguf, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

No hay informacion en la documentacion disponible sobre la arquitectura interna del checkpoint padre mas alla de su pertenencia a la familia Qwen3.8 y su tamano de 27,3B parametros. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

Lo que si se puede reconstruir es la cadena de transformaciones: un modelo Qwen3.8 de 27B es ajustado por el autor del checkpoint base mediante una intervencion de abliteration (denominada "Heretic"), cuantizado posteriormente a una asignacion de 2,5 bits por peso y finalmente reempaquetado en este SNAP-GGUF. El paquete contiene 360 tensores en F32 (los que por tamano o sensibilidad no se cuantizan, tipicamente normas y sesgos) y 410 tensores en Q8_0. La model card insiste en que este reempaquetado "puede cambiar la calidad" y que las puntuaciones de perplexity y divergencia KL del checkpoint padre aplican solo a ese fichero, no a esta exportacion.

La unica prueba de funcionamiento publicada por el autor es un chequeo de generacion greedy en x86-64 con el cargador de CPU: todos los shards se leen y la suma 37 + 25 devuelve 62. No se publican mediciones en Snapdragon.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el chequeo 37 + 25 en modo greedy indican uso de dialogo y razonamiento aritmetico sencillo.
- Compatibilidad con llama.cpp: requiere una compilacion con soporte `qwen35`.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` del Hub, es decir, puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Efecto de la abliteration: se espera menor tendencia al rechazo en el ajuste del modelo base, si bien el alcance exacto de este comportamiento no esta documentado en la ficha.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Multilingue: no disponible; no se enumeran idiomas.
- Capacidades especiales (modo think, vision, audio): no disponibles. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Inferencia local en portatil o estacion de trabajo x86: el paquete ocupa 27,052 GiB de pesos y puede cargarse con llama.cpp desde CPU; es la ruta de despliegue verificada por el autor y sirve para prototipar sobre una maquina sin GPU dedicada ample VRAM.
- Pruebas de prototipado en Android/Snapdragon: el sufijo SNAP y el empaquetado en ocho shards indican un objetivo de ejecucion en plataformas mobiles con llama.cpp; el autor no ha medido rendimiento, por lo que el caso es de evaluacion, no de produccion.
- Experimentos de desinhibicion controlada: al derivar de un checkpoint abliterado, resulta util para investigacion sobre el fenomeno de rechazo y sobre su efecto en tareas abiertas, comparando respuestas frente al modelo original no intervenido.
- Servicio de chat autogestionado en endpoints: la etiqueta `endpoints_compatible` permite levantarlo como endpoint conversacional, aunque la ausencia de licencia especificada obliga a resolver esa cuestion antes de exponerlo.
- Evaluacion de calidad de cuantizacion a 2,5 bpw: el fichero sirve como sujeto de laboratorio para medir la degradacion hacia arriba frente al checkpoint padre (perplexity, divergencia KL), ya que el autor advierte que las metricas no son heredadas.
- Integracion basica de aritmetica y tareas cortas: el chequeo de suma 37 + 25 confirma capacidad de calculo trivial en generacion greedy; utilizarlo en pipelines de validacion unitaria o smoke tests de despliegue.
- Descarga y revision de artefactos en entornos con integridad exigida: SHA256SUMS permitido hace que el paquete encaje en pipelines de MLOps que verifican checksums antes de servir un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es el chequeo de generacion greedy en x86-64 (37 + 25 = 62) y la afirmacion de que el paquete contiene 360 tensores F32 y 410 Q8_0. No hay MMLU, HumanEval, GSM8K ni metricas de perplexity/KL propias de esta exportacion; las del checkpoint padre, segun la propia model card, no son aplicables.

## Requisitos de hardware

- VRAM/ memoria de pesos: 27,052 GiB en pesos nativos; cualquier ejecucion necesita memoria adicional para buffers de runtime y KV cache. La model card no cuantifica el overhead.
- GPU: no se especifican modelos recomendados. Con ~27 GiB de pesos en Q8_0/F32, una tarjeta de 24 GB no los aloja completos sin salida a memoria del sistema; serian necesarias GPUs de 32 GB o superiores (por ejemplo A100 40 GB, H100) o repartir con offload. No hay dato publicado que lo confirme.
- GPU de consumo: no cabe en RTX 4090 (24 GB) por el tamano de los pesos; quedaria lejos de una RTX 3060/4060. Solo seria viable con strong offload a RAM o usando un paquete cuantizado mas agresivamente.
- Ruta verificada: CPU en x86-64 mediante llama.cpp con soporte `qwen35`, cargando los ocho shards conjuntamente.
- Snapdragon: el nombre lo sugiere como objetivo, pero el autor declara explicitamente que "Snapdragon speed and memory headroom remain unmeasured".
- Opciones de despliegue: llama.cpp (requerido, build con soporte qwen35), carga por CPU documentada y compatibilidad con endpoints del Hub. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad/`tags` | Rendimiento documentado |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF (este) | 27,32 B | No disponible | GGUF (8 shards, 360 F32 + 410 Q8_0) | No disponible | Hub, `quantized`, `snap-gguf`, `endpoints_compatible` | No disponible (solo smoke test 37+25=62) |
| Qwen3.8-27B-Heretic-FITQ2-2.5bpw (padre) | 27,32 B | No disponible | No disponible | No disponible | Hub | Perplexity y KL del checkpoint padre, no transferibles a esta exportacion |
| Otros modelos de ~27B de la familia Qwen3.8 cuantizados a GGUF | No disponible | No disponible | GGUF | No disponible | Hub | No disponible |

No hay en la informacion disponible datos de benchmarks ni especificaciones de terceros que permitan una comparativa numerica fiable frente a alternativas concretas.

## Limitaciones y advertencias

- Licencia no especificada: no se indica licencia en los metadatos ni en la model card; no se puede asumir uso comercial permitido hasta aclararlo con el autor o con la licencia del checkpoint ancestral.
- Riesgo de degradacion por cuantizacion: la subtraction 2.5bpw (2,5 bits por peso) con reempaquetado GGUF es agresiva; el autor advierte que la codificacion nativa "can change quality" y que las metricas del checkpoint padre no son aplicables.
- Sesgos derivados de la abliteration: la intervencion "Heretic" reduce el rechazo del modelo por diseno; puede producir respuestas afirmativas en solicitudes que un modelo alineado rechazaria, con implicaciones de contenido y contexto de uso.
- Riesgo de alucinacion: no se han publicado estudios de fidelidad o tasa de alucinacion para esta exportacion.
- Contexto e idiomas: no se especifican longitud de contexto ni idiomas, por lo que no debe asumirse rendimiento multilingue ni ventanas largas.
- Fallo de carga: exige una compilacion de llama.cpp con soporte `qwen35`; versiones sin ese soporte no abriran el modelo. Es obligatorio mantener los ocho shards en el mismo directorio.
- Sin mediciones en el objetivo declarado: no hay datos de velocidad ni de headroom de memoria en Snapdragon, y la unica prueba es x86-64 CPU.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de consulta; el artefacto es reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF
- Checkpoint padre: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Fichero de entrada GGUF: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF/blob/main/Qwen3.8-27B-Heretic-FITQ2-2.5bpw-SNAP-GGUF-00001-of-00008.gguf
- No se han encontrado papers, blogs, demostraciones ni repositorios adicionales en la informacion disponible.
