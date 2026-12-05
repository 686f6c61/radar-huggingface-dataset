# LibertAIDAI/Hy4-flash-EXL3-3.5bpw

## Resumen

Hy4-flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Tencent, publicado bajo la licencia Tencent Hy 1.0. Esta ficha describe la variante cuantizada `LibertAIDAI/Hy4-flash-EXL3-3.5bpw`, una derivacion creada por LibertAIDAI que aplica cuantizacion EXL3 de 3,5 bits por peso a los expertos enrutados del modelo base, manteniendo el resto de tensores en BF16 byte a byte identicos al checkpoint original. El objetivo de esta build es reducir el peso del trunk lo suficiente como para que el modelo quepa en una unica GPU de 96 GB, algo imposible con el checkpoint en BF16.

El modelo base declara 220 000 millones de parametros totales con 12 000 millones activos por token, e incorpora una arquitectura hibrida con atencion MLA dispersa y deslizante, LatentMoE, iHC y un mecanismo denominado Engram que aporta 63 500 millones de parametros adicionales en forma de tablas de embedding de gran tamano. La build cuantizada ocupa 194,42 GiB distribuidos en 26 shards de safetensors, con los expertos enrutados en EXL3 3,5 bpw y el resto del trunk en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 220 000 millones de parametros en hardware de un solo nodo mediante el runtime exllamav3, con un fork especifico que anade la arquitectura `hy_v4_flash`. Es una build text-only: la torre de vision y los tensores DFly2 se incluyen en el repositorio pero el runtime actual no los conecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion MLA dispersa/deslizante, LatentMoE, iHC y Engram; arquitectura `hy_v4_flash` en exllamav3 |
| Parametros totales | 104 367 364 006 (segun safetensors del repo cuantizado); el modelo base declara 220 000 millones totales con 12 000 millones activos |
| Parametros activos | 12 000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3,5 bpw (`mul1`) en expertos enrutados; BF16 en atencion, indexer comprimido, shared expert, proyecciones LatentMoE, router, capa densa 0, iHC, proyecciones Engram, tablas Engram, token embedding y lm_head |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (derivada de Apache-2.0, con terminos MaaS en la seccion 10) |
| Formato de pesos | safetensors (26 shards), libreria exllamav3 |
| Tamano del repositorio | 208,9 GB |
| Tamano del artefacto | 194,42 GiB (trunk en GPU: 76,22 GiB; expertos: 60,9 GiB) |
| Modulos de expertos cuantizados | 62 976 modulos EXL3 (trellis I16 + suh/svh F16 + marcador mul1) |
| Capas | 42 |
| Tablas Engram | 4 tablas de 164-165 M x 96, BF16 sin cuantizar, 118 GiB en total, con streaming de filas desde disco |

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE con atencion MLA (Multi-head Latent Attention) en configuracion hibrida de tipo disperso y deslizante, junto con modulos LatentMoE, iHC y un componente Engram que aporta 63 500 millones de parametros en tablas de embedding de gran tamano (4 tablas de 164-165 millones de filas por 96 dimensiones). Los expertos enrutados se organizan en 41 capas de 512 expertos con proyecciones gate/up/down. La capa 0 es densa. El modelo base declara 220 000 millones de parametros totales y 12 000 millones activos por token.

Esta build cuantizada no reentrena ni modifica el modelo: aplica EXL3 3,5 bpw exclusivamente a los 62 976 modulos de expertos enrutados y conserva el resto de tensores en BF16 byte a byte identicos al checkpoint base. La verificacion incluida en la model card reporta correlacion 0,999948 y 100 % de acuerdo de argmax frente al slice BF16 de 3 capas (capas 0-2, incluida la tabla Engram de 31,7 GB de la capa 1). No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO, en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento configurable: la plantilla de chat admite `reasoning_effort="no_think"` para respuestas directas o el modo de pensamiento de alto esfuerzo por defecto (etiquetas think).
- Plantilla de chat Jinja incluida (`chat_template.jinja`) con tokens especiales `hy_start`, `hy_middle` y `hy_end`.
- Soporte de cache paginado (paged cache) en el runtime exllamav3 para prefill y decodificacion.
- Capacidades de vision: la torre de vision y los tensores DFly2 se incluyen en el repositorio, pero el runtime actual no los conecta; esta build es text-only.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 220 000 millones de parametros en una unica GPU de 96 GB: la build de 3,5 bpw deja el trunk en 76,22 GiB, lo que permite cargar el modelo completo en una tarjeta de 96 GB con un presupuesto de KV ajustado. Adecuado para equipos que no disponen de nodos multi-GPU.
- Inferencia en un GB10 de 128 GB: la model card indica que una unica tarjeta de 128 GB es comoda para esta build, lo que la hace util para estaciones de trabajo con memoria unificada.
- Servicio de chat multi-turno en ingles y chino: la plantilla de chat incluida y el modo de razonamiento configurable permiten alternar entre respuestas directas y razonamiento extendido segun la carga.
- Despliegue en dos GPUs de 96 GB mediante layer split (`-gs`) de exllamav3: al no estar los modulos de atencion y Engram shardeados por tensor parallelism, el layer split es la unica opcion valida para repartir el modelo entre dos tarjetas.
- Investigacion sobre cuantizacion de modelos MoE de gran escala: la build documenta la verificacion byte a byte de tensores no expertos y la correlacion con el BF16, lo que sirve como referencia para estudiar el impacto de EXL3 en expertos enrutados.
- Entornos con almacenamiento SSD rapido: las tablas Engram (118 GiB) se transmiten por filas desde disco en tiempo de ejecucion, por lo que el modelo es viable en equipos con SSD NVMe y memoria GPU limitada.
- Pruebas de humo y validacion de pipelines: el repositorio incluye `run_smoke.py` para verificar la carga completa del modelo y la generacion de tokens en el dispositivo objetivo antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun benchmark de throughput ni de calidad. La unica metrica de verificacion disponible es la comparacion del slice de 3 capas frente al BF16: correlacion 0,999948 y 100 % de acuerdo de argmax.

