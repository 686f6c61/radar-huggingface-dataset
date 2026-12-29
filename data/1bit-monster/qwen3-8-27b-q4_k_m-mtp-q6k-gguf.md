# 1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF

## Resumen

Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF es una cuantizacion GGUF de tipo k-quant publicada por el usuario 1bit-MONSTER sobre el modelo base Qwen/Qwen3.8-27B. Se trata de una cuantizacion Q4_K_M del modelo completo (incluida la cabeza de prediccion multi-token) en la que el bloque MTP (`blk.64`, quince tensores, ocho cuantizables) se mantiene en Q6_K. El artefacto pesa 15,73 GiB en disco (16,9 GB de repositorio) y esta pensado para decodificacion especulativa y prefill en GPU integrada Strix Halo mediante la ruta GGUF de llama.cpp dentro del motor "1bit engine".

Su relevancia es practica: el autor lo presenta como la receta que utiliza para medir todos sus numeros de velocidad, con 18,93 tok/s en decodificacion con cabecera MTP frente a 12,51 tok/s sin ella en una Radeon 8060S (gfx1151). El propio autor advierte que el archivo queda por debajo de su umbral de calidad (93,627 % de mismo top-1 frente a BF16, con un umbral declarado del 95 %) y recomienda otras cuantizaciones si la fidelidad o el tamano pesan mas que la velocidad de decodificacion con borrador.

La licencia es Apache 2.0 y el pipeline declarado es text-generation, con soporte de idioma unicamente en ingles segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de prediccion multi-token (MTP) en el bloque `blk.64` |
| Parametros totales | No disponible (el alcance del recuento de parametros no esta verificado; el autor no publica el dato) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las pruebas se realizaron con `-c 512` en perplejidad y `-c 4096` en el servidor; no es una especificacion del modelo) |
| Tipos de cuantizacion | Q4_K_M para el tronco completo y Q6_K para el bloque MTP (`blk.64`); vocabulario de 248.320 tokens |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 15,73 GiB en disco) |

## Arquitectura y entrenamiento

El archivo no es un modelo entrenado desde cero, sino una cuantizacion del modelo base Qwen/Qwen3.8-27B. La arquitectura del modelo base corresponde a un transformer con vocabulario de 248.320 tokens y una cabeza de prediccion multi-token (MTP) identificada como `blk.64`, formada por quince tensores de los cuales ocho son cuantizables. En esta receta, todo el modelo, incluida la cabeza MTP, se cuantiza en Q4_K_M, mientras que el bloque `blk.64` se fija en Q6_K. El coste de esa fijacion es de 0,08 GiB adicionales respecto a un Q4_K_M plano.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO) del modelo base, ya que la model card solo documenta el proceso de cuantizacion. Tampoco se detalla si el modelo base emplea atencion lineal, atencion completa u otra variante: el unico indicador tecnico es que el servidor se ejecuto con `-fa on` (flash attention) y que el proceso de cuantizacion se midio con `llama-perplexity` 0.8.0-dev (commit `8a263c4fa`).

