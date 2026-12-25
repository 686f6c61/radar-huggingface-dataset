# jamescaden/DudZ-Kestrel-Quality-Compact-Lite-Experimental

## Resumen

DudZ Kestrel Quality, Compact y Lite (Experimental) es un conjunto de tres checkpoints GGUF de caracter experimental publicados por el usuario jamescaden (DudZ) sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo nuevo desde cero, sino una adaptacion de pesos del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts con 35B de parametros totales y 3B activos) con la proyeccion de salida modificada, pesos de draft integrados y precision de expertos y lookup alterada.

Los tres ficheros (Quality v1.3, Compact v1.4 y Lite v1.6) corresponden a checkpoints historicos de un estudio comparativo interno del autor y se ofrecen para reproducir comparaciones con una version antigua del stack de inferencia. El autor indica explicitamente que la version vigente es otro repositorio (Kestrel), por lo que estos ficheros deben tratarse como material de investigacion local y no como una release estable.

Su relevancia es limitada pero concreta: demuestran una via de compresion agresiva (hasta 13,8 GB para un modelo de 56,4B de parametros en el Hub) con soporte de decodificacion especulativa mediante draft tokens integrados, alcanzando 250-283 tokens/s de decodificacion en una RTX 5090 segun las mediciones del propio autor. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B (arquitectura qwen4exp en GGUF) |
| Parametros totales | 56.376.690.560 (56,4B segun metadatos del Hub) |
| Parametros activos | 3B (indicado en el nombre del modelo base, Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Lite usa IQ2_XXS en gate y up projections, IQ2_XS en down projections y conserva la cabeza de salida entrenada; Quality y Compact usan otras combinaciones de cuantizacion no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere soporte para la arquitectura qwen4exp y tipos de tensor mixtos) |

Variantes incluidas en el repositorio:

| Checkpoint | Tamano (GB) | Test local /200 | GSM8K /1.319 | Decode (tokens/s) | Carga (s) |
|---|---:|---:|---:|---:|---:|
| Quality 1.3 | 17,949 | 175 | 1.255 | 277,32 | 5,40 |
| Compact 1.4 | 15,986 | 162 | 1.240 | 282,70 | 5,93 |
| Lite 1.6 | 13,839 | 159 | 1.163 | 251,35 | 3,16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos por token. DudZ no entrena desde cero: adapta la proyeccion de salida, integra pesos de draft para decodificacion especulativa y modifica la precision de los expertos y de las tablas de lookup. Los tres checkpoints difieren entre si en las elecciones de cuantizacion aplicadas a expertos y proyecciones.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO; el autor describe los ficheros como conversiones con perdida (lossy) para investigacion local. La innovacion tecnica destacable es el uso de hasta dos draft tokens integrados en el propio GGUF, lo que permite decodificacion especulativa sin un modelo draft separado, junto con pesos de lookup alojados en memoria del sistema.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matematico de nivel escolar: el autor reporta 1.255/1.319 en GSM8K para la variante Quality.
- Resolucion de preguntas de conocimiento general: 175/200 en el test local del autor para Quality.
- Decodificacion especulativa con hasta dos draft tokens integrados en el propio fichero GGUF.
- Inferencia en texto puro: no requiere pesos de referencia separados ni proyector de vision.
- Soporte de tool calling, agentes, thinking mode, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de tecnicas de cuantizacion: los tres checkpoints permiten medir el compromiso entre tamano (13,8 a 17,9 GB), velocidad de carga y precision en GSM8K y en un test local de 200 preguntas, usando el mismo modelo base.
- Investigacion en decodificacion especulativa: los draft tokens integrados permiten estudiar el impacto de la decodificacion especulativa en throughput (251-283 tokens/s segun el autor) sin gestionar un modelo draft externo.
- Despliegue en entornos con VRAM limitada: la variante Lite (13,8 GB) cabe en GPUs de consumo de 16 GB o superiores y arranca en 3,16 s, lo que facilita prototipos rapidos de generacion de texto.
- Reproduccion de experimentos con stacks antiguos: el autor indica que estos ficheros sirven para reproducir comparaciones con la version anterior de su runtime de inferencia.
- Benchmarking de runtimes GGUF: al requerir soporte para la arquitectura qwen4exp y tipos de tensor mixtos, sirven para validar implementaciones de llama.cpp modificadas frente a cargadores estandar.
- Estudio de conversiones con perdida: la cuantizacion IQ2_XXS/IQ2_XS de la variante Lite permite analizar la degradacion de calidad en modelos MoE de gran tamano comprimidos a menos de 4 bits por parametro.

