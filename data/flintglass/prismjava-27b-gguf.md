# flintglass/PrismJava-27B-GGUF

## Resumen

PrismJava-27B es un ajuste fino (LoRA PEFT) de Qwen/Qwen3.8-27B especializado en generacion de codigo Java 21 (OpenJDK 21), desarrollado por flintglass. El repositorio publicado aqui contiene los pesos cuantizados en formato GGUF (Q4_K_M) para su ejecucion con llama.cpp y Ollama. El objetivo del modelo es producir codigo Java 21 que compile sin avisos bajo `javac --release 21 -Xlint:all -Werror` y pase pruebas ejecutadas con `java -ea`.

El modelo parte de un transformer denso de 27B parametros (26.895.998.464 parametros reales segun metadatos del Hub) y se entrena sobre el corpus sintetico PrismJava-Hard-Corpus, donde cada solucion se verifica en vivo compilando y ejecutando contra arneses de prueba visibles y ocultos. La relevancia practica es concreta: en la evaluacion declarada por el autor sobre 500 tareas, el Pass@1 en Java 21 pasa del 39,60% del modelo base al 55,40%, con una mejora de la tasa de compilacion sin avisos del 65,6% al 86,2%.

Se publica bajo licencia Apache-2.0, con el foco puesto en el lenguaje Java moderno (records, sealed interfaces, pattern matching, streams, `java.util.concurrent`, `java.time`). No es un modelo generalista: es un especialista de dominio orientado a asistencia de codigo Java verificable por compilador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune LoRA PEFT de Qwen/Qwen3.8-27B; pesos convertidos a GGUF) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 15,59 GB) |
| Idiomas soportados | no disponible (el entrenamiento es de codigo Java; idiomas naturales no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el adaptador LoRA PEFT esta en flintglass/PrismJava-27B |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (PEFT) sobre Qwen/Qwen3.8-27B, un transformer denso de 27B parametros. Los pesos resultantes se distribuyen convertidos a GGUF en cuantizacion Q4_K_M (15,59 GB), lo que permite la inferencia con llama.cpp y Ollama. No se publica informacion sobre la arquitectura interna del modelo base, la ventana de contexto nativa ni detalles de atencion o decodificacion especulativa.

El entrenamiento se realizo unicamente sobre flintglass/PrismJava-Hard-Corpus, un conjunto sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con el compilador oficial OpenJDK 21 usando `javac --release 21 -Xlint:all -Werror` y `java -ea` sobre arneses de prueba visibles y ocultos adversariales. La seleccion de checkpoint se hizo estrictamente por metrica de validacion (`best_epoch=1`), lo que indica un unico ciclo de ajuste para evitar sobreajuste. No se indica el numero de tokens de entrenamiento ni el uso de RLHF o DPO. Las tareas cubren clases de biblioteca estandar de Java 21 (records, sealed interfaces, pattern matching, streams, `java.util.concurrent`, `java.time`); los proyectos multimodulo con Maven/Gradle y frameworks de terceros (Spring, Netty) quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo Java 21 (OpenJDK 21), con foco en clases autocontenidas de la biblioteca estandar.
- Compilacion limpia sin avisos como objetivo explicito de entrenamiento (`-Xlint:all -Werror`).
- Capacidades de conversational segun los tags del Hub; no hay detalle adicional de optimizacion conversacional.
- Inferencia compatible con llama.cpp y Ollama segun la propia model card.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo "thinking".
- Capacidades multilingues de lenguaje natural: no disponibles.

## Casos de uso

- Generacion asistida de clases Java 21 en IDE: el modelo produce soluciones que compilan con `-Xlint:all -Werror`, reduciendo iteraciones manuales de correccion de avisos.
- Evaluacion automatica de tareas de programacion en entornos educativos: sirve como generador de referencia que se valida con `javac` y `java -ea` antes de aceptar la respuesta.
- Generacion de pruebas unitarias y arneses de prueba en Java: se puede integrar en pipelines que compilan y ejecutan para verificar que la salida satisface la especificacion.
- Migracion de codigo Java antiguo a construcciones modernas (records, sealed interfaces, pattern matching): al estar entrenado explicitamente en Java 21, tiende a usar APIs y sintaxis actuales.
- Asistencia a la formacion de desarrolladores en concurrencia y fechas con `java.util.concurrent` y `java.time`, dentro del dominio de la distribucion evaluada.
- Prototipado local en entornos sin conexion: al distribuirse como GGUF Q4_K_M de 15,59 GB, se puede ejecutar en estaciones de trabajo con llama.cpp u Ollama sin dependencias de servicios externos.
- Generacion de codigo en pipelines de revision estatica: el modelo entrega fragmentos compilables que pasan controles de linter antes del merge.
- Uso como modelo de referencia en experimentos de ajuste fino (el adaptador LoRA `flintglass/PrismJava-27B` permite reproducir y comparar el efecto del ajuste sobre el base Qwen/Qwen3.8-27B).

## Benchmarks y rendimiento

Los datos provienen de la evaluacion declarada por el autor sobre el arnes `hard_test` (n=500, comparacion del base identico frente al modelo entrenado). El modelo de la tabla marcado "PrismJava-27B (27B Dense)" corresponde a los pesos sin cuantizar; el repo distribuye la cuantizacion Q4_K_M, sin datos especificos de rendimiento para esa cuantizacion en la informacion disponible.

| Modelo | All-Java 21 Pass@1 | Compilacion sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJava-27B (27B Dense) | 55,40% | 86,2% | 79,6% | 55,4% | 728,0 |
| gemma-4-31b-it | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| Base identico (Qwen/Qwen3.8-27B) | 39,60% | 65,6% | 59,2% | 39,6% | 895,7 |
| deepseek-v3.2 | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B (etiquetado qwen3.5-27b en la tabla) | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| Qwen3.6-35B-A3B (etiquetado qwen3.5-35b-a3b) | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |

Resumen de mejoras declaradas frente al base: +15,80 puntos en Pass@1, 86,2% de compilacion sin avisos, y una reduccion del 18,7% en tokens de salida (895,7 a 728,0). Los datos son autodeclarados por el autor; no hay evaluacion independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB para el archivo Q4_K_M de 15,59 GB, mas overhead de contexto. Con `-c 8192` la ventana activa consume memoria adicional; conviene reservar del orden de 18-20 GB para evitar fallos por OOM.
- GPU recomendadas para cuantizacion Q4_K_M: una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar el modelo completo en GPU con margen; A100 40 GB, H100 80 GB o similares ofrecen holgura para contextos mas largos.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas (por ejemplo RTX 4090, RTX 3090, RTX 5080 si dispone de VRAM suficiente). En GPUs con 8-12 GB habria que hacer offload parcial a CPU, con caida notable de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run`), cualquier runtime compatible con GGUF; los tags del Hub marcan `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Java 21 (hard_test) | Compilacion sin avisos | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| flintglass/PrismJava-27B-GGUF | 27B denso (GGUF Q4_K_M) | no disponible (ejemplo `-c 8192`) | 55,40% (dato del autor, pesos sin cuantizar) | 86,2% | apache-2.0 | Hugging Face (GGUF); adaptador LoRA en repo separado |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | 39,60% | 65,6% | no disponible en esta ficha | Hugging Face |
| google/gemma-4-31b-it | 31B | no disponible | 55,40% | 79,0% | no disponible en esta ficha | no disponible en esta ficha |
| deepseek/deepseek-v3.2 | no disponible | no disponible | 35,00% | 73,4% | no disponible en esta ficha | no disponible en esta ficha |

Nota: los datos comparativos proceden del arnes del autor del modelo; no se ha verificado de forma independiente. La tabla original etiqueta el modelo base de forma inconsistente (`qwen/qwen3.5-27b` aparece en una fila mientras que la model card indica Qwen/Qwen3.8-27B como base), lo que introduce ambiguedad.

## Limitaciones y advertencias

- Corpus completamente sintetico: el entrenamiento y la evaluacion se basan en un corpus generado sinteticamente con google/gemma-4-26b-a4b-it y verificacion por compilador; el comportamiento fuera de esa distribucion (frameworks, proyectos multimodulo con Maven/Gradle) no esta caracterizado.
- Frameworks excluidos: Spring, Netty y otros frameworks de terceros quedan explicitamente fuera de la evaluacion; no debe asumirse calidad en ese dominio.
- Sesgo de dominio: es un especialista de Java 21; no hay garantias para otros lenguajes ni para tareas generales de conversacion, aunque el tag `conversational` aparece en el Hub.
- Riesgo de alucinacion en API: aunque el objetivo de compilacion limpia reduce errores, el compilador no valida semantica funcional completa; la verificacion con pruebas ocultas baja del 79,6% (visible) al 55,4% (oculta) en la propia evaluacion.
- Idiomas de lenguaje natural no declarados: no hay informacion sobre capacidades multilingues.
- Los resultados de la cuantizacion Q4_K_M no se han publicado; los benchmarks mostrados corresponden a los pesos densos sin cuantizar, por lo que puede existir degradacion no medida.
- Metadatos incompletos del Hub: el pipeline no esta disponible, los idiomas no estan disponibles, y las descargas/likes son 0 en el momento de la consulta; no hay evidencia externa de uso en produccion.
- La fila de comparativa etiquetada `qwen/qwen3.5-27b` sugiere una inconsistencia en el arnes del autor que conviene verificar antes de tomar el benchmark como referencia.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones de dominio anteriores siguen aplicando en produccion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/flintglass/PrismJava-27B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismJava-27B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo generador del corpus: google/gemma-4-26b-a4b-it (referenciado en la model card)
- Otros enlaces (papers, repos, demos): no disponibles en la informacion proporcionada.
