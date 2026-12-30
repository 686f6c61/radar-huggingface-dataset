# flintglass/PrismJava-4B-GGUF

## Resumen

PrismJava-4B-GGUF es la distribucion en formato GGUF del modelo flintglass/PrismJava-4B (Wave 58), un especialista en Java 21 (OpenJDK 21) afinado mediante PEFT LoRA sobre Qwen/Qwen3.5-4B. Lo desarrolla el usuario flintglass y esta publicado bajo licencia Apache-2.0 con 4.205.751.296 parametros de pesos completos (aproximadamente 4B).

El modelo resuelve un problema concreto: la generacion de codigo Java moderno que compile sin avisos con `javac --release 21 -Xlint:all -Werror` y pase pruebas unitarias ejecutadas con `java -ea`. Frente a su base identica (Qwen/Qwen3.5-4B), que obtiene un 4,60 % de Pass@1 en el conjunto hard_test (n=500), PrismJava-4B alcanza un 35,40 %, una mejora de +30,80 puntos porcentuales, con una tasa de compilacion sin avisos del 70,2 % frente al 25,8 % de la base.

Es relevante ahora porque demuestra que un modelo de 4B cuantizado a Q4_K_M (2,55 GB) puede superar en una tarea vertical especializada a modelos mucho mayores como DeepSeek-V3.2 (35,00 %) o Qwen3.8-27B (32,80 %) en su propio benchmark, lo que lo hace desplegable en portatiles y GPUs de consumo. La longitud de contexto no aparece en la informacion proporcionada y la arquitectura detallada del modelo base no se documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B, fine-tuning PEFT LoRA) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado: PrismJava-4B-Q4_K_M.gguf, 2,55 GB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); existe adaptador LoRA PEFT en formato original |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna del backbone en la informacion proporcionada; el modelo es un fine-tuning mediante adaptador PEFT LoRA sobre Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y el contexto del modelo base. El repositorio GGUF contiene una unica cuantizacion Q4_K_M de 2,55 GB.

El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismJava-Hard-Corpus, sintetizado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado en vivo con OpenJDK 21 mediante `javac --release 21 -Xlint:all -Werror` y `java -ea`, tanto en harness visibles como en pruebas ocultas adversariales. La seleccion de checkpoint se hizo estrictamente sobre el split de validacion (best_epoch=2). No hay menciones a RLHF ni DPO. El benchmark se evaluo sobre clases Java 21 standard-library autocontenidas (records, sealed interfaces, pattern matching, streams, java.util.concurrent, java.time); los proyectos Maven/Gradle multi-modulo y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada.

## Capacidades

- Generacion de codigo Java 21 conforme a la especificacion OpenJDK 21, con enfasis en compilacion limpia (`-Xlint:all -Werror`).
- Razonamiento de codigo y resolucion de problemas de programacion verificados por compilacion y ejecucion.
- Uso de caracteristicas modernas del lenguaje: records, sealed interfaces, pattern matching, streams y concurrencia con java.util.concurrent.
- Generacion conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el foco es Java 21.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Generacion de clases Java 21 autocontenidas en pipelines de CI: el modelo puede producir codigo que pase `javac --release 21 -Xlint:all -Werror` en un 70,2 % de los casos sobre el benchmark, integrarse en un paso de validacion automatica y reducir el numero de iteraciones de correccion frente a la base (4,60 % de Pass@1).
- Asistente de migracion a Java 21: reescribir codigo legacy hacia records, sealed interfaces y pattern matching, validando despues la compilacion y las pruebas con `java -ea` en local.
- Generacion de pruebas unitarias con la API de Java: el modelo tiene experiencia en java.util.concurrent y java.time, entornos habituales donde generar tests de concurrencia y fechas es laborioso.
- Autocompletado en IDE o editores especializados: distribuido via llama.cpp u Ollama con 2,55 GB de peso Q4_K_M, cabe en portatiles y ofrece una reduccion del 7,1 % en tokens de salida medios (801,4 frente a 863,1), lo que abarata el uso en editores.
- Evaluacion educativa y correccion automatica: comparar soluciones de alumnos que compilan y pasan pruebas de forma determinista, usando el modelo para explicar y proponer mejoras.
- Investigacion en evaluacion de codigo: servir como baseline pequeno y especializado frente a modelos de 27B o 120B en tareas Java 21 acotadas, con un coste de inferencia una o dos ordenes de magnitud menor.
- Backend de microservicios small: resolver tareas de dominio acotadas (transformacion, serializacion, validacion) en entornos donde no se despliegan modelos grandes por restricciones de GPU.

