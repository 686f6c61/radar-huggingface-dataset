# flintglass/PrismJava-9B-GGUF

## Resumen

PrismJava-9B-GGUF es la distribucion cuantizada en formato GGUF del ajuste fino PrismJava-9B (Wave 58), un modelo especializado en Java 21 (OpenJDK 21) desarrollado por el usuario flintglass y derivado de Qwen/Qwen3.5-9B. Su objetivo es generar codigo Java 21 que compile sin avisos con `javac --release 21 -Xlint:all -Werror` y pase pruebas de ejecucion reales con `java -ea`, incluyendo arneses de test ocultos y adversariales.

El modelo base aporta una arquitectura transformer densa de 8.953.803.264 parametros (aproximadamente 9B) y el ajuste se realizo sobre PrismJava-Hard-Corpus, un corpus sintetico verificado en vivo contra el compilador y la JVM. La relevancia practica reside en la mejora medida sobre el modelo base identico en Pass@1 con todas las comprobaciones de Java 21 activas (13,20% a 29,00%), acompanada de una reduccion del 22,7% en tokens generados de media.

La ficha publicada corresponde al artefacto GGUF con cuantizacion Q4_K_M (5,29 GB), pensado para ejecucion local con llama.cpp u Ollama, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso; derivado de Qwen/Qwen3.5-9B (detalle interno no disponible) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `PrismJava-9B-Q4_K_M.gguf`, 5,29 GB) |
| Idiomas soportados | no disponibles en los metadatos; el foco funcional es Java 21 |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; adaptador PEFT LoRA disponible en `flintglass/PrismJava-9B` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9B parametros, y se ajusta mediante LoRA/PEFT (adaptador publicado como `flintglass/PrismJava-9B`) sobre el dataset `flintglass/PrismJava-Hard-Corpus`. Este corpus se sintetizo con `google/gemma-4-26b-a4b-it` (tambien Apache-2.0) y cada solucion fue compilada y ejecutada en vivo con OpenJDK 21 usando `javac --release 21 -Xlint:all -Werror` y `java -ea`, tanto sobre arneses visibles como sobre arneses ocultos adversariales.

La seleccion de checkpoint se hizo estrictamente sobre la particion de validacion (`best_epoch=1`). El resultado declarado es una mejora de +15,80 puntos en Pass@1 sobre el modelo base identico bajo las mismas condiciones de evaluacion, con un aumento de la tasa de compilacion sin avisos del 40,8% al 57,8% y una reduccion del 22,7% en tokens de salida promedio (966,5 a 747,3). No se documentan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Java 21 conforme a los estandares del lenguaje: records, sealed interfaces, pattern matching, streams, `java.util.concurrent` y `java.time`, segun la distribucion sintetica evaluada.
- Compilacion limpia: el ajuste persigue codigo que pase `javac --release 21 -Xlint:all -Werror` sin avisos.
- Correccion funcional frente a pruebas: evaluado con arneses de test visibles y ocultos ejecutados con `java -ea`.
- Generacion conversacional: el repositorio esta etiquetado como `conversational`.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue local en llama.cpp y Ollama.
- Capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio o modo pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas en los metadatos.

## Casos de uso

- Generacion de clases Java 21 en proyectos nuevos: el modelo produce codigo con records, sealed interfaces y pattern matching que pasa las comprobaciones de javac con `-Xlint:all -Werror`, util para esqueletos de clases en revisiones de codigo automatizadas.
- Pruebas unitarias autocontenidas: dado que el entrenamiento verifica con `java -ea` contra arneses de test, el modelo es adecuado para generar clases de prueba o soluciones que deben satisfacer un contrato de ejecucion.
- Asistencia local sin conexion para desarrolladores Java: el GGUF Q4_K_M de 5,29 GB se ejecuta con llama.cpp u Ollama, lo que permite integrar un asistente de codigo Java en estaciones de trabajo sin GPU de gran capacidad.
- Migracion de codigo a Java 21: el foco en `--release 21` y en APIs modernas lo hace util para reescribir construcciones antiguas hacia records y pattern matching, reduciendo avisos del compilador.
- Refactorizacion con reduccion de tokens: la reduccion del 22,7% en tokens promedio de salida implica respuestas mas concisas, ventajosa en pipelines por lotes donde el coste por token y la latencia importan.
- Evaluacion de modelos en entornos de investigacion: sirve como referencia de especializacion vertical sobre un modelo base de 9B, con protocolo de evaluacion reproducible (compilacion y ejecucion reales) para comparar tecnicas de ajuste.

