# flintglass/PrismNumPy-27B-GGUF

## Resumen

PrismNumPy-27B es un ajuste fino (LoRA PEFT) del modelo denso Qwen/Qwen3.8-27B, desarrollado por el usuario flintglass y especializado en computacion cientifica con NumPy y SciPy. Su objetivo es resolver tareas de programacion numerica vectorizada en Python, con soluciones verificadas mediante ejecucion real frente a baterias de tests visibles y ocultas (precision numerica, broadcasting, dtypes y casos limite). El repositorio publicado contiene unicamente la version cuantizada en GGUF Q4_K_M (15,59 GB) para su uso con llama.cpp y Ollama.

El modelo tiene 26.895.998.464 parametros (unos 26,9B densos, sin componentes MoE) y se entrena solo sobre el corpus sintetico flintglass/PrismNumPy-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado con arneses de NumPy y SciPy. Frente a la base identica, mejora el Pass@1 en tareas de NumPy+SciPy del 57,00% al 60,40% y reduce la longitud media de salida un 36,5% (de 1109,4 a 704,9 tokens), lo que lo hace relevante para pipelines donde la verbosidad y los errores numericos son costosos.

La licencia es Apache-2.0 tanto para el ajuste como para el corpus, lo que facilita su integracion comercial. Ahora bien, las cifras publicadas son de un benchmark sintetico y auto-contenido, sin soporte de E/S de disco, bindings de GPU ni librerias de ploteo, por lo que deben interpretarse como una mejora acotada a ese dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B; detalles de atencion no disponibles) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (PrismNumPy-27B-Q4_K_M.gguf, 15,59 GB); adaptador LoRA PEFT en el repo flintglass/PrismNumPy-27B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parametros, y se ajusta mediante LoRA PEFT con el corpus sintetico flintglass/PrismNumPy-Hard-Corpus. El corpus se genero con google/gemma-4-26b-a4b-it bajo licencia Apache-2.0 y cada solucion se ejecuto y verifico con arneses de NumPy y SciPy. La seleccion de checkpoint se hizo exclusivamente sobre validacion (best_epoch=2), sin filtrar por el conjunto de test final.

La evaluacion se realiza sobre un conjunto `hard_test` de n=500 problemas con dos niveles de verificacion: tests visibles (parte de la especificacion) y tests ocultos adversariales que comprueban precision numerica, reglas de broadcasting, tipos de dato y casos limite. No se documentan detalles de la arquitectura interna (tipo de atencion, uso de RLHF/DPO, numero de tokens de entrenamiento ni composicion exacta del dataset), por lo que esos datos no estan disponibles.

## Capacidades

