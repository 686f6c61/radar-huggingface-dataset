# flintglass/PrismJava-4B

## Resumen

PrismJava-4B es un adaptador LoRA (PEFT) especializado en Java 21 (OpenJDK 21) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es resolver una carencia concreta: la generacion de codigo Java moderno (records, sealed interfaces, pattern matching, streams, `java.util.concurrent`, `java.time`) que compile sin advertencias bajo `javac --release 21 -Xlint:all -Werror` y supere pruebas en tiempo de ejecucion con `java -ea`. El adaptador se entrena con el corpus sintetico PrismJava-Hard-Corpus, verificado en vivo con el compilador y la JVM oficiales.

La relevancia del modelo reside en su eficiencia: con solo 4B parametros y un adaptador de 0,2 GB, alcanza un Pass@1 del 35,40 % en su suite de benchmark `hard_test` (n=500), frente al 4,60 % del modelo base identico, lo que supone una mejora de 30,80 puntos. Ademas, reduce el numero medio de tokens generados un 7,1 % respecto al base.

El modelo se distribuye como adaptador LoRA en safetensors (libreria PEFT) y tiene una version GGUF Q4_K_M independiente de 2,55 GB para llama.cpp y Ollama. Esta publicado integramente bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); tamano del adaptador LoRA: no disponible en detalle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,55 GB) en el repositorio derivado; adaptador LoRA en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT entrenado sobre Qwen/Qwen3.5-4B, un transformer denso de 4B parametros. La innovacion principal no esta en la arquitectura del adaptador, sino en el ciclo de entrenamiento y verificacion: cada solucion del corpus sintetico PrismJava-Hard-Corpus se compila y ejecuta en vivo con OpenJDK 21 mediante `javac --release 21 -Xlint:all -Werror` y `java -ea`, tanto en arneses de prueba visibles como en arneses adversariales ocultos. La seleccion de checkpoint se realizo estrictamente sobre validacion (`best_epoch=2`).

El corpus se sintetizo con `google/gemma-4-26b-a4b-it` (Apache-2.0) y se filtro por compilacion y ejecucion reales, lo que reduce la presencia de codigo Java incorrecto o no compilable en los datos de entrenamiento. No se especifica la composicion exacta del dataset, el numero de tokens de entrenamiento ni la existencia de etapas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Java 21 de biblioteca estandar: records, sealed interfaces, pattern matching, streams, `java.util.concurrent` y `java.time`.
- Codigo que compila sin advertencias bajo `-Xlint:all -Werror`, con una tasa de compilacion sin avisos del 70,2 % en el benchmark.
- Resolucion de tareas de programacion verificables con arneses de prueba (`java -ea`), con un Pass@1 del 35,40 % en pruebas ocultas.
- Reduccion de verbosidad en la salida: 801,4 tokens de media frente a 863,1 del base.
- El modelo base Qwen/Qwen3.5-4B conserva sus capacidades generales, aunque la model card solo documenta el comportamiento verificado en Java.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo Java en el IDE para el sector financiero y empresarial: el modelo genera clases Java 21 conformes a la biblioteca estandar que compilan sin advertencias, lo que reduce el tiempo de revision en entornos con `-Werror`.
- Generacion automatizada de pruebas unitarias y arneses de verificacion: el entrenamiento con `java -ea` y pruebas ocultas favorece la produccion de codigo orientado a superar tests, util en pipelines de integracion continua.
- Migracion de codigo Java a construcciones modernas (records, sealed interfaces, pattern matching): es la biblioteca estandar especifica de Java 21, ideal para refactorizaciones acotadas de clases y metodos.
- Despliegue en el borde o en portatiles de desarrollo con recursos limitados: la version GGUF Q4_K_M de 2,55 GB puede ejecutarse localmente con llama.cpp u Ollama en GPU de consumo.
- Educacion y formacion en Java moderno: el modelo produce codigo con estilo consistente y sin advertencias del compilador, adecuado como tutor offline sin dependencia de la nube.
- Evaluacion comparativa de modelos de codigo: sirve como caso de estudio de LoRA de bajo coste (0,2 GB) frente a modelos de 27B a 120B, con datos de benchmark publicados y reproducibles.
- Prototipado de utilidades Java de biblioteca estandar (procesado de colecciones, concurrencia, fechas) en entornos sin acceso a modelos cerrados.

