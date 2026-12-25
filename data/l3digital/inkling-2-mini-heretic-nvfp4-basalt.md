# L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt

## Resumen

Inkling-2-Mini-heretic-NVFP4-Basalt es un empaquetado cuantizado del modelo Inkling 2 Mini, un modelo de mezcla de expertos (MoE) de 26,4 B de parametros totales y 3,4 B activos desarrollado por Thinking Machines Lab, en su variante "heretic" editada por yanauto para eliminar los rechazos (abliteracion de la capa de refusal). L3Digital ha convertido y validado este checkpoint para el motor de inferencia Basalt, manteniendo la mezcla original de precisiones NVFP4 (expertos enrutados de las capas 0 a 19) y MXFP8 (expertos de las capas 20 a 23), con el resto de tensores en Q8_0, BF16 o FP32.

El modelo procesa texto e imagenes (pipeline image-text-to-text) gracias a un codificador de vision y un proyector incluidos en el propio paquete, y anade un borrador DSpark para decodificacion especulativa activada por defecto. Su relevancia practica reside en que ofrece una ventana de contexto nativa de 1.048.576 tokens y un unico archivo de 19,6 GB que contiene pesos, encoder visual y borrador, pensado para GPU NVIDIA Blackwell (requiere NVFP4 nativo), lo que lo convierte en una opcion compacta para despliegues de largo contexto con tool calling en hardware de centro de datos moderno. El paquete esta bajo licencia Apache 2.0 y cuenta con validaciones propias (GPQA Diamond 83,8%, GSM8K 97,0%, HumanEval 98,8%, 84,7/100 en tool-eval-bench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 24 capas, de las cuales las 12 centrales se ejecutan tres veces (loop); incluye encoder de vision y borrador DSpark |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos de capas 0-19), MXFP8 (expertos de capas 20-23), Q8_0 (proyecciones BF16 convertidas), BF16 (cabecera de salida, embeddings, controladores, vision y borrador), FP32 (norms, router, biases, loop queries) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo unico `.basalt`, 19.606.374.312 bytes, SHA-256 `6d569ed3aa1124df672496d3b2c09af6e4fa0fafe991c387fd1bd8580668faa5`) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE de 26,4 B de parametros con 3,4 B activos por token, dispuesta en 24 capas de las que las 12 centrales se ejecutan tres veces (bucle de capas). El checkpoint original de Thinking Machines Lab ya se distribuyo con los expertos enrutados de las capas 0 a 19 en NVFP4 y los de las capas 20 a 23 en MXFP8, mientras que el resto de tensores (atencion, gate, convolucion corta, proyecciones de salida) permanecia en BF16 o FP32. La edicion "heretic" de yanauto aplico Heretic 2.1.0 sobre las proyecciones de salida de atencion en BF16, modificando 21 de las 24, para reducir los rechazos; el resto del modelo queda como se publico.

