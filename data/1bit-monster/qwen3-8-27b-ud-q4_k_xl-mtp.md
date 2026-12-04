# 1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP

## Resumen

Qwen3.8-27B-UD-Q4_K_XL-MTP es un bundle listo para ejecutar publicado por el usuario 1bit-MONSTER que empaqueta dos ficheros ya existentes de Unsloth: la cuantizacion dinamica UD-Q4_K_XL del modelo Qwen3.8-27B (17,56 GB) y su cabeza draft MTP (multi-token prediction) en Q4_0 (1,37 GB), pensada para decodificacion especulativa. No introduce pesos nuevos: es un re-host documentado de una combinacion concreta medida por el autor en hardware AMD consumer (Strix Halo, backend Vulkan). El modelo base Qwen3.8-27B tiene 27.320.697.856 parametros segun los safetensors del modelo original.

La relevancia del bundle es practica: el autor reporta que emparejar la cuantizacion con la cabeza MTP eleva el decode de aproximadamente 12 tok/s a 29-36 tok/s en llama.cpp con Vulkan, y a 35,0 / 28,3 / 28,9 tok/s (codigo / prosa / prompts cortos) mediante su propio motor `1bit serve --mtp`. Es, por tanto, una receta de velocidad para servir un modelo de 27B en iGPU AMD, no una mejora de calidad.

Conviene senalar que la propia model card clasifica el repositorio como `declined`: lo describe como un bundle superado, no una release vigente, y remite a `Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF` como la version que supera los criterios de publicacion. Ademas, la procedencia de los bytes del fichero base esta registrada como `provenance-unrecorded`, y la unica fila de calidad disponible para esos bytes tiene referencia no registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con cabeza MTP para decodificacion especulativa; detalles de capas y atencion no disponibles |
| Parametros totales | 27.320.697.856 (modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Dynamic 2.0 de Unsloth) para el modelo; Q4_0 para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo + cabeza MTP) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: reempaqueta dos artefactos. El primero es `Qwen3.8-27B-UD-Q4_K_XL.gguf` (17.559.178.144 bytes), una cuantizacion dinamica UD-Q4_K_XL de Unsloth cuyo metadata GGUF declara `general.quantized_by = Unsloth` y como base `Qwen/Qwen3.8-27B`. El segundo es `MTP/mtp-Qwen3.8-27B-Q4_0.gguf` (1.369.590.656 bytes), byte a byte identico al publicado en `unsloth/Qwen3.8-27B-GGUF` en la revision `4af51b35`, con sha256 `50d9ce5a6da381bb…`.

La innovacion tecnica del bundle es el uso conjunto de ambos ficheros mediante decodificacion especulativa con la cabeza MTP: en llama.cpp se invoca con `--spec-type draft-mtp -md MTP/mtp-Qwen3.8-27B-Q4_0.gguf` y una longitud maxima de draft de 3. El autor indica que Vulkan fue consistentemente mejor backend que ROCm para este emparejamiento en Strix Halo. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline del modelo base apuntan a uso de chat; el bundle esta pensado para servir conversaciones.
- Decodificacion especulativa con cabeza MTP: acelera el decode entre 2,4x y 3x aproximadamente frente a la ejecucion sin cabeza en las mediciones del autor.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia compatibles.
- Capacidades del modelo base Qwen3.8-27B (razonamiento, codigo, matematicas, tool calling, multilingue): no disponible en la informacion proporcionada; no se detallan en la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Servicio de chat en hardware AMD consumer: el bundle esta medido en Strix Halo con Vulkan y ofrece 28-35 tok/s, suficiente para conversaciones interactivas en una iGPU sin GPU dedicada.
- Asistente de codigo en local: el autor reporta 35,0 tok/s en prompts de codigo via `1bit serve --mtp`, lo que permite autocompletado y generacion de fragmentos con latencia aceptable en escritorio.
- Prototipado de agentes con contexto conversacional: al ser un GGUF compatible con llama.cpp, se puede integrar en pipelines de agentes que requieran ejecucion local y privada.
- Evaluacion de decodificacion especulativa: util como referencia reproducible para comparar el rendimiento de cabezas MTP frente a decode sin draft en distintos backends (Vulkan vs ROCm).
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen de la maquina, adecuado para prototipos con informacion sensible.
- Benchmarking de cuantizaciones: sirve para comparar la calidad (KLD, top-1) de UD-Q4_K_XL frente a otras cuantizaciones de la escalera de Unsloth en el mismo hardware.

