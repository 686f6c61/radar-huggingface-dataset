# flintglass/Gemma-4-E4B-PrismJava

## Resumen

Gemma-4-E4B-PrismJava es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it, especializado en generacion y correccion de codigo Java 21 (OpenJDK 21). El adaptador se entrena con el corpus sintetico flintglass/PrismJava-Hard-Corpus, cuyas soluciones se compilan y ejecutan de forma automatica con javac --release 21 -Xlint:all -Werror y java -ea, lo que introduce una verificacion por compilador y ejecucion en el propio proceso de generacion de datos.

El objetivo es mejorar la tasa de codigo Java 21 correcto y sin avisos de compilacion en un modelo pequeno (E4B efectivo), reduciendo ademas la longitud media de las respuestas. Es relevante porque demuestra que un adaptador de bajo coste (0,3 GB en el repositorio) puede elevar de forma sustancial las metricas de un modelo base en un dominio de lenguaje de programacion concreto, sin necesidad de reentrenar el modelo completo.

La ficha se centra en el adaptador PEFT; el autor publica ademas una version GGUF independiente (Q4_K_M, 4,94 GB) para llama.cpp y Ollama en flintglass/Gemma-4-E4B-PrismJava-GGUF. El modelo no proporciona informacion sobre arquitectura interna, contexto o composicion de datos mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-e4b-it); detalles de la arquitectura base no disponibles |
| Parametros totales | No disponible (el adaptador en el repositorio ocupa 0,3 GB; el modelo base se denomina E4B) |
| Parametros activos | No disponible (la nomenclatura E4B sugiere parametros efectivos, sin datos confirmados en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Version GGUF Q4_K_M publicada por separado (4,94 GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible (etiqueta de idiomas vacia en Hugging Face) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT); GGUF en el repositorio Gemma-4-E4B-PrismJava-GGUF |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre google/gemma-4-e4b-it, con libreria PEFT y pesos en safetensors. La model card no detalla hiperparametros del adaptador (rango, modulos objetivo), numero de tokens de entrenamiento ni si se aplico RLHF o DPO; solo indica seleccion de checkpoint exclusivamente por validacion (best_epoch=2).

El entrenamiento se realizo sobre el dataset sintetico flintglass/PrismJava-Hard-Corpus, generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con OpenJDK 21 mediante javac --release 21 -Xlint:all -Werror y java -ea. Cada solucion pasa por harness de pruebas visibles y pruebas ocultas adversariales, lo que filtra codigo que no compila o que falla en ejecucion. La distribucion evaluada se limita a clases Java 21 de biblioteca estandar (records, sealed interfaces, pattern matching, streams, java.util.concurrent, java.time); los proyectos Maven/Gradle multimodulo y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo Java 21 conforme a la biblioteca estandar: records, sealed interfaces, pattern matching, streams, concurrencia (java.util.concurrent) y java.time.
- Compilacion sin avisos: el adaptador eleva la tasa de compilacion sin warnings bajo -Xlint:all -Werror del 47,2 % al 76,0 % en el conjunto evaluado.
- Correccion y reescritura de codigo Java 21 con foco en errores de compilacion y fallos en pruebas de ejecucion.
- Reduccion de verbosidad: la media de tokens de salida baja de 1562,9 a 824,5 en el conjunto de evaluacion.
- Capacidades generales heredadas del modelo base google/gemma-4-e4b-it, sin informacion adicional detallada en la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de migracion a Java 21: el adaptador genera clases que compilan con --release 21 y -Xlint:all -Werror, adecuado para reescribir codigo legacy (lambdas, records, sealed) minimizando avisos de compilacion.
- Generacion de codigo en pipelines de CI: al reducir la tasa de errores de compilacion y de ejecucion en pruebas ocultas (del 19,8 % al 40,6 % en Pass@1), permite usar el modelo como generador de parches verificados por javac antes de abrir un pull request.
- Cumplimiento de estilo estricto en entornos corporativos: configuraciones que tratan avisos de compilacion como errores (equivalente a -Xlint:all -Werror) se benefician de la tasa de compilacion sin warnings del 76,0 %.
- Generacion de pruebas unitarias y harness de ejecucion: la verificacion con java -ea durante el entrenamiento favorece codigo con aserciones y casos limite correctamente gestionados.
- Tareas de concurrencia en Java: con enfasis del corpus en java.util.concurrent, el modelo puede apoyar en la escritura de ejecutores, sincronizacion y colecciones concurrentes.
- Procesamiento de fechas y horas: con enfasis en java.time, es util para utilidades de conversion, formateo y calculo temporal con API moderna.
- Autocompletado y asistencia en IDE para desarrolladores Java 21: integrable como modelo local mediante el adaptador o la version GGUF Q4_K_M en llama.cpp u Ollama.
- Reduccion de latencia y coste de inferencia en entornos locales: la reduccion del 47,2 % en tokens de salida promedio disminuye el coste de generacion frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500), con base y adaptador evaluados de forma identica:

