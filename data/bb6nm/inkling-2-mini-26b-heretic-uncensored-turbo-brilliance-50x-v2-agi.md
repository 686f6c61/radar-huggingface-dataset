# bb6nm/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario bb6nm en Hugging Face. Se trata de una variante "abliterated" y sin censura (uncensored) de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 26.388 millones de parametros totales, entrenado para eliminar los mecanismos de rechazo y alineacion del modelo original, ademas de incorporar un sistema de modos de razonamiento e instruccion que el autor denomina "AI Constructs".

El modelo se presenta como una solucion multiproposito orientada a generacion de texto, razonamiento, codigo, escritura creativa, roleplay y tareas de agente, con soporte declarado de 27 modos de razonamiento, 27 modos de instruccion, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs". El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la informacion disponible no detalla la arquitectura de vision.

Su relevancia actual radica en dos factores: por un lado, la eliminacion de restricciones de contenido lo hace atractivo para investigacion sobre alineacion, red teaming y generacion creativa sin filtros; por otro lado, la incorporacion de modos de razonamiento estructurados y "constructs" especializados (coder, teacher, agent, brainstorm) apunta a un uso como modelo de proposito general en entornos donde se requiere control fino del comportamiento. No obstante, la ausencia de benchmarks publicados y de documentacion tecnica detallada limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 26.388.641.280 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 53,5 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Fecha de publicacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base thinkingmachines/Inkling-2-Mini, del cual hereda la arquitectura MoE (mixture of experts) y, presumiblemente, el tokenizador y la ventana de contexto. El repositorio etiqueta el modelo con `inkling2_loop`, un identificador que sugiere un bucle de razonamiento iterativo propio del linaje Inkling-2, aunque no se documenta en la informacion disponible en que consiste exactamente dicho mecanismo.

El ajuste fino se presenta como "Heretic" y "Uncensored/Abliterated", terminos que en la practica indican la aplicacion de tecnicas de abliteration (ablacion de direcciones de rechazo en el espacio de activaciones) para eliminar el comportamiento de negativa ante peticiones sensibles. Ademas, el autor declara la incorporacion de "27 reasoning modes", "27 instruct modes", "15 AI Constructs", "5 Super AI Constructs" y "21 AGI Constructs", asi como un modo "Turbo-Brilliance" y "9 Xhigh reasoning modes". No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se detalla si el ajuste incluyo datos multimodales pese al pipeline image-text-to-text declarado.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modos de razonamiento declarados (incluido un modo "Xhigh" de razonamiento extendido y etiquetas think).
- Generacion de codigo, segun el tag "coder" y el "Coder AI Construct".
- Escritura creativa en todos los generos: ficcion, story, roleplay, poesia.
- Modos de instruccion especializados ("27 instruct modes") para controlar el estilo y el rol de la respuesta.
- "AI Constructs" especializados: Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder, entre otros.
- Capacidad de agente y razonamiento multi-paso, segun el tag "Agent AI Construct".
- Soporte multimodal image-text-to-text declarado en el pipeline (no confirmado en detalle).
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Comportamiento sin censura (uncensored/abliterated): no rechaza peticiones que el modelo base rechazaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el caracter abliterated permite estudiar como se comporta un modelo sin mecanismos de rechazo, util para red teaming y para analizar sesgos residuales tras la ablacion.
- Generacion creativa sin filtros: escritura de ficcion, guiones y roleplay donde el modelo base tenderia a rechazar contenido sensible; los modos de escritura creativa y los "constructs" de brainstorm facilitan la generacion de ideas.
- Asistencia a desarrolladores con el "Coder AI Construct": generacion y revision de codigo en pipelines internos, siempre que se valide el output por la ausencia de benchmarks.
- Ensenanza y tutoria con el "Universal Teacher AI Construct": generacion de explicaciones y material didactico adaptado, aprovechando los modos de instruccion para ajustar el nivel.
- Prototipado de agentes: el "Agent AI Construct" y los modos de razonamiento multi-paso permiten construir flujos de agente para tareas de planificacion y ejecucion de herramientas.
- Brainstorming de negocio: el "Brainstorm Business AI Construct" esta orientado a generar ideas y analisis en contextos empresariales, aunque requiere supervision humana por el riesgo de alucinacion.
- Experimentacion multimodal: al declarar pipeline image-text-to-text, puede emplearse en prototipos de descripcion de imagenes o VQA, aunque la informacion sobre el componente de vision es insuficiente para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: el repositorio ocupa 53,5 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para cargar los pesos completos sin cuantizar.
- Con cuantizacion a 8 bits, la huella se reduce aproximadamente a la mitad (~27 GB), lo que permite su uso en una RTX 4090 (24 GB) solo si se aplica cuantizacion 4-bit o se descarga parcialmente a CPU.
- Con cuantizacion 4-bit, la huella estimada ronda los 13-15 GB, lo que cabe en GPUs consumer como RTX 4090, RTX 4080 o RTX 3090.
- Opciones de despliegue: al ser un MoE con pesos safetensors, es compatible con vLLM, TGI y llama.cpp (previa conversion a GGUF), asi como con Ollama si se publica una version GGUF. No se confirma soporte oficial en ninguna de estas herramientas.
- Latencia y throughput estimados: no disponibles. Al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic (este modelo) | ~26,4 B (MoE) | no disponible | apache-2.0 | Fine-tune sin censura, acceso gated |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4 B (MoE) | no disponible | no disponible | Modelo original alineado, sin modos "construct" |
| Alternativas abliterated de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa cuantitativa con otros modelos de la misma categoria no esta disponible al no haberse publicado benchmarks ni especificaciones completas del modelo base.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Modelo abliterated/uncensored: puede generar contenido danino, ofensivo o ilegal; no es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo elevado de alucinacion: la eliminacion de mecanismos de rechazo puede reducir la calibracion del modelo y aumentar la generacion de afirmaciones falsas con tono seguro.
- Idiomas limitados a ingles y chino: no hay soporte declarado de castellano, por lo que su uso en espanol producira resultados de calidad incierta.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su adopcion.
- Documentacion tecnica escasa: no se detallan parametros activos, contexto, dataset de entrenamiento ni el funcionamiento real de los "27 modos" y "constructs", lo que impide validar las afirmaciones del autor.
- Licencia apache-2.0 declarada, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la compatibilidad de licencias antes de uso comercial.
- El pipeline image-text-to-text sugiere vision, pero no se confirma la arquitectura multimodal ni su calidad.
- Fecha de creacion futura (2026-12-06) y cero descargas/likes: modelo sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bb6nm/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
