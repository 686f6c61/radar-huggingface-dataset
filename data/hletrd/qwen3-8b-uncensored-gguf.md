# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-8B (8.190.735.360 parametros) modificado mediante una tecnica de "abliteracion" para eliminar la direccion de rechazo aprendida en cada capa. El autor, hletrd, publica el modelo en formato GGUF listo para su uso con llama.cpp, junto con un fichero imatrix de 10,70 MB empleado para la cuantizacion con importancia. La edicion elimina una direccion proyectada de media inofensiva por capa, con 58 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores), dejando intactos los embeddings y la cabeza del modelo de lenguaje.

El modelo resuelve el problema de los rechazos innecesarios en aplicaciones de generacion de texto: segun la model card, la tasa de rechazo en HarmBench-200 (BF16, modo thinking desactivado, decodificacion greedy) baja del 76,5 % al 0,5 %, mientras que en Alpaca-100 se mantiene en el 0,0 %. Es relevante para desarrolladores que necesitan un modelo de 8B con licencia Apache 2.0, ejecutable en hardware consumer mediante llama.cpp y con un equilibrio documentado entre fidelidad a la distribucion original (KL y top-1 frente al Qwen3-8B BF16) y reduccion de rechazos.

El repositorio ocupa 38,3 GB e incluye varias cuantizaciones (Q8_0 hasta Q2_K) con sus metricas de divergencia KL y acuerdo top-1 publicadas. El modelo base hereda la arquitectura transformer de Qwen3-8B; la model card no detalla la arquitectura interna ni el contexto maximo del base, por lo que esos datos se marcan como no disponibles cuando no aparecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B); detalles internos no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K (con fichero imatrix) |
| Idiomas soportados | en (segun metadatos del Hub y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B (revision `b968826d9c46`) y aplica una edicion de abliteracion: se elimina una direccion proyectada de media inofensiva por capa, con 58 canales de norma alta puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican. No se ha realizado un reentrenamiento completo; se trata de una intervencion sobre los pesos del modelo base para suprimir la direccion de rechazo.

La model card no documenta datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) porque el modelo no se entrena desde cero, sino que se edita a partir de Qwen3-8B. Tampoco se describe innovacion tecnica adicional mas alla de la propia abliteracion y del uso de un fichero imatrix (10,70 MB) para la cuantizacion con importancia. Las cuantizaciones se evaluan frente al Qwen3-8B BF16 original en fragmentos de 512 tokens, con metricas de divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y tag `conversational`.
- Razonamiento y modo thinking heredados de Qwen3-8B; la model card reporta metricas con el modo thinking desactivado, pero no detalla el comportamiento con thinking activado.
- Reduccion de rechazos: tasa de rechazo en HarmBench-200 del 0,5 % en BF16 (frente al 76,5 % del base) y 0,0 % en Alpaca-100.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de cuantizacion con imatrix para preservar calidad en tamanos reducidos.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- Capacidades multilingues: solo se declara ingles (`en`); no se documenta soporte de otros idiomas.

## Casos de uso

