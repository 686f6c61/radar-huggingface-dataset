# FINAL-Bench/Darwin-27B-RSI-GGUF

## Resumen

Darwin-27B-RSI-GGUF es la cuantizacion Q4_K_M del modelo Darwin-27B-RSI, publicado por FINAL-Bench (organizacion vinculada al desarrollador VIDRAFT). Se trata de un modelo de generacion de texto de tipo "thinking" orientado a razonamiento, derivado de Darwin-27B-Opus y refinado mediante un proceso que el autor denomina "Recursive Self-Improvement" (RSI), con la particularidad declarada de que no se emplearon respuestas escritas por humanos en su entrenamiento. El modelo base cuenta con 27.320.697.856 parametros (unos 27,3 mil millones), lo que lo situa en la franja de modelos densos de gran tamano aptos para despliegue en una sola GPU de gama alta.

El artefacto publicado es un unico fichero GGUF de 16,8 GB en cuantizacion Q4_K_M, pensado para su uso con llama.cpp y compatible con endpoints. Segun la model card, las comprobaciones internas del autor no muestran diferencias de precision en GPQA Diamond entre este fichero Q4_K_M y el BF16, y se utilizo como ruta de razonamiento del modelo Darwin-27B-JEV dentro del "Decision Index". El modelo se distribuye con licencia Apache 2.0.

La relevancia de esta ficha radica en dos aspectos: por un lado, la promesa de mantener la precision del BF16 con una cuantizacion de 4 bits que reduce el peso a 16,8 GB; por otro, la metodologia de entrenamiento sin etiquetas humanas, que resulta de interes para investigadores que estudian el auto-mejoramiento recursivo. No obstante, la informacion publica disponible es escasa y gran parte de las afirmaciones procede unicamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor empleado en el ejemplo de ejecucion con `-c 65536`); contexto nativo no confirmado |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe BF16 en el repositorio base |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (tipo de atencion, uso de MoE, capas, etc.). Se sabe que es un modelo denso de 27,3 mil millones de parametros, etiquetado como modelo de razonamiento con "thinking" y que requiere un presupuesto de tokens generoso porque emite un bloque de razonamiento antes de la respuesta final. El modelo base es Darwin-27B-RSI, a su vez derivado de Darwin-27B-Opus.

