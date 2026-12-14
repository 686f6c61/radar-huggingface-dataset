# kvnloo/Qwen3.8-27B-TPU-Q4-MLX

## Resumen

`kvnloo/Qwen3.8-27B-TPU-Q4-MLX` es una cuantización de 4 bits del modelo base `Qwen/Qwen3.8-27B`, publicada por el usuario kvnloo. El resultado es un artefacto optimizado para inferencia en MLX (el framework de Apple para silicio unificado) y generado mediante una receta GPTQ con sharding en 4 chips TPU. El repositorio ocupa 18,8 GB y los pesos empaquetados en formato MLX suman 17,53 GiB.

El interés de esta release no reside en el modelo base, sino en el proceso de cuantización: se aplicó GPTQ-affine con grupos de 64 sobre las 400 capas lineales del `language_model`, sin errores de memoria (OOM) durante el proceso, y se validó con un conjunto de calibración declarado como estrictamente aislado de datos de competición (corpus clínico, medwiki, general, código y matemáticas). La model card incluye un "recibo" de evaluación con métricas de divergencia KL, perplejidad y top-1 respecto al profesor.

Es relevante para quienes necesitan ejecutar un modelo de ~27B parámetros en hardware Apple con un presupuesto de memoria ajustado, o para quienes estudian recetas de cuantización asistida por TPU. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque el artefacto hereda las limitaciones propias de una cuantización agresiva a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 27B (segun nombre del modelo base); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, GPTQ-affine, grupos de 64 (`Q4 g64`), empaquetado MLX (`mlx_packed_affine`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`), aunque la informacion proporcionada no detalla su arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni contexto maximo). Lo que si se documenta es el proceso de cuantizacion: se aplico GPTQ con cuantizacion afin y tamano de grupo 64 sobre las 400 capas lineales del modulo `language_model`, distribuyendo el trabajo en 4 chips TPU. El proceso se ejecuto con MLX 0.32.5 nativo y no registro ningun OOM.

La calibracion se realizo con un corpus denominado `v2_med_corpus`, compuesto por datos clinicos, medwiki, generales, codigo y matematicas, declarado como disjunto de las fuentes y aislado de datos de competicion. La model card incluye dos busquedas de hiperparametros (search_a y search_b) con sus metricas: KL de 0,02328 y 0,02294 respectivamente, perplejidad de 4,338 y 4,277, y top-1 de 0,9471 y 0,9491 frente al profesor (cuya perplejidad es 4,281). La mejora de KL respecto a una cuantizacion RTN se cifra en -35,8 % y -32,5 %. El gate0 reporta una divergencia maxima absoluta de logits de 0,001029 y top-1 de 1,0, lo que sugiere una fidelidad alta en la primera capa evaluada.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Qwen3.8-27B, aunque la model card no las detalla.
- Razonamiento y matematicas: el corpus de calibracion incluye datos de math y code, lo que sugiere que el modelo base fue entrenado o ajustado en esas areas.
- Codigo: presencia de datos de codigo en la calibracion; capacidades concretas no disponibles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia en MLX: soporte nativo para el framework de Apple, con pesos empaquetados listos para `mlx_lm`.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el artefacto esta empaquetado en formato MLX y ocupa 17,53 GiB, por lo que encaja en equipos con 32 GB o 64 GB de memoria unificada. Se usaria con `mlx_lm.generate` o `mlx_lm.server` para prototipos y asistentes locales.
- Prototipado de asistentes clinicos o de documentacion medica: el corpus de calibracion incluye datos clinicos y medwiki, lo que hace al modelo razonablemente alineado con vocabulario biomedico, aunque no sustituye a un modelo validado clinicamente.
- Generacion de codigo en entornos sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon, permite integrar el modelo en flujos de autocompletado o revision de codigo en portatiles de desarrollo.
- Evaluacion de recetas de cuantizacion: investigadores pueden reproducir las metricas KL, perplejidad y top-1 del recibo de evaluacion para comparar GPTQ-affine frente a RTN en modelos de ~27B.
- Despliegue en entornos air-gapped: la certificacion de aislamiento de datos de competicion y los checksums SHA-256 por fichero en `release_manifest.json` facilitan auditorias de procedencia en entornos regulados.
- Base para fine-tuning ligero (LoRA/QLoRA) sobre pesos cuantizados: util para adaptar el modelo a dominios concretos manteniendo la huella de memoria reducida, aunque requiere verificar compatibilidad con MLX.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas internas de la cuantizacion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion tal cual aparecen en la model card.

| Metrica | search_a | search_b | RTN (referencia) | Profesor |
|---|---|---|---|---|
| KL | 0,02328 | 0,02294 | 0,03629 / 0,03397 | 0 |
| Perplejidad | 4,338 | 4,277 | no disponible | 4,281 |
| Top-1 | 0,9471 | 0,9491 | no disponible | 1,0 |
| Mejora KL vs RTN | -35,8 % | -32,5 % | — | — |
| Gate0 max abs dLogit | 0,001029 | — | — | — |
| Gate0 top-1 | 1,0 | — | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 17,53 GiB para los pesos empaquetados; con overhead de inferencia (KV cache, buffers) se recomienda un minimo de 24 GB y preferiblemente 32 GB o 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). El artefacto esta pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada. En GPUs NVIDIA consumer no es directamente utilizable sin reconvertir los pesos.
- Opciones de despliegue: `mlx_lm` (generate y server), `mlx-lm` con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI con este empaquetado concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| kvnloo/Qwen3.8-27B-TPU-Q4-MLX | 27B (no verificado) | no disponible | 4 bits GPTQ-affine MLX | Apache 2.0 | safetensors MLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | sin cuantizar | Apache 2.0 | safetensors |
| Otras cuantizaciones Q4 del mismo base | 27B | no disponible | 4 bits (GGUF, AWQ, etc.) | Apache 2.0 | segun receta |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada; la unica comparacion documentada es frente a RTN en KL, con una mejora del 32-36 %.

## Limitaciones y advertencias

- Cuantizacion agresiva a 4 bits: aunque la KL es baja (0,023), la perplejidad sube de 4,281 (profesor) a 4,277-4,338, y el top-1 cae al 94,7-94,9 %, lo que implica degradacion medible en tareas sensibles.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen3.8-27B, no evaluados aqui.
- Riesgo de alucinacion: no cuantificado para esta release; el proceso de cuantizacion puede amplificar errores en dominios fuera del corpus de calibracion.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo base puede tener terminos adicionales que conviene revisar.
- Compatibilidad: el empaquetado `mlx_packed_affine` esta atado a MLX 0.32.5 o superior; no es portable a otros runtimes sin reconversion.
- Procedencia: el autor declara aislamiento de datos de competicion y publica checksums, pero no se aporta verificacion independiente.
- Recuento de parametros no verificado: el tamano de 27B proviene del nombre del modelo base, no de un recuento auditado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kvnloo/Qwen3.8-27B-TPU-Q4-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Manifiesto de release (`release_manifest.json`): incluido en el repositorio del modelo
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
