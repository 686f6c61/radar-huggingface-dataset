# capyctl/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una cuantizacion GGUF de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un modelo de lenguaje de arquitectura MoE (mixture of experts) con 40 capas y 384 expertos enrutados, publicado por el usuario capyctl bajo licencia MIT. El checkpoint original es de DeepSeek y esta cuantizacion busca hacer viable la inferencia en una unica GPU con memoria unificada de 128 GB (por ejemplo, una NVIDIA DGX Spark / GB10 con unos 121,7 GiB utilizables), preservando los 384 expertos enrutados.

La cuantizacion emplea una asignacion de precision mixta guiada por matriz de importancia (imatrix) con tipos IQ1_S, IQ1_M, IQ2_XXS e IQ2_XS para los expertos enrutados, Q8_0 para tensores densos, atencion, expertos compartidos y embeddings, y F32 para normas, routers y sesgos. Las tablas Engram (`per_layer_token_embd.weight`) se mantienen en un shard separado de 103 GiB que se lee de forma perezosa desde NVMe mediante las opciones `--ple` y `--lazy-mode on` de llama.cpp.

Es relevante porque demuestra una estrategia de despliegue extremo para modelos MoE de gran tamano en hardware de consumo profesional con memoria unificada, separando el backbone residente en GPU (110,54 GiB) de las tablas de lookup en almacenamiento NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados, expertos compartidos, tablas Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de `llama-server` con `-c 131072`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q8_0 (densos, atencion, expertos compartidos, embeddings); F32 (normas, routers, sesgos); IQ4_NL (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards, 213,54 GiB en total; backbone GPU-resident de 110,54 GiB + Engram de 103,00 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados, acompanado de expertos compartidos, tensores densos de atencion y tablas Engram (`per_layer_token_embd.weight` en las capas 1 y 14). La cuantizacion se realizo con `llama.cpp` (commit `cbfd5eb`) a partir de la revision `1589ebaad349c28fa53ee02584ff0b48c1728522` del modelo original: conversion con `convert_hf_to_gguf.py --outtype bf16 --split-max-size 45G`, copiando los expertos enrutados de forma bit-exacta como MXFP4 y descomprimiendo las lineales FP8 a BF16.

La matriz de importancia se genero con `llama-imatrix` sobre 120 chunks (61.440 tokens) de `calibration_datav3.txt`, cubriendo entre el 99,2 % y el 100 % de los 384 expertos enrutados por capa. La asignacion de precision se hizo con `llama-quantize --allow-requantize --keep-split --imatrix imatrix.gguf --tensor-type per_layer_token_embd.weight=iq4_nl --target-exclude f16,bf16 --target-size 220.0GiB`, reservando mayor precision (IQ1_M / IQ2_XXS / IQ2_XS) a las capas de mayor impacto (blk.15, 19, 23, 31, 34, 35, 37, 38 y 39). No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto con soporte de modo razonamiento (thinking) activable o desactivable por peticion mediante `chat_template_kwargs: {"enable_thinking": false}` o `"reasoning_effort": "none"`.
- Separacion limpia entre `reasoning_content` y `content`, sin fugas de etiquetas think en las pruebas de humo realizadas.
- Generacion de codigo y matematicas basicas verificadas en el smoke test (por ejemplo, `17 * 23` → `391` y `19 * 21` → `399`).
- Soporte de tool calling en paralelo con `--jinja`, devolviendo `tool_calls` JSON validos con `finish_reason: "tool_calls"`.
- Capacidades multilingues: no disponible.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamano en una unica estacion con memoria unificada de 128 GB: el checkpoint permite cargar el backbone completo (110,54 GiB) en una DGX Spark o GB10, manteniendo las tablas Engram en NVMe y evitando la necesidad de un cluster multi-GPU.
- Asistente de razonamiento con contexto largo: con 131.072 tokens de ventana configurados y KV cache en Q8_0, es adecuado para tareas de analisis de documentos extensos, resumenes de repositorios o conversaciones multi-turno largas.
- Agentes con tool calling: el soporte de `--jinja` y de tool calls en paralelo permite integrar el modelo en pipelines de agentes que invocan APIs o funciones externas con `finish_reason: "tool_calls"`.
- Generacion de codigo asistida en local: el modelo produce Python limpio y resuelve operaciones aritmeticas basicas; puede usarse como copiloto local en entornos sin conexion.
- Verificacion determinista de respuestas: con `temperature: 0` y thinking desactivado el modelo se comporta de forma reproducible, util para tests de regresion o evaluacion automatica.
- Prototipado de investigacion sobre cuantizacion extrema: el repo incluye `imatrix.gguf` (1,5 GiB, 120 chunks) para reproducir o re-dirigir la cuantizacion a otros tamanos objetivo.
- Servicio de chat multi-cliente: el ejemplo de `llama-server` usa `-np 4` (cuatro slots paralelos), adecuado para servir a varios usuarios concurrentes en un entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 110,54 GiB para el backbone residente en GPU; 103,00 GiB adicionales para las tablas Engram que se leen de forma perezosa desde NVMe (total en disco: 213,54 GiB mas el `imatrix.gguf` opcional de 1,5 GiB).
- GPU recomendadas: NVIDIA DGX Spark / GB10 con ~121,7 GiB de memoria unificada utilizable. No esta indicado para GPUs de consumo con 24 GB o 48 GB.
- Cabe en consumer GPU: no, con esta cuantizacion orientada a 128 GB unificados.
- Opciones de despliegue: `llama-server` / `llama.cpp` (version `v1.1.0` o superior, commit `cbfd5eb`) con `--ple`, `--lazy-mode on`, `--load-mode dio`, `--fit off`, `-ngl 999`, KV cache Q8_0, `--flash-attn on` y `--jinja`.
- Latencia y throughput: no disponible. El smoke test se ejecuto con `4×32k` de KV cache Q8_0, `--batch-size 2048` y `--ubatch-size 1024`.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoria (MoE de gran tamano cuantizados para 128 GB unificados). No disponible.

## Limitaciones y advertencias

- La cuantizacion extrema de los expertos enrutados (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS) puede degradar la calidad respecto al modelo original en BF16/MXFP4; no se han publicado evaluaciones que cuantifiquen la perdida.
- El modelo depende de funcionalidades recientes de `llama.cpp` (`--ple`, `--lazy-mode on`, `--load-mode dio`) presentes desde la version `v1.1.0`; versiones anteriores no cargaran el checkpoint correctamente.
- Las tablas Engram (103 GiB) se leen de NVMe bajo demanda, por lo que el rendimiento dependera fuertemente de la velocidad del almacenamiento y de la tasa de aciertos en cache.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion.
- La licencia MIT del repo de cuantizacion no necesariamente cubre los pesos originales; conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- El checkpoint ocupa 213,54 GiB en disco mas el `imatrix.gguf` opcional, lo que exige almacenamiento NVMe amplio y rapido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/capyctl/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revision del modelo base citada: `1589ebaad349c28fa53ee02584ff0b48c1728522`
