# allenai/Molmo3-8B

## Resumen

Molmo3-8B es un modelo vision-lenguaje (VLM) completamente abierto desarrollado por el Allen Institute for AI (Ai2), disenado especificamente para comprension espacial y 3D, grounding y razonamiento embodied. Combina un encoder visual SigLIP2-so400m-patch14-384 con un modelo de lenguaje Qwen3-8B, alcanzando 8.695 millones de parametros totales. Su propuesta diferencial frente a otros VLM es que integra percepcion geometrica, grounding 2D y 3D, razonamiento espacial y razonamiento embodied en un unico modelo, manteniendo ademas las capacidades generales de imagen, video y multiples imagenes heredadas de Molmo2.

El modelo resuelve el problema de la localizacion precisa en el espacio: no solo describe lo que ve, sino que estima propiedades 3D de bajo nivel (campo de vision de la camara, profundidad metrica en un punto, normales de superficie, puntos correspondientes entre vistas), produce bounding boxes 3D y mascaras de segmentacion a partir de expresiones en lenguaje natural, y genera instrucciones paso a paso ancladas a puntos y direcciones de movimiento. Esto lo hace relevante para robótica, navegacion, realidad aumentada y cualquier tarea donde la geometria importa.

La version 8B se publica bajo licencia Apache 2.0, con pesos en safetensors y soporte nativo en Transformers 5.26 o superior. Existe tambien una variante de 4B. El modelo esta entrenado exclusivamente con datasets publicos de terceros y nuevos datasets que Ai2 liberara. Su ventana de contexto y detalles de cuantizacion no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder SigLIP2-so400m-patch14-384 + LLM Qwen3-8B), con cabezas separadas de pointing y segmentacion |
| Parametros totales | 8.695.178.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Molmo3-8B es un modelo multimodal que empareja un encoder visual SigLIP2-so400m-patch14-384 con el modelo de lenguaje Qwen3-8B como backbone textual. La innovacion arquitectonica principal es el uso de cabezas dedicadas y separadas para pointing y segmentacion, en lugar de escribir coordenadas como texto. La funcion `generate(..., return_dict_in_generate=True)` devuelve la salida de estas cabezas en el campo `grounding`, con una entrada por chat del batch, y el procesador (`processor.post_process_grounding`) combina los ids de localizacion con los tokens generados para decodificar puntos en pixeles, mascaras, profundidades y normales. Esto permite un grounding mas preciso y estructurado que la generacion textual de coordenadas.

El entrenamiento se realizo sobre datasets publicos de terceros y un conjunto de nuevos datasets que Ai2 publicara. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta disenado para tareas de comprension espacial, 3D y embodied, ademas de las capacidades generales de imagen, video y multiples imagenes. No se detallan innovaciones como decodificacion especulativa o attention linear en la informacion disponible.

## Capacidades

- Estimacion de propiedades 3D de bajo nivel: campo de vision de la camara, profundidad metrica en un punto, normales de superficie y puntos correspondientes entre vistas.
- Grounding 2D y 3D: puntos, mascaras de segmentacion, puntos con profundidad o normal de superficie, y bounding boxes 3D a partir de expresiones libres en lenguaje natural.
- Razonamiento espacial y de acciones: affordance pointing, instrucciones paso a paso ancladas a puntos y direcciones de movimiento (DoPoints), trayectorias y QA espacial y embodied.
- Comprension de imagenes, videos y multiples imagenes: QA, captioning, conteo, pointing y tracking en video.
- Conversacion multi-turno en formato chat mediante `apply_chat_template`.
- Soporte nativo en Transformers 5.26 o superior (y versiones anteriores mediante `trust_remote_code=True` con la revision previa).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Robotica y manipulacion: el modelo puede estimar profundidad metrica y normales de superficie a partir de una imagen para que un brazo robotico planifique agarres y evite colisiones, usando las cabezas de grounding para localizar objetos por expresion en lenguaje natural.
- Navegacion asistida y realidad aumentada: la estimacion del campo de vision de la camara y los puntos correspondientes entre vistas permiten anclar elementos virtuales de forma geometricamente coherente sobre el mundo real.
- Anotacion automatica de datasets 3D: generacion de bounding boxes 3D y mascaras de segmentacion a partir de descripciones textuales, acelerando la creacion de datos etiquetados para entrenar otros modelos.
- Analisis de video para vigilancia o deporte: el tracking y pointing en video permiten seguir objetos o personas a lo largo de fotogramas y responder preguntas espaciales sobre su trayectoria.
- Asistentes embodied y agentes: las instrucciones paso a paso ancladas a puntos y direcciones de movimiento (DoPoints) sirven para guiar a un agente en tareas de manipulacion o desplazamiento con referencias espaciales concretas.
- QA sobre documentos visuales y multiples imagenes: responder preguntas que requieren comparar varias imagenes o razonar sobre relaciones espaciales entre elementos de distintas vistas.
- Segmentacion interactiva en herramientas de edicion: el usuario describe un objeto y el modelo devuelve la mascara correspondiente, integrable en flujos de edicion de imagen o video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (8.695 millones de parametros) se requieren aproximadamente 17-18 GB solo para los pesos, mas el overhead del encoder visual y las cabezas de grounding; se recomienda al menos 24 GB de VRAM para inferencia comoda en bfloat16.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con 16 GB requeririan cuantizacion, aunque los tipos de cuantizacion no estan documentados.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB probablemente solo con cuantizacion no documentada.
- Opciones de despliegue: Transformers 5.26 o superior de forma nativa; existe un fork de vLLM mantenido por Ai2 (`allenai/molmo3-vllm`). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Molmo3-8B | 8.695 M | no disponible | VLM con grounding 2D/3D y espacial | Apache 2.0 | Hugging Face, Transformers, vLLM (fork Ai2) |
| Molmo3-4B | no disponible | no disponible | Variante reducida de la misma familia | Apache 2.0 | Hugging Face |
| Molmo2 | no disponible | no disponible | VLM general (imagen, video, multi-imagen) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo soporta ingles segun la model card, lo que limita su uso en castellano sin evaluacion adicional.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero al entrenarse con datasets publicos de terceros puede heredar sesgos presentes en ellos.
- Alucinacion: no se cuantifica el riesgo de alucinacion; como todo VLM, puede generar descripciones o localizaciones incorrectas, especialmente en escenas ambiguas o con oclusiones.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar tareas con muchas imagenes o videos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de terceros subyacentes.
- Dependencias: requiere Transformers 5.26 o superior para soporte nativo; versiones anteriores necesitan `trust_remote_code=True` y una revision concreta del repositorio.
- Produccion: el soporte en vLLM depende de un fork mantenido por Ai2, no del vLLM upstream, lo que puede afectar al mantenimiento y a la compatibilidad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/Molmo3-8B
- Variante 4B: https://huggingface.co/allenai/Molmo3-4B
- Paper: https://allenai.org/papers/molmo3
- Blog: https://allenai.org/blog/molmo3
- Codigo: https://github.com/allenai/molmo3
- vLLM fork: https://github.com/allenai/molmo3-vllm
- Demo (Ai2 Playground): https://playground.allenai.org/?model=molmo3-8b
- Coleccion de modelos Molmo3: https://huggingface.co/collections/allenai/molmo3
- Coleccion Molmo2: https://huggingface.co/collections/allenai/molmo2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
