# Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine

## Resumen

Inkling-2-Mini-atlas-exl3-9g-fp8-ingine es una distribucion cuantizada del modelo base Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) de 31.000 millones de parametros, publicada por Atlas3D. El paquete combina pesos densos preempaquetados en FP8 con pesos MoE cuantizados en EXL3 a 2 bits, todo en formato safetensors nativo del motor `atlas-ingine`. El objetivo es reducir el peso en disco a unos 8,97 GB (9,63 GB con el drafter especulativo DSpark) manteniendo, segun el autor, paridad numerica bit a bit con el empaquetado FP8 en tiempo de ejecucion.

La relevancia de esta ficha esta en su enfoque de despliegue: permite ejecutar un modelo MoE de 31B con una ventana de contexto de 1.048.576 tokens en GPUs de consumo de 12 GB a 24 GB, apoyandose en cache KV cuantizada en Q4_0, streaming por paginas en tres niveles y tiering de expertos por DMA-LRU. Es, por tanto, una pieza pensada para inferencia local de contexto largo mas que para entrenamiento o ajuste fino.

El modelo se publica bajo licencia Apache 2.0 y depende de una rama concreta del motor `atlas-ingine` (`feat/kvq4-elastic-9g`, commit `a3513b6` o posterior). No se dispone de informacion sobre el pipeline, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags y model card |
| Parametros totales | 16.956.401.920 (16,96 B, dato real de safetensors); la model card declara 31B MoE |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | FP8 denso preempaquetado + EXL3 2-bit en expertos MoE; cache KV Q4_0 (`--kv-q4`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo `atlas-ingine`), 2 shards + `mtp.safetensors` (DSpark) |
| Tamano en disco | 8,967 GB texto; 9,633 GB con DSpark |
| Modelo base | Inkling-2-Mini |
| Libreria / motor | `atlas-ingine` (rama `feat/kvq4-elastic-9g`, commit `a3513b6`+) |
| Descargas / likes | 123 / 0 |
| Fecha de creacion | 2026-11-24 |

## Arquitectura y entrenamiento

La model card describe el paquete como pesos MoE cuantizados de Inkling-2-Mini (31B MoE) en formato safetensors nativo de `atlas-ingine`. La cuantizacion combina dos esquemas: capas densas en FP8 preempaquetado en disco (eliminando el repacking BF16->FP8 en el arranque, con carga en caliente de 4,4 s en una RTX 3090) y expertos MoE en EXL3 a 2 bits. El autor afirma paridad numerica bit a bit con el empaquetado `--dense-fp8` en tiempo de ejecucion: divergencia KL de 0,000000 en media, p50, p95, maximo y prefill, con 129/129 coincidencias de token top-1, verificado en el job `job-1124005332-a6fa69` (exit 0, recibo `att-6822101c`).