## Requisitos de hardware

- VRAM estimada: el trunk debe caber en GPU (76,22 GiB para esta build); los expertos suman 60,9 GiB y las tablas Engram (118 GiB) se transmiten desde disco y no necesitan residir en GPU.
- GPU de 96 GB: cabe, con presupuesto de KV ajustado; la model card recomienda las builds de 3,0 o 2,5 bpw si se necesita mas margen de KV.
- GPU de 128 GB (GB10): configuracion comoda para esta build.
- Dos GPUs de 96 GB: viable mediante layer split (`-gs`) de exllamav3; no usar tensor parallelism porque los modulos de atencion y Engram no estan shardeados.
- GPU de consumo: no disponible; el modelo no cabe en tarjetas consumer de 24 o 48 GB en esta build.
- Almacenamiento: se recomienda mantener las tablas Engram (118 GiB) en SSD por el streaming de filas.
- Opciones de despliegue: exllamav3 con el fork `moshemalawach/exllamav3` en la rama `hy4-flash` (commit `1af65c4`); se incluye un parche `hy4-exllamav3.patch` para instalaciones existentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash EXL3 3.5 bpw (esta build) | 220 000 M / 12 000 M (base) | no disponible | EXL3 3,5 bpw en expertos, BF16 en trunk | Tencent Hy 1.0 | Hugging Face, runtime exllamav3 |
| Hy4-flash EXL3 4 bpw | 220 000 M / 12 000 M (base) | no disponible | EXL3 4 bpw en expertos, BF16 en trunk | Tencent Hy 1.0 | Hugging Face, requiere 128 GB o 2x96 GB |
| Hy4-flash EXL3 3 bpw | 220 000 M / 12 000 M (base) | no disponible | EXL3 3 bpw en expertos, BF16 en trunk | Tencent Hy 1.0 | Hugging Face, mas margen de KV |
| Hy4-flash EXL3 2.5 bpw | 220 000 M / 12 000 M (base) | no disponible | EXL3 2,5 bpw en expertos, BF16 en trunk | Tencent Hy 1.0 | Hugging Face, trunk mas pequeno |

No se dispone de informacion sobre modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Build text-only: la torre de vision y los tensores DFly2 se incluyen pero el runtime actual no los conecta; no se puede usar para tareas multimodales.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible en la informacion proporcionada.
- No se han publicado benchmarks de calidad ni de throughput; la propia model card indica que no se reclama ninguno.
- La licencia Tencent Hy 1.0 incluye terminos MaaS en la seccion 10; es necesario revisar las condiciones para uso comercial y para ofrecer el modelo como servicio.
- El runtime requiere un fork especifico de exllamav3 (rama `hy4-flash`, commit `1af65c4`); no es compatible con el exllamav3 estandar sin aplicar el parche incluido.
- No se puede usar tensor parallelism en dos GPUs porque los modulos de atencion y Engram no estan shardeados; solo layer split.
- Las tablas Engram requieren almacenamiento SSD rapido por el streaming de filas; un disco lento degradara la latencia.
- El campo `quantization_config.bits` de `config.json` es un entero por compatibilidad con transformers; los bits exactos por modulo (incluidos medios pasos) estan en `quantization_config.json` bajo `tensor_storage.*.bits_per_weight`.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El numero de descargas (150) y de likes (0) es bajo, lo que sugiere poca validacion comunitaria de esta build concreta.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-3.5bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Coleccion Hy4-flash EXL3: https://huggingface.co/collections/LibertAIDAI/hy4-flash-exl3-6afe62b412b76248d8d29b0b
- Build de 4 bpw: https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-4bpw
- Build de 3 bpw: https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-3bpw
- Build de 2,5 bpw: https://huggingface.co/LibertAIDAI/Hy4-flash-EXL3-2.5bpw
- Fork de exllamav3 con soporte `hy_v4_flash`: https://github.com/moshemalawach/exllamav3 (rama `hy4-flash`, commit `1af65c4`)
