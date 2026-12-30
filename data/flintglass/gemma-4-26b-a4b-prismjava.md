# flintglass/Gemma-4-26B-A4B-PrismJava

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismJava` es un adaptador LoRA (formato PEFT) publicado por el usuario flintglass que especializa el modelo base `google/gemma-4-26b-a4b-it` en generación de código Java 21 (OpenJDK 21). El adaptador se ha entrenado sobre el corpus sintético `flintglass/PrismJava-Hard-Corpus`, cuyas soluciones se verifican de forma automática con `javac --release 21 -Xlint:all -Werror` y `java -ea` frente a baterías de tests visibles y ocultas. Todo el pipeline se declara bajo licencia Apache-2.0.

El modelo base es un MoE de 26.000 millones de parámetros totales con 4.000 millones activos por token, según la propia model card del adaptador. La especialización busca un objetivo muy concreto: aumentar la tasa de compilación sin avisos y la tasa de acierto Pass@1 en ejercicios de Java 21 de dificultad alta, reduciendo además la longitud media de las respuestas generadas.

Es relevante ahora porque el adaptador reporta una mejora verificable frente al modelo base sin cambios de licencia ni dependencias propietarias: +12,40 puntos de Pass@1 en Java 21 y una reducción del 36% en tokens de salida. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto recién publicado y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE de tipo transformer; arquitectura interna del base no detallada en la informacion disponible |
| Parametros totales | 26B en el modelo base (adaptador LoRA: no disponible) |
| Parametros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No especificados para el adaptador; existe una version GGUF Q4_K_M del proyecto (15,64 GB) |
| Idiomas soportados | no disponibles (la especializacion es en Java 21) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF Q4_K_M en el repositorio hermano |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `google/gemma-4-26b-a4b-it`, un modelo de mezcla de expertos con 26B de parámetros totales y 4B activos. La model card no detalla hiperparámetros del adaptador (rango, alpha, módulos objetivo), datos de índice del corpus ni número de tokens de entrenamiento. Tampoco se indica si el modelo base emplea atención lineal, decodificación especulativa u otras innovaciones.

El entrenamiento se ha realizado exclusivamente sobre `flintglass/PrismJava-Hard-Corpus`, un corpus sintetizado con el propio Gemma-4-26B-A4B-IT y filtrado mediante compilación y ejecución real con OpenJDK 21 (`javac --release 21 -Xlint:all -Werror`) más `java -ea`. Las soluciones se evalúan contra tests visibles y tests ocultos adversariales. La selección de checkpoint es estricta sobre validación (`best_epoch=1`). El alcance declarado son clases autocontenidas de la biblioteca estándar de Java 21 (records, interfaces selladas, pattern matching, streams, `java.util.concurrent`, `java.time`); quedan fuera builds multi-módulo de Maven/Gradle y frameworks de terceros como Spring o Netty.

## Capacidades

- Generación de código Java 21 con foco en compilación sin avisos (`-Xlint:all -Werror`).
- Resolución de ejercicios de dificultad alta verificados con tests visibles y ocultos.
- Uso de características modernas de Java 21: records, interfaces selladas, pattern matching y streams.
- Programación concurrente con `java.util.concurrent` y manejo de fechas con `java.time`.
- Reducción de verborrea: 835,8 tokens de salida de media frente a 1305,0 del modelo base.
- Capacidades heredadas del base (conversación, instrucciones, tool calling) no documentadas en la model card.
- Soporte multilingüe: no disponible; únicamente se documenta relevancia para Java.

## Casos de uso

- Generación de clases Java 21 autocontenidas: el adaptador eleva la tasa de compilación sin avisos al 84,8%, por lo que encaja en utilidades internas y ejercicios donde se exige código limpio de compilador.
- Asistentes de código en IDE para proyectos Java 21: la reducción del 36% en tokens de salida acelera la generación y abarata la inferencia en autocompletado y refactorizaciones puntuales.
- Corrección de errores de compilación: el entrenamiento con `-Xlint:all -Werror` favorece respuestas que evitan warnings y errores de tipado.
- Generación de tests unitarios Java: el corpus incluye tests visibles y ocultos, por lo que el modelo puede proponer casos de prueba alineados con el estilo del dataset.
- Prototipado de APIs modernas: records, interfaces selladas y pattern matching son el vocabulario dominante del corpus, útil para migrar código heredado a Java 21.
- Evaluación comparativa de modelos en tareas de Java: sirve como referencia de especialización LoRA dentro de pipelines de benchmarking interno.
- Formación y evaluación de desarrolladores: el modelo puede explicar soluciones y señalar errores de compilación en ejercicios de dificultad alta.

## Benchmarks y rendimiento

Los resultados proceden de la propia model card, sobre `hard_test` con n=500:

| Modelo | Pass@1 Java 21 | Compilacion 0 warnings | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| PrismJava (26B MoE, 4B activos) | 55,20% | 84,8% | 78,2% | 55,2% | 835,8 |
| Base identico (Gemma-4-26B-A4B-IT) | 42,80% | 66,0% | 64,6% | 42,8% | 1305,0 |
| DeepSeek-V3.2 | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| Qwen3.6-35B-A3B | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |

No hay resultados publicados en benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en safetensors y requiere cargar el modelo base completo (26B totales, 4B activos).
- VRAM estimada para el base en bf16: no disponible en la información proporcionada.
- Existe una versión GGUF Q4_K_M de 15,64 GB, ejecutable con `llama.cpp` u Ollama; con esa cuantización puede caber en GPU de consumo de 24 GB como la RTX 4090, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: PEFT/transformers para el adaptador, `llama.cpp` y Ollama para el GGUF. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Java 21 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJava (este) | 26B MoE / 4B activos | no disponible | 55,20% | Apache-2.0 | Hugging Face, 0 descargas |
| Gemma-4-31B-IT | 31B | no disponible | 55,40% | no disponible en esta ficha | Hugging Face |
| Gemma-4-26B-A4B-IT (base) | 26B MoE / 4B activos | no disponible | 42,80% | no disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 35,00% | no disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE / 3B activos | no disponible | 27,20% | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: exige el base `google/gemma-4-26b-a4b-it` para funcionar.
- El corpus de entrenamiento es 100% sintético, generado por el propio modelo base; puede heredar sesgos y artefactos de ese generador.
- La evaluación solo cubre clases Java 21 autocontenidas; quedan fuera Maven/Gradle multi-módulo y frameworks de terceros como Spring o Netty.
- No hay resultados en benchmarks generalistas ni evaluación independiente; el repositorio presenta 0 descargas y 0 likes.
- No se documentan riesgos de alucinación concretos, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- En producción, el checkpoint seleccionado (best_epoch=1) sugiere posible sobreajuste a validación; no se reportan métricas de generalización fuera del corpus sintético.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJava
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJava-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
