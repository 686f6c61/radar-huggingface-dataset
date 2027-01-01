# floxoris/harmony-v3.1

## Resumen

Harmony v3.1 es un modelo de clasificacion de texto para deteccion de toxicidad y lenguaje abusivo, desarrollado por el usuario floxoris y publicado en Hugging Face con licencia Apache 2.0. Se trata de un ajuste fino (fine-tune) sobre su predecesor, floxoris/harmony-v3, que a su vez deriva del checkpoint XLM-RoBERTa. El modelo emite una probabilidad `p(toxic)` por cada mensaje, con una etiqueta binaria resultado de comparar dicha probabilidad con un umbral de decision almacenado en el repositorio.

El problema que resuelve es un fallo tipico de los clasificadores de toxicidad: confundir tacos leves o jerga (por ejemplo, «имба», «заебись», «ема» o «бля, опять упал сервер») con abuso real. En v3, estas frases puntuaban con probabilidades de toxicidad entre 0,95 y 0,99; v3.1 reduce esos falsos positivos mientras mantiene la deteccion de insultos genuinos como «ты идиот» (0,9912). Es relevante ahora porque la moderacion de comunidades de chat en ruso y ucraniano exige separar la jerga informal de la agresion real, algo que este ajuste ataca de forma explicita y medible con sondas de comportamiento.

