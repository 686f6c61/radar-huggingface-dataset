# allenai/Molmo3-8B

## Resumen

Molmo3-8B es un modelo de visión-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), disenado especificamente para comprension espacial y 3D, grounding y razonamiento encarnado (embodied reasoning). Combina un backbone de lenguaje Qwen3-8B con un codificador visual SigLIP2-so400m-patch14-384, dando un total de aproximadamente 8.700 millones de parametros. Su propuesta diferencial frente a otros VLM es que aborda la percepcion geometrica de bajo nivel (campo de vision de camara, profundidad metrica, normales de superficie) junto con grounding 2D y 3D, todo en un unico modelo.

El modelo forma parte de la familia Molmo3, que incluye tambien una variante de 4B. Hereda las capacidades de imagen, video y multiples imagenes de Molmo2, y anade tareas especificas de razonamiento espacial: pointing de affordances, instrucciones paso a paso ancladas a puntos (DoPoints), trayectorias y QA espacial y encarnado. Es relevante ahora porque ofrece estas capacidades bajo licencia Apache 2.0 con pesos abiertos, entrenado sobre datasets publicos de terceros y nuevos datasets que Ai2 se compromete a publicar.

La arquitectura emplea cabezas dedicadas para pointing y segmentacion en lugar de generar coordenadas como texto, lo que permite una salida estructurada de elementos de grounding (puntos, mascaras, cajas 3D) que se decodifica a JSON. El modelo esta pensado para investigacion en robotica, vision 3D y agentes que necesitan razonar sobre el espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: backbone de lenguaje Qwen3-8B + codificador visual SigLIP2-so400m-patch14-384, con cabezas dedicadas de pointing y segmentacion |
| Parametros totales | 8.695.178.240 (~8,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo; no se documentan cuantizaciones GGUF/AWQ oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con codigo custom: modeling_molmo3.py, processing_molmo3.py, configuration_molmo3.py) |

## Arquitectura y entrenamiento

Molmo3-8B es un modelo multimodal de tipo image-text-to-text que empareja un transformer de lenguaje Qwen3-8B con el vision encoder SigLIP2-so400m-patch14-384. Sobre esta base, el modelo incorpora cabezas de salida especificas para pointing y segmentacion, en lugar de emitir coordenadas como texto. Durante la generacion, `generate(..., return_dict_in_generate=True)` devuelve la salida de estas cabezas en `out.grounding`, con una entrada por conversacion del batch. El procesador combina la salida de las cabezas, los tokens generados y los metadatos de preprocesado para construir un documento JSON estructurado con los elementos de grounding (puntos, mascaras, cajas 3D, normales, profundidad).

El modelo se entrena sobre datasets publicos de terceros mas un conjunto de nuevos datasets que Ai2 publicara. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la separacion de las cabezas de grounding del flujo de texto, que permite un anclaje espacial mas preciso que la generacion de coordenadas como tokens, y la integracion de percepcion 3D de bajo nivel (campo de vision, profundidad metrica, normales de superficie, puntos correspondientes entre vistas) en el mismo modelo que realiza QA general sobre imagenes y video.

## Capacidades

