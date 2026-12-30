# flintglass/Gemma-4-E4B-PrismJava-GGUF

## Resumen

Gemma-4-E4B-PrismJava-GGUF es la distribucion en formato GGUF del ajuste fino Gemma-4-E4B-PrismJava (Wave 58) de flintglass, un especialista en Java 21 (OpenJDK 21) construido sobre el modelo base google/gemma-4-e4b-it. El autor lo publica bajo licencia Apache-2.0 y lo orienta a tareas de generacion y correccion de codigo Java moderno, con enfasis en compilacion sin avisos y ejecucion con aserciones activas.

El paquete GGUF pesa 5.3 GB en el repositorio y el archivo principal es Gemma-4-E4B-PrismJava-Q4_K_M.gguf (4.94 GB, cuantizacion Q4_K_M), pensado para su uso directo en llama.cpp y Ollama. Los pesos completos declarados en los metadatos del Hub son 7.463.013.674 parametros, aunque la nomenclatura E4B del modelo base indica un modelo de 4B efectivos.

La relevancia inmediata es la combinacion de una licencia permisiva (Apache-2.0), un corpus de entrenamiento verificado de forma activa con el compilador y las pruebas de OpenJDK 21, y una mejora medida en la tasa de aprobado Pass@1 sobre el modelo base (de 19,80% a 40,60%) en el conjunto de evaluacion del autor. Es un modelo recien publicado (30 de diciembre de 2026), sin descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-e4b-it; el autor no detalla la arquitectura) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del adaptador LoRA en el repositorio PEFT enlazado) |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura del modelo base mas alla de la referencia a google/gemma-4-e4b-it. Se trata de un ajuste fino mediante adaptador PEFT LoRA (publicado aparte en flintglass/Gemma-4-E4B-PrismJava) y posteriormente convertido a GGUF cuantizado en Q4_K_M. Los datos de entrenamiento proceden unicamente del dataset flintglass/PrismJava-Hard-Corpus, descrito como sintetico: generado con google/gemma-4-26b-a4b-it (tambien Apache-2.0) y verificado en vivo con OpenJDK 21 mediante `javac --release 21 -Xlint:all -Werror` y `java -ea`.

La seleccion de checkpoint fue estricta, basada solo en el conjunto de validacion (best_epoch=2). No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El corpus cubre clases Java 21 de la biblioteca estandar (records, interfaces selladas, pattern matching, streams, java.util.concurrent, java.time); quedan fuera de la distribucion evaluada las construcciones multi-modulo de Maven/Gradle y frameworks de terceros como Spring o Netty.

## Capacidades

- Generacion y correccion de codigo Java 21 (OpenJDK 21) con enfasis en compilacion sin avisos (`-Xlint:all -Werror`) y ejecucion con aserciones (`java -ea`).
- Razonamiento de codigo en dominios de la biblioteca estandar: records, interfaces selladas, pattern matching, streams, concurrencia (java.util.concurrent) y fechas/horas (java.time).
- Produccion de soluciones mas concisas: el autor reporta una reduccion del 47,2% en tokens de salida medios frente al modelo base (1562,9 -> 824,5).
- Conversacion multi-turno: el tag conversational aparece en los metadatos del Hub.
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion de clases Java 21 autocontenidas: el modelo esta entrenado con soluciones compiladas y ejecutadas con OpenJDK 21, por lo que es adecuado para producir clases independientes que reemplacen a un asistente generalista en tareas de generacion unitaria.
- Revision de codigo con foco en compilacion estricta: al haber sido entrenado con `-Xlint:all -Werror`, puede emplearse para detectar y corregir avisos de compilacion y lint en APIs de la biblioteca estandar.
- Asistencia en migracion a Java 21: util para reescribir codigo hacia records, interfaces selladas, pattern matching y streams con una tasa de compilacion sin avisos reportada del 76%.
- Autocompletado en entornos locales con recursos limitados: el GGUF Q4_K_M de 4,94 GB cabe en GPU de consumo, lo que permite desplegarlo en un portatil o estacion de trabajo para asistencia de codigo offline.
- Generacion de tests y ejercicios de Java 21: su entrenamiento sobre un corpus verificado con `java -ea` lo hace util para producir clases y pruebas que se ejecuten con aserciones activas en pipelines de integracion.
- Evaluacion de candidatos de codigo en pipelines de CI internos: su salida mas corta (824,5 tokens medios frente a 1562,9 del base) reduce el coste de compilacion y validacion en bucles automatizados.
- Regresiones controladas frente al modelo base: al estar documentada la comparativa base/ajustado con el mismo arnes, sirve como referencia en experimentos de destilacion y especializacion de codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (`n=500`, configuracion identica para base y modelo ajustado):

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| flintglass/Gemma-4-E4B-PrismJava (4B efectivos) | 40,60% | 76,0% | 62,0% | 40,6% | 824,5 |
| DeepSeek-V3.2 | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| Qwen3.6-35B-A3B | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |
| Gemma-4-E4B-IT (base identico) | 19,80% | 47,2% | 35,8% | 19,8% | 1562,9 |

