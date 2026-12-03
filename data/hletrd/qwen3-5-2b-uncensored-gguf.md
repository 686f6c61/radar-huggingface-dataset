# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una version cuantizada en formato GGUF de Qwen/Qwen3.5-2B, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por el equipo Qwen (Alibaba). El autor de esta redistribucion, hletrd, ha aplicado una modificacion de tipo abliteration sobre los pesos del modelo base: elimina una direccion de rechazo por capa en los pesos escritores del flujo residual, con 23 canales de alta norma puestos a cero en las capas 4 a 20 (escala 0.9, 34 tensores). Los embeddings y la cabeza del modelo de lenguaje no se han tocado.

El modelo base tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y una ventana de contexto que el ejemplo de ejecucion de la model card fija en 8192 tokens mediante el flag `-c 8192`. La relevancia de esta ficha radica en que combina un modelo pequeno, multimodal y de licencia Apache 2.0 con una reduccion drastica de la tasa de rechazo: segun el autor, la tasa de rechazo en HarmBench-200 cae del 82,0 % en el modelo original al 0,5 % en la version sin censura, manteniendo un 0,0 % de rechazos en Alpaca-100 en ambos casos.

El repositorio incluye siete cuantizaciones (de Q8_0 a Q2_K) mas una importance matrix, con tamanos que van de 2,01 GB a 986 MB, lo que permite desplegarlo en hardware de consumo. La model card reporta metricas de fidelidad frente a los pesos BF16 originales (divergencia KL y acuerdo top-1) para cada cuantizacion, lo que facilita elegir el equilibrio entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens segun el ejemplo de ejecucion de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (mas importance matrix) |
| Idiomas soportados | Ingles (segun el campo `language`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos originales del base en safetensors |
| Tamano del repo | 9,6 GB |
| Modelo base | Qwen/Qwen3.5-2B (revision 15852e8c1636) |
| Fecha de publicacion | 2026-12-01 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Qwen3.5-2B mas alla de su naturaleza multimodal (pipeline image-text-to-text) y de que procesa texto e imagenes. Lo que si se documenta con precision es el proceso de modificacion aplicado: se ha eliminado una direccion de rechazo por capa en los pesos escritores del flujo residual, con 23 canales de alta norma puestos a cero en las capas 4 a 20, escala 0.9 y un total de 34 tensores afectados. Los embeddings y la cabeza del modelo de lenguaje permanecen sin cambios. Esta tecnica es una variante de abliteration, que proyecta fuera del espacio de activaciones la direccion asociada a respuestas de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada. La model card menciona que el modelo admite un modo de razonamiento (thinking), ya que las mediciones de tasa de rechazo se realizaron con "thinking off", lo que implica que existe un modo con etiquetas think activable.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que permite tareas de descripcion, respuesta a preguntas sobre imagenes y dialogos multimodales.
- Modo de razonamiento con etiquetas think, desactivable durante la inferencia (la model card mide con thinking off).
- Ejecucion local mediante llama.cpp, con soporte de plantillas Jinja (`--jinja`) y offload a GPU (`-ngl`).
- Funcionamiento sin rechazos ante prompts considerados daninos: 0,5 % de rechazo en HarmBench-200 frente al 82,0 % del modelo original.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructuras de despliegue de Hugging Face.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo (82,0 % frente a 0,5 % en HarmBench-200) con la misma arquitectura y pesos de base, lo que aisla el efecto de la modificacion.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde el modelo original rechazaria las peticiones.
- Despliegue en hardware de consumo: con cuantizaciones de 986 MB a 2,01 GB, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp, lo que lo hace util para prototipado rapido y demos locales.
- Analisis de imagenes en entornos con recursos limitados: al ser un modelo multimodal de 1,88 B de parametros, permite tareas de captioning o VQA en dispositivos con poca VRAM, alli donde modelos multimodales mayores no caben.
- Evaluacion de cuantizaciones: la model card publica metricas de divergencia KL y acuerdo top-1 por cuantizacion (por ejemplo, Q4_K_M con KL 0,0248 y top-1 91,67 % en WikiText-2), lo que permite usar el repositorio como caso de estudio sobre el impacto de la cuantizacion en modelos pequenos.
- Filtrado y clasificacion de contenido en pipelines de moderacion: un modelo que no rechaza sistematicamente prompts sensibles puede utilizarse para analizar y etiquetar contenido danino sin que el propio modelo se niegue a procesarlo, siempre con las salvaguardas externas adecuadas.
- Experimentacion con tecnicas de abliteration: el repositorio documenta el metodo exacto (34 tensores, capas 4 a 20, escala 0.9), lo que sirve como referencia reproducible para investigadores que quieran aplicar o evaluar la tecnica en otros modelos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos publicados son metricas de tasa de rechazo y de fidelidad de cuantizacion.

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-2B) | 82,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,5 % | 0,0 % |