| Modelo | All-Java 21 Pass@1 | Compilacion sin warnings | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 55,40 % | 79,0 % | 76,8 % | 55,4 % | 947,7 |
| flintglass/Gemma-4-E4B-PrismJava | 40,60 % | 76,0 % | 62,0 % | 40,6 % | 824,5 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 35,00 % | 73,4 % | 60,8 % | 35,0 % | 954,7 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,80 % | 53,4 % | 46,0 % | 32,8 % | 1137,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 27,20 % | 48,6 % | 39,4 % | 27,2 % | 1208,3 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 25,20 % | 43,8 % | 41,6 % | 25,2 % | 1792,7 |
| Base identico (google/gemma-4-e4b-it) | 19,80 % | 47,2 % | 35,8 % | 19,8 % | 1562,9 |

Mejoras del adaptador frente al modelo base: +20,80 puntos en Pass@1, +28,8 puntos en compilacion sin warnings, +26,2 puntos en pruebas visibles, +20,8 puntos en pruebas ocultas y -47,2 % en tokens promedio de salida.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador PEFT: depende del modelo base google/gemma-4-e4b-it; no se proporcionan cifras de VRAM en la informacion disponible. El repositorio del adaptador ocupa 0,3 GB adicionales sobre los pesos base.
- Version GGUF Q4_K_M: 4,94 GB de fichero, lo que en la practica exige al menos esa cantidad de memoria y acostumbra a caber en GPUs de consumo con 8 GB o mas, aunque no se confirma en la model card.
- GPU recomendadas: no disponible.
- Despliegue: PEFT con transformers y peft (como indica la model card) para el adaptador; llama.cpp u Ollama para la version GGUF Q4_K_M. Soporte de vLLM o TGI no documentado.
- Latencia y throughput: no disponible. Si se informa una reduccion del 47,2 % en tokens de salida promedio frente al base (824,5 frente a 1562,9), lo que indica menor coste de generacion por respuesta.

## Comparativa con modelos similares

| Modelo | Tipo | Pass@1 Java 21 | Licencia | Disponibilidad |
|---|---|---:|---|---|
| flintglass/Gemma-4-E4B-PrismJava | Adaptador LoRA sobre E4B | 40,60 % | Apache-2.0 | Hugging Face (adaptador 0,3 GB; GGUF Q4_K_M 4,94 GB) |
| google/gemma-4-e4b-it (base) | Modelo completo E4B | 19,80 % | No disponible en la informacion | Hugging Face |
| google/gemma-4-31b-it | Modelo completo 31B | 55,40 % | No disponible en la informacion | Hugging Face |
| deepseek/deepseek-v3.2 | Modelo completo | 35,00 % | No disponible en la informacion | Hugging Face |
| openai/gpt-oss-120b | Modelo completo MoE | 25,20 % | No disponible en la informacion | Hugging Face |

Comparativa centrada en la tarea evaluada (codigo Java 21 verificado con compilador y ejecucion). El adaptador supera al modelo base en todas las metricas y a DeepSeek-V3.2, Qwen3.8-27B, Qwen3.6-35B-A3B y GPT-OSS-120B en Pass@1 y tokens medios dentro de este conjunto de evaluacion, pero queda por debajo de Gemma-4-31B-IT. Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus es sintetico y limitado a clases de biblioteca estandar de Java 21; el rendimiento en proyectos Maven/Gradle multimodulo y frameworks de terceros (Spring, Netty) no esta evaluado y no puede extrapolarse.
- La evaluacion (n=500) es autocontenida y la seleccion de checkpoint es valida solo con el propio conjunto de validacion; no hay evidencia de generalizacion fuera de ese dominio.
- Riesgo de alucinacion en APIs de bibliotecas no cubiertas por el corpus y en codigo que requiera dependencias externas.
- Tasas absolutas moderadas: el 40,6 % de Pass@1 implica que la mayoria de las generaciones no superan las pruebas ocultas; requiere validacion obligatoria en produccion.
- Sin informacion sobre idiomas soportados (etiqueta vacia); se asume herencia del modelo base pero no esta documentado.
- Licencia Apache-2.0 para el adaptador; las condiciones de uso del modelo base google/gemma-4-e4b-it no constan en la informacion proporcionada y deben verificarse antes de uso comercial.
- No se documentan sesgos, contexto maximo ni comportamiento con prompts fuera del dominio Java, por lo que no deben presumirse capacidades generales equivalentes al modelo base (razonamiento, tool calling, vision, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-E4B-PrismJava
- Version GGUF Q4_K_M (llama.cpp / Ollama): https://huggingface.co/flintglass/Gemma-4-E4B-PrismJava-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
