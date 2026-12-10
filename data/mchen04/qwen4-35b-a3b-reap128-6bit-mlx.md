# mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX

## Resumen

Este repositorio contiene una cuantizacion y poda del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). La version que nos ocupa es un checkpoint experimental publicado por el usuario mchen04 en Hugging Face, adaptado especificamente para su ejecucion en Apple Silicon mediante la libreria MLX y su extension mlx-vlm. El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware de consumo con memoria unificada limitada (24 GiB en un Mac mini M4), mediante una combinacion de cuantizacion a 6 bits, poda selectiva de expertos (REAP con retencion de 128 expertos) y almacenamiento externo de la tabla PLE fuera de la memoria cableada de la GPU.

La relevancia de esta ficha radica en que demuestra una estrategia concreta para llevar modelos MoE multimodales a equipos de sobremesa de Apple, aunque con advertencias importantes: el autor marca explicitamente esta build como "experimental, no verificada" porque fallo una prueba factual no vista (no cerro la etiqueta think en 256 tokens). El checkpoint conserva tanto capacidades de texto como de vision, con un peso residente de 15,14 GiB y una tabla PLE externa de 16,69 GiB mapeada en disco, lo que permite inferencia con un pico de memoria MLX de 17,14 GiB.

Es, por tanto, un artefacto de interes para desarrolladores que quieran probar modelos MoE multimodales en Macs con 24 GiB de RAM unificada, pero no una opcion recomendada para produccion sin validacion adicional. El autor remite a la variante REAP192 4-bit como alternativa verificada para inferencia residente en 24 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto + vision), con tabla PLE (n-gram) |
| Parametros totales | 19.367.565.203 (segun safetensors del repo); el nombre del modelo base indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (probado hasta 4096 tokens en benchmarks) |
| Tipos de cuantizacion | 6 bits (group size 64) en MLX; poda REAP con 128 expertos retenidos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con PLE externa en `ple-store.json` (mmap) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidad multimodal (image-text-to-text), segun los tags del repositorio (qwen4_moe, vision-language). Incluye una tabla PLE (probablemente "n-gram PLE" o embedding de n-gramas) de gran tamano que en esta build se mantiene fuera de la memoria cableada de la GPU mediante un almacen externo mapeado en disco (`ple-store.json`), referenciado desde `text_config.ple_storage`. Esta decision de diseno permite reducir el peso residente a 15,14 GiB a costa de un fichero externo de 16,69 GiB.

El proceso de adaptacion aplicado por mchen04 combina tres tecnicas: (1) cuantizacion a 6 bits con group size 64 en MLX; (2) poda por saliencia REAP reteniendo 128 expertos, calibrada con 96 muestras de `gsm8k_train`, `wikitext2_train` y `mbpp_train` con semilla 42 y ponderacion por router; y (3) almacenamiento externo de la PLE. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La revision upstream referenciada es `849378c8db0d`.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), con soporte de vision segun el pipeline declarado.
- Modo de razonamiento con etiquetas think, segun se deduce de la advertencia sobre no cerrar la etiqueta think en 256 tokens.
- Respuesta a preguntas factuales de texto (10/10 en el conjunto de evaluacion del autor).
- Respuesta a preguntas sobre imagenes (3/4 en el conjunto de evaluacion del autor).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales: inferencia en Apple Silicon con memoria unificada limitada gracias a la PLE externa.

## Casos de uso

- Prototipado de asistentes multimodales en Mac: permite cargar un MoE con vision en un Mac mini M4 de 24 GiB y probar flujos de descripcion de imagenes y QA visual sin GPU dedicada, usando `mlx-vlm` y el almacen externo de PLE.
- Evaluacion de tecnicas de compresion: util como banco de pruebas para estudiar el impacto de la poda REAP (128 expertos) y la cuantizacion a 6 bits sobre calidad y perplexidad (3,769 en held-out con semilla 42).
- Investigacion sobre almacenamiento externo de tablas de embeddings: caso practico de como mantener una tabla PLE de 16,69 GiB fuera de la memoria cableada y medir el impacto en latencia y pico de RAM.
- Generacion de codigo asistida en local: el modelo base se entrena con datos tipo mbpp (usado en calibracion), por lo que puede emplearse para autocompletado y explicacion de codigo en entornos de desarrollo sobre Apple Silicon, con validacion manual por el estado experimental.
- Analisis de documentos con imagenes en flujos offline: al soportar image-text-to-text, puede emplearse para extraer descripciones de figuras o capturas en pipelines locales sin conexion.
- Educacion e investigacion academica: permite a estudiantes reproducir experimentos de cuantizacion y poda MoE en hardware asequible, siguiendo el recetario de calibracion publicado (96 muestras, semilla 42).
- Benchmarking de MLX frente a otras pilas: sirve para comparar throughput (27,3 tok/s de decodificacion a contexto 128, 25,5 tok/s a 4096) y latencia de prompt (263-336 tok/s) en M4.

