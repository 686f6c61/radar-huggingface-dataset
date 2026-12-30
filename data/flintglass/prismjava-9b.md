# flintglass/PrismJava-9B

## Resumen

PrismJava-9B es un adaptador LoRA PEFT (Wave 58) desarrollado por flintglass sobre el modelo denso Qwen/Qwen3.5-9B, especializado en Java 21 (OpenJDK 21). Su objetivo es mejorar la generacion de codigo Java moderno que compile sin avisos bajo `javac --release 21 -Xlint:all -Werror` y pase pruebas de ejecucion con `java -ea`, un filtro sensiblemente mas estricto que la correccion funcional habitual.

El adaptador se entrena exclusivamente con el corpus sintetico flintglass/PrismJava-Hard-Corpus, verificado en vivo contra el compilador y el ejecutor de OpenJDK 21. Frente a su modelo base identico (Qwen/Qwen3.5-9B), eleva el Pass@1 en Java 21 del 13,2 % al 29,0 % (+15,8 puntos), la tasa de compilacion sin avisos del 40,8 % al 57,8 % y reduce un 22,7 % los tokens de salida medios (de 966,5 a 747,3).

Es relevante porque demuestra que un adaptador de 0,2 GB sobre un modelo denso de 9B puede acercarse a modelos mucho mayores (DeepSeek-V3.2 con 35,0 % o Qwen3.8-27B con 32,8 %) en una tarea de codigo fuertemente restringida, con licencia Apache-2.0 y distribucion completa de pesos en formato PEFT, ademas de una version GGUF Q4_K_M publicada para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9B (modelo base); tamano del adaptador no disponible (repo de 0,2 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,29 GB) en la version standalone; tipos adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT montado sobre Qwen/Qwen3.5-9B, un transformer denso de 9B parametros. El adaptador se entrena sobre flintglass/PrismJava-Hard-Corpus, un corpus sintetico generado con el modelo Apache-2.0 google/gemma-4-26b-a4b-it y filtrado mediante ejecucion real: cada solucion se compila con `javac --release 21 -Xlint:all -Werror` y se ejecuta con `java -ea` frente a arneses de prueba visibles y ocultos adversariales.

La seleccion de checkpoint es estricta y solo usa el conjunto de validacion (`best_epoch=1`), sin fuga de datos de test. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO; la informacion disponible solo indica generacion sintetica con gemma-4-26b-a4b-it y verificacion con OpenJDK 21. La evaluacion cubre clases de la biblioteca estandar de Java 21 (records, sealed interfaces, pattern matching, streams, `java.util.concurrent`, `java.time`); los builds Maven/Gradle multimodulo y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo Java 21 conforme a la biblioteca estandar: records, sealed interfaces, pattern matching, streams, concurrencia y `java.time`.
- Compilacion sin avisos bajo `javac --release 21 -Xlint:all -Werror` (57,8 % de tasa en la evaluacion).
- Resolucion de problemas de codigo con pruebas visibles y ocultas adversariales (Pass@1 del 29,0 %).
- Reduccion de la verbosidad en las respuestas: 747,3 tokens medios frente a 966,5 del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en Java 21.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de clases Java 21 en pipelines de CI: el modelo esta entrenado para emitir codigo que pase `-Xlint:all -Werror`, lo que reduce las iteraciones de correccion en etapas de compilacion estricta.
- Asistente de migracion a Java 21: resulta adecuado para reescribir codigo hacia records, sealed interfaces y pattern matching, ya que esas construcciones forman parte del corpus verificado.
- Correccion de ejercicios con pruebas ocultas: su entrenamiento con arneses adversariales lo hace util en entornos de evaluacion automatizada de codigo Java.
- Generacion de utilidades de concurrencia: el corpus cubre `java.util.concurrent`, por lo que es aplicable a tareas de sincronizacion y ejecucion paralela en la biblioteca estandar.
- Prototipado de logica de negocio con `java.time`: el modelo cubre la API de fechas y horas de Java 21, adecuada para calculos temporales y validaciones.
- Despliegue local con Ollama o llama.cpp: la version GGUF Q4_K_M de 5,29 GB permite integrar el modelo en flujos de desarrollo sin GPU dedicada o con VRAM limitada.
- Reduccion de coste por token: con un 22,7 % menos de tokens de salida medios que el modelo base, es adecuado para entornos con presupuesto de inferencia ajustado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `hard_test` (n=500, mismo conjunto para base y adaptador):