## Benchmarks y rendimiento

Resultados de `hard_test` (n=500) declarados por el autor, sobre el mismo protocolo para todos los modelos (compilacion con `javac --release 21 -Xlint:all -Werror` y ejecucion con `java -ea`):

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 55,40% | 79,0% | 76,8% | 55,4% | 947,7 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 35,00% | 73,4% | 60,8% | 35,0% | 954,7 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 32,80% | 53,4% | 46,0% | 32,8% | 1137,4 |
| PrismJava-9B (este modelo, 9B denso) | 29,00% | 57,8% | 43,6% | 29,0% | 747,3 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 27,20% | 48,6% | 39,4% | 27,2% | 1208,3 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 25,20% | 43,8% | 41,6% | 25,2% | 1792,7 |
| Qwen/Qwen3.5-9B (base identico) | 13,20% | 40,8% | 25,4% | 13,2% | 966,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 5,29 GB en disco; la memoria necesaria en ejecucion supera ese tamano por el contexto y el estado interno (no se reporta medicion exacta).
- GPU recomendadas: no disponibles en la informacion del modelo; con esta huella de pesos es compatible con GPUs de consumo de gama alta con 8 GB o mas de VRAM, y con GPUs de datacenter tipo A100 o H100 para despliegue por lotes.
- Compatibilidad con GPU de consumo: si, cualquier tarjeta con capacidad de albergar un GGUF de 5,29 GB mas contexto; el autor no publica requisitos explicitos por modelo de GPU.
- Opciones de despliegue: llama.cpp via `llama-server` (ejemplo del autor con `-c 8192`), Ollama (`ollama run hf.co/flintglass/PrismJava-9B-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Java 21 | Zero-Warn Compile | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismJava-9B | 9B denso | no disponible | 29,00% | 57,8% | Apache-2.0 | GGUF y adaptador LoRA en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 13,20% | 40,8% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 32,80% | 53,4% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 35,00% | 73,4% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 55,40% | 79,0% | no disponible | Hugging Face |

La ventaja de PrismJava-9B frente a los modelos comparables no es tanto la precision absoluta como la relacion entre precision, tamano de pesos (5,29 GB en Q4_K_M) y concision de salida (747,3 tokens medios frente a 947-1792 en los modelos de mayor tamano).

## Limitaciones y advertencias

- Ambito restringido: la evaluacion y el entrenamiento cubren clases de la biblioteca estandar de Java 21; builds multimodulo de Maven o Gradle y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada.
- Naturaleza sintetica del corpus: el dataset se genero con otro modelo, por lo que los sesgos de ese generador pueden heredarse; no se detalla la composicion del corpus.
- Riesgo de alucinacion: como en cualquier modelo de codigo, puede producir APIs inexistentes o soluciones que compilan pero fallan en ejecucion; la verificacion real con compilador y tests sigue siendo necesaria en produccion.
- Cobertura idiomatica y linguistica no documentada: no hay declaracion de idiomas naturales soportados ni de rendimiento fuera de Java.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; no se documentan restricciones adicionales del modelo base en la informacion disponible.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el unico archivo publicado es Q4_K_M; no hay un conjunto de cuantizaciones alternativo ni evidencia externa de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismJava-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismJava-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