## Benchmarks y rendimiento

Resultados del hard_test verificado (n=500, misma base frente a modelo entrenado, todas las soluciones Java 21 con `-Xlint:all -Werror` y `java -ea`):

| Modelo | All-Java 21 Pass@1 | Zero-Warn Compile | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 55,40 % | 79,0 % | 76,8 % | 55,4 % | 947,7 |
| PrismJava-4B (4B Edge) | 35,40 % | 70,2 % | 55,0 % | 35,4 % | 801,4 |
| DeepSeek-V3.2 | 35,00 % | 73,4 % | 60,8 % | 35,0 % | 954,7 |
| Qwen3.8-27B | 32,80 % | 53,4 % | 46,0 % | 32,8 % | 1.137,4 |
| Qwen3.6-35B-A3B | 27,20 % | 48,6 % | 39,4 % | 27,2 % | 1.208,3 |
| GPT-OSS-120B | 25,20 % | 43,8 % | 41,6 % | 25,2 % | 1.792,7 |
| Qwen/Qwen3.5-4B (base identica) | 4,60 % | 25,8 % | 10,2 % | 4,6 % | 863,1 |

Mejora respecto a la base: Pass@1 de 4,60 % a 35,40 % (+30,80 pts), compilacion sin avisos de 25,8 % a 70,2 %, y tasa de acierto visible de 10,2 % a 55,0 % con oculto de 4,6 % a 35,4 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 2,55 GB en disco; la carga completa en memoria ronda 3-4 GB en funcion del contexto y los buffers de KV cache.
- GPU recomendadas: por su tamano, cualquier GPU consumer moderna es valida; no se aportan recomendaciones especificas de A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, con amplio margen (por ejemplo, GPUs de 8 GB o superiores); el tamano de 2,55 GB en Q4_K_M permite uso en portatiles con GPU discretas modestas o en modo CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismJava-4B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismJava-4B-GGUF:Q4_K_M`). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles; unicamente se conoce el contexto de ejemplo de 8192 tokens y la reduccion del 7,1 % en tokens medios de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Java 21 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJava-4B-GGUF | ~4B | no disponible | 35,40 % | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 4,60 % | no indicada en la ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 35,00 % | no indicada en la ficha | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 32,80 % | no indicada en la ficha | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 55,40 % | no indicada en la ficha | Hugging Face |

La ventaja competitiva de PrismJava-4B es su relacion parametros/rendimiento en Java 21: empatiza con DeepSeek-V3.2 y supera ligeramente a Qwen3.8-27B con una fraccion de los parametros, aunque queda por debajo de Gemma-4-31B-IT en la tarea evaluada. La comparativa se limita al benchmark propio del autor, no a evaluaciones independientes en HumanEval u otros conjuntos.

## Limitaciones y advertencias

- Evaluacion unica y del autor: los resultados proceden de un unico harness y corpus sinteticos; no hay validacion independiente.
- Brecha oculto/visible: el modelo pasa el 55,0 % de los casos visibles frente al 35,4 % de los ocultos, indicando sobreajuste parcial al conjunto visible.
- Alcance acotado a Java 21 standard-library: Maven/Gradle multi-modulo y frameworks de terceros como Spring o Netty quedan fuera de la distribucion evaluada y su rendimiento ahi es desconocido.
- Sin datos de contexto: no se publican la longitud de contexto del modelo base ni los idiomas soportados; el ejemplo usa 8192 tokens.
- Sesgos y alucinacion: no se han publicado analisis de sesgos; al ser un modelo de 4B, el riesgo de alucinacion en APIs poco conocidas o en proyectos complejos no debe subestimarse.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen/Qwen3.5-4B conviene verificar las condiciones del modelo base antes de produccion.
- Zero likes y descargas en el Hub: el modelo es reciente (creado el 2026-12-30) y no ha sido validado por la comunidad.
- Repositorio de solo 2,7 GB con una unica cuantizacion Q4_K_M; no hay versiones superiores (Q6, Q8, bf16) en el repo para evaluar la perdida de calidad por cuantizacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismJava-4B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismJava-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
