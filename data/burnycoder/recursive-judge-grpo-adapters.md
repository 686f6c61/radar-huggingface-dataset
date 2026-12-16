# BurnyCoder/recursive-judge-grpo-adapters

## Resumen

`recursive-judge-grpo-adapters` es una coleccion de adaptadores PEFT (LoRA) publicada por el usuario BurnyCoder sobre modelos Qwen, orientada a un estudio de investigacion sobre aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) y jueces recursivos ("verifying verifier of verifier"). El repositorio no distribuye pesos completos, sino deltas de adaptadores en formato safetensors que deben cargarse sobre el modelo base correspondiente.

El modelo base declarado en los metadatos es `Qwen/Qwen2.5-1.5B-Instruct`, aunque la model card tambien referencia `Qwen/Qwen3.5-2B-Base` y el uso de jueces congelados `Qwen3.5-4B` durante el entrenamiento. El objetivo del trabajo es medir si anadir jueces adicionales en el bucle de recompensa mejora la exactitud del "solver" (el modelo que resuelve problemas aritmeticos de dos pasos) sin degradar la calidad de las verificaciones.

Su relevancia es metodologica mas que de producto: documenta con datos pareados, intervalos de confianza y replicas de semilla como cambia la exactitud del solver al pasar de uno a dos y tres jueces, y muestra que el beneficio se satura (dos jueces +34,38 pp frente a uno; tres jueces +28,12 pp). El tamano del repositorio es de 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores PEFT (LoRA) sobre transformer decoder-only Qwen |
| Parametros totales | No disponible (depende del base: 1,5B en Qwen2.5-1.5B-Instruct; ~2B en Qwen3.5-2B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo; la model card menciona pruebas con NF4 en el solver |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct, Qwen/Qwen3.5-2B-Base |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion | 2026-11-26 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA entrenados con GRPO, un algoritmo de optimizacion de politica que agrupa varias respuestas por prompt y calcula ventajas relativas dentro del grupo. El bucle de recompensa es "recursivo": un juez inicial (Judge 1) emite un veredicto sobre la respuesta del solver y cada juez adicional lee los informes anteriores antes de emitir su propio veredicto. Solo el solver aprende; los jueces permanecen congelados.

El estudio compara tres brazos con presupuesto identico de 256 actualizaciones, misma inicializacion, misma semilla y mismo orden de prompts: un juez, dos jueces y tres jueces. Los jueces usados en la comparativa principal son instancias congeladas de Qwen3.5-4B (`winner-d1`, `winner-d2`, `winner-d3`), con replicas de semilla `-29` y `-43` y una repeticion con la misma semilla `winner-d2-17r`. La revision original del solver es `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`. El entrenamiento no es bit-reproducible: la primera divergencia registrada entre el brazo de uno y dos jueces es una diferencia numerica en el calculo del optimizador en la actualizacion 3 (normas de gradiente 19,375 frente a 18,625), antes de que los creditos relativos de los jueces difieran en la actualizacion 22.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de dos pasos (el dominio evaluado en el estudio: expresiones como `(47 - 9) - 7` con dos resultados intermedios).
- Razonamiento paso a paso con salida estructurada de dos pasos (`0, 12`, `51, 46`, etc.).
- Aprendizaje por refuerzo con recompensas basadas en jueces LLM (GRPO con creditos relativos por grupo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible fuera del dominio aritmetico evaluado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el repositorio incluye adaptadores especificos por rol y por ejecucion (`runs/RUN_ID`, `runs/calibrated/RUN_ID`, `runs/new-judges/winner-d1`, `winner-d2`, `winner-d3`, `runs/solver-fit/`), lo que permite reproducir cada brazo del estudio por separado.

## Casos de uso

- Reproduccion de investigacion en RLHF/RLVR: cargar los adaptadores `winner-d1`, `winner-d2` y `winner-d3` sobre el base Qwen para replicar la comparativa de uno, dos y tres jueces con el mismo presupuesto de 256 actualizaciones y comprobar los intervalos pareados publicados.
- Estudio de jueces recursivos: usar los adaptadores como solver fijo y sustituir el juez congelado por otros modelos para medir si el patron de saturacion (dos jueces mejor que tres) se mantiene con jueces de distinta familia.
- Evaluacion de robustez de recompensas: analizar los casos concretos documentados en la model card (por ejemplo `(7 - 7) + 12`, donde los tres solvers producen `0,19` en lugar de `0, 12`) para estudiar modos de fallo inducidos por el juez.
- Docencia y formacion en RL para LLMs: el repositorio de datos y logs asociado (`BurnyCoder/recursive-judge-grpo-study`) permite recorrer rollouts, recompensas y puntuaciones exactas paso a paso, util como material practico de un curso sobre GRPO.
- Auditoria de reproducibilidad: comparar las normas de gradiente y el primer punto de divergencia (actualizacion 3 y actualizacion 22) para ilustrar por que el entrenamiento con GRPO no es bit-reproducible y como aislar la fuente de la diferencia.
- Pruebas de hardware y precision: los adaptadores de `runs/solver-fit/` registran su propio modelo base, revision y precision, y la model card reporta una prueba con cuantizacion NF4 en la que se completo una actualizacion y se parsearon 16/16 respuestas, util para validar pipelines de entrenamiento en GPU de consumo.
- Analisis de calibracion de veredictos: los datos muestran que los tres jueces coincidieron en 96/96 respuestas de desarrollo guardadas, lo que sirve como caso de estudio sobre redundancia de jueces y coste computacional asociado.

## Benchmarks y rendimiento

Resultados del estudio con jueces congelados Qwen3.5-4B (32 problemas de desarrollo):

| Solver | Actualizaciones | Grupos con recompensa mixta | Soluciones exactas |
|---|---|---|---|
| Solver inicial | 0 | — | 20/32 (62,5%) |
| Juez 1 congelado | 256 | 17/256 | 18/32 (56,2%) |
| Juez 2 congelado | 256 | 17/256 | 29/32 (90,6%) |
| Juez 3 congelado | 256 | 15/256 | 27/32 (84,4%) |

Comparativas pareadas (mismos problemas entre checkpoints, intervalo del 95% remuestreando problemas dentro de una sola semilla):

| Comparacion | Ganadas | Perdidas | Diferencia (pp) | Intervalo pareado 95% (pp) |
|---|---|---|---|---|
| Uno menos inicial | 3 | 5 | -6,25 | -25,0 a +9,4 |
| Dos menos uno | 12 | 1 | +34,38 | +15,6 a +53,1 |
| Tres menos uno | 10 | 1 | +28,12 | +9,4 a +46,9 |
| Tres menos dos | 0 | 2 | -6,25 | -15,6 a +0,0 |

Calificacion de las respuestas fijas de cada checkpoint:

| Respuestas de | Exactas del solver | Veredictos correctos J1 | J2 | J3 | Arreglos de J3 | Errores nuevos de J3 |
|---|---|---|---|---|---|---|
| Solver con Juez 1 | 18/32 | 20/32 | 20/32 | 20/32 | 0 | 0 |
| Solver con Juez 2 | 29/32 | 28/32 | 28/32 | 28/32 | 0 | 0 |
| Solver con Juez 3 | 27/32 | 26/32 | 26/32 | 26/32 | 0 | 0 |

Ejemplos de respuestas sobre el mismo calculo:

| Expresion | Pasos exactos | Solver 1 juez | Solver 2 jueces | Solver 3 jueces |
|---|---|---|---|---|
| (7 - 7) + 12 | 0, 12 | `0,19` (incorrecto) | `0,19` (incorrecto) | `0,19` (incorrecto) |
| (39 + 12) - 5 | 51, 46 | `51,46` (correcto) | `51,46` (correcto) | `51,46` (correcto) |
| (47 - 9) - 7 | 38, 31 | `38, 21` (incorrecto) | `38,31` (correcto) | `38,31` (correcto) |
| (12 - 12) + 11 | 0, 11 | `0,13` (incorrecto) | `0,11` (correcto) | `0,13` (incorrecto) |
| (1 + 6) - 6 | 7, 1 | `7,1` (correcto) | `7,-5` (incorrecto) | `7,-5` (incorrecto) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 0,4 GB y contiene solo adaptadores; la VRAM depende del modelo base cargado (Qwen2.5-1.5B-Instruct o Qwen3.5-2B-Base). En precision completa, 1,5B parametros en bf16 ocupan aproximadamente 3 GB de pesos; en cuantizacion de 4 bits (NF4), del orden de 1 GB.
- La model card reporta una prueba de hardware con el solver en NF4 en la que se completo una actualizacion y se parsearon 16/16 respuestas; no se especifica la GPU empleada.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) con el base de 1,5B en 4 u 8 bits; con el base de 2B el margen es algo menor pero sigue siendo viable.
- Para entrenamiento GRPO con jueces congelados de 4B (Qwen3.5-4B) hace falta memoria adicional para el juez, aunque este no se actualiza; se recomienda al menos 24 GB de VRAM o descarga del juez a CPU/otra GPU.
- Opciones de despliegue: la libreria declarada es `peft`; los adaptadores se cargan con `PeftModel` sobre el base en transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors de adaptadores no es directamente compatible con llama.cpp sin fusionar previamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| recursive-judge-grpo-adapters (este) | Adaptadores sobre 1,5B / 2B | No disponible | Adaptadores LoRA de un estudio GRPO con jueces recursivos | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica de Qwen) | Modelo instructivo generalista | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Base | ~2B | No disponible | Modelo base generalista | No disponible en la informacion | Hugging Face |
| Qwen3.5-4B (juez congelado) | ~4B | No disponible | Juez LLM usado en el bucle de recompensa | No disponible en la informacion | Hugging Face |