El rasgo metodologico mas destacado, segun el autor, es el uso de "Recursive Self-Improvement" con "zero human-written answers": el refinamiento se habria realizado sin respuestas etiquetadas por humanos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla ninguna innovacion de inferencia (decodificacion especulativa, atencion lineal, etc.). La model card menciona etiquetas think para delimitar el bloque de razonamiento, pero no aporta detalles tecnicos adicionales.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento explicito con modo "thinking": genera un bloque de razonamiento antes de la respuesta final.
- Razonamiento cientifico de nivel avanzado segun el autor (referencia a GPQA Diamond en la familia Darwin).
- Capacidad declarada de auto-mejoramiento recursivo (RSI) en su entrenamiento, no como funcionalidad en inferencia.
- Compatibilidad con llama.cpp y endpoints (`endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no confirmadas explicitamente; el modo thinking sugiere razonamiento por pasos, pero no se documenta soporte de agentes.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento cientifico y tecnico asistido: el modelo esta orientado a preguntas de nivel experto (el autor cita GPQA Diamond como referencia de la familia), por lo que encaja en tareas de analisis de problemas de fisica, quimica o biologia donde se requiere cadena de razonamiento explicita.
- Despliegue en una sola GPU de 96 GB: al ocupar 16,8 GB en Q4_K_M, permite ejecutar el modelo completo junto con otros componentes del pipeline (por ejemplo, un motor de decision como el "Decision Index" del autor) en un unico acelerador, simplificando la infraestructura.
- Servicio de inferencia local con llama.cpp: mediante `llama-server` con `--jinja` y contexto de 65.536 tokens, se puede montar un endpoint compatible con la API de chat para prototipos y entornos de investigacion sin depender de servicios en la nube.
- Evaluacion de metodologias de auto-mejoramiento: investigadores interesados en RSI y entrenamiento sin etiquetas humanas pueden usar el modelo como objeto de estudio y comparar su comportamiento con modelos entrenados de forma convencional.
- Generacion de razonamiento para tareas de verificacion: el bloque de razonamiento previo a la respuesta permite auditar el proceso seguido por el modelo, util en entornos donde se exige trazabilidad del razonamiento.
- Experimentacion en estaciones de trabajo con GPU consumer de gran VRAM: con 16,8 GB de pesos, el modelo puede cargarse en GPUs de 24 GB o mas (por ejemplo, RTX 4090) si se ajusta el contexto y el offload de capas, aunque el contexto de 65.536 tokens completo exige mas memoria.
- Base para fine-tuning o destilacion: al estar bajo Apache 2.0 y en formato GGUF, sirve como punto de partida para experimentos de cuantizacion adicional o para generar datos sinteticos de razonamiento.

## Benchmarks y rendimiento

La informacion proporcionada no incluye resultados numericos de benchmarks para Darwin-27B-RSI-GGUF. La model card unicamente afirma que las comprobaciones internas del autor no muestran diferencias de precision en GPQA Diamond entre este Q4_K_M y el BF16, y menciona un resultado de GPQA Diamond 88,89 para un modelo distinto de la familia (Darwin-35B-ZTC-ColdWeight), que no debe atribuirse a este modelo.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,8 GB solo para los pesos en Q4_K_M; hay que sumar la memoria de la cache KV, que con contexto de 65.536 tokens puede anadir varios GB adicionales.
- GPU recomendadas: el autor indica que el motor completo cabe en una GPU de 96 GB (por ejemplo, A100 80 GB no bastaria para el conjunto completo segun esa afirmacion; H100 80 GB queda justo y H100 96 GB o A100 96 GB encajan). Para el modelo aislado, una GPU de 24 GB o mas es suficiente con contexto moderado.
- GPU consumer: cabe en RTX 4090 (24 GB) y en GPUs de 32 GB como la RTX 5090, siempre ajustando el contexto y el numero de capas offloaded.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 65536 --port 7931` segun el ejemplo del autor), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, llama-cpp-python). vLLM y TGI no se mencionan para este fichero GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Darwin-27B-RSI-GGUF | 27,3 mil millones | 65.536 (ejemplo de ejecucion) | GGUF Q4_K_M | Apache 2.0 | Entrenamiento RSI sin etiquetas humanas; sin benchmarks publicos |
| Darwin-27B-RSI (BF16) | 27,3 mil millones | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base del GGUF |
| Darwin-35B-ZTC-ColdWeight | no disponible | no disponible | GGUF (37,9 GB, un fichero) | no disponible | Modelo distinto de la familia, con GPQA Diamond 88,89 segun el autor |

No se dispone de informacion sobre modelos de terceros comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks publicos verificables: las afirmaciones de precision (equivalencia con BF16 en GPQA Diamond) proceden solo de comprobaciones internas del autor y no se acompanan de datos reproducibles.
- Metodologia no documentada: no se detalla el dataset, el numero de tokens ni el proceso exacto de RSI, lo que impide evaluar la calidad y los sesgos del entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos; el modo thinking no garantiza la veracidad de la respuesta final.
- Idiomas: no se especifica que idiomas soporta; no hay garantia de buen rendimiento en castellano.
- Contexto: el valor de 65.536 tokens aparece en el ejemplo de ejecucion, no como especificacion oficial del contexto nativo; conviene validarlo.
- Tool calling y agentes: no confirmados; no disenar pipelines de agentes sobre este modelo sin validacion previa.
- Coste de inferencia: el modo thinking consume muchos tokens por respuesta, lo que incrementa la latencia y el coste en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no esta afiliado a TypeSafe AI ni a su producto Jev, segun aclara el autor.
- Madurez: el repositorio tiene pocas descargas (267) y likes (31), lo que sugiere una adopcion limitada y escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI-GGUF
- Modelo base BF16: https://huggingface.co/FINAL-Bench/Darwin-27B-RSI
- Modelo relacionado Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
- Sitio del desarrollador: https://vidraft.net
- Organizacion en Hugging Face: https://huggingface.co/FINAL-Bench