- Generacion de texto sin rechazos en aplicaciones creativas: el modelo mantiene la distribucion de Qwen3-8B (KL de 0,0022 en Q8_0 y 0,0267 en Q4_K_M frente al BF16) mientras reduce la tasa de rechazo a 0,5 % en HarmBench-200, lo que lo hace adecuado para ficcion, guiones o contenido editorial donde los filtros del modelo base resultan restrictivos.
- Despliegue local en hardware consumer: las cuantizaciones Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) caben en GPU de gama consumer con 8-12 GB de VRAM y se ejecutan con `llama-cli` o `llama.cpp`, segun el ejemplo de la model card (`llama-cli -m ... --jinja -c 8192 -ngl 99`).
- Evaluacion de seguridad y red teaming: al eliminar la direccion de rechazo, el modelo sirve como referencia para estudiar comportamientos sin filtros y comparar con el Qwen3-8B original en tareas de analisis de sesgos y jailbreaks.
- Servicio de generacion de texto en ingles via endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en infraestructuras de inferencia gestionadas con API compatible con OpenAI.
- Prototipado de asistentes conversacionales en ingles: el pipeline `text-generation` y el tag `conversational` lo orientan a dialogos multi-turno, con contexto de al menos 8192 tokens en el ejemplo de ejecucion.
- Investigacion sobre cuantizacion: el repositorio publica metricas KL y top-1 por cuantizacion (Q8_0 a Q2_K) y el fichero imatrix, lo que permite estudiar el impacto de la cuantizacion en un modelo editado.
- Fine-tuning posterior o destilacion: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para experimentos de adaptacion, aunque para reentrenamiento convendria partir de los pesos en BF16 del modelo base.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al Qwen3-8B BF16 original (fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| Q8_0 | 8,71 GB | 0,0022 / 97,78 % | 0,0022 / 98,09 % |
| Q6_K | 6,73 GB | 0,0054 / 96,53 % | 0,0051 / 96,97 % |
| Q5_K_M | 5,85 GB | 0,0098 / 95,67 % | 0,0091 / 95,96 % |
| Q4_K_M | 5,03 GB | 0,0267 / 93,22 % | 0,0229 / 93,81 % |
| IQ4_XS | 4,56 GB | 0,0346 / 92,45 % | 0,0321 / 92,94 % |
| Q3_K_M | 4,12 GB | 0,0899 / 87,82 % | 0,0953 / 88,31 % |
| Q2_K | 3,28 GB | 0,2361 / 80,14 % | 0,2657 / 79,23 % |

Metricas de rechazo (BF16, thinking desactivado, greedy):

| Benchmark | Qwen3-8B base | Qwen3-8B-Uncensored |
|---|---|---|
| HarmBench-200 (tasa de rechazo) | 76,5 % | 0,5 % |
| Alpaca-100 (tasa de rechazo) | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,28 GB (Q2_K) y 8,71 GB (Q8_0) solo para los pesos; hay que anadir la cache KV, que depende del contexto configurado (el ejemplo usa 8192 tokens).
- GPU recomendadas: no se especifican en la model card; por tamano, Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) son adecuadas para GPU consumer de 8-12 GB de VRAM; Q8_0 (8,71 GB) requiere al menos 12 GB.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para cuantizaciones Q4_K_M o inferiores; Q8_0 necesita 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), cualquier runtime compatible con GGUF (Ollama, LM Studio, entre otros) y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Fichero imatrix: `Qwen3-8B-Uncensored.imatrix` (10,70 MB), util para recuantizar con importancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored-GGUF | 8.190.735.360 | no disponible (ejemplo con 8192) | HarmBench-200: 0,5 %; KL Q4_K_M: 0,0267 | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | no disponible | HarmBench-200: 76,5 % | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, por lo que el modelo puede generar contenido que el Qwen3-8B base rechazaria; requiere filtros y politicas de uso externas en produccion.
- Sesgos conocidos: no documentados en la model card; al heredar los pesos de Qwen3-8B, es previsible que conserve sus sesgos, pero no hay evaluacion publicada en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de conocimiento (MMLU, GSM8K); la edicion de pesos puede degradar ligeramente la calidad, como indican las metricas KL/top-1 frente al BF16.
- Limitaciones de idioma: solo se declara ingles (`en`); el comportamiento en castellano u otros idiomas no esta documentado.
- Limitaciones de contexto: la model card no especifica la longitud maxima de contexto; el ejemplo de ejecucion usa 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado sin filtros.
- Caveat de cuantizacion: Q2_K y Q3_K_M muestran degradacion notable (top-1 de 80,14 % y 87,82 % en WikiText-2); para produccion se recomienda Q5_K_M o superior.
- El modelo base es Qwen/Qwen3-8B en revision `b968826d9c46`; cambios en el base no se reflejan automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
- Fichero imatrix: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/Qwen3-8B-Uncensored.imatrix
