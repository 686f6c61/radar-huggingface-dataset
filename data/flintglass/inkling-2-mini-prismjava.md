# flintglass/Inkling-2-Mini-PrismJava

## Resumen

Inkling-2-Mini-PrismJava (Wave 58) es un adaptador LoRA PEFT publicado por el usuario flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini, especializado en generacion y correccion de codigo Java 21 (OpenJDK 21). El adaptador se entrena exclusivamente con el corpus sintetico flintglass/PrismJava-Hard-Corpus y cada solucion generada se compila y ejecuta con `javac --release 21 -Xlint:all -Werror` y `java -ea`, tanto contra tests visibles como contra conjuntos ocultos adversariales.

El modelo base es una arquitectura MoE de 26B parametros totales y 3B parametros activos (26B-A3B) segun la tabla comparativa de la model card. El adaptador pesa 1,5 GB en el repositorio y esta pensado para cargarse junto al modelo base via PEFT, aunque el autor ofrece tambien una exportacion GGUF Q4_K_M independiente de 16,28 GB para llama.cpp y Ollama.

La relevancia actual reside en que el ajuste eleva el Pass@1 en tareas Java 21 compiladas con cero warnings del 2,20% al 61,80% respecto al mismo modelo base, con una reduccion del 44,1% en tokens de salida medios. Es un ejemplo de especializacion estrecha verificada por compilador sobre un modelo MoE de tamano medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (26B-A3B) segun la model card; el adaptador es un LoRA PEFT sobre el modelo base |
| Parametros totales | 26B (modelo base, segun la model card) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoRA en safetensors; GGUF Q4_K_M disponible en el repo hermano (16,28 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) para PEFT; GGUF en el repositorio flintglass/Inkling-2-Mini-PrismJava-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT que se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo MoE de 26B parametros totales y 3B activos. El entrenamiento se realiza unicamente con flintglass/PrismJava-Hard-Corpus, un dataset sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y filtrado mediante compilacion y ejecucion real en OpenJDK 21 con las opciones `--release 21 -Xlint:all -Werror` y `java -ea`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

La seleccion de checkpoint es estricta y solo se hace sobre el conjunto de validacion (best_epoch=2). El corpus y los benchmarks cubren clases autocontenidas de la biblioteca estandar de Java 21: records, interfaces selladas, pattern matching, streams, java.util.concurrent y java.time. Quedan fuera de la distribucion evaluada los proyectos multi-modulo de Maven o Gradle y los frameworks de terceros como Spring o Netty.

## Capacidades