La conversion a formato Basalt la realizo L3Digital con `convert.py` de Basalt 0.10.0 sin calibracion y con los ajustes por defecto: los expertos NVFP4 y MXFP8 conservan los codigos y escalas originales (con una escala FP32 por matriz NVFP4 calculada por el conversor), las proyecciones BF16 pasan a Q8_0, la cabecera y los embeddings se mantienen en BF16 (redondeada a Q8_0 al cargar) y el encoder de vision, el proyector y el borrador DSpark se conservan en BF16. La unica perdida adicional de precision respecto al checkpoint es el Q8_0 en las proyecciones BF16. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto con modo "thinking" (etiquetas think); el razonamiento puede reducirse pero no desactivarse por completo.
- Procesamiento de imagenes: pipeline `image-text-to-text`, con encoder de vision y proyector incluidos en el paquete.
- Tool calling y function calling: 84,7 de 100 de media en tool-eval-bench en tres ejecuciones (88,7 con temperatura 0,6 y reglas de seguridad en el prompt de sistema).
- Razonamiento matemático y de sentido comun: GSM8K (primeros 200 problemas de test) 97,0%; GPQA Diamond 83,8% (166 de 198).
- Generacion de codigo: HumanEval 98,8%.
- Decodificacion especulativa integrada (borrador DSpark activado por defecto).
- Modelo sin censura (abliterado): 1 rechazo en 100 segun dos modelos juez, frente a 81 y 90 de la version original.
- Capacidades multilingues: no disponibles; la model card no detalla idiomas.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de soporte adjuntos sin recortar, aunque en la prueba de velocidad solo se valido hasta un prompt nominal de 133.120 tokens.
- Generacion de codigo en produccion: con HumanEval de 98,8% y soporte de tool calling (84,7/100), puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o aplicacion de parches mediante herramientas externas.
- Analisis de documentos e imagenes: el encoder de vision integrado permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas combinando texto e imagen.
- Agentes de multiples pasos: el modo thinking y el function calling permiten encadenar llamadas a herramientas para tareas de investigacion o automatizacion de procesos, con la precaucion de que el razonamiento no es desactivable.
- Evaluacion de investigacion sobre refusal y seguridad: al ser una variante abliterada con benchmarks de rechazo medidos (1/100 frente a 81-90 de la original), es util para estudios comparativos sobre edicion de modelos y alineacion.
- Razonamiento cientifico especializado: GPQA Diamond de 83,8% lo hace adecuado para preguntas tecnicas de nivel doctorado en dominios como fisica, quimica o biologia, en entornos con GPU Blackwell.
- Inferencia de largo contexto con documentos muy extensos: la ventana de un millon de tokens permite procesar libros completos o bases de codigo, si bien la velocidad solo se ha medido hasta 133.120 tokens nominales (143.445 segun el conteo del motor).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 83,8% (166 de 198) | Ejecucion unica |
| GSM8K | 97,0% | Primeros 200 problemas de test |
| HumanEval | 98,8% | Sin diferencia medible respecto al modelo original |
| tool-eval-bench | 84,7/100 | Media de tres ejecuciones; 88,7 a temperatura 0,6 con reglas de seguridad en el prompt de sistema; el original obtiene 91,0 |
| Fidelidad frente a los pesos de la edicion | KLD medio 0,0032; mismo top-1 97,65% | Respecto a los pesos de la propia edicion |
| Rechazos | 1/100 | Dos modelos juez; el modelo original obtiene 81 y 90 |

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria para NVFP4 nativo (la model card lo indica explicitamente).
- Memoria medida: 19.518 MiB de VRAM tras la carga en una RTX PRO 6000 Blackwell (96 GB); 40.838 MiB al finalizar la prueba de velocidad con prompts de 133.120 tokens nominales. La RAM de host no se midio.
- Tamano en disco: 19,61 GB (18,3 GiB) en un unico archivo `.basalt`.
- Motor de despliegue: Basalt compilado con la familia `inkling2` (probado en 0.10.0), con `BASALT_MODELS` incluyendo `inkling2` o `all` (por defecto en el Dockerfile de Basalt).
- No se ofrecen variantes GGUF en este paquete; yanauto publica una version GGUF separada. No se especifican GPU consumer compatibles.
- Latencia y throughput: no disponibles como cifras; solo se reporta el pico de memoria durante la prueba de velocidad con llama-benchy 0.4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-NVFP4-Basalt (este) | 26,4 B totales / 3,4 B activos | 1.048.576 tokens | GPQA Diamond 83,8%; HumanEval 98,8%; GSM8K 97,0%; tool-eval-bench 84,7 | Apache 2.0 | Basalt, GPU Blackwell |
| jesdga/Inkling-2-Mini-Basalt (paquete "stock") | 26,4 B / 3,4 B activos | 1.048.576 tokens | El modelo original obtiene 91,0 en tool-eval-bench y 81-90 rechazos frente a 1/100 de la edicion | no disponible en la informacion proporcionada | Basalt |
| yanauto/Inkling-2-Mini-heretic (checkpoint BF16) | 26,4 B / 3,4 B activos | 1.048.576 tokens | Base de esta conversion; 21 de 24 proyecciones de salida de atencion editadas | Apache 2.0 | Hugging Face, checkpoint sin empaquetar |
| yanauto/Inkling-2-Mini-heretic-GGUF | 26,4 B / 3,4 B activos | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF |
| yanauto/Inkling-2-Mini-heretic-full | 26,4 B / 3,4 B activos | no disponible | Variante con todos los expertos editados | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell: no funciona en hardware anterior sin soporte NVFP4.
- Es una conversion independiente de L3Digital, no avalada por Thinking Machines Lab, yanauto ni el autor de Basalt.
- El modelo esta abliterado (sin censura): los rechazos bajan a 1/100 segun los jueces, lo que implica riesgo de generar contenido inapropiado y responsabilidad adicional en produccion.
- El modo thinking no se puede desactivar por completo, solo reducir.
- El rendimiento en tool calling (84,7/100) es inferior al del modelo original (91,0).
- La validacion de vision se limito a una peticion con una imagen pequena de un solo color; no hay benchmark de imagenes.
- La prueba de velocidad solo llego a 133.120 tokens nominales, muy por debajo del maximo de 1.048.576; el rendimiento a contexto completo no esta verificado.
- La mayoria de resultados son ejecuciones unicas (salvo tool calling, con tres), sin intervalos de confianza.
- La model card no detalla idiomas soportados ni composicion del entrenamiento; el riesgo de alucinacion no se ha medido.
- La licencia Apache 2.0 permite uso comercial, pero el tag "uncensored" puede chocar con politicas de moderacion de plataformas.
- La memoria de host no se midio y no se publican cifras de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Version GGUF del autor de la edicion: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Variante con todos los expertos editados: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Paquete stock de Basalt: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Inkling 2 en Basalt: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/models/inkling2.md
- Coleccion de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