## Benchmarks y rendimiento

Datos publicados por el autor en un M4 Mac mini (24 GiB, macOS 26.2, mlx 0.32.5, mlx-vlm 0.8.2, transformers 5.26.0), decodificacion greedy:

| Metrica | Valor |
|---|---|
| Tamano en disco | 31,87 GiB |
| Peso residente | 15,14 GiB |
| PLE externa | 16,69 GiB |
| Bits efectivos por peso (residente) | 6,714 |
| Bits efectivos por peso (incl. PLE) | 6,861 |
| Perplexidad held-out (semilla 42) | 3,769 |
| QA de texto held-out | 10/10 (100,0%) |
| QA de vision held-out | 3/4 (75,0%) |
| Pico de memoria MLX | 17,14 GiB |

Rendimiento por longitud de contexto:

| Contexto | Tokens de prompt | Prompt tok/s mediana (min-max) | Decode tok/s mediana (min-max) | Tokens generados | Pico MLX | Errores |
|---|---|---|---|---|---|---|
| 128 | 153 | 263,1 (262,8-263,1) | 27,3 (27,0-27,3) | 64 | 15,74 GiB | 0 |
| 1024 | 1002 | 336,3 (336,1-336,3) | 27,0 (27,0-27,0) | 64 | 16,47 GiB | 0 |
| 4096 | 3912 | 332,1 (331,8-332,2) | 25,5 (25,4-25,6) | 64 | 17,14 GiB | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: pico de 17,14 GiB en MLX; peso residente 15,14 GiB; PLE externa de 16,69 GiB en disco.
- Hardware probado: Apple M4 Mac mini con 24 GiB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; esta build esta pensada para Apple Silicon via MLX.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 24 GiB de memoria unificada; no se documenta soporte para GPUs NVIDIA.
- Opciones de despliegue: `mlx-vlm` (CLI `python -m mlx_vlm.generate` y API Python `load`/`generate`), con dependencias fijadas (mlx 0.32.5, mlx-vlm en commit `f7fcdbe`, transformers 5.26.0, huggingface_hub 2.5.0). vLLM, llama.cpp, Ollama y TGI no estan documentados para esta build.
- Latencia y throughput: 27,3 tok/s de decodificacion a contexto 128 y 25,5 tok/s a 4096; prompt a 263-336 tok/s; sin errores en las tres longitudes probadas.

## Comparativa con modelos similares

Comparativa dentro de la propia familia de builds MLX del autor (misma base Qwen4-35B-A3B):

| Build | Estado | Modo (Mac 24 GiB) | Disco | Peso residente | Pico MLX |
|---|---|---|---|---|---|
| Unpruned 4-bit | verificado | bounded | 31,15 GiB | 19,19 GiB | 9,70 GiB |
| REAP192 4-bit | verificado | resident | 26,92 GiB | 14,96 GiB | 17,32 GiB |
| REAP128 6-bit (esta) | experimental | resident | 31,87 GiB | 15,14 GiB | 17,14 GiB |
| REAP192 6-bit | verificado | bounded | 37,97 GiB | 21,24 GiB | 8,96 GiB |

Frente a modelos de otras familias (por ejemplo, alternativas MoE multimodales de tamano similar), no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental y no verificado: fallo una prueba factual no vista (no cerro la etiqueta think en 256 tokens), por lo que el autor no lo recomienda como build de referencia.
- Vision degradada por la poda: en la prueba sintetica de formas (cuadrado rojo 128x128 + circulo azul), todas las builds REAP podadas reportan "blue oval" en lugar de "blue circle"; las no podadas aciertan.
- Calidad de vision limitada: 3/4 en QA visual held-out.
- Riesgo de alucinacion y de no terminar el razonamiento: el fallo de cierre de etiqueta think indica posibles problemas de formato en produccion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no documentada; solo se ha validado hasta 4096 tokens.
- Dependencia de un almacen externo (`ple-store.json`) que debe acompanar al modelo; su ausencia o desalineacion rompe la inferencia.
- Licencia Apache-2.0 permite uso comercial, pero el estado experimental y la falta de validacion desaconsejan produccion sin pruebas propias.
- Requiere versiones muy concretas de mlx, mlx-vlm, transformers y huggingface_hub; otras versiones pueden no funcionar.
- Sin datos de sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Qwen4-35B-A3B (MLX): https://huggingface.co/collections/mchen04/qwen4-35b-a3b-mlx-6b16ecd034f32c704f590b79
- Build verificada recomendada (REAP192 4-bit): https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Build BF16 sin perdidas: https://huggingface.co/mchen04/Qwen4-35B-A3B-BF16-MLX
- Build 8-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-8bit-MLX
- Build 6-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-6bit-MLX
- Build 4-bit sin poda: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- REAP192 8-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- REAP192 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-6bit-MLX
- REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
