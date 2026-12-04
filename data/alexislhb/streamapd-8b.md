# Alexislhb/StreamAPD-8B

## Resumen

StreamAPD-8B es un modelo de video-lenguaje para interaccion en streaming, desarrollado por Alexislhb y publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante ajuste fino del modelo multimodal Qwen3-VL-8B-Instruct aplicando el metodo StreamAPD (Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation), un proceso de autodestilacion que convierte un modelo de video offline en un modelo capaz de operar sobre flujos de video en tiempo real sin necesidad de anotaciones de un profesor externo mas potente.

El modelo resuelve un problema concreto: los modelos de video tradicionales asumen que el video completo esta disponible antes de responder, mientras que en aplicaciones reales (asistentes en directo, vigilancia, retransmisiones) el modelo debe decidir por si mismo cuando intervenir. StreamAPD-8B amplia el vocabulario del modelo base con dos tokens especiales de decision que le permiten decidir de forma conjunta cuando hablar y que responder en una unica pasada autoregresiva, sin modificar la arquitectura ni anadir modulos de memoria externos.

Con 8.767.123.696 parametros (aproximadamente 8.770 millones), un repositorio de 17,5 GB en safetensors y una ventana de contexto que el autor documenta hasta 65.536 tokens en su configuracion de despliegue con vLLM, el modelo es relevante porque demuestra que es posible obtener mejoras sustanciales en tareas de interaccion proactiva sobre video en streaming mediante destilacion de politica agentica sobre un modelo abierto de tamano medio, manteniendo la licencia permisiva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda Qwen3-VL-8B-Instruct), sin modificaciones estructurales; se anaden dos tokens especiales de decision |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens segun la configuracion de vLLM del autor (hereda el contexto del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 para vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

StreamAPD-8B parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y video junto con texto. El ajuste no introduce cambios arquitectonicos ni modulos de memoria adicionales: la innovacion consiste en ampliar el vocabulario con dos tokens de decision, `</Silence>` (ID 151669) y `</Response>` (ID 151670), que el modelo emite de forma autoregresiva para decidir si permanece en silencio observando nuevos fotogramas o si responde de inmediato con el texto que sigue. De este modo, la decision de intervencion y la generacion de la respuesta se resuelven en una sola pasada.

El entrenamiento se basa en StreamAPD (Self-Improving Offline Video LLMs for Online Interaction via Agentic Policy Distillation), un esquema de autodestilacion en el que el propio modelo genera trayectorias de politica agentica que se utilizan como supervision, sin depender de un profesor externo mas potente ni de anotaciones humanas adicionales. El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos deben consultarse en el paper asociado, que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y video.
- Comprension de video en streaming: procesa fotogramas de forma incremental y decide cuando intervenir.
- Decision proactiva de intervencion mediante los tokens `</Silence>` y `</Response>`, integrada en la generacion autoregresiva.
- Respuesta a preguntas sobre eventos en tiempo real (real-time understanding) y sobre eventos pasados (backward tracing), segun los benchmarks reportados.
- Razonamiento multi-paso sobre secuencias de video largas.
- Procesamiento de multiples imagenes por prompt (la configuracion de vLLM admite hasta 768 imagenes por peticion).
- Capacidades multilingues: no disponible (no se documentan idiomas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision y video heredadas del modelo base Qwen3-VL-8B-Instruct.

## Casos de uso

- Asistentes en directo para retransmisiones: el modelo observa el flujo de video y decide cuando emitir un comentario o respuesta, evitando intervenciones innecesarias gracias al token de silencio; encaja en retransmisiones deportivas, eventos o streams donde se requiere reactividad.
- Atencion al cliente con video en vivo: en videollamadas de soporte tecnico, el modelo puede seguir la pantalla del usuario y responder solo cuando detecta un problema relevante, manteniendo el contexto de la conversacion multi-turno.
- Vigilancia y monitorizacion inteligente: analisis continuo de camaras donde el modelo permanece en silencio mientras no hay eventos y emite alertas o descripciones cuando detecta una situacion de interes, reduciendo falsos positivos frente a sistemas que responden a cada fotograma.
- Robots y agentes embodied con percepcion en tiempo real: el modelo actua como modulo de decision de cuando intervenir en funcion del video de la camara del robot, integrable en bucles de control que necesitan latencia baja y respuestas puntuales.
- Analisis de reuniones y clases grabadas en directo: seguimiento de la sesion para generar resumenes o respuestas a preguntas del publico en el momento adecuado, sin esperar al final de la grabacion.
- Moderacion de contenido en plataformas de video: deteccion proactiva de escenas que requieren intervencion mientras el video se emite, con la posibilidad de emitir una respuesta descriptiva solo cuando se supera un umbral de relevancia.
- Evaluacion de accesibilidad: descripcion automatica y proactiva de escenas para personas con discapacidad visual, emitiendo descripciones cuando cambia el contenido visual relevante.

## Benchmarks y rendimiento

Resultados publicados por el autor (tabla 1 del paper) frente al modelo base Qwen3-VL-8B:

| Benchmark | Qwen3-VL-8B | StreamAPD-8B | Ganancia |
|---|---:|---:|---:|
| OVO-Bench | 61,53 | 64,07 | +2,54 |
| StreamingBench Real-Time | 83,36 | 85,04 | +1,68 |
| OVBench | 53,83 | 57,57 | +3,74 |
| ODVBench | 58,22 | 63,45 | +5,23 |
| StreamingBench Proactive | 40,80 | 55,20 | +14,40 |
| PhoStream | 36,07 | 54,27 | +18,21 |
| OmniMMI | 22,77 | 23,80 | +1,03 |
| ViSpeak-Bench (0-5) | 2,14 | 2,44 | +0,30 |
| SPOT-Bench | 3,48 | 18,00 | +14,52 |
| IPIBench | 20,77 | 29,65 | +8,87 |
| **Overall** | **42,36** | **49,99** | **+7,63** |

Las mayores ganancias se concentran en las tareas de interaccion proactiva (PhoStream +18,21; SPOT-Bench +14,52; StreamingBench Proactive +14,40), lo que es coherente con el objetivo del ajuste. En tareas de comprension offline la mejora es mas moderada (OmniMMI +1,03; StreamingBench Real-Time +1,68).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (17,5 GB de repositorio), se necesitan aproximadamente 18-22 GB de VRAM solo para los pesos, mas el coste de la cache KV para contexto largo. Con contexto de 65.536 tokens la memoria adicional puede ser considerable; se recomienda planificar al menos 40-80 GB para cargas reales.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para despliegues con contexto largo y multiples imagenes. Una RTX 4090 (24 GB) puede alojar los pesos en bfloat16, pero el contexto y el numero de imagenes por prompt quedan muy limitados.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con contexto reducido y pocas imagenes; en GPUs de 16 GB solo mediante cuantizacion, que el autor no documenta.
- Opciones de despliegue: vLLM es la via documentada por el autor (servidor OpenAI-compatible con `--max-model-len 65536` y `--limit-mm-per-prompt '{"image":768,"video":0}'`). La libreria transformers tambien es compatible. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StreamAPD-8B | 8.770 M | 65.536 (config. vLLM) | Video LLM en streaming con decision proactiva | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct | no disponible en la informacion | no disponible en la informacion | Video LLM offline multimodal | Apache 2.0 | Hugging Face |
| Otros video-LLM en streaming de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos cuantitativos disponible es frente al modelo base Qwen3-VL-8B-Instruct, sobre el que StreamAPD-8B mejora el promedio global de 42,36 a 49,99. No se dispone de datos de benchmarks frente a otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se distribuye con solo 4 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de los resultados reportados por el autor.
- Los benchmarks proceden de la tabla 1 del paper del autor; no se han verificado de forma externa.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez; se desconoce su comportamiento en dominios alejados del video en streaming.
- No se documentan los idiomas soportados; el modelo base Qwen3-VL es multilingue, pero el ajuste puede haber degradado el rendimiento en idiomas no representados en los datos de destilacion.
- El uso de los tokens de decision requiere configurar `skip_special_tokens=False` y `return_token_ids=True`; un pipeline que los elimine o los ignore rompe el mecanismo de intervencion.
- La configuracion de vLLM del autor limita el video a 0 elementos por prompt (`"video":0`), lo que sugiere que el flujo de video en streaming se gestiona a nivel de aplicacion mediante imagenes sucesivas, no como entrada de video nativa.
- Aunque la licencia es Apache 2.0, hereda las condiciones del modelo base Qwen3-VL-8B-Instruct; conviene revisar dichas condiciones antes de un uso comercial.
- No se documentan cuantizaciones oficiales; el despliegue en hardware de consumo queda condicionado a conversiones no oficiales.
- El modelo esta orientado a interaccion en tiempo real; su uso en tareas offline puede no aportar ventajas frente al modelo base y anade la complejidad del manejo de tokens de decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alexislhb/StreamAPD-8B
- Pagina del proyecto: https://alexios-hub.github.io/StreamAPD-Page/
- Coleccion StreamAPD: https://huggingface.co/collections/Alexislhb/streamapd-6b10000c3fd2eff571290328
- Codigo en GitHub: https://github.com/Alexios-hub/StreamAPD
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
