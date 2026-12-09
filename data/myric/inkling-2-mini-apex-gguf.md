# Myric/Inkling-2-Mini-APEX-GGUF

## Resumen

Inkling-2-Mini-APEX-GGUF es una cuantizacion en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Myric. El modelo original es un transformer con arquitectura MoE y capas recurrentes (looped transformer), con 26.070.385.152 parametros totales y licencia Apache 2.0. Esta publicacion concreta no es un modelo nuevo, sino una receta de cuantizacion medida y documentada que busca maximizar la fidelidad respecto a BF16 dentro de un presupuesto de bytes ajustado.

El archivo principal, `Inkling-2-Mini-APEX-measured.gguf`, ocupa 13,96 GB (4,28 bits por peso) y se construye a partir del GGUF BF16 usando una matriz de importancia ponderada por codigo y un barrido de sensibilidad por rol de tensor. Segun la model card, a igual tamano que la variante I-Compact del vendor, esta version queda un 24% mas cerca de BF16 en divergencia KL y completa una suite agentica de 42 tareas en un 28% menos de tiempo de reloj con un 35% menos de tokens de salida, manteniendo la misma puntuacion perfecta.

Su relevancia practica es doble: por un lado, demuestra que la asignacion por rol de tensor con medicion empirica bate a las recetas genericas de cuantizacion en este rango de tamano; por otro, la arquitectura Inkling-2 ya esta soportada en `llama.cpp` upstream (commit `1fe1c97` o posterior), lo que permite servir el modelo sin forks ni parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes (looped transformer); capas 6-17 se ejecutan tres veces por token |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio documentada; el modelo base soporta hasta 1M, sin evaluacion de contexto largo en esta publicacion |
| Tipos de cuantizacion | Receta mixta: Q6_K (attention), Q4_K (expertos intermedios y embeddings/salida), Q3_K (expertos de capas externas), IQ4_NL (ffn_down_exps), F32 (normas, convoluciones, routers, controles de bucle) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 13,96 GB, 4,28 bpw) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos que incorpora un mecanismo de bucle: las capas 6 a 17 se ejecutan tres veces por token compartiendo el mismo conjunto de pesos (`loop.start=6`, `loop.end=18`, `loop.count=3`). Esta publicacion no entrena ni afina el modelo, solo lo cuantiza, por lo que los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha reside en el proceso de cuantizacion. Se genera una matriz de importancia con `llama-imatrix` sobre un corpus de calibracion con aproximadamente un 70% de codigo (349 fragmentos, contexto de 512), se realiza un barrido de sensibilidad por rol de tensor y se asigna cada tipo de cuantizacion contra un presupuesto de bytes. El archivo `inkling2-apex-measured.txt` documenta la receta para 702 de los 704 tensores. La model card senala dos restricciones propias de la arquitectura: el tensor `ffn_down_exps` tiene `ne0 = 1152`, lo que impide codificarlo con K-quants y obliga a elegir entre `Q8_0`, `Q5_0`, `Q5_1`, `Q4_0`, `Q4_1` e `IQ4_NL` (8.200 millones de parametros afectados); y el bucle de capas 6-17 comparte pesos entre pasadas, un factor de confusion que el autor registra pero no resuelve.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento con esfuerzo configurable mediante el parametro `reasoning_effort`, con niveles de `minimal` a `max`; el nivel `minimal` es el mejor medido en la suite agentica.
- Ejecucion de tareas agenticas de multiples pasos: la suite de 42 tareas del laboratorio (25 generales, 5 dificiles, 9 frontier, 3 tier4a) se completa sin fallos, bucles ni items vacios.
- Capacidades multimodales del modelo base (imagen, audio y video) no verificadas en esta cuantizacion; la model card indica explicitamente que es solo texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Agentes autonomos en produccion: el modelo completa una suite agentica de 42 tareas con 253 items sin fallos en 49,1 minutos y 1.816 tokens de salida por tarea, lo que lo hace adecuado para pipelines de agentes donde el coste por tarea importa.
- Asistentes de codigo en local: la matriz de importancia esta ponderada al 70% con codigo y la receta asigna Q6_K a las capas de atencion, por lo que la fidelidad en tareas de programacion se prioriza sobre otras.
- Despliegue en hardware de gama alta de consumo: con 13,96 GB en formato GGUF y soporte en `llama.cpp` upstream, cabe en GPUs con 16 GB o mas de VRAM usando `llama-server`.
- Servicio con contexto medio: la configuracion recomendada (`-c 65536`) cubre conversaciones multi-turno y documentos de hasta 64K tokens, aunque la evaluacion de contexto largo no se ha realizado.
- Sustitucion de cuantizaciones genericas: para equipos que ya sirven Inkling-2-Mini en formato I-Compact, esta receta ofrece menor divergencia KL (0,008638 frente a 0,011336) con practicamente el mismo tamano (13,96 GB frente a 14,10 GB).
- Reproducibilidad e investigacion de cuantizacion: la publicacion incluye la receta completa, la matriz de importancia y los comandos de reproduccion, lo que permite auditar y replicar el proceso en otros modelos con arquitecturas similares.

