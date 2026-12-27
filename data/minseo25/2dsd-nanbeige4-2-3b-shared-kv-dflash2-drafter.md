# minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter

## Resumen

`minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter` es un drafter de decodificacion especulativa (DFlash-2) disenado para acelerar la inferencia del modelo objetivo `minseo25/2dsd-nanbeige4.2-3b-shared-kv`, una variante con comparticion de KV a traves de loops del modelo Nanbeige4.2-3B. Lo publica el usuario `minseo25` en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), desarrollado por SqueezeAILab, y se distribuye bajo licencia Apache 2.0.

El modelo no es un modelo de proposito general: es un componente auxiliar de aproximadamente 1.380 millones de parametros que propone tokens candidatos en bloques de tamano k = 16 para que el modelo objetivo los verifique. No genera respuestas finales por si mismo; sirve para reducir el coste de decodificacion de modelos con arquitectura de loops, manteniendo la salida greedy y la distribucion de muestreo originales gracias a un selector de candidatos y a la verificacion con el ultimo loop.

Su relevancia es practica: segun los datos publicados por el autor, el sistema completo alcanza una mejora media de 2,58x en throughput (de 153,4 a 396,4 tokens por segundo) frente a la decodificacion autorregresiva del modelo base en tareas de razonamiento y codigo, con concurrencia 1 y decodificacion greedy sobre una GPU H100 NVL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DFlash de 5 capas Transformer con convoluciones causales dentro de bloque y selector de candidatos (rango 256, top 16 tokens), anchura oculta 3072 |
| Parametros totales | 1.382.839.552 (metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter emplea un backbone DFlash de cinco capas Transformer con la misma anchura oculta que el modelo objetivo (3072), convoluciones causales dentro de bloque y un selector de candidatos de rango 256 con top 16 tokens, operando con un tamano de bloque k = 16. Un unico drafter sirve para todos los niveles de loop r = 1, ..., R, con R = 2. El modelo reutiliza los embeddings congelados y la LM head del objetivo; la mascara de embeddings es aprendida.

Las entradas de contexto de loop se extraen de cinco capas del objetivo por loop (indices 0-based 1, 6, 10, 14 y 19 de las 22 totales): al redactar en el loop r, el contexto combina las caracteristicas del loop R de los tokens ya confirmados con las del loop r de los tokens en curso. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 16 y profundidades r en {1, 2} muestreadas de forma uniforme.

La decodificacion especulativa de 2DSD verifica con el ultimo loop, por lo que preserva las salidas greedy del objetivo y su distribucion de muestreo. Por defecto la decodificacion es greedy; para muestreo se recomienda `--temperature 0.6 --top-p 0.95`.

## Capacidades

- Proposicion de tokens candidatos en bloques de 16 para decodificacion especulativa sobre un modelo objetivo concreto.
- Servicio a multiples profundidades de loop (r = 1 y r = 2) con un unico modelo.
- Verificacion con el ultimo loop que preserva las salidas greedy y la distribucion de muestreo del objetivo.
- Reutilizacion de embeddings y LM head del modelo objetivo, lo que reduce el coste de almacenamiento del drafter.
- Decodificacion greedy por defecto y soporte de muestreo configurable (temperatura y top-p).
- No soporta generacion autonoma de texto, tool calling, agentes, vision ni audio: es exclusivamente un componente de aceleracion.

## Casos de uso

- Servicio de inferencia de alta concurrencia sobre el objetivo Nanbeige4.2-3B: integrar el drafter mediante el repositorio 2DSD para reducir latencia en produccion, con una mejora media de 2,58x en throughput segun los datos del autor.
- Evaluacion de modelos de razonamiento: los benchmarks publicados incluyen GSM8K, MATH-500, AIME24/25, GPQA-Diamond y OlympiadBench, tareas donde el drafter acelera la generacion de cadenas de razonamiento largas manteniendo las salidas greedy del objetivo.
- Generacion de codigo en pipelines de evaluacion: con HumanEval+ y MBPP+ reportados a 2,84x y 2,46x respectivamente, el drafter reduce el tiempo de ejecucion de suits de evaluacion masivas.
- Aplicaciones interactivas con requisitos de latencia baja: al operar con bloques de 16 tokens y verificar con el ultimo loop, permite mantener tiempos de respuesta consistentes en chats de un solo usuario.
- Reduccion de coste en despliegues con GPUs de gama alta: con H100 NVL se reportan 396,4 tokens por segundo de media, lo que permite servir mas solicitudes por unidad de hardware.
- Investigacion sobre decodificacion especulativa en modelos con loops: el repositorio 2DSD y el paper permiten reproducir el entrenamiento con 13.000 prompts y evaluar distintas profundidades de loop.

## Benchmarks y rendimiento

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 158,1 | 403,9 | 2,55x |
| MATH-500 | 156,3 | 476,2 | 3,05x |
| HumanEval+ | 159,5 | 453,1 | 2,84x |
| MBPP+ | 159,7 | 392,7 | 2,46x |
| AIME24/25 | 146,8 | 401,1 | 2,73x |
| GPQA-Diamond | 148,6 | 304,8 | 2,05x |
| OlympiadBench | 145,4 | 367,7 | 2,53x |
| Media (geometrica) | 153,4 | 396,4 | 2,58x |

Condiciones de la medicion: concurrencia 1, decodificacion greedy, R = 2, GPU H100 NVL, respuestas repetitivas filtradas. La linea base autorregresiva es el modelo base Nanbeige4.2-3B con KV por loop sobre vLLM; 2DSD ejecuta el objetivo con KV compartida y r1 = 1.

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval u otros) para este drafter en la informacion disponible; los datos anteriores son de throughput.

