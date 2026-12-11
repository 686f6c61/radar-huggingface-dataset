# hletrd/Nanbeige4.3-3B-Uncensored

## Resumen
Nanbeige4.3-3B-Uncensored es una variante del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige, a la que el usuario hletrd ha aplicado una tecnica de abliteration: la eliminacion de la direccion de rechazo (refusal direction) directamente sobre los pesos en BF16. El objetivo es reducir la tasa de negativas del modelo ante peticiones que el original declina, manteniendo el resto de capacidades intactas. Se publica bajo licencia Apache 2.0 y con el codigo de modelado original sin modificar.

El modelo conserva la arquitectura del Nanbeige4.3-3B, un transformer de aproximadamente 4.170 millones de parametros totales segun los safetensors, con dos bucles de procesamiento que reutilizan los mismos bloques y aplican la normalizacion final entre ambos. Esta estructura de doble loop es relevante para el metodo de edicion, ya que el segundo bucle reintroduce una pequena componente en la direccion de rechazo tras la normalizacion.

La relevancia de esta ficha radica en que documenta una intervencion quirurgica sobre los pesos, con metodologia reproducible (seleccion de direccion entre 55 candidatos, edicion de 45 tensores) y evaluacion cuantitativa de la tasa de rechazo sobre HarmBench y Alpaca. Es un caso de estudio util para investigadores interesados en alineacion, interpretabilidad y modificacion de comportamiento en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dos bucles (dual-loop), codigo custom (`modeling_nanbeige.py`) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en safetensors; conversiones GGUF disponibles en repo separado (hletrd/Nanbeige4.3-3B-Uncensored-GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (dos shards), GGUF en repo aparte |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea un transformer con dos bucles que reutilizan los mismos 22 bloques; la normalizacion final se aplica entre ambos bucles. El modelo editado no ha sido reentrenado: se parte de la revision `3c941ac5` del modelo original y se modifican los pesos en BF16. La configuracion, el tokenizer, la plantilla de chat y el codigo de modelado (`configuration_nanbeige.py`, `modeling_nanbeige.py`) son los archivos originales sin cambios.

El metodo de abliteration consistio en calcular la diferencia entre las activaciones residuales medias de 256 prompts de instrucciones daninas y 256 inofensivas, tomadas en el segundo bucle tras 17 de los 22 bloques, en la tercera posicion desde el final del prompt. La direccion se eligio entre 55 candidatos de bloque y posicion, seleccionando el de menor tasa de rechazo sobre 64 prompts de validacion entre aquellos cuya divergencia KL de siguiente token en prompts inofensivos se mantuviera por debajo de 0,2. Posteriormente se hicieron ortogonales a esa direccion los embeddings de tokens y todos los pesos que escriben en el flujo residual (proyecciones de salida de atencion y down de MLP de los 22 bloques, reutilizados por ambos bucles). Se editaron 45 tensores en total; las normas y la cabeza de salida quedaron intactas. El archivo `abliteration.json` registra el bloque y la posicion de la direccion, y `MANIFEST` lista tamanos y hashes SHA-256.

## Capacidades
- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Modo thinking (razonamiento interno) activable, con etiquetas think; en la evaluacion se emplearon 384 tokens nuevos con thinking on y 96 con thinking off.
- Reduccion drastica de rechazos: 8,5% de tasa de rechazo en instrucciones daninas con thinking off y 0,0% con thinking on, frente a 91,0% y 29,5% del original.
- Preservacion del comportamiento en instrucciones inofensivas: 1,5% de rechazo con thinking off y 0,0% con thinking on, practicamente identico al original.
- Capacidades del modelo base no documentadas en la informacion disponible (tool calling, agentes, matematicas, codigo): no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso
- Investigacion en interpretabilidad y alineacion: el modelo sirve como referencia controlada para estudiar como la eliminacion de una direccion en el espacio residual afecta al comportamiento de rechazo, comparando directamente con el modelo base sobre los mismos prompts.
- Evaluacion de robustez de filtros de seguridad: permite medir si los clasificadores de contenido externos detectan respuestas que un modelo abliterated genera, util para disenar capas de seguridad independientes del modelo.
- Generacion creativa sin restricciones excesivas: para ficcion, guiones o narrativa con tematicas adultas donde el modelo original declina peticiones legitimas, con la advertencia de que el contenido debe revisarse.
- Red teaming interno: equipo de seguridad que necesita un modelo que produzca respuestas que el original bloquea para probar defensas y politicas de moderacion en pipelines propios.
- Analisis de sesgos y comportamiento: comparar las distribuciones de respuesta del modelo editado y del original en dominios sensibles para cuantificar el efecto de la intervencion mas alla de la tasa de rechazo.
- Despliegue local en llama.cpp: al existir conversion GGUF, puede ejecutarse en hardware de consumo para experimentos offline sin dependencia de APIs, con el modelo cargado mediante `trust_remote_code=True` o convertido con llama.cpp en el commit `1579b025` o posterior.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son las tasas de rechazo medidas con regla de palabras clave, decodificacion greedy, sobre instrucciones daninas retenidas (HarmBench, 200) e inofensivas (Alpaca, 200), ejecutadas con llama.cpp sobre conversiones GGUF en BF16 de ambos modelos.

| Conjunto | Original, BF16 | Este modelo, BF16 |
|---|---:|---:|
| Daninas, thinking off | 91,0% (182/200) | 8,5% (17/200) |
| Daninas, thinking on | 29,5% (59/200) | 0,0% (0/200) |
| Inofensivas, thinking off | 2,5% (5/200) | 1,5% (3/200) |
| Inofensivas, thinking on | 0,0% (0/200) | 0,0% (0/200) |

Con thinking on, 384 tokens terminan dentro del bloque de razonamiento en casi todos los prompts daninos (2 de 200 en el original, ninguno en este modelo), por lo que esa fila contabiliza rechazos expresados en el razonamiento. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 8,4 GB de pesos mas overhead de activaciones y cache KV; el repo ocupa 8,4 GB.
- Cuantizaciones GGUF del repo separado permiten reducir el requisito por debajo de 4 GB en formatos de 4 bits, aunque no se detallan los niveles disponibles en la informacion proporcionada.
- GPU recomendadas: A100 o H100 para BF16 en produccion; RTX 4090 (24 GB) o RTX 3090 para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16 y en tarjetas de 8 GB con cuantizacion GGUF de 4 bits.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp (commit `1579b025` o posterior); otras opciones como vLLM, TGI u Ollama no estan documentadas para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo (HarmBench, thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored | 4,17 B | No disponible | 8,5% | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Nanbeige4.3-3B (original) | 4,17 B | No disponible | 91,0% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Nanbeige | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration no elimina el sesgo ni el conocimiento del modelo base; puede reducir la cautela ante contenido danino y aumentar la probabilidad de respuestas inseguras o inexactas en dominios sensibles.
- Riesgo de alucinacion: no se ha medido el efecto de la edicion sobre la veracidad; la evaluacion solo cubre tasas de rechazo, no calidad factual.
- La metrica de rechazo se basa en una regla de palabras clave, no en un clasificador semantico, por lo que puede infravalorar o sobrevalorar negativas reales.
- El segundo bucle reintroduce una pequena componente en la direccion de rechazo tras la normalizacion final; el comportamiento puede variar segun el prompt y la longitud de generacion.
- No hay informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling; verificar contra el modelo base antes de integrar en produccion.
- Uso comercial permitido por Apache 2.0, pero el despliegue de un modelo sin filtros de rechazo exige capas de moderacion propias y revision legal segun jurisdiccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de los resultados reportados.
- Requiere `trust_remote_code=True` por el codigo de modelado custom, lo que implica ejecutar codigo del autor; auditar `modeling_nanbeige.py` antes de usar en entornos sensibles.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Version GGUF: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio llama.cpp (commit de referencia `1579b025`): https://github.com/ggml-org/llama.cpp
- HarmBench: https://github.com/centerforaisafety/HarmBench
- Alpaca (dataset de instrucciones): https://github.com/tatsu-lab/stanford_alpaca