## Benchmarks y rendimiento

Datos reportados por el autor (evaluacion estricta original, sin revision adicional ni votacion):

| Modelo | Test local /200 | GSM8K /1.319 | Decode (tokens/s) | Carga (s) |
|---|---:|---:|---:|---:|
| Kestrel Quality 1.3 | 175 | 1.255 | 277,32 | 5,40 |
| Kestrel Compact 1.4 | 162 | 1.240 | 282,70 | 5,93 |
| Kestrel Lite 1.6 | 159 | 1.163 | 251,35 | 3,16 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible. El autor advierte que ninguno de los tres modelos alcanza su objetivo local del 95 % en el test de 200 preguntas y que estos resultados no implican una posicion en leaderboards.

## Requisitos de hardware

- VRAM estimada: entre 13,8 GB (Lite) y 17,9 GB (Quality) solo para los pesos; a ello hay que sumar la KV cache y el contexto, cuyo tamano no esta disponible.
- GPU de referencia del autor: RTX 5090. Encaja tambien en GPUs de consumo de 16 GB o mas para Lite y Compact; Quality requiere alrededor de 18 GB, por lo que una RTX 4090 (24 GB) seria suficiente.
- Los pesos de lookup se alojan en memoria del sistema segun el autor, por lo que se recomienda RAM suficiente ademas de la VRAM.
- Runtime: requiere una version modificada de llama.cpp con soporte para la arquitectura qwen4exp y tipos de tensor mixtos; otros cargadores pueden seguir una ruta de ejecucion distinta. El runtime no se incluye en el repositorio.
- Throughput medido por el autor: 251-283 tokens/s de decodificacion en RTX 5090 con las optimizaciones locales.
- Opciones de despliegue adicionales como vLLM, Ollama o TGI: no disponible (el formato GGUF y la arquitectura experimental limitan las alternativas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DudZ Kestrel Lite 1.6 | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hub |
| DudZ Kestrel Quality 1.3 | 56,4B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hub |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | Hub de Qwen |
| jamescaden/Kestrel (version vigente) | no disponible | no disponible | no disponible en la informacion proporcionada | Hub |

No se dispone de datos de modelos comparables de terceros con los que contrastar rendimiento, por lo que la comparativa se limita al modelo base y a la version vigente del mismo autor.

## Limitaciones y advertencias

- Los tres modelos son experimentales y el autor recomienda usar el repositorio Kestrel vigente en su lugar.
- No ninguno alcanza el objetivo local del 95 % de acierto: Quality obtiene 175/200, Compact 162/200 y Lite 159/200.
- La cuantizacion es con perdida (IQ2_XXS e IQ2_XS en Lite), lo que degrada la calidad frente al modelo base; GSM8K cae de 1.255 a 1.163 entre Quality y Lite.
- Requiere un runtime modificado de llama.cpp con soporte qwen4exp; cargadores convencionales pueden no funcionar o ejecutar una ruta distinta con resultados diferentes.
- Los resultados de velocidad dependen de optimizaciones locales y de una RTX 5090, por lo que no son extrapolables sin ajuste.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluacion publicada fuera de los tests del autor.
- Idiomas soportados: no disponible; la model card no detalla cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Las claves privadas y el encoder de DudZ no se incluyen; los ficheros se distribuyen con `SHA256SUMS.txt` para verificacion de integridad.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse el NOTICE y la licencia del modelo base.

## Enlaces

- Repositorio principal: https://huggingface.co/jamescaden/DudZ-Kestrel-Quality-Compact-Lite-Experimental
- Version vigente del autor: https://huggingface.co/jamescaden/Kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