Mejora declarada del ajuste frente al base: +20,80 puntos en Pass@1 (19,80% -> 40,60%) y reduccion del 47,2% en tokens de salida medios. Otros benchmarks (MMLU, HumanEval, GSM8K) no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 5-6 GB considerando pesos (4,94 GB) y cache de contexto; con contexto de 8192 la memoria total puede acercarse a 7-8 GB.
- GPU recomendadas: el tamano permite GPUs de consumo de 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o RTX 4090 para mayor contexto y velocidad. Tambien cabe en GPUs de datacenter (A100, H100) aunque estas estan sobredimensionadas para un modelo de 4B efectivos.
- Compatibilidad con GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M; en tarjetas de 6 GB puede requerir contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/Gemma-4-E4B-PrismJava-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismJava-GGUF:Q4_K_M`). No se publican instrucciones para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de ejecucion en CPU: viable con llama.cpp dado el tamano Q4_K_M, aunque sin datos de rendimiento publicados.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | All-Java 21 Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Gemma-4-E4B-PrismJava-GGUF | 7,46B totales / 4B efectivos | no disponible | 40,60% | Apache-2.0 | GGUF en Hub, PEFT LoRA en Hub |
| DeepSeek-V3.2 | no disponible | no disponible | 35,00% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 32,80% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 55,40% | no disponible | no disponible |
| Gemma-4-E4B-IT (base) | 4B efectivos | no disponible | 19,80% | no disponible | no disponible |

Nota: la comparativa procede del arnes del autor y solo mide el dominio especifico de Java 21 de biblioteca estandar; no debe extrapolarse a tareas generales.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y se limitan a clases Java 21 autocontenidas; quedan fuera Maven/Gradle multi-modulo y frameworks de terceros (Spring, Netty).
- El entrenamiento es sintetico, generado con google/gemma-4-26b-a4b-it: puede heredar sesgos o errores del modelo generador en APIs menos comunes.
- Riesgo de alucinacion en APIs no cubiertas o en dependencias de terceros, al no haber visto ejemplos verificados de esas distribuciones.
- Longitud de contexto e idiomas no documentados: la ventana maxima real y el soporte multilingue no pueden confirmarse.
- El ajuste es de dominio estrecho (Java 21): el rendimiento en otras tareas de codigo o lenguajes puede degradarse respecto al modelo base.
- No se han verificado en la informacion disponible las cuantizaciones adicionales al Q4_K_M, lo que limita el control de precision/rendimiento en desplegues.
- Aunque la licencia es Apache-2.0, el corpus sintetico proviene de un modelo generador cuya licencia y terminos deben revisarse por separado antes de uso comercial en casos de alto riesgo.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta: no hay evidencia independiente de su comportamiento en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJava-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJava
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Perfil del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
- Paper: no disponible