La comparativa es limitada porque este repositorio no es un modelo autonomo sino un conjunto de adaptadores experimentales; su rendimiento solo es interpretable junto al base y al protocolo de evaluacion del estudio (32 problemas de desarrollo, una semilla).

## Limitaciones y advertencias

- No es un modelo listo para produccion: son adaptadores de investigacion con 0 descargas y una evaluacion sobre 32 problemas de desarrollo y una unica semilla; los intervalos de confianza son amplios (por ejemplo, -25,0 a +9,4 pp en la comparacion uno menos inicial).
- El dominio evaluado es aritmetica de dos pasos; no hay evidencia de generalizacion a otras tareas.
- El entrenamiento no es bit-reproducible: la primera diferencia registrada entre brazos es numerica en el optimizador (actualizacion 3), no atribuible al credito de los jueces.
- La linea base de un juez se registro despues de conocer las puntuaciones de los brazos con mas jueces, lo que introduce un caveat metodologico explicito en la model card.
- Los tres jueces devolvieron el mismo veredicto en 96/96 respuestas guardadas, por lo que el beneficio observado con dos jueces no proviene de corregir veredictos del juez, sino de cambios en el credito relativo dentro de los grupos (1/256 grupos en el brazo de dos jueces).
- Riesgo de alucinacion: presente en el dominio aritmetico, con errores sistematicos como `0,19` en lugar de `0, 12` en los tres solvers.
- Sesgos conocidos, limitaciones de idioma y de contexto: no disponibles.
- Restricciones de licencia: Apache 2.0 en el repositorio de adaptadores; deben verificarse las licencias de los modelos base (Qwen2.5-1.5B-Instruct y Qwen3.5-2B-Base) antes de uso comercial.
- El identificador del modelo base en los metadatos (`Qwen/Qwen2.5-1.5B-Instruct`) no coincide con el base citado en la model card para los brazos principales (`Qwen/Qwen3.5-2B-Base` y jueces Qwen3.5-4B); hay que comprobar que adaptador corresponde a que base antes de cargarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/BurnyCoder/recursive-judge-grpo-adapters
- Dataset del estudio (datos crudos, logs y paper): https://huggingface.co/datasets/BurnyCoder/recursive-judge-grpo-study
- Repositorio del estudio: https://github.com/BurnyCoder/verifying-verifier-of-verifier-llm-reinforcement-learning
- Documentacion de uso de adaptadores: https://github.com/BurnyCoder/verifying-verifier-of-verifier-llm-reinforcement-learning/blob/main/docs/usage.md#using-a-published-adapter
- Protocolo y decodificador del estudio: https://github.com/BurnyCoder/verifying-verifier-of-verifier-llm-reinforcement-learning/blob/main/reports/newer-frozen-judges.md#online-solver-comparison
- Resultados de rollouts, recompensas y puntuaciones exactas: https://github.com/BurnyCoder/verifying-verifier-of-verifier-llm-reinforcement-learning/tree/main/results/new-judges
- Explorador interactivo: https://burnycoder.github.io/verifying-verifier-of-verifier-llm-reinforcement-learning/
