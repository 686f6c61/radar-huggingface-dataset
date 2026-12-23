# Aitherium/AitherGale-422B-MixedV3-Hadamard

## Resumen

AitherGale-422B-MixedV3-Hadamard es una cuantización GGUF de precisión mixta del modelo Mistral 5 Flash (`mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicada por Aitherium dentro de su familia de modelos comprimidos. El modelo base es un Mixture-of-Experts de 422,1B parámetros totales con 24,1B activos, 512 expertos enrutados, 1M de contexto y visión nativa. Esta versión aplica una transformación Walsh-Hadamard `H_128` junto con un esquema de cuantización propio denominado `LB2_BIN` v3 (`TYPE_LB2_BIN` 150, `flags=13`), que comprime los expertos enrutados en precisión mixta mientras mantiene el tronco en cuantizaciones estándar de alta precisión.

El resultado es un cuerpo de pesos de 123,955 GiB repartido en 11 shards, un 24,61 GB más pequeño que el GGUF `IQ2_M` upstream (157,71 GB). El objetivo declarado es servir un MoE fronterizo en estaciones de trabajo con 192 GB de memoria unificada, 2× H100 de 80 GB o nodos Blackwell en paralelismo de pipeline.

Su relevancia actual es limitada y experimental: el modelo requiere un runtime personalizado (`awzeal-core` con el grafo `nemochonk` de `llama.cpp#35028`) y no funciona en `llama.cpp` stock ni en `ocak`. El propio autor advierte de que las verificaciones de KLD y throughput en decodificación (`batch=1`) están pendientes, y recomienda su flagship `AitherApex-552B-1214-MixedV3-Hadamard` para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Mistral 5 Flash, con Hyper-Connections y parametros SSM; 512 expertos enrutados en 37 bloques |
| Parametros totales | 422,1B (segun model card del modelo base) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en precision mixta `LB2_BIN` v3 (`PTQ2_0`, `PTQ2_A32`) y `MXFP4` sin perdida; tronco en `Q8_0` y `Q6_K`; normas, gates, Hyper-Connections y SSM en `F32`; proyector de vision en `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | GGUF (11 shards, 123,955 GiB en total) |

Datos adicionales de integridad y empaquetado:

| Parametro | Valor |
|---|---|
| SHA-256 del GGUF reensamblado | `753ea8c31b42f1bd044a7c13ed6138a63bddd3a2a9dc793d062d04a9c72a3ff1` |
| Proyector de vision | `AitherGale-422B-mmproj-Q8_0.gguf` (1,729 GiB, SHA-256 `65d26a35b42f5eb2f769f0ca00b549de570e9f27afa2cbb747399844f44ed26b`) |
| Repo | 135,0 GB |
| Pipeline | image-text-to-text |
| Cuantizador | `AitherOS/lib/training/deepseek_v4_quantizer.py` (`mixed_v3_hadamard`), 4417,12 s en `cuda` |
| GGUF de origen | `ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base: un transformer MoE con 512 expertos enrutados distribuidos en 37 bloques, 24,1B parámetros activos por token y mecanismos adicionales de Hyper-Connections (`hc_*`) y parámetros SSM. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación de esta variante está en la compresión, no en el entrenamiento. Los expertos enrutados (74 tensores × 512 expertos = 37.888 slices) se transforman con una Walsh-Hadamard `H_128` y se codifican en `LB2_BIN` v3 con asignación global Zipf: 30.090 slices en `PTQ2_0`, 7.401 en `PTQ2_A32` y 397 expertos "calientes" en `MXFP4` sin pérdida. El tronco protegido mantiene proyecciones de atención, GDP, compartidas y latentes en `Q8_0`, los embeddings de entrada y salida en `Q6_K`, y las normas, gates del router, Hyper-Connections y parámetros SSM en `F32` verbatim. El runtime necesita el tipo `150` (`LB2_BIN`) y el grafo `nemochonk` de `ggml-org/llama.cpp#35028` integrado en `awzeal-core`; no es compatible con binarios estándar.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con visión nativa heredada del base.
- Procesamiento de imágenes mediante el proyector `AitherGale-422B-mmproj-Q8_0.gguf`.
- Contexto de hasta 1M tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Enrutamiento MoE con 512 expertos y 24,1B parámetros activos, lo que reduce el coste de cómputo por token frente a un modelo denso de tamaño equivalente.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Investigación de cuantización de MoE: el modelo sirve como artefacto de referencia para estudiar el impacto de `LB2_BIN` v3 con Walsh-Hadamard frente a `IQ2_M` o `MXFP4` en un MoE de 422B, siempre que se disponga del runtime `awzeal-core` con el grafo `nemochonk`.
- Evaluación de calidad con KLD: el autor publica el artefacto a la espera de recibos de KLD y Top-1, de modo que el caso de uso inmediato es completar esas mediciones y comparar contra el flagship `AitherApex-552B-1214-MixedV3-Hadamard` (0,0884 KLD / 88,28% Top-1).
- Análisis multimodal de documentos extensos: con 1M de contexto y visión nativa, podría procesar informes, planos o capturas junto a texto largo en una estación de trabajo con 192 GB de memoria unificada, una vez validado el runtime.
- Reproducción y auditoría de integridad: los 11 shards con SHA-256 verificable y el script de reensamblado permiten validar la cadena de compresión desde el GGUF de origen hasta el artefacto final.
- Despliegue en 2× H100 de 80 GB o nodos Blackwell con paralelismo de pipeline: el tamaño de 123,955 GiB está dimensionado para estos entornos, aunque el throughput real no está medido.
- Integración en productos embebidos: la licencia permite pesos locales y harnesses de producto embebidos, por lo que un equipo con el runtime adaptado podría distribuirlo en hardware propio sin exponerlo como API gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los recibos de KLD en vivo y de decodificación `batch=1` en tok/s están pendientes de integrar el grafo `nemochonk` en el runtime personalizado. Tampoco se publican cifras de MMLU, HumanEval, GSM8K ni de evaluación multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia: 123,955 GiB de cuerpo de pesos más 1,729 GiB del proyector de visión, más overhead de contexto KV para ventanas de hasta 1M tokens (no cuantificado en la información disponible).
- GPU recomendadas por el autor: estaciones de trabajo con 192 GB de memoria unificada, 2× H100 de 80 GB o 2 nodos Blackwell con paralelismo de pipeline.
- GPU de consumo: no cabe en ninguna GPU consumer actual; el tamaño de pesos supera con holgura los 24-48 GB de las RTX 4090 o RTX 5090.
- Opciones de despliegue: exclusivamente `awzeal-core` con el tipo `LB2_BIN` 150 y el grafo `nemochonk` de `ggml-org/llama.cpp#35028`. No es compatible con `llama.cpp` stock, `ocak`, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor recomienda, para `llama.cpp` stock sobre Mistral 5, usar los GGUF upstream `MXFP4` o `IQ2_M`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| AitherGale-422B-MixedV3-Hadamard | 422,1B totales / 24,1B activos | 1M | GGUF `LB2_BIN` v3; requiere `awzeal-core` | Mistral 5 Ecosystem Open-Weight | Preview; KLD y tok/s pendientes |
| NemoChonk-Flash-422B-A24B-Preview (`IQ2_M`) | 422,1B / 24,1B | 1M | GGUF `IQ2_M` (157,71 GB); `llama.cpp` stock | Mistral 5 Ecosystem Open-Weight | Disponible en `ggml-org` |
| AitherGale-422B-PTQ1_0 | 422,1B / 24,1B | 1M | GGUF ternario `PTQ1_0` | Mistral 5 Ecosystem Open-Weight | Artefacto de investigación; el autor desaconseja su uso diario en código |
| AitherApex-552B-1214-MixedV3-Hadamard | 552B (flagship) | No disponible | GGUF `LB2_BIN` v3 (249,43 GB) | Licencia de la familia Aither | Verificado con 0,0884 KLD / 88,28% Top-1 |

## Limitaciones y advertencias

- Runtime no estándar: requiere `LB2_BIN` tipo 150 y el grafo `nemochonk`; no arranca en `llama.cpp` stock ni en `ocak`, lo que bloquea su uso inmediato en la mayoría de despliegues.
- Estado de validación incompleto: los recibos de KLD en vivo y de throughput en decodificación `batch=1` no se han publicado; solo se ha verificado la integridad de los shards, cabeceras y payloads.
- Licencia restrictiva para servicios gestionados: el alojamiento como Model-as-a-Service API independiente exige licencia comercial de Mistral; el uso local, benchmarks y harnesses embebidos sí están permitidos.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del base Mistral 5 Flash, hereda los sesgos de su dataset de entrenamiento, que no se documenta.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados: no disponibles; la model card no especifica cobertura lingüística.
- Requisitos de memoria elevados: 123,955 GiB de pesos más KV cache para 1M de contexto excluyen su uso en hardware de consumo.
- El propio autor recomienda evitar las variantes `AitherGale-*-PTQ1_0` para código diario y sugiere el flagship `AitherApex-552B` si se necesita un MoE fronterizo servible hoy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-422B-MixedV3-Hadamard
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF de origen: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Variante ternaria: https://huggingface.co/Aitherium/AitherGale-422B-PTQ1_0
- Flagship recomendado: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Runtime: https://github.com/Aitherium/awzeal-core
- PR de `llama.cpp` con el grafo `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35028
- Otros modelos de la familia: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE, https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32, https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Blog del autor: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Forge: https://app.aitherium.com/forge/models