- Generacion de codigo Java 21 conforme a las reglas de compilacion estricta (-Xlint:all, -Werror) sin warnings.
- Resolucion de ejercicios de programacion Java 21 con tests visibles y ocultos, con un Pass@1 del 61,80% en el conjunto hard_test (n=500).
- Uso de caracteristicas modernas de Java: records, interfaces selladas, pattern matching, streams, concurrencia y API de tiempo.
- No se ha documentado soporte de tool calling, function calling, comportamiento de agente ni razonamiento multi-paso.
- Capacidad multilingue: no disponible.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Generacion de codigo Java 21 en pipelines de build: el adaptador puede producir clases que compilan con `-Xlint:all -Werror` sin warnings (90,4% de tasa de compilacion sin warnings en el benchmark), lo que reduce el trabajo de limpieza manual antes de pasar a integracion continua.
- Revision automatica y correccion de codigo Java legado: el modelo reescribe fragmentos conforme a Java 21 y solo devuelve soluciones que se han compilado y ejecutado contra tests; util para migraciones parciales a records y sealed interfaces.
- Generacion de tests unitarios con JUnit y ejecucion en `java -ea`: el modelo se ha entrenado con tests visibles y ocultos, por lo que se puede emplear para generar casos de prueba a partir de una especificacion de clase.
- Formacion y evaluacion de desarrolladores: el modelo sirve para generar explicaciones y soluciones comentadas de problemas de Java 21, con un output medio de ~1000 tokens frente a ~1790 tokens del base.
- Prototipado de utilidades de biblioteca estandar: implementacion de clases concretas (records, sellados, streams, concurrencia) para scripting interno o pruebas de concepto, sin dependencias externas.
- Evaluacion comparativa de especializaciones LoRA: el repositorio sirve como referencia para replicar el pipeline de compilacion y ejecucion en otros dominios (Rust, Go, Kotlin) y comparar el coste de un adaptador LoRA frente a un fine-tuning completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto hard_test (n=500) con el mismo modelo base y evaluacion identica:

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismJava (26B-A3B MoE) | 61,80% | 90,4% | 84,8% | 61,8% | 999,8 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |
| Identical Base (thinkingmachines/Inkling-2-Mini) | 2,20% | 3,6% | 3,6% | 2,2% | 1789,5 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Modelo base: MoE de 26B parametros totales y 3B activos. La VRAM minima depende de la cuantizacion; el autor no publica cifras de VRAM.
- GGUF Q4_K_M: el repositorio hermano publica un fichero de 16,28 GB; con ese tamano se puede cargar por completo en GPUs consumer de 24 GB (RTX 4090/3090) siempre que la carga en memoria coincida con el fichero.
- Inferencia en precision completa BF16/FP16 del modelo base: no disponible en la documentacion; requeriria, por el numero de parametros totales, GPU profesional tipo A100/H100 o equivalente con al menos ~52 GB de pesos.
- Despliegue: llama.cpp y Ollama para el GGUF Q4_K_M; transformers + PEFT para el adaptador LoRA; vLLM y TGI no se mencionan en la documentacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 Java 21 | Compilacion sin warnings | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismJava | 26B (3B activos) | 61,80% | 90,4% | Apache-2.0 | LoRA PEFT + GGUF Q4_K_M |
| Gemma-4-31B-IT | 31B | 55,40% | 79,0% | Apache-2.0 (segun la model card) | checkpoint completo |
| DeepSeek-V3.2 | no disponible | 35,00% | 73,4% | no disponible | API/checkpoint |
| Qwen3.8-27B | 27B | 32,80% | 53,4% | no disponible | checkpoint completo |
| Identical Base (Inkling-2-Mini) | 26B (3B activos) | 2,20% | 3,6% | Apache-2.0 | checkpoint completo |

La ventaja del adaptador frente a Gemma-4-31B-IT es de 6,4 puntos de Pass@1 en Java 21 y 11,4 puntos en compilacion sin warnings, con un modelo de 26B parametros totales y 3B activos. Los modelos comparados son de proposito general; no se ha encontrado ningun especialista Java 21 equivalente en la misma categoria.

## Limitaciones y advertencias

- Dominio muy estrecho: los benchmarks solo cubren clases Java 21 autocontenidas con la biblioteca estandar. Proyectos multi-modulo con Maven o Gradle y frameworks de terceros (Spring, Netty) quedan fuera de la distribucion evaluada y no hay datos de rendimiento.
- Sesgo de distribucion sintetica: el corpus se genera con Gemma-4-26B-A4B-IT, por lo que el adaptador hereda los sesgos del modelo generador y del filtro de compilacion, que favorece codigo que pasa compilacion pero podria no seguir estandares de estilo o seguridad en produccion.
- Riesgo de alucinacion: los tests ocultos adversariales muestran un 61,80% de Pass@1 y un 90,4% de compilacion sin warnings; un 9,6% de compilaciones aun emite warnings y un 38,2% de soluciones fallan al menos un test oculto.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial; requiere mantener los avisos de licencia y citar el modelo base thinkingmachines/Inkling-2-Mini.
- Es un adaptador LoRA: no se puede ejecutar sin el modelo base (salvo con la exportacion GGUF Q4_K_M, que tiene su propio repositorio y tamano de 16,28 GB).
- Idiomas, contexto, soporte de tool calling y agentes: no documentados; no se recomienda su uso en esos escenarios sin evaluacion previa.
- El autor publica sus propios benchmarks; no hay verificacion independiente de los resultados.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/flintglass/Inkling-2-Mini-PrismJava
- GGUF Q4_K_M para llama.cpp / Ollama: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJava-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