- Estimacion de propiedades 3D de bajo nivel: campo de vision de camara, profundidad metrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, mascaras de segmentacion, puntos con profundidad o normal de superficie, y cajas delimitadoras 3D, todos a partir de expresiones de referencia en lenguaje libre.
- Razonamiento sobre espacio y acciones: pointing de affordances, instrucciones paso a paso ancladas en puntos y direcciones de movimiento (DoPoints), trayectorias, y QA espacial y encarnado.
- Comprension de imagenes, video y multiples imagenes: QA, captioning, conteo, pointing y tracking en video.
- Salida estructurada de grounding en JSON mediante el procesador (puntos, mascaras, cajas 3D).
- Capacidades multilingues: solo ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, orientado a razonamiento encarnado y espacial (no se documenta un modo agente general).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Robotica y manipulacion: el modelo puede recibir una imagen del entorno y una instruccion en lenguaje natural, y devolver puntos de affordance y trayectorias para guiar el agarre o el movimiento de un brazo robotico, gracias a sus capacidades de pointing y DoPoints.
- Navegacion y razonamiento encarnado: en agentes simulados, el modelo responde preguntas espaciales y genera instrucciones paso a paso ancladas a puntos de la escena, lo que permite planificar acciones sobre el entorno.
- Reconstruccion y analisis 3D a partir de imagenes: estimacion de profundidad metrica, normales de superficie y puntos correspondientes entre vistas para tareas de fotogrametria ligera o preprocesado de pipelines 3D.
- Segmentacion guiada por lenguaje: dado un prompt de referencia libre ("la taza roja junto a la ventana"), el modelo devuelve mascaras de segmentacion, util para anotacion automatica de datasets o edicion de imagen.
- Deteccion y localizacion de objetos en 2D y 3D: generacion de cajas delimitadoras 3D y puntos con profundidad para inventariado, inspeccion industrial o analisis de escenas.
- Analisis de video con tracking: seguimiento de objetos y pointing en video para vigilancia, analisis deportivo o monitorizacion de procesos.
- Anotacion asistida de datos espaciales: uso del modelo para preetiquetar puntos, mascaras y cajas en datasets de vision, acelerando el etiquetado humano.
- QA multimodal sobre documentos e imagenes multiples: responder preguntas que requieren comparar varias imagenes o razonar sobre su disposicion espacial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluaciones, pero no se han proporcionado los valores numericos en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (~8,7 B de parametros), se requieren aproximadamente 17-18 GB solo para los pesos, mas overhead de activaciones y del codificador visual; en la practica, se recomienda al menos 24 GB de VRAM para inferencia comoda en bfloat16.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, o GPUs consumer de gama alta con 24 GB o mas (RTX 4090, RTX 3090).
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) en bfloat16, con margen ajustado; cuantizaciones de menor precision no estan documentadas oficialmente.
- Opciones de despliegue: Transformers con `trust_remote_code` (probado con transformers 5.5.3 y PyTorch 2.11); existe un fork de vLLM mantenido por Ai2 (allenai/molmo3-vllm). No se documentan soportes de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-8B | ~8,7 B | no disponible | VLM espacial y 3D, grounding | Apache 2.0 | Pesos abiertos en HF |
| Molmo3-4B | no disponible | no disponible | VLM espacial y 3D (variante menor) | Apache 2.0 | Pesos abiertos en HF |
| Molmo2 | no disponible | no disponible | VLM general (imagen, video, multi-imagen) | no disponible | Pesos abiertos en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a la familia Molmo; no se han facilitado datos de alternativas de otros autores.

## Limitaciones y advertencias

- Idiomas: el modelo solo soporta ingles segun la model card; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, pero al entrenarse sobre datasets publicos de terceros puede heredar sesgos presentes en ellos.
- Alucinacion: como todo modelo generativo, puede producir descripciones o anclajes espaciales incorrectos; las salidas de grounding deben validarse en aplicaciones criticas.
- Contexto: la longitud de contexto no esta disponible, lo que limita la planificacion de cargas con entradas largas o muchas imagenes.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento subyacentes.
- Produccion: el modelo requiere `trust_remote_code` y una version muy reciente de transformers (>=5.2); la implementacion nativa en transformers esta en progreso, lo que puede implicar inestabilidad de API. El soporte de vLLM es un fork mantenido por Ai2, no el upstream.
- Cuantizacion: no se documentan opciones oficiales de cuantizacion, lo que dificulta el despliegue en hardware con menos VRAM.
- Madurez: el repositorio tiene muy pocas descargas y likes en el momento de la consulta, lo que sugiere un ecosistema aun incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/Molmo3-8B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Codigo: https://github.com/allenai/molmo3
- vLLM (fork de Ai2): https://github.com/allenai/molmo3-vllm
- Demo (Ai2 Playground): https://playground.allenai.org/?model=molmo3-8b
- Coleccion Molmo3 en Hugging Face: https://huggingface.co/collections/allenai/molmo3
- Variante 4B: https://huggingface.co/allenai/Molmo3-4B
- Coleccion Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