- Generacion de codigo Python para computacion numerica con NumPy y SciPy.
- Implementacion de rutinas vectorizadas: operaciones con arrays, broadcasting, manipulado de dtypes y comprobaciones de precision numerica.
- Resolucion de problemas con casos limite (valores NaN/Inf, formas irregulares, desbordamientos de dtype).
- Generacion de codigo mas conciso: reduccion del 36,5% en tokens de salida medios frente a la base.
- Conversacion multiturno (el repo incluye el tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp y Ollama.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia en cuadernos cientificos: generacion de rutinas NumPy/SciPy para analisis de datos tabulares, con especial atencion a broadcasting y dtypes, donde el modelo rinde mas que su base identica (60,40% frente a 57,00% Pass@1 en el benchmark).
- Integracion en pipelines de ciencia de datos: autocompletado de funciones vectorizadas a partir de pruebas visibles, reduciendo la verbosidad de la salida (704,9 tokens medios frente a 1109,4) y el coste de revision.
- Generacion de tests numericos: a partir de una funcion dada, producir conjuntos de casos limite y comprobaciones de precision con `numpy.testing` o `scipy` para ejecutar en CI.
- Migracion de codigo numerico: reescritura de bucles Python hacia operaciones vectorizadas con NumPy, aprovechando el foco del ajuste en broadcasting y dtypes.
- Modelos de simulacion y procesado de senal: propuestas de implementaciones con SciPy (filtros, interpolacion, transformadas) que el desarrollador puede validar ejecutando los tests.
- Despliegue local con Ollama: prototipado sin GPU de gama alta gracias a la cuantizacion Q4_K_M de 15,59 GB, usando `ollama run hf.co/flintglass/PrismNumPy-27B-GGUF:Q4_K_M`.
- Servicio interno de generacion de codigo: exposicion mediante `llama-server` en un endpoint compatible con la API de OpenAI para herramientas internas de analisis cientifico.

## Benchmarks y rendimiento

Resultados publicados en el conjunto `hard_test` (n=500), comparando base y modelo entrenado con el mismo entorno:

| Modelo | Pass@1 NumPy+SciPy | Hygiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| PrismNumPy-27B (27B denso) | 60,40% | 86,4% | 72,0% | 60,4% | 704,9 |
| Base identica (Qwen/Qwen3.8-27B) | 57,00% | 81,0% | 69,8% | 57,0% | 1109,4 |
| Qwen3.8-27B | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| GPT-OSS-120B | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 15-16 GB solo para los pesos en Q4_K_M; anadir 1-3 GB de overhead de contexto KV segun la longitud de contexto configurada. El ejemplo oficial usa `-c 8192`, que supone varios GB adicionales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para uso comodo con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado (8192 tokens) con Q4_K_M.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas con Q4_K_M; en GPUs de 16 GB puede requerir contexto muy reducido o descarga parcial a CPU via offload.
- Opciones de despliegue: llama.cpp (`llama-server -hf flintglass/PrismNumPy-27B-GGUF:Q4_K_M --port 8080 -c 8192`), Ollama (`ollama run hf.co/flintglass/PrismNumPy-27B-GGUF:Q4_K_M`). Para vLLM, TGI y otras no hay conversion GGUF publicada ni datos de soporte.
- Latencia y throughput: no disponibles. El unico dato de coste computacional publicado es la reduccion del 36,5% en tokens generados por solucion (704,9 frente a 1109,4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 NumPy+SciPy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismNumPy-27B-GGUF | 26,9B densos | No disponible | 60,40% | Apache-2.0 | GGUF en Hub |
| Qwen/Qwen3.8-27B (base) | 27B densos (aprox.) | No disponible | 57,00% | No disponible en la informacion | Hub |
| Gemma-4-31B-IT | 31B (aprox.) | No disponible | 77,00% | No disponible en la informacion | Hub |
| DeepSeek-V3.2 | No disponible | No disponible | 66,40% | No disponible en la informacion | Hub |
| Qwen3.6-35B-A3B | 35B (MoE, activos no disponibles) | No disponible | 41,00% | No disponible en la informacion | Hub |

En la comparativa publicada, PrismNumPy supera a su base identica y a Qwen3.8-27B en Pass@1, pero queda por detras de Gemma-4-31B-IT y DeepSeek-V3.2 en exactitud; a cambio, es el modelo con menor numero de tokens medios de salida de la tabla (704,9).

## Limitaciones y advertencias

- Dominio muy acotado: el ajuste cubre exclusivamente computacion numerica vectorizada con NumPy y SciPy sin E/S de disco, bindings de GPU ni librerias de ploteo; otros tipos de codigo Python no estan evaluados.
- Benchmark sintetico y auto-contenido: las cifras (60,40% Pass@1) provienen de un conjunto generado automaticamente con gemma-4-26b-a4b-it, no de benchmarks publicos independientes, y no hay datos de MMLU, HumanEval ni similares.
- Riesgo de alucinacion: no se han publicado tasas especificas; la metrica hygiene es del 86,4%, inferior a la de Gemma-4-31B-IT (99,2%) y DeepSeek-V3.2 (99,6%), lo que indica un porcentaje no trivial de salidas con problemas de formato o de cumplimiento de especificacion.
- La evaluacion pasa por tests visibles (72,0%) pero cae notablemente en los ocultos (60,4%), una diferencia de 11,6 puntos que sugiere sobreajuste a las especificaciones presentes en el enunciado.
- Idiomas soportados no declarados en el Hub, aunque el modelo base es alineado principalmente con ingles y chino; no se garantiza calidad en castellano.
- La version principal es un adaptador LoRA; el repositorio GGUF solo publica Q4_K_M, por lo que no hay variantes de mayor o menor precision para ajustar rendimiento y calidad.
- El contexto no se documenta en la model card; el ejemplo de llama-server emplea 8192 tokens, pero no hay confirmacion del maximo soportado tras el ajuste.
- Licencia Apache-2.0 permisiva para uso comercial, sin restricciones adicionales, pero el aval de calidad se limita a las metricas autoninformadas por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismNumPy-27B-GGUF
- Adaptador LoRA PEFT: https://huggingface.co/flintglass/PrismNumPy-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
