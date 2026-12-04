# JoaoZaokk/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa, sin embargo, no es el modelo original sino una coleccion de cuantizaciones GGUF publicadas por el usuario JoaoZaokk bajo licencia Apache 2.0, pensadas para ejecutar el modelo en una unica GPU de consumo RTX 3090 de 24 GB. El repositorio incluye diez variantes de cuantizacion calibradas con una imatrix personalizada, un proyector multimodal BF16 y la matriz de calibracion, todo generado con llama.cpp.

El modelo base emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, ademas de una cabeza de decodificacion especulativa nativa (MTP, multi-token prediction) integrada en la capa `blk.40` y embeddings por capa (PLE). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de vision. La relevancia de esta publicacion reside en que demuestra que un MoE de 35B puede servirse integramente en VRAM de consumo con velocidades de generacion de 130 a 146 tokens por segundo en las cuantizaciones de 4 bits.

La informacion disponible sobre el modelo base es limitada: no se detallan la longitud de contexto oficial, los idiomas soportados ni los datos de entrenamiento. Esta ficha se centra en lo que el repositorio documenta explicitamente y marca como no disponible todo aquello que no aparece en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (multi-token prediction) y Per-Layer Embeddings (PLE) |
| Parametros totales | 35B (nominal, segun nombre del modelo); el campo safetensors del repo indica 446.571.248, valor no coherente con el nombre y probablemente correspondiente a un subconjunto o metadato erroneo |
| Parametros activos | ~3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, MXFP4_MOE, Q4_K_S, IQ4_XS, IQ3_M, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | no disponible (la calibracion imatrix uso un corpus multilingue, de codigo y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas imatrix y proyector multimodal BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. La publicacion GGUF preserva dos elementos arquitectonicos destacables: una cabeza de prediccion multi-token (MTP) nativa en la capa `blk.40`, que permite decodificacion especulativa integrada en el propio modelo, y Per-Layer Embeddings (PLE), un esquema de embeddings por capa que el conversor debe tratar con cuidado para no degradar la calidad. La conversion se realizo desde los safetensors BF16 originales con `convert_hf_to_gguf.py`, procesando 912 tensores.

La calibracion de las cuantizaciones uso una imatrix personalizada de 372 MiB y 633 tensores, generada sobre Q8_0 a partir de 96 fragmentos de un corpus mixto multilingue, de codigo y matematicas. El autor define overrides de tipo por tensor para proteger las partes sensibles: `per_layer_token_embd.weight` en q4_K, `blk.1.ple_conv1d.weight` en bf16, las proyecciones `output_hc_down/up` en q8_0, y la atencion, indexer, HC y `nextn.eh_proj` de `blk.40` en q8_0, con el FFN de esa capa en q4_K. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento (etiquetas think) segun se deduce de las pruebas de sanidad que detectan bucles de pensamiento.
- Generacion de codigo: las pruebas de sanidad incluyen aserciones y sintaxis Python, y la calibracion incorpora codigo.
- Matematicas: el corpus de calibracion incluye contenido matematico.
- Vision y multimodalidad: el pipeline declarado es image-text-to-text y se distribuye un proyector `mmproj` BF16 para usar con `llama-server`.
- Decodificacion especulativa nativa mediante MTP, con aceleracion de generacion configurable.
- Capacidades multilingues: la calibracion es multilingue, aunque no se detallan los idiomas concretos.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en una RTX 3090: la cuantizacion Q4_K_S ocupa 32,3 GiB y alcanza un pico de 21.394 MiB de VRAM, por lo que se puede servir integramente en una GPU de 24 GB sin offload a CPU, ideal para desarrollo y prototipado sin infraestructura en la nube.
- Generacion de codigo asistida de baja latencia: con MTP y `--spec-draft-backend-sampling` el autor reporta hasta 228,85 tok/s en codigo con `n_max=3`, adecuado para autocompletado o agentes de codigo en local.
- Procesamiento de imagenes y texto: el proyector multimodal BF16 permite pasar imagenes a `llama-server` con `--mmproj`, util para tareas de descripcion, extraccion o respuesta sobre documentos escaneados.
- Evaluacion e investigacion de cuantizaciones: la matriz de PPL sobre WikiText-2 y las pruebas de sanidad permiten comparar el impacto de cada nivel de cuantizacion en un MoE con MTP y PLE, como referencia metodologica.
- Servicio de chat multi-turno en local: con `-c 8192` y KV cache f16 se pueden mantener conversaciones con contexto moderado en una sola GPU de consumo.
- Despliegue de bajo coste en entornos con privacidad de datos: al ejecutarse en hardware propio con licencia Apache 2.0, encaja en escenarios donde no se pueden enviar datos a APIs externas.
- Pruebas de rendimiento y benchmarking de llama.cpp: las configuraciones documentadas sirven para reproducir mediciones de throughput y precision especulativa en arquitecturas `sm_86`.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad sobre WikiText-2 y throughput en una RTX 3090 (24 GB), con llama.cpp commit `59b7165`, `-ngl 99` y KV cache q8_0 durante la evaluacion.

| Quant | Tamano (GiB) | VRAM pico (MiB) | WikiText-2 PPL (32c, c=2048) | tg128 (t/s) | MTP n=3 (t/s, acc) | Sanity 3/3 |
|---|---:|---:|---:|---:|---:|---|
| Q8_0 (ref) | ~56.0 | offload parcial | 6.6680 ± 0.09546 | — | — | — |
| Q4_K_M | 33.559 | 22.598 | 6.7076 ± 0.09537 | 136.14 | 137.19 (0.3485) | PASS |
| MXFP4_MOE | 32.055 | 21.042 | 6.7189 ± 0.09664 | 122.71 | 132.52 (0.3522) | PASS |
| Q4_K_S (recomendado) | 32.336 | 21.394 | 6.7221 ± 0.09538 | 139.69 | 146.13 (0.3733) | PASS |
| IQ4_XS | 31.291 | 20.277 | 6.8284 ± 0.09846 | 130.83 | 132.59 (0.3273) | PASS |
| IQ3_M | 28.239 | 17.151 | 6.8719 ± 0.09572 | 118.83 | 120.49 (0.3171) | PASS |
| IQ3_S | 28.061 | 16.969 | 6.9098 ± 0.09639 | 117.13 | 122.85 (0.3333) | FAIL (asercion Python) |
| IQ3_XXS | 26.604 | 15.488 | 7.1019 ± 0.09944 | 120.01 | 117.94 (0.2840) | PASS |
| IQ2_S | 23.792 | 12.611 | 8.3508 ± 0.12048 | 123.94 | 130.55 (0.3485) | PASS |
| IQ2_XS | 23.730 | 12.547 | 8.8783 ± 0.12901 | 122.44 | 136.47 (0.4082) | FAIL (sintaxis Python) |
| IQ2_XXS | 22.779 | 12.183 | 10.4622 ± 0.15177 | 126.53 | 131.26 (0.3531) | FAIL (bucle think) |

El autor reporta ademas hasta 188-209 tok/s con `n_max=1` y 228,85 tok/s en codigo con `n_max=3` usando su rama optimizada para `sm_86` y `--spec-draft-backend-sampling`. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 12,2 GiB para IQ2_XXS hasta 22,6 GiB para Q4_K_M; el recomendado Q4_K_S requiere 21,4 GiB de pico.
- GPU recomendada: RTX 3090 de 24 GB es la referencia del autor; cabe integramente sin offload a CPU con `-ngl 99`.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y presumiblemente en RTX 4090 (24 GB) y GPUs de 24 GB o mas; las cuantizaciones de 2-3 bits caben en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de MTP mediante `--spec-type draft-mtp`; no se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 117-140 tok/s en baseline y 118-146 tok/s con MTP n=3 en la RTX 3090; hasta 228,85 tok/s en codigo con la rama optimizada `sm_86`.
- Nota de disponibilidad: el autor advierte que los ficheros grandes se suben secuencialmente en segundo plano por un enlace de ~400 KB/s, por lo que pueden no estar todos disponibles al consultar el repo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, se puede contrastar con otras publicaciones GGUF de MoE de tamano similar, pero no se aportan cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El campo de parametros safetensors del repo (446.571.248) no cuadra con el nombre del modelo (35B) ni con el tamano de los ficheros (32-56 GiB); conviene verificar los metadatos antes de confiar en ellos.
- Las cuantizaciones IQ3_S, IQ2_XS e IQ2_XXS fallan las pruebas de sanidad (asercion Python, sintaxis Python y bucle think respectivamente): no son recomendables para produccion.
- Por debajo de 3 bits la perplejidad se degrada notablemente (IQ2_S: 8,35; IQ2_XXS: 10,46 frente a 6,67 en Q8_0).
- Riesgo de alucinacion y de bucles de razonamiento en cuantizaciones agresivas, documentado en las pruebas de sanidad.
- No se detallan sesgos conocidos, idiomas soportados ni longitud de contexto oficial.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las cuantizaciones.
- El estado de subida de los ficheros puede ser incompleto; verificar la disponibilidad real de cada `.gguf` antes de integrarlo en un pipeline.
- El rendimiento reportado depende de una rama optimizada para `sm_86` y de flags especificos; los resultados pueden variar en otro hardware o versiones de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JoaoZaokk/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (herramienta de conversion e inferencia): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la informacion disponible papers, blogs, repos adicionales ni demos del autor.