## Benchmarks y rendimiento

Resultados de perplejidad y divergencia sobre el corpus `ppl_mixed_code_heavy.raw` (64 fragmentos de 512 de contexto, mismos fragmentos para todas las variantes, logits BF16 como referencia):

| Metrica | Este archivo | APEX I-Compact | BF16 |
|---|---:|---:|---:|
| Tamano | 13,96 GB | 14,10 GB | 52 GB |
| PPL | 2,0435 | 2,0617 | 2,0386 |
| KLD media | 0,008638 ± 0,000266 | 0,011336 ± 0,000285 | no aplica |
| RMS Δp | 3,046% | 3,540% | no aplica |
| Mismo top p | 97,647% | 97,414% | no aplica |
| pp512 / tg128 (GB10) | 830,6 / 41,5 | 764,6 / 36,6 | no disponible |

Suite agentica de 42 tareas con `reasoning_effort=minimal`:

| Metrica | Este archivo | I-Compact | I-Quality (minimal) |
|---|---:|---:|---:|
| Tareas | 42/42 | 42/42 | 42/42 |
| Items | 253/253 | 253/253 | 253/253 |
| Fallos / bucles / vacios | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Tiempo de reloj | 49,1 min | 68,4 min | 34,1 min |
| Tokens de salida por tarea | 1.816 | 2.788 | 1.064 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB solo para los pesos; con contexto de 65.536 tokens y cache KV hay que anadir varios GB adicionales segun el numero de capas y cabezas.
- GPU recomendadas: cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090, A100 40 GB, H100) para contexto completo; en GPUs de 16 GB puede requerir reducir contexto o descargar capas a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con margen para contexto moderado; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con contexto reducido.
- Opciones de despliegue: `llama.cpp` upstream (commit `1fe1c97` o posterior, con `src/models/inkling2-loop.cpp`), `llama-server` con `--jinja -fa on -c 65536`. No se menciona soporte para vLLM, TGI u Ollama en la informacion disponible.
- Rendimiento medido en GB10: 830,6 tokens/s en prefill (pp512) y 41,5 tokens/s en generacion (tg128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | KLD vs BF16 | Licencia |
|---|---|---:|---:|---:|---|
| Inkling-2-Mini-APEX-measured (esta ficha) | 26,07B | 64K configurado (1M en el base) | 13,96 GB | 0,008638 | Apache 2.0 |
| Inkling-2-Mini APEX I-Compact (mudler) | 26,07B | idem | 14,10 GB | 0,011336 | Apache 2.0 |
| Inkling-2-Mini APEX I-Quality (mudler) | 26,07B | idem | 18,68 GiB | no disponible | Apache 2.0 |
| Inkling-2-Mini BF16 (ggml-org) | 26,07B | idem | 52 GB | referencia | Apache 2.0 |

Las tres variantes cuantizadas pertenecen al mismo modelo base y comparten arquitectura y licencia; la diferencia esta en la receta de cuantizacion. I-Quality obtiene mejores tiempos y menor numero de tokens de salida en la suite agentica, pero a costa de un 34% mas de peso.

## Limitaciones y advertencias

- Solo texto: las rutas multimodales del modelo base (imagen, audio, video) no se han probado en esta cuantizacion.
- Contexto: la model card indica que el modelo soporta hasta 1M tokens, pero no se ha evaluado el rendimiento en contexto largo; la configuracion de servicio documentada es de 64K.
- Idioma: solo se declara ingles; no hay evaluacion de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se han publicado mediciones especificas de factualidad o alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Cuantizacion: la receta usa tipos agresivos (Q3_K en expertos de capas externas e IQ4_NL en `ffn_down_exps`) que degradan ligeramente la fidelidad respecto a BF16 (PPL 2,0435 frente a 2,0386; RMS Δp del 3,046%).
- Restriccion de `ffn_down_exps`: el tensor no admite K-quants por su dimension `ne0 = 1152`; `llama-quantize` cae silenciosamente a tipos legacy de 32 bloques si no se especifica uno valido.
- Factor de confusion no resuelto: el bucle de capas 6-17 comparte pesos entre pasadas y no se ha establecido si amplifica el error de cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si anaden restricciones adicionales.
- El archivo `Inkling-2-Mini-APEX-I-Quality.gguf` incluido en el repositorio no es del autor de esta ficha, sino una copia sin cambios del vendor; no debe atribuirse a esta receta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Inkling-2-Mini-APEX-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF BF16 de referencia: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Variantes APEX del vendor: https://huggingface.co/mudler/Inkling-2-Mini-APEX-GGUF
- Benchmarks del laboratorio (42 tareas): https://huggingface.co/Myric/apex-quant-benchmarks