| Modelo | All-Java 21 Pass@1 | Compilacion sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 55,40 % | 79,0 % | 76,8 % | 55,4 % | 947,7 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 35,00 % | 73,4 % | 60,8 % | 35,0 % | 954,7 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,80 % | 53,4 % | 46,0 % | 32,8 % | 1137,4 |
| PrismJava-9B (9B denso) | 29,00 % | 57,8 % | 43,6 % | 29,0 % | 747,3 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 27,20 % | 48,6 % | 39,4 % | 27,2 % | 1208,3 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 25,20 % | 43,8 % | 41,6 % | 25,2 % | 1792,7 |
| Base identico (Qwen/Qwen3.5-9B) | 13,20 % | 40,8 % | 25,4 % | 13,2 % | 966,5 |

Deltas propios del adaptador respecto al base: +15,80 puntos en Pass@1, +17,0 puntos en compilacion sin avisos (40,8 % a 57,8 %), +18,2 puntos en visibles (25,4 % a 43,6 %), +15,8 puntos en ocultas (13,2 % a 29,0 %) y -22,7 % en tokens de salida medios (966,5 a 747,3). No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para el modelo mergeado de 9B: aproximadamente 18-19 GB en bf16/fp16, unos 10-12 GB en cuantizacion de 8 bits y alrededor de 6 GB con el GGUF Q4_K_M de 5,29 GB publicado.
- GPU recomendadas: A100 40/80 GB, H100 para bf16 y alto throughput; L4, A10G o RTX 4090 para cuantizaciones de 8 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y holgadamente en RTX 3090/4080 en Q4_K_M; en GPUs de 8 GB es posible solo con cuantizaciones agresivas o descarga parcial a CPU.
- Opciones de despliegue: vLLM y Transformers con PEFT para el adaptador; llama.cpp y Ollama para el GGUF Q4_K_M del repo hermano; TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la documentacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Java 21 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJava-9B | 9B denso (adaptador LoRA) | No disponible | 29,00 % | Apache-2.0 | Hugging Face, GGUF en repo hermano |
| Qwen3.8-27B | 27B denso | No disponible | 32,80 % | No disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 35,00 % | No disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, MoE | No disponible | 27,20 % | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B denso | No disponible | 13,20 % | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de contexto, licencia ni disponibilidad verificada del resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento y de evaluacion es sintetico y se centra en clases autocontenidas de la biblioteca estandar de Java 21; builds Maven/Gradle multimodulo y frameworks de terceros (Spring, Netty) no estan cubiertos.
- La tasa de compilacion sin avisos es del 57,8 % y el Pass@1 del 29,0 %, por lo que el modelo falla en mas de la mitad de los casos en un regimen estricto; requiere verificacion automatica en produccion.
- No se documentan sesgos linguisticos, demograficos ni tecnicos; esta informacion no esta disponible.
- Riesgo de alucinacion en APIs de Java no cubiertas por el corpus sintetico; no se han publicado tasas medidas.
- No se documentan los idiomas soportados ni la longitud de contexto; no se debe asumir comportamiento multilingue.
- La licencia es Apache-2.0 y el autor declara proveniencia 100 % Apache-2.0 del corpus y del modelo de sintesis; los modelos base y de generacion de datos son de terceros y sus condiciones deben verificarse antes de un uso comercial.
- El repositorio solo contiene el adaptador PEFT; para inferencia standalone es necesario el GGUF del repo hermano o cargar el adaptador sobre el modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- [Hugging Face: flintglass/PrismJava-9B](https://huggingface.co/flintglass/PrismJava-9B)
- [GGUF Q4_K_M: flintglass/PrismJava-9B-GGUF](https://huggingface.co/flintglass/PrismJava-9B-GGUF)
- [Modelo base: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Dataset: flintglass/PrismJava-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus)
- [Modelo de sintesis: google/gemma-4-26b-a4b-it](https://huggingface.co/google/gemma-4-26b-a4b-it)