## Requisitos de hardware

- VRAM estimada para el drafter: el repositorio ocupa 2,8 GB en safetensors; con 1.380 millones de parametros, la inferencia en precision completa requiere aproximadamente 2,8 GB de VRAM solo para pesos, mas el espacio de activaciones y KV del objetivo.
- Hardware de referencia: las mediciones del autor se realizaron sobre una GPU H100 NVL con concurrencia 1.
- GPU recomendadas: H100 NVL como referencia publicada; no se han publicado mediciones en A100, RTX 4090 u otras GPUs.
- Encaje en GPU de consumo: no disponible; el modelo debe ejecutarse junto al objetivo Nanbeige4.2-3B con KV compartida, cuyo requisito de VRAM no se detalla en la model card.
- Opciones de despliegue: el repositorio oficial `SqueezeAILab/2DSD` mediante `scripts/generate.py --model nanbeige4.2-3b`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para el drafter; la linea base autorregresiva del objetivo si se ejecuta en vLLM.
- Latencia y throughput estimados: 396,4 tokens por segundo de media con H100 NVL, R = 2 y greedy, con un rango de 304,8 tok/s (GPQA-Diamond) a 476,2 tok/s (MATH-500).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter (2DSD DFlash-2) | 1,38 B | no disponible | 396,4 tok/s media (2,58x) en H100 NVL | Apache 2.0 | Hugging Face, repo 2DSD |
| Nanbeige4.2-3B (objetivo) | no disponible (nombre indica 3B) | no disponible | 153,4 tok/s media en H100 NVL | Apache 2.0 | Humming Face `Nanbeige/Nanbeige4.2-3B` |
| Otros drafters de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona como drafter acoplado al objetivo `minseo25/2dsd-nanbeige4.2-3b-shared-kv` y depende del repositorio 2DSD para su ejecucion.
- No se han publicado datos de sesgos, alucinacion, cobertura idiomatica ni longitud de contexto; su calidad depende enteramente del modelo objetivo y de la verificacion con el ultimo loop.
- Los unicos benchmarks disponibles son de throughput; no hay evaluaciones de precision del drafter.
- Las mediciones se limitaron a concurrencia 1 y decodificacion greedy sobre H100 NVL; el rendimiento con lotes grandes, cuantizacion o GPUs de menor capacidad no esta documentado.
- La licencia Apache 2.0 se hereda de Nanbeige4.2-3B; el modelo incluye una copia de la LM head del objetivo, por lo que las obligaciones de la licencia del derivado aplican tambien.
- El numero de descargas (44) y de likes (0) indica un uso muy limitado; no hay senales de comunidad ni de mantenimiento continuado mas alla de la actualizacion del 26 de diciembre de 2026.
- Se trata de un artefacto de investigacion asociado a un paper (arXiv:2612.35772) y no se ofrecen garantias de estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter
- Modelo objetivo: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Referencia arXiv: arXiv:2612.35772
