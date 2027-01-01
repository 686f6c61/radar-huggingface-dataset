# flintglass/PrismJava-27B

## Resumen

`flintglass/PrismJava-27B` es un adaptador LoRA (PEFT) de rango completo sobre el modelo denso `Qwen/Qwen3.8-27B`, especializado en generacion de codigo Java 21 (OpenJDK 21). Lo desarrolla el usuario flintglass (Wave 58) y se distribuye bajo licencia Apache-2.0. El problema que aborda es la baja tasa de compilacion limpia y ejecucion correcta de los modelos generalistas cuando se les exige codigo Java moderno (records, sealed interfaces, pattern matching, concurrencia de `java.util.concurrent`), un nicho donde los errores de compilacion con `-Xlint:all -Werror` son frecuentes.

Su relevancia practica reside en el metodo de verificacion: cada solucion del corpus de entrenamiento `flintglass/PrismJava-Hard-Corpus` se compila y ejecuta en vivo con `javac --release 21 -Xlint:all -Werror` y `java -ea` contra baterias de tests visibles y ocultas adversariales. El resultado declarado es un incremento de +15,80 puntos en Pass@1 sobre el modelo base identico en el conjunto `hard_test` (n=500), pasando de 39,60% a 55,40%, con una tasa de compilacion sin warnings del 86,2% frente al 65,6% del base.

El repositorio pesa 0,7 GB porque contiene unicamente los pesos del adaptador, no el modelo base. Se ofrece tambien un GGUF `Q4_K_M` independiente de 15,59 GB para `llama.cpp` y Ollama. Los datos de contexto, parametros activos e idiomas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `Qwen/Qwen3.8-27B`) con adaptador LoRA PEFT |
| Parametros totales | 27B en el modelo base; el adaptador LoRA ocupa 0,7 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` disponible en `flintglass/PrismJava-27B-GGUF` (15,59 GB); pesos del adaptador en safetensors |
| Idiomas soportados | No disponibles (especializado en Java 21; el modelo base no declara idiomas en esta ficha) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT LoRA); GGUF para `llama.cpp`/Ollama en el repo hermano |
| Libreria | peft |
| Dataset de entrenamiento | `flintglass/PrismJava-Hard-Corpus` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27B parametros, sobre el que se aplica un ajuste fino mediante LoRA (PEFT). El adaptador se entrena exclusivamente sobre `flintglass/PrismJava-Hard-Corpus`, un corpus sintetico generado con `google/gemma-4-26b-a4b-it` (Apache-2.0) y verificado en vivo con OpenJDK 21 usando `javac --release 21 -Xlint:all -Werror` y `java -ea` contra harnesses de test visibles y ocultos adversariales. La seleccion de checkpoint es estricta sobre validacion (`best_epoch=1`).

La innovacion tecnica destacable no es arquitectonica, sino de proceso: el filtrado por compilacion y ejecucion real elimina soluciones que compilan con warnings o que fallan tests ocultos, lo que se traduce en una reduccion del 18,7% en tokens de salida promedio (de 895,7 a 728,0) y en una tasa de compilacion sin warnings del 86,2%. El corpus evaluado cubre clases de la biblioteca estandar de Java 21 (records, sealed interfaces, pattern matching, streams, `java.util.concurrent`, `java.time`); los builds multi-modulo de Maven/Gradle y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada. No se reportan detalles de RLHF, DPO ni numero total de tokens de entrenamiento.

## Capacidades

- Generacion de codigo Java 21 (OpenJDK 21) con enfasis en compilacion limpia bajo `-Xlint:all -Werror`.
- Uso de caracteristicas modernas del lenguaje: records, sealed interfaces, pattern matching, streams, concurrencia (`java.util.concurrent`) y `java.time`.
- Razonamiento sobre tareas de programacion con tests visibles y ocultos (estilo benchmark Pass@1).
- Reduccion de tokens de salida promedio frente al base (728,0 frente a 895,7), lo que sugiere respuestas mas concisas.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Generacion de clases Java 21 en pipelines de CI: el modelo produce codigo que compila con `-Xlint:all -Werror` en el 86,2% de los casos del `hard_test`, lo que reduce iteraciones de correccion en integracion continua.
- Asistente de refactorizacion a Java moderno: conversion de codigo legacy a records, sealed interfaces y pattern matching, aprovechando el entrenamiento especifico en estas construcciones.
- Sintesis de tests unitarios con JUnit y ejecucion `java -ea`: el modelo se entrena con harnesses de test visibles y ocultos, por lo que puede generar casos de prueba coherentes con la especificacion.
- Implementacion de utilidades de concurrencia: tareas con `java.util.concurrent` (executors, futures, sincronizacion) donde los errores de compilacion con warnings son frecuentes en modelos generalistas.
- Formacion y evaluacion tecnica: generacion de ejercicios y soluciones de referencia de Java 21 verificables por compilacion, util en plataformas de evaluacion automatica.
- Codigo de biblioteca estandar sin dependencias: scripts y utilidades que solo usan el JDK, con `java.time` y streams, adecuado para entornos con restricciones de dependencias.
- Relleno de codigo en IDE (autocompletado de metodos y clases): el adaptador mejora la tasa de compilacion limpia sobre el base, lo que reduce falsos positivos en sugerencias.

## Benchmarks y rendimiento

Resultados declarados en el `hard_test` (n=500, misma evaluacion para base y entrenado):

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismJava-27B` (27B denso) | 55,40% | 86,2% | 79,6% | 55,4% | 728,0 |
| `google/gemma-4-31b-it` | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| Base identico (`Qwen/Qwen3.8-27B`) | 39,60% | 65,6% | 59,2% | 39,6% | 895,7 |
| `deepseek/deepseek-v3.2` | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| `qwen/qwen3.5-27b` | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| `qwen/qwen3.5-35b-a3b` | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| `openai/gpt-oss-120b` | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |

Mejoras del adaptador frente al base identico: +15,80 puntos en Pass@1, +20,6 puntos en compilacion sin warnings, +20,4 puntos en tests visibles, +15,8 puntos en tests ocultos y -18,7% en tokens de salida promedio.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base de 27B en precision BF16/FP16 (aproximadamente 54 GB de pesos) o en cuantizacion. Con el GGUF `Q4_K_M` de 15,59 GB, la inferencia cabe en torno a 18-20 GB de VRAM incluyendo cache KV.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 de 27B; RTX 4090 (24 GB) o RTX 3090 (24 GB) para el GGUF `Q4_K_M`.
- Cabe en GPU de consumo: si, con el formato GGUF `Q4_K_M` en tarjetas de 24 GB; con cuantizaciones de menor precision podria caber en 16 GB, aunque no se documentan.
- Opciones de despliegue: `llama.cpp` y Ollama mediante `flintglass/PrismJava-27B-GGUF`; vLLM, TGI o transformers con PEFT para servir el adaptador sobre el base en BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Java 21 | Compilacion sin warnings | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/PrismJava-27B` | 27B denso | No disponible | 55,40% | 86,2% | Apache-2.0 | Hugging Face (adaptador) + GGUF |
| `google/gemma-4-31b-it` | 31B | No disponible | 55,40% | 79,0% | No disponible en esta ficha | No disponible en esta ficha |
| `Qwen/Qwen3.8-27B` (base) | 27B denso | No disponible | 39,60% | 65,6% | No disponible en esta ficha | Hugging Face |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 35,00% | 73,4% | No disponible en esta ficha | No disponible en esta ficha |
| `qwen/qwen3.5-27b` | 27B | No disponible | 32,80% | 53,4% | No disponible en esta ficha | No disponible en esta ficha |

El adaptador iguala en Pass@1 a `google/gemma-4-31b-it` (55,40%) con menor numero de tokens promedio (728,0 frente a 947,7) y una tasa de compilacion sin warnings 7,2 puntos superior, sobre un modelo base de 27B frente a 31B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el corpus de entrenamiento es sintetico y de dominio cerrado (biblioteca estandar Java 21), lo que puede generar respuestas rigidas fuera de ese dominio.
- Riesgo de alucinacion: el modelo puede inventar APIs de frameworks de terceros (Spring, Netty) fuera de su distribucion de entrenamiento; el 13,8% de compilaciones del `hard_test` aun generan warnings.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento es en Java 21 y no se cubren builds multi-modulo de Maven/Gradle ni frameworks.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion; el modelo base `Qwen/Qwen3.8-27B` no declara su licencia en la informacion disponible y debe verificarse antes de produccion.
- Caveats de produccion: es un adaptador LoRA que requiere cargar el modelo base; el repo del adaptador pesa 0,7 GB, no es un modelo autonomo. El checkpoint seleccionado es `best_epoch=1` con seleccion estricta sobre validacion, lo que puede indicar sobreajuste al corpus sintetico. La evaluacion `hard_test` es sintetica y autodeclarada; conviene validar en codigo real propio antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismJava-27B
- GGUF `Q4_K_M` para `llama.cpp`/Ollama: https://huggingface.co/flintglass/PrismJava-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo sintetico del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