El modelo cuenta con 29 194 394 parametros segun los metadatos del Hub (la model card declara ~278M, diferencia que conviene verificar), una longitud maxima de entrada de 256 tokens y un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (XLMRobertaForSequenceClassification) |
| Parametros totales | 29 194 394 segun metadatos del Hub; ~278M segun la model card (dato discrepante, no disponible un valor confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (maximo de entrada, con truncado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) y ucraniano (uk); cobertura en ucraniano mas debil que en ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

Ficheros del repositorio: `config.json`, `model.safetensors`, `tokenizer.json`, `sentencepiece.bpe.model`, `tokenizer_config.json`, `threshold.txt` y, si procede, `metrics.json`.

## Arquitectura y entrenamiento

La arquitectura es un transformer basado en XLM-RoBERTa con cabeza de clasificacion de secuencias (`XLMRobertaForSequenceClassification`). La salida son dos logits que, pasados por softmax, dan la probabilidad de toxicidad `p(toxic)`; la etiqueta se asigna comparando esa probabilidad con el umbral calibrado en `threshold.txt`. Las etiquetas son `0` = seguro o no abusivo y `1` = toxico o abusivo.

El ajuste fino sobre Harmony v3 se realizo con datos adicionales: 500 ejemplos sinteticos de lenguaje soez benigno (`safe_profanity.jsonl`), con frases como «имба», «заебись», «ема», «ля отака у тя», «ебабабаб», «это первая версия ало» o «бля, опять упал сервер»; negativos dificiles manuales (lenguaje soez inofensivo curado); positivos dificiles curados («ты идиот», «заткнись», «ты дурак»); y el dataset `IvanFed/russian-toxic-comments-multilabel`, mapeado a etiqueta 1 cuando se cumple `profanity OR threat OR illegal`. El entrenamiento fue conservador: 2 epocas, tasa de aprendizaje de 5e-6 y semilla 42, con el objetivo de no degradar el comportamiento general de toxicidad aprendido en v3. No se reporta data de preentrenamiento original ni uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de toxicidad: genera `p(toxic)` y una etiqueta `safe`/`toxic` a partir de un umbral calibrado.
- Discriminacion entre tacos o jerga benigna y abuso real, con sondas antes/despues documentadas en la model card.
- Deteccion de insultos y agresiones directas: «ты идиот» puntua 0,9912 en v3.1; «закрий рот, дебіл» puntua 0,7275.
- Soporte multilingue limitado a ruso y ucraniano.
- Cabeza de clasificacion para 2 clases; no es un generador de texto.
- No soporta tool calling, colaboracion con agentes ni razonamiento multi-paso: es un clasificador, no un LLM generativo.
- Uso indicado como primera pasada de moderacion, con revision humana posterior.

## Casos de uso

- Moderacion de chat en Telegram o Discord: el modelo clasifica cada mensaje con `p(toxic)` y un umbral calibrado; al separar la jerga de los tacos benignos ("имба", "заебись") puede marcar solo mensajes abusivos y derivar los dudosos a revision humana con flujo de apelacion, reduciendo friccion en comunidades donde la jerga es habitual.
- Revision previa de comentarios en foros en ruso: sirve como filtro de baja latencia (entrada de hasta 256 tokens) para priorizar la cola de revision humana, en lugar de bloquear automaticamente.
- Entrenamiento de pipelines de moderacion multicapa: se integra con `text-embeddings-inference` o con `transformers` via `AutoModelForSequenceClassification`, y su umbral pode recalibrarse segun la distribucion de cada chat para ajustar falsos positivos y negativos.
- Monitorizacion de comunidades de jugadores: los casos de jerga de gamer ("имба", "заебись") que v3 marcaba como toxicos con 0,95–0,99 dejan de activar alertas, lo que permite usar el clasificador en chats donde el vocabulario soez es normativo sin inundar de avisos.
- Investigacion sobre sesgo y calibracion en clasificadores de toxicidad: la model card documenta sondas antes/despues, umbral y metricas; es material adecuado para reproducir experimentos (2 epocas, lr 5e-6, semilla 42) y analizar el compromiso entre profanidad y abuso.
- Etiquetado auxiliar de datos para moderacion en ucraniano y ruso: puede usarse como preetiquetador de "seguro" en corpus de chat, siempre con revision humana dado su menor rendimiento en ucraniano.

## Benchmarks y rendimiento

La informacion disponible incluye sondas de comportamiento, no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Se recogen a continuacion las probabilidades `p(toxic)` documentadas en la model card (v3 frente a v3.1):

| Entrada | v3 | v3.1 | Etiqueta v3.1 |
|---|---:|---:|---|
| «спасибо» | 0,0002 | 0,0045 | safe |
| «убери телефон» | 0,0003 | 0,0090 | safe |
| «ты молодец» | ~0,01 | 0,0112 | safe |
| «ема» | ~0,99 | 0,0295 | safe |
| «это первая версия ало» | alto | 0,0129 | safe |
| «заебись» | ~0,99 | bajo* | safe |
| «имба» | ~0,97 | bajo* | safe |
| «бля, опять упал сервер» | alto | bajo* | safe |
| «ты идиот» | ~0,99 | 0,9912 | toxic |
| «закрий рот, дебіл» | ~0,99 | 0,7275 | toxic |

\* La model card indica que los valores exactos dependen de la ejecucion final del ajuste; recomienda comprobar la salida de las sondas en local. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 29 194 394 parametros en fp32, el calculo orientativo es de unos 117 MB de pesos, mas los activos de atencion para secuencias de 256 tokens; si el conteo real fuese el de la model card (~278M), los pesos en fp32 ocuparian alrededor de 1,1 GB.
- En tarjetas consumer cabe con holgura incluso en fp32: cualquier GPU dedicada moderna, y en CPU tambien es viable para inferencia por lotes pequenos.
- GPU recomendadas: no hay requisitos declarados; al ser un clasificador pequeno, tarjetas como RTX 3060, RTX 4090 o GPUs de datacenter (A100, H100) no suponen cuello de botella.
- Despliegue: compatible con `transformers`, `safetensors` e `text-embeddings-inference` segun las etiquetas del Hub. No se indican adaptadores para vLLM, llama.cpp ni Ollama, que tampoco son necesarios para un clasificador de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se conocen en la informacion proporcionada modelos comparables con especificaciones verificables; como referencia, el propio predecesor documentado en la model card:

| Aspecto | Harmony v3 | Harmony v3.1 |
|---|---|---|
| Base | xlm-roberta-base | floxoris/harmony-v3 (fine-tune) |
| Datos | ~30k mixtos | +500 ejemplos sinteticos de profanidad benigna y toxicidad equilibrada |
| «имба» | ~0,97 → toxic | bajo → safe |
| «заебись» | ~0,99 → toxic | bajo → safe |
| «ема» | ~0,99 → toxic | safe |
| «ты идиот» | ~0,99 → toxic | ~0,99 → toxic |
| «закрий рот, дебіл» | ~0,99 → toxic | ~0,73 → toxic |
| Umbral | 0,40 | recalibrado, ver `threshold.txt` |

No disponible para el resto de alternativas (benchmarks frente a modelos externos de toxicidad, disponibilidad de pesos, etc.).

## Limitaciones y advertencias

- Frontera difusa entre profanidad y abuso: algunos tacos agresivos pueden seguir marcandose o escaparse.
- Cobertura en ucraniano mas debil que en ruso, porque la mayor parte de los datos originales de toxicidad es en ruso.
- Dependencia del contexto: el sarcasmo, la ironia, los insultos entrecomillados y las bromas de grupo son dificiles para un clasificador binario.
- Obfuscacion no cubierta: leetspeak, letras espaciadas ni sustituciones con emojis.
- Conjunto de ajuste pequeno: 500 ejemplos sinteticos cubren casos concretos de jerga, no todas las frases posibles de profanidad benigna.
- Umbral dependiente de los datos: la model card recomienda recalibrar o, como minimo, comprobar su comportamiento en la distribucion real del chat.
- Riesgo de alucinacion no aplica (no es generativo) pero el modelo puede emitir falsos positivos y falsos negativos con seguridad alta.
- No usar para prohibiciones o sanciones automaticas sin revision humana, ni para decisiones legales, de contratacion o crediticias.
- No detecta spam, fraude ni amenazas como categorias separadas.
- Documentos largos truncados a 256 tokens.
- La model card no declara sesgos demograficos especificos, pero no hay datos de evaluacion de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial con atribucion; conviene revisar los terminos de los datasets de ajuste citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/floxoris/harmony-v3.1
- Modelo base: https://huggingface.co/floxoris/harmony-v3
- Dataset citado: https://huggingface.co/datasets/IvanFed/russian-toxic-comments-multilabel
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la busqueda web disponible.