## Benchmarks y rendimiento

Calidad (KLD frente a referencia, `llama-perplexity --kl-divergence`):

| Fichero | KLD medio | Top-1 coincidente | Referencia | Instrumento |
|---|---|---|---|---|
| `Qwen3.8-27B-UD-Q4_K_XL.gguf` de este repo (sha256 `3f227079…`) | 0,0081 | 95,3 % | no registrada | Strix Halo, Vulkan |
| Rebuild actual de Unsloth del mismo quant (sha256 `2a5f3565…`, 17,66 GB), no son los bytes de este repo | 0,00524 | 96,94 % | `base-bf16.kld`, 16 x 512 = 4.080 posiciones, vocabulario completo de 248.320 tokens | GPU, build `5776842df` |

Velocidad (decode):

| Prueba | Resultado | Estado MTP |
|---|---|---|
| Decode en llama.cpp Vulkan, Strix Halo | 29-36 tok/s | Activado, draft n-max 3 |
| Decode via `1bit serve --mtp`, codigo / prosa / corto | 35,0 / 28,3 / 28,9 tok/s | Activado, draft 3 |
| Decode via `1bit serve` sin cabeza | 12,2 tok/s | Desactivado |
| Prefill | no medido | No se debe inferir a partir de las filas de decode |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio estimado: el bundle ocupa aproximadamente 18,9 GB en disco (17,56 GB modelo + 1,37 GB cabeza MTP); para inferencia se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto.
- Hardware medido: Strix Halo (iGPU AMD) con backend Vulkan; el autor indica que Vulkan rinde mejor que ROCm para este emparejamiento.
- GPU dedicadas: no se han publicado mediciones para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090) o en equipos con memoria unificada de 32 GB o superior; no se especifica en la model card.
- Opciones de despliegue: llama.cpp (`llama-server` con `--spec-type draft-mtp`), motor propio `1bit serve --mtp` del autor; compatibilidad con vLLM, Ollama o TGI no disponible.
- Latencia y throughput: 29-36 tok/s en decode con MTP en Strix Halo; prefill no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-UD-Q4_K_XL-MTP (este repo) | 27,3 B | no disponible | GGUF | Apache 2.0 | Bundle superado segun el autor; procedencia del fichero base no registrada |
| Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF (mismo autor) | 27,3 B | no disponible | GGUF | Apache 2.0 | Release vigente recomendada por el autor; procedencia registrada con comando de cuantizacion y hash BF16 |
| unsloth/Qwen3.8-27B-GGUF (UD-Q4_K_XL actual) | 27,3 B | no disponible | GGUF | Apache 2.0 | Rebuild de 17,66 GB con KLD 0,00524 y top-1 96,94 %; no incluye la cabeza MTP empaquetada |
| Qwen/Qwen3.8-27B (BF16 original) | 27,3 B | no disponible | safetensors | Apache 2.0 | Modelo base de referencia; requiere mucha mas memoria |

## Limitaciones y advertencias

- Repositorio clasificado como `declined` por el propio autor: es un bundle superado, no una release vigente; para uso nuevo remite a `Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF`.
- Procedencia del fichero base no registrada (`provenance-unrecorded`): no existe comando de cuantizacion, mapa por tensor ni hash de origen para `Qwen3.8-27B-UD-Q4_K_XL.gguf`, y ninguna revision de `unsloth/Qwen3.8-27B-GGUF` publica esos bytes exactos.
- La unica fila de calidad de los bytes de este repo tiene referencia no registrada; debe tratarse como `quality-row-reference-unrecorded` hasta re-evaluarse contra `base-bf16.kld`.
- La escalera de cuantizaciones que justifica la eleccion de UD-Q4_K_XL es prosa, no filas medidas; el autor la registra como `sweet-spot-unmeasured`.
- Prefill no medido: no se debe inferir a partir de las cifras de decode.
- Rendimiento medido unicamente en Strix Halo con Vulkan; no hay datos para NVIDIA, ROCm ni otras plataformas.
- Sesgos, riesgo de alucinacion y limitaciones de idioma del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la falta de trazabilidad de los bytes del fichero base es un caveat relevante para produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP
- Release recomendada por el autor: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_K_M-MTP-Q6K-GGUF
- Coleccion de variantes Qwen3.8 del autor: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Pagina de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
- Issue del motor del autor sobre este bundle: https://github.com/1bit-MONSTER/engine/issues/3723
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
