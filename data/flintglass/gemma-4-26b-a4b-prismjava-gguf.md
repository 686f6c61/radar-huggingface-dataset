# flintglass/Gemma-4-26B-A4B-PrismJava-GGUF

## Resumen

Gemma-4-26B-A4B-PrismJava-GGUF es la version cuantizada en formato GGUF del ajuste fino Gemma-4-26B-A4B-PrismJava (Wave 58), desarrollado por flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Se trata de un especialista en Java 21 (OpenJDK 21) entrenado exclusivamente con el corpus sintetico flintglass/PrismJava-Hard-Corpus y verificado mediante compilacion y ejecucion real con `javac --release 21 -Xlint:all -Werror` y `java -ea`.

El modelo parte de una arquitectura MoE (Mixture of Experts) con 25.233.142.046 parametros totales y en torno a 4B parametros activos, segun la nomenclatura A4B. El unico fichero distribuido en este repositorio es `Gemma-4-26B-A4B-PrismJava-Q4_K_M.gguf` (15,64 GB, cuantizacion Q4_K_M), pensado para despliegue con llama.cpp y Ollama. El repo completo ocupa 16,8 GB.

Su relevancia radica en que el ajuste mejora de forma medible la generacion de codigo Java 21 estricto respecto al modelo base: segun la model card, el Pass@1 en el conjunto hard_test (n=500) sube del 42,80% al 55,20% (+12,40 puntos), la tasa de compilacion sin warnings pasa del 66,0% al 84,8% y la longitud media de salida se reduce un 36,0% (de 1305,0 a 835,8 tokens). La licencia declarada es Apache-2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | En torno a 4B (denominacion A4B) |
| Longitud de contexto | No disponible (el quickstart usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible (tags de la ficha centrados en Java/OpenJDK) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismJava-Q4_K_M.gguf`, 15,64 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante adaptador PEFT LoRA (publicado por separado como flintglass/Gemma-4-26B-A4B-PrismJava) sobre el modelo base google/gemma-4-26b-a4b-it, una arquitectura MoE con 25,23 mil millones de parametros totales y aproximadamente 4B activos. La especializacion se realiza sobre flintglass/PrismJava-Hard-Corpus, un corpus sintetico generado con el propio modelo base y verificado en vivo con el compilador oficial OpenJDK 21 (`javac --release 21 -Xlint:all -Werror`) y ejecucion con `java -ea`, tanto en harness de tests visibles como en tests ocultos adversariales.

La seleccion de checkpoint se hace exclusivamente sobre el conjunto de validacion (`best_epoch=1`), sin contaminar con el conjunto de test. El ajuste no modifica el tokenizer ni la arquitectura base, solo los pesos; la distribucion GGUF incluida en este repositorio es la cuantizacion Q4_K_M del resultado. No se mencionan tecnicas adicionales como RLHF, DPO, decodificacion especulativa o attention lineal en la informacion proporcionada.

## Capacidades

- Generacion de codigo Java 21: clases de biblioteca estandar, records, interfaces selladas (sealed interfaces), pattern matching, streams, `java.util.concurrent` y `java.time`.
- Compilacion limpia: entrenado para producir codigo que compila bajo `javac --release 21 -Xlint:all -Werror` sin warnings.
- Verificacion de ejecucion: orientado a soluciones que pasan `java -ea` en harness de tests visibles y ocultos.
- Razonamiento multi-step aplicado a problemas de programacion complejos (conjunto Hard de la evaluacion).
- Salidas mas concisas que el modelo base (reduccion media del 36,0% en tokens generados).
- Conversacional: el tag `conversational` esta presente en la ficha del Hub.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Multilingue: no disponible.

## Casos de uso

- Generacion de clases Java 21 en pipelines de CI: el modelo produce codigo que compila con `-Xlint:all -Werror`, lo que reduce el numero de correcciones manuales antes de fusionar cambios en repositorios con compilacion estricta.
- Asistencia en migracion a Java 21: al estar entrenado con records, sealed interfaces y pattern matching, es adecuado para reescribir codigo legado hacia constructos modernos del lenguaje.
- Generacion de tests unitarios y harness con `java -ea`: la verificacion por ejecucion incluida en el entrenamiento lo hace util para producir codigo de test que compila y corre.
- Autocompletado de fragmentos en un IDE o servidor llama.cpp: con `llama-server` y `-c 8192` puede servirse como endpoint HTTP local en una estacion de desarrollo con GPU de consumo.
- Resolucion de problemas competitivos o ejercicios de algoritmos en Java: el modelo se evalua en un conjunto Hard con tests ocultos adversariales, un escenario equivalente a entornos de evaluacion automatica.
- Integracion en Ollama para equipos de desarrollo: la publicacion del GGUF permite `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismJava-GGUF:Q4_K_M` sin configuracion adicional.
- Formacion y evaluacion de investigacion sobre ajuste de MoE con datos sinteticos verificados por compilador: el repositorio documenta la distribucion de datos y los resultados frente al modelo base.

## Benchmarks y rendimiento

Resultados de la model card sobre `hard_test` (n=500, misma evaluacion para base y ajustado):

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| flintglass/Gemma-4-26B-A4B-PrismJava (26B MoE, 4B activos) | 55,20% | 84,8% | 78,2% | 55,2% | 835,8 |
| Base identico (google/gemma-4-26b-a4b-it) | 42,80% | 66,0% | 64,6% | 42,8% | 1305,0 |
| DeepSeek-V3.2 | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| Qwen3.6-35B-A3B | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |

Mejora declarada frente al modelo base: +12,40 puntos de Pass@1, +18,8 puntos de compilacion sin warnings, +13,6 puntos en tests visibles, +12,4 puntos en tests ocultos y -36,0% en longitud media de salida. La evaluacion es auto-contenida en la biblioteca estandar de Java 21; no cubre builds Maven/Gradle multi-modulo ni frameworks de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 15,64 GB, por lo que requiere aproximadamente 17-20 GB de memoria de GPU o memoria unificada considerando el contexto y overhead de llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100, H200 o GPUs profesionales con 24 GB o mas para contexto amplio; RTX 4090 (24 GB) y RTX 3090 (24 GB) admiten el modelo a 4-8K de contexto con margen.
- GPU de consumo: cabe en RTX 4090/3090 (24 GB) con el Q4_K_M; en tarjetas de 16 GB no cabe completamente y exigiria descarga a CPU o cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/Gemma-4-26B-A4B-PrismJava-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismJava-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 4B activos, el computo por token deberia acercarse al de un modelo de 4B activos, con cuello de botella principal en el ancho de banda de memoria (15,64 GB de pesos).
- Repositorio: 16,8 GB en disco.

## Comparativa con modelos similares

Comparativa dentro de la misma tarea (generacion de Java 21) segun los datos de la model card:

| Modelo | Parametros | Pass@1 (hard_test) | Compile sin warnings | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT | 31B densos | 55,40% | 79,0% | No disponible en esta ficha | google/gemma-4-31b-it |
| Gemma-4-26B-A4B-PrismJava | 26B MoE, 4B activos | 55,20% | 84,8% | Apache-2.0 | flintglass (GGUF y LoRA) |
| DeepSeek-V3.2 | No disponible | 35,00% | 73,4% | No disponible | deepseek/deepseek-v3.2 |
| Qwen3.8-27B | ~27B (segun nombre) | 32,80% | 53,4% | No disponible | qwen/qwen3.5-27b |
| Qwen3.6-35B-A3B | 35B MoE, 3B activos | 27,20% | 48,6% | No disponible | qwen/qwen3.5-35b-a3b |
| GPT-OSS-120B | ~120B | 25,20% | 43,8% | No disponible | openai/gpt-oss-120b |

Frente a Gemma-4-31B-IT, el ajuste PrismJava practicamente iguala el Pass@1 (55,20% frente a 55,40%) con un modelo MoE de 4B activos y menor longitud de salida (835,8 frente a 947,7 tokens), pero supera claramente la tasa de compilacion sin warnings (84,8% frente a 79,0%).

## Limitaciones y advertencias

- La evaluacion cubre exclusivamente clases auto-contenidas de la biblioteca estandar de Java 21; builds Maven/Gradle multi-modulo y frameworks como Spring o Netty quedan fuera de la distribucion evaluada y su rendimiento en esos entornos no esta medido.
- El corpus de entrenamiento es 100% sintetico, generado por el propio modelo base; esto puede introducir sesgos y patrones repetitivos derivados del generador y no cubre estilos de codigo de repositorios reales.
- Riesgo de alucinacion en APIs y paquetes no presentes en la biblioteca estandar, ya que el entrenamiento se centra en Java 21 puro.
- Los benchmarks son auto-reportados por el autor; no se dispone de replicacion independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y se creo el mismo dia de la consulta (30-12-2026); no hay evidencia de uso en produccion.
- Longitud de contexto formal del modelo: no disponible. El ejemplo de despliegue usa 8192 tokens, pero no se garantiza calidad a longitudes mayores.
- Idiomas soportados no especificados: aunque parte de un modelo conversacional, su ajuste se limita a codigo Java.
- Licencia Apache-2.0 declarada, pero se recomienda revisar tambien la licencia del modelo base google/gemma-4-26b-a4b-it antes de uso comercial.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; no se han publicado metricas del efecto de la cuantizacion sobre el Pass@1.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJava-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJava
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo comparado de referencia: https://huggingface.co/google/gemma-4-31b-it
