# Hetailang/MergeCodec-Qwen2.5-1.5B-Experts

## Resumen

MergeCodec-Qwen2.5-1.5B-Experts es un paquete de investigacion publicado por Hetailang que contiene ocho expertos de tarea (fine-tuning completo en BF16) derivados de Qwen/Qwen2.5-1.5B-Instruct, junto con un codec compacto de vectores de tarea denominado MergeCodec (C = 64) de 51,13 MiB y 13,26 millones de parametros entrenables compartidos. El objetivo del paquete es reproducir y evaluar el metodo propuesto en el articulo *MergeCodec: Learning to Compress and Compose Task Vectors* (Wang, Gu y Liu, ICLR 2027), que aprende a comprimir y componer vectores de tarea (delta_t = theta_t - theta_0) para combinar multiples especialistas en un unico modelo sin almacenar cada checkpoint completo.

Cada experto se entrena de forma independiente sobre una de ocho tareas de Super-NaturalInstructions (agnews, yelp, abductivenli, quoref, conllpp, xsum, asdiv y openbookqa) con particiones agrupadas 80/10/10 sin fuga de datos y semilla 42. La relevancia practica reside en que el codec C64 iguala o supera ligeramente la media macro de los ocho expertos individuales (81,27 frente a 80,41) ocupando apenas 51 MiB, lo que ilustra una via de compresion de modelos multi-tarea para despliegue con recursos limitados.

El modelo base es un transformer decoder-only Qwen2 de 1.500 millones de parametros con contexto nativo de 32.768 tokens, licencia Apache-2.0 y pesos en safetensors. El repositorio completo ocupa 24,8 GB porque incluye los ocho checkpoints BF16 completos (unos 2,9 GiB cada uno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con fine-tuning completo por tarea |
| Parametros totales | ~1.500 millones por experto (Qwen2.5-1.5B-Instruct); codec MergeCodec C64 con 13,26 millones de parametros entrenables compartidos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con max_length = 2048 y max_answer_tokens = 256 |
| Tipos de cuantizacion | No disponible en la model card; los checkpoints se publican en BF16 |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta multitud de idiomas, pero la model card no lo detalla) |
| Licencia | Apache-2.0 (las tareas individuales de SuperNI conservan sus terminos de Instance License) |
| Formato de pesos | safetensors (BF16) para los ocho expertos; .pt y .pt.json para el codec |

## Arquitectura y entrenamiento

El paquete se construye sobre Qwen/Qwen2.5-1.5B-Instruct (snapshot fijado 989aa7980e4cf806f80c7fef2b1adb7bc71aa306). Para cada una de las ocho tareas se realiza un fine-tuning completo de todos los parametros durante 3 epocas con AdamW fused, learning rate 2e-5, weight_decay 0,01, warmup coseno del 3 %, clipping de norma de gradiente global a 1,0, microbatch 4 con acumulacion de gradiente 4 (batch efectivo 16), pesos maestros en FP32 con autocast BF16 y exportacion en BF16 del checkpoint con menor perdida de respuesta en desarrollo. La supervision usa la plantilla de chat oficial de Qwen con la definicion de la tarea y la entrada sin procesar en el turno de usuario, la primera salida de referencia mas EOS en el turno del asistente, y mascaras -100 en prompt y tokens de relleno.

La innovacion tecnica es el codec MergeCodec: un modulo de 13,26 millones de parametros entrenables compartidos que aprende a comprimir y componer vectores de tarea delta_t = theta_t - theta_0 en un espacio latente de dimension C = 64. El codec se entrena durante 4.000 episodios con lambda = 1 fijo y se publica como qwen2.5_1.5b_c64_mixed.pt (51,13 MiB) junto a un manifest.json con digests SHA-256, pasos de entrenamiento y puntuaciones de test retenido. La evaluacion se realiza con la herramienta mergecodec (subcomandos download, prepare-data y evaluate).

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen2.5-1.5B-Instruct.
- Clasificacion de topicos (agnews) y analisis de polaridad de sentimiento (yelp).
- Clasificacion por inferencia abductiva (abductivenli).
- Generacion de respuestas extractivas sobre contexto (quoref, metrica Token F1).
- Reconocimiento de entidades nombradas (conllpp, Entity Micro-F1).
- Resumen abstractivo de documentos (xsum, ROUGE-L).
- Razonamiento aritmetico de un paso (asdiv, Numeric EM).
- Responder preguntas de sentido comun con contexto (openbookqa).
- Composicion de multiples expertos de tarea mediante el codec C64 para obtener un modelo multi-tarea unico.
- Carga directa de cada experto con transformers (AutoModelForCausalLM y AutoTokenizer usando el parametro subfolder).
- No se documentan en la model card capacidades de tool calling, agentes, vision ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Clasificacion de noticias a escala: cargar el experto agnews (91,50 % de accuracy en test) para etiquetar titulares y cuerpos en pipelines de agregacion de contenido, con la opcion de sustituirlo por el codec C64 (92,76 %) si se necesita servir varias tareas desde un unico checkpoint.
- Analisis de sentimiento en resenas de producto: usar el experto yelp (96,53 % de accuracy) o el codec C64 (98,26 %) para moderacion y analitica de opiniones en comercio electronico.
- Extraccion de entidades en textos legales o clinicos: el experto conllpp alcanza 92,40 de Entity Micro-F1, adecuado para preetiquetado de corpus NER antes de revision humana.
- Resumen de articulos y actas: el experto xsum obtiene 24,77 de ROUGE-L (frente a 17,83 de la base), util para generar resumenes de una frase en boletines o informes internos.
- Resolucion de problemas aritmeticos de un paso: el experto asdiv logra 88,17 de Numeric EM, aplicable a tutoria educativa o comprobacion automatica de ejercicios escolares.
- Preguntas y respuestas sobre contexto documental: quoref (82,84 de Token F1) y openbookqa (80,38 de accuracy) permiten construir asistentes de consulta sobre manuales y bases de conocimiento cerradas.
- Investigacion en composicion de modelos: el paquete sirve como banco reproducible para estudiar vectores de tarea, tecnicas de merging y compresion de especialistas, con particiones y metricas fijadas en manifest.json.
- Despliegue multi-tarea con presupuesto de almacenamiento reducido: el codec C64 (51 MiB) permite recomponer los ocho comportamientos sin almacenar 8 x 2,9 GiB de checkpoints BF16.