La innovacion destacable de esta receta es el uso de la cabecera MTP incluida en el propio archivo para decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`, con una tasa de aceptacion de borradores del 37,85 % (335 de 885). El autor documenta ademas una comparacion frente a las cuantizaciones dinamicas de Unsloth: `UD-Q4_K_M` es 0,31 GiB mas pequeno, tiene una KLD 2,13 veces menor (0,009719 frente a 0,020742) y +2,35 puntos de mismo top-1, mientras que este archivo conserva la decodificacion con borrador mas rapida (19,18 frente a 14,17 tok/s) y un prefill un 62 % superior (609 frente a 376 pp512), atribuido a que un tronco Q4_K uniforme verifica cuatro posiciones de borrador de forma mas economica que un tronco con cuantizaciones mixtas tipo i-quant.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Decodificacion especulativa integrada mediante la cabeza MTP del propio archivo, sin necesidad de un modelo borrador externo.
- Compatible con endpoints (`endpoints_compatible` en metadatos).
- Ejecucion en la ruta GGUF de llama.cpp, incluido `llama-server` con flash attention.
- No disponible: razonamiento explicito, modo pensamiento, tool calling, function calling, agentes, vision, audio, matemticas o codigo no aparecen documentados en la informacion disponible.
- Multilenguaje: limitado a ingles segun los metadatos.

## Casos de uso

- Decodificacion de alta velocidad en equipos con GPU integrada Strix Halo: el archivo esta optimizado para la ruta GGUF de llama.cpp con `-ngl 99 -c 4096 -np 1 -fa on`, alcanzando 18,93 tok/s con borrador MTP frente a 12,51 tok/s sin el, lo que lo hace adecuado para asistentes interactivos locales en hardware sin GPU discreta.
- Prefill intensivo en documentos medianos: con 560,3 tok/s en pp512 (y 609 pp512 en la medicion comparativa frente a Unsloth `UD-Q4_K_M`), es una opcion practica para resumir o procesar prompts largos en local.
- Evaluacion comparativa de cuantizaciones: el autor publica la metodologia exacta (`llama-perplexity` con `--kl-divergence`, 16 chunks de 512, referencia BF16 propia con sha256 `22ab9aac…`), lo que permite reproducir y auditar la comparacion frente a `UD-Q4_K_M` y `Q5_K_M` con MTP Q6_K.
- Prototipado de pipelines de decodificacion especulativa: al incluir la cabeza MTP dentro del mismo GGUF, sirve para probar `--spec-type draft-mtp` y distintos valores de `--spec-draft-n-max` sin gestionar un segundo modelo.
- Despliegue en entornos con restricciones de memoria cercanas a 16 GiB: el archivo de 15,73 GiB cabe en un presupuesto de 16 GiB con margen minimo, aunque el autor advierte que no es la mejor relacion calidad por byte.
- Aplicaciones conversacionales en ingles de baja latencia: la tasa de 18,93 tok/s en hardware integrado es suficiente para chat interactivo en una sola peticion (`-np 1`), que es el regimen en el que se midieron los numeros.

## Benchmarks y rendimiento

Calidad frente a referencia BF16 propia (`base-bf16.kld`, sha256 `22ab9aac8b374b42f28ef3159e4eb9410c4c1a86a6418af280bf46ae2e33215a`), medida con `llama-perplexity` 0.8.0-dev (commit `8a263c4fa`), CPU only (`-ngl 0`, 16 hilos), corpus `wiki.test.raw`, 16 chunks × 512 = 4.080 posiciones puntuadas sobre el vocabulario completo de 248.320 tokens:

| Metrica | Valor |
|---|---|
| Mean KLD | 0,020742 ± 0,000743 |
| Same top-1 token | 93,627 ± 0,382 % |
| PPL(Q) / PPL(base) | 1,007025 ± 0,003702 |
| Mean PPL(Q) | 7,510092 ± 0,296156 |
| Mean PPL(base) | 7,457703 ± 0,293709 |
| Cor(ln PPL(Q), ln PPL(base)) | 99,56 % |
| RMS Δp | 3,592 ± 0,144 % |

Velocidad en Strix Halo (Radeon 8060S, gfx1151), misma build:

| Prueba | Resultado | Estado MTP |
|---|---|---|
| pp512 (prefill) | 560,3 ± 65,5 tok/s | no aplica |
| Decode plano | 12,51 tok/s | off |
| Decode con borrador | 18,93 tok/s | on (`--spec-type draft-mtp --spec-draft-n-max 3`) |
| Aceptacion de borrador | 335 / 885 = 37,85 % | on |

Comparacion publicada por el autor:

| Archivo | Same top-1 | KLD | Tamano | Notas |
|---|---|---|---|---|
| Este archivo (Q4_K_M + MTP Q6_K) | 93,627 % | 0,020742 | 15,73 GiB | Decode con borrador 19,18 tok/s; prefill 609 pp512 |
| Unsloth `UD-Q4_K_M` | 95,980 % | 0,009719 | 15,43 GiB | 0,31 GiB mas pequeno; decode con borrador 14,17 tok/s; prefill 376 pp512 |
| `Q5_K_M` + MTP `Q6_K` | 95,833 % | no disponible en el extracto | 18,23 GiB | Opcion entre k-quants planos |

Advertencia metodologica del propio autor: `llama-perplexity` registra quince veces `unused tensor blk.64.*`, por lo que la columna KLD no puede ver el bloque `blk.64`; fijar la cabeza en Q6_K mueve bytes y comportamiento de borrador, no calidad. La build de `llama-perplexity` reporta 4.080 posiciones puntuadas aunque el comando indica `--chunks 16` con `-c 512`, discrepancia ya presente en la documentacion original.

## Requisitos de hardware

- Tamano en disco: 15,73 GiB (16,9 GB de repositorio). No se publica VRAM estimada; el autor no infiere memoria a partir del recuento de parametros.
- Medido en GPU integrada Strix Halo (Radeon 8060S, gfx1151) con `llama-server -ngl 99 -c 4096 -np 1 -fa on`, 461 tokens de prompt, 128 tokens greedy, 5 repeticiones, maximo de las 5.
- No hay datos de VRAM ni de rendimiento en A100, H100, RTX 4090 u otras GPU discretas.
- Opciones de despliegue: `llama-server` y `llama-bench` de llama.cpp (build con commit `8a263c4fa`), con soporte de flash attention (`-fa on`) y decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 3`). No se documentan vLLM, Ollama, TGI ni otros motores.
- Throughput medido: 560,3 ± 65,5 tok/s en pp512; 12,51 tok/s en decode plano; 18,93 tok/s con borrador; tasa de aceptacion de borradores del 37,85 %.
- Las mediciones de calidad se hicieron en CPU con `-ngl 0` y 16 hilos, lo que sugiere que la evaluacion es viable sin GPU aunque lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (same top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF | No disponible | No disponible | 93,627 % | Apache 2.0 | Hugging Face GGUF |
| Unsloth Qwen3.8-27B `UD-Q4_K_M` | No disponible | No disponible | 95,980 % | Apache 2.0 (heredada del base) | Hugging Face |
| Qwen3.8-27B `Q5_K_M` + MTP `Q6_K` | No disponible | No disponible | 95,833 % | Apache 2.0 (heredada del base) | Hugging Face |
| Qwen/Qwen3.8-27B (BF16, referencia) | No disponible | No disponible | referencia (KLD 0) | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas cuantizaciones; no hay datos en la informacion disponible sobre modelos de otra familia comparables en parametros o tarea.

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 93,627 % de mismo top-1 frente al 95 % declarado como barra de calidad, y KLD 0,020742 frente a 0,009719 de `UD-Q4_K_M`.
- No es la mejor opcion calidad por byte: el autor recomienda explicitamente `UD-Q4_K_M` (0,31 GiB mas pequeno, KLD 2,13 veces menor) o `Q5_K_M` + MTP `Q6_K` (18,23 GiB) cuando prima la fidelidad.
- El bloque `blk.64` (MTP) no queda cubierto por la medicion de KLD: `llama-perplexity` lo ignora y lo registra quince veces como tensor no usado, por lo que no existe evaluacion de calidad de la cabeza de borrador mas alla de su tasa de aceptacion.
- Solo ingles declarado; no hay evidencia de rendimiento multilingue.
- No se documentan capacidades de tool calling, agentes, razonamiento estructurado ni vision; no deben asumirse a pesar de la etiqueta `conversational`.
- Los numeros de velocidad se midieron en una caja compartida usando el maximo de cinco repeticiones, por lo que son estimaciones optimistas en un hardware concreto (Strix Halo / gfx1151) y no directamente extrapolables a otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- No existe informacion sobre sesgos, tasas de alucinacion, contexto maximo soportado por el modelo ni pruebas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/1bit-MONSTER
- Coleccion "Qwen3.8 variants - 1bit-MONSTER": https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Repositorio de llama.cpp (herramienta de inferencia referenciada): no se incluye enlace en la model card