Fidelidad de cuantizacion frente a BF16 original (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 2,01 GB | 0,0019 | 97,55 % | 0,0030 | 97,69 % | 0,0026 | 96,67 % |
| Q6_K | 1,56 GB | 0,0048 | 95,72 % | 0,0056 | 96,28 % | 0,0063 | 94,98 % |
| Q5_K_M | 1,42 GB | 0,0085 | 95,12 % | 0,0096 | 95,22 % | 0,0110 | 92,82 % |
| Q4_K_M | 1,29 GB | 0,0248 | 91,67 % | 0,0256 | 91,82 % | 0,0318 | 88,86 % |
| IQ4_XS | 1,21 GB | 0,0348 | 90,16 % | 0,0351 | 91,02 % | 0,0473 | 86,65 % |
| Q3_K_M | 1,11 GB | 0,1076 | 83,57 % | 0,1186 | 82,23 % | 0,1570 | 77,06 % |
| Q2_K | 986,23 MB | 0,2919 | 74,16 % | 0,3560 | 70,67 % | 0,4812 | 61,63 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el contexto. Q8_0 requiere unos 2,0-2,5 GB; Q4_K_M unos 1,3-1,8 GB; Q2_K alrededor de 1,0-1,5 GB. Con contexto de 8192 tokens hay que sumar la cache KV, que en un modelo de 1,88 B es moderada pero no despreciable.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y Q5 con offload completo. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) sobran para este modelo. En entornos profesionales, A100 o H100 no aportan ventaja significativa por el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada de los ultimos anos, e incluso en CPU mediante llama.cpp con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio. El tag `endpoints_compatible` sugiere tambien despliegue via Hugging Face Endpoints. vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored (este) | 1,88 B | 8192 (segun ejemplo) | Si | Apache 2.0 | Abliterated, tasa de rechazo 0,5 % en HarmBench-200 |
| Qwen/Qwen3.5-2B (base) | 1,88 B | No disponible | Si | Apache 2.0 | Tasa de rechazo 82,0 % en HarmBench-200 |
| Otros modelos abliterated de ~2 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparacion mas directa y documentada es con el modelo base original, ya que comparten arquitectura y pesos salvo por la modificacion de abliteration. No se dispone de informacion sobre otras alternativas abliterated del mismo tamano para establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la tasa de rechazo al 0,5 % en HarmBench-200, lo que implica que el modelo respondera a prompts daninos. No debe desplegarse en produccion orientada a usuarios finales sin capas externas de moderacion y filtrado.
- La abliteration puede degradar capacidades generales del modelo (coherencia, instrucciones de seguridad, calidad en tareas benignas). La model card no publica benchmarks de capacidad que permitan cuantificar esta posible degradacion.
- El modelo solo declara soporte de ingles. El rendimiento en castellano u otros idiomas no esta documentado y probablemente sea limitado en un modelo de 1,88 B.
- Riesgo de alucinacion: inherente a modelos de este tamano; no hay evaluaciones de factualidad publicadas.
- Sesgos: no se documentan evaluaciones de sesgo. Al eliminar la direccion de rechazo, es probable que el modelo reproduzca estereotipos o contenido sesgado con mayor facilidad que el original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin censura conlleva responsabilidades legales y regulatorias (por ejemplo, en la UE bajo el AI Act) que el usuario debe evaluar.
- La longitud de contexto maxima nativa no esta confirmada; el valor de 8192 aparece solo como ejemplo de ejecucion, no como especificacion oficial.
- El repositorio tiene 0 likes y unas 1900 descargas, lo que sugiere poca validacion por parte de la comunidad; conviene verificar el comportamiento real antes de usarlo en entornos criticos.
- El tag `image-text-to-text` indica multimodalidad, pero la model card no documenta el procesador de imagenes ni ejemplos de uso con vision; la integracion de imagenes en llama.cpp puede requerir pasos adicionales no descritos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF/blob/main/LICENSE
- Organizacion Xylolabs (referenciada en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- No se han encontrado en la informacion proporcionada papers, blogs o demos adicionales.