## Benchmarks y rendimiento

Resultados en particiones de test retenidas (datos de la model card):

| Tarea | ID SuperNI | Metrica | N test | Base (0-shot) | Experto fine-tuned | MergeCodec C64 (Full8, lambda=1) |
|---|---|---|---:|---:|---:|---:|
| agnews | task379_agnews_topic_classification | Accuracy | 635 | 22,68 | 91,50 | 92,76 |
| yelp | task475_yelp_polarity_classification | Accuracy | 691 | 48,77 | 96,53 | 98,26 |
| abductivenli | task069_abductivenli_classification | Accuracy | 660 | 64,24 | 86,67 | 89,55 |
| quoref | task002_quoref_answer_generation | Token F1 | 603 | 55,56 | 82,84 | 83,56 |
| conllpp | task610_conllpp_ner | Entity Micro-F1 | 381 | 0,00 | 92,40 | 89,16 |
| xsum | task1290_xsum_summarization | ROUGE-L | 619 | 17,83 | 24,77 | 24,32 |
| asdiv | task864_asdiv_singleop_question_answering | Numeric EM | 93 | 1,08 | 88,17 | 89,25 |
| openbookqa | task1286_openbookqa_question_answering | Accuracy | 520 | 56,35 | 80,38 | 83,27 |
| Media macro 8 tareas | — | Mixta (0-100) | 4.202 | 33,31 | 80,41 | 81,27 (media 18 subconjuntos: 84,76) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de un experto en BF16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits (no publicada por el autor, pero factible con herramientas estandar) bajaría a rangos de 1,5-2 GB y 0,8-1 GB respectivamente.
- El codec C64 ocupa 51,13 MiB, pero la evaluacion completa requiere descargar los ocho expertos (24,8 GB de repositorio) y recomponerlos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para un experto en BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100/H100 solo si se evalua el panel completo o se hace fine-tuning adicional.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores para un experto individual; el panel completo con los ocho expertos cargados simultaneamente requiere del orden de 24 GB.
- Opciones de despliegue: transformers (carga directa con subfolder), y la CLI mergecodec para descarga, preparacion de datos y evaluacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un checkpoint Qwen2 en safetensors son compatibles con dichas herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MergeCodec-Qwen2.5-1.5B-Experts | ~1,5B por experto + codec 13,26M | 32.768 tokens | Media macro SuperNI 8 tareas: 81,27 (codec C64) / 80,41 (expertos) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Base 0-shot en las mismas tareas: 33,31 de media macro | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B (base) | 1,5B | 32.768 tokens | No evaluado en la model card | Apache-2.0 | Hugging Face |
| Mezclas multi-tarea convencionales (model soup / task arithmetic) | ~1,5B | 32.768 tokens | No disponibles en la informacion proporcionada | Depende del autor | No disponible |

## Limitaciones y advertencias

- El paquete no es un modelo generalista: cada experto esta especializado en una unica tarea de SuperNI y su rendimiento fuera de esa tarea no se ha medido.
- El codec C64 se entrena para componer los ocho expertos concretos; no se documenta su generalizacion a tareas o modelos distintos.
- Riesgo de alucinacion no cuantificado en la model card; al derivar de un modelo de 1,5B, la fidelidad factual en generacion abierta es limitada.
- Las tareas de SuperNI conservan sus terminos de Instance License, que pueden imponer restricciones adicionales al uso comercial segun la tarea.
- El repositorio ocupa 24,8 GB por incluir ocho checkpoints BF16; el despliegue en produccion debe planificar el almacenamiento o usar solo el codec junto a los expertos necesarios.
- El articulo asociado esta marcado como ICLR 2027, lo que indica que los resultados son de un trabajo en revision o reciente y no cuentan aun con validacion independiente amplia.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin senales de adopcion ni mantenimiento por parte de la comunidad.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas para estos expertos.
- La longitud de contexto de 32.768 tokens corresponde al modelo base; el entrenamiento de los expertos se hizo con max_length = 2048, por lo que el rendimiento mas alla de esa ventana no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hetailang/MergeCodec-Qwen2.5-1.5B-Experts
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset Super-NaturalInstructions (repositorio): https://github.com/allenai/natural-instructions
- Articulo citado: Wang, Gu y Liu, *MergeCodec: Learning to Compress and Compose Task Vectors*, ICLR 2027 (sin URL disponible en la informacion proporcionada)