## Benchmarks y rendimiento

Los datos proceden del benchmark `hard_test` del propio autor (n=500, misma evaluacion para base y adaptado):

| Modelo | Pass@1 Java 21 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 55,40 % | 79,0 % | 76,8 % | 55,4 % | 947,7 |
| **PrismJava-4B (4B Edge)** | **35,40 %** | 70,2 % | 55,0 % | 35,4 % | 801,4 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 35,00 % | 73,4 % | 60,8 % | 35,0 % | 954,7 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 32,80 % | 53,4 % | 46,0 % | 32,8 % | 1137,4 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 27,20 % | 48,6 % | 39,4 % | 27,2 % | 1208,3 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 25,20 % | 43,8 % | 41,6 % | 25,2 % | 1792,7 |
| Base identico (`Qwen/Qwen3.5-4B`) | 4,60 % | 25,8 % | 10,2 % | 4,6 % | 863,1 |

Datos adicionales de la comparativa base frente a entrenado: tasa de compilacion sin avisos de 25,8 % a 70,2 % y reduccion del 7,1 % en tokens de salida.

## Requisitos de hardware

- Adaptador LoRA: 0,2 GB en safetensors; requiere cargar el modelo base Qwen/Qwen3.5-4B (4B parametros) en precision completa o cuantizada. VRAM estimada del base en bf16: alrededor de 8-9 GB; en cuantizacion de 4 bits: 3-4 GB aproximados (estimacion orientativa).
- Version GGUF Q4_K_M: 2,55 GB en disco; cabe en GPU de consumo de 4 GB (GTX 1650, RTX 3050), y con holgura en 8 GB (RTX 3060, RTX 4060) o 12 GB (RTX 3060 12 GB, RTX 4070).
- GPU profesionales recomendadas para mayor throughput: A100 40 GB u H100 80 GB, no necesarias dado el tamano.
- Despliegue: PEFT + Transformers para el adaptador; llama.cpp y Ollama para la version GGUF; vLLM y TGI serian opciones tras fusionar el adaptador al base, aunque no estan documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Java 21 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJava-4B | 4B (adaptador LoRA) | No disponible | 35,40 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 4,60 % | No disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 32,80 % | No disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 35,00 % | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 55,40 % | No disponible en la informacion | Hugging Face |

La comparativa muestra que PrismJava-4B iguala a DeepSeek-V3.2 (35,40 % frente a 35,00 %) y supera a modelos de 27B (32,80 %) y de 35B-A3B (27,20 %) con una fraccion del coste computacional. Gemma-4-31B-IT obtiene el mayor Pass@1 (55,40 %), pero con 31B parametros y 947,7 tokens medios de salida.

## Limitaciones y advertencias

- Alcance restringido a clases Java 21 de biblioteca estandar autocon contenidas: las compilaciones multi-modulo con Maven o Gradle y los frameworks de terceros (Spring, Netty) quedan fuera de la distribucion evaluada.
- El corpus de entrenamiento y el benchmark son sinteticos, generados con Gemma-4-26b-a4b-it y auto-verificados con OpenJDK 21; los resultados pueden diferir en tareas reales de produccion.
- Riesgo de alucinacion en APIs poco representadas dentro de la biblioteca estandar; el filtrado por compilacion reduce, pero no elimina, este riesgo.
- Los resultados de benchmark son autodeclarados por el autor y no cuentan con replicacion externa publicada.
- El modelo se distribuye como adaptador: no es autonomo sin el modelo Qwen/Qwen3.5-4B ni sin el GGUF derivado de 2,55 GB.
- Idiomas soportados no documentados: se desconoce su comportamiento fuera del ingles y castellano como idiomas de comentarios.
- Sin datos de descargas ni uso comunitario (0 descargas al momento de la consulta), lo que implica ausencia de validacion independiente.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse antes de distribuir en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismJava-4B
- Version GGUF (Q4_K_M, 2,55 GB): https://huggingface.co/flintglass/PrismJava-4B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelos comparados citados en la model card: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.5-27b, https://huggingface.co/qwen/qwen3.5-35b-a3b, https://huggingface.co/openai/gpt-oss-120b