El paquete incluye ademas un drafter especulativo DSpark (`mtp.safetensors`) para decodificacion especulativa, y se apoya en el motor para tres tecnicas de despliegue: cache KV global Q4_0, streaming de KV por paginas en tres niveles y tiering de expertos por DMA-LRU (`--atlas-6g`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Inkling-2-Mini.
- Contexto largo: ventana de 1.048.576 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificacion especulativa mediante el drafter DSpark incluido, con umbral configurable (`--spec-threshold`).
- Integracion con generadores externos (video, audio, imagen y musica) a traves de los adaptadores ligeros Plato's Keys de Atlas, sin cargar el codificador de texto de difusion en VRAM.
- Despliegue en hardware de 6 GB a 24 GB gracias al tiering de expertos y al streaming de KV.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio nativos: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M tokens de contexto, el modelo puede ingerir un arbol de codigo completo o un corpus de documentacion tecnica en una sola pasada y responder preguntas cruzadas sin trocear el material.
- Asistentes de codigo en local: el paquete de 8,97 GB cabe en GPUs de consumo de 12-24 GB, lo que permite ejecutar un MoE de 31B en estaciones de trabajo sin GPU de datacenter; util para autocompletado y refactorizacion con datos que no deben salir de la maquina.
- Procesamiento de expedientes y contratos largos: la ventana de 1M tokens permite resumir o extraer clausulas de expedientes completos en una sola llamada, con cache KV Q4_0 para reducir la VRAM del contexto.
- Generacion multimodal orquestada: usar este modelo como "cerebro" que redacta prompts y dirige generadores externos (MiniMax-H3, FLUX.2, Krea-2, YuE2) mediante Plato's Keys, sin cargar el text encoder de difusion en VRAM.
- Despliegue en hardware limitado: con `--atlas-6g` y `--kv-paged`, el modelo puede servirse en GPUs de 6-12 GB, habilitando prototipos y demos en portatiles con GPU discreta.
- Investigacion sobre cuantizacion: el paquete sirve como referencia reproducible de paridad numerica FP8/EXL3 con verificacion SHA256SUMS y recibos de job, util para validar pipelines de cuantizacion propios.
- Servicio de inferencia con decodificacion especulativa: el drafter DSpark y el umbral `--spec-threshold 0.8` permiten reducir la latencia por token en cargas interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento verificable es la paridad numerica declarada por el autor: divergencia KL de 0,000000 y 129/129 coincidencias top-1 frente al empaquetado FP8 en tiempo de ejecucion, ademas de una carga en caliente de 4,4 s en RTX 3090.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 8,97 GB en disco (9,63 GB con DSpark); en ejecucion, el autor indica un rango de 6 GB a 24 GB de VRAM segun configuracion.
- GPUs de consumo: RTX 3090 validada para carga en caliente (4,4 s); el rango declarado de 12-24 GB cubre RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 y RTX 4090.
- GPUs de datacenter: A100 y H100 son compatibles por VRAM, aunque no se documentan mediciones en la informacion disponible.
- Configuracion minima: `--atlas-6g` con tiering DMA-LRU de expertos para GPUs de 6 GB.
- Motor de despliegue: exclusivamente `atlas-ingine` (rama `feat/kvq4-elastic-9g`, commit `a3513b6`+), compilado con CMake y Ninja. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto y memoria: `--kv-q4` (cache KV Q4_0) y `--kv-paged` (streaming en tres niveles) para sostener ventanas largas; el ejemplo de la model card usa `--max-ctx 262144`.
- Latencia y throughput: no disponibles, salvo el tiempo de carga en caliente citado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base Inkling-2-Mini (31B MoE) seria el punto de comparacion natural en precision completa, pero no se dispone de sus especificaciones ni resultados.

## Limitaciones y advertencias

- Dependencia estricta del motor: requiere `atlas-ingine` en una rama concreta (`feat/kvq4-elastic-9g`, commit `a3513b6` o posterior); no es cargable en vLLM, llama.cpp, Ollama ni transformers estandar.
- Discrepancia de parametros: los safetensors suman 16,96 B de parametros, mientras la model card declara 31B MoE; conviene verificar el conteo real antes de dimensionar el despliegue.
- Cuantizacion agresiva: los expertos MoE en EXL3 a 2 bits pueden degradar calidad en tareas sensibles; la paridad declarada es frente al empaquetado FP8, no frente al modelo en BF16.
- Contexto largo costoso: aunque se anuncia 1M de tokens, sostenerlo requiere cache KV Q4_0 y streaming por paginas; la calidad en ventanas extremas no esta documentada.
- Idiomas no declarados: se desconoce el soporte multilingue real y el comportamiento en castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de sesgos; debe validarse antes de uso en produccion.
- Procedencia: el modelo tiene 0 likes y 123 descargas, y el autor no publica resultados de benchmarks independientes; tratar las afirmaciones de la model card como no auditadas externamente.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias del motor y los adaptadores Plato's Keys deben revisarse por separado.
- Integridad: verificar siempre `SHA256SUMS` tras la descarga, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-exl3-9g-fp8-ingine
- Coleccion Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Repositorio del motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Adaptadores Plato's Keys: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Coleccion Omni by Atlas: https://huggingface.co/collections/Atlas3D/omni-by-atlas-6b09daccd0f65e23233163b3
