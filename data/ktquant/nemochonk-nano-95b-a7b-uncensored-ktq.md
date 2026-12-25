# ktquant/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored en cuantizacion KTQ-v1 es una build cuantizada del modelo multimodal `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, publicada por el usuario `ktquant` para el motor de inferencia Radiance sobre GPU AMD RDNA 4 (`gfx1201`). El modelo es un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, con torre de vision Pixtral y una cabeza MTP de borrador especulativo de 98.304 tokens. La variante ha sido ademas "abliterated" y "uncensored", lo que implica que se ha atenuado el mecanismo de rechazo del modelo base.

La relevancia de esta publicacion es de infraestructura: propone dos perfiles cuantizados (`h406` de 53,07 GiB y `h382` de 50,70 GiB) que caben integramente en VRAM sobre dos aceleradores de 32 GiB (`R9700 TP2`) con cache KV en FP8, manteniendo 24 de 29 capas MoE en MXFP4 nativo y decodificacion especulativa con cabeza MTP. El autor reporta una perdida de calidad muy contenida frente al modelo original: delta KLD de +0,00722 en `h406` y +0,01024 en `h382` sobre `wikitext-2`, con perplejidad de 7,8300 y 7,8540 respectivamente frente a 7,8154 del original en BF16 con expertos MXFP4.

El modelo usa la licencia `mistral-5-ecosystem-open-weight-license` (identificador `other` en Hugging Face), tiene el pipeline `image-text-to-text` y un tamano de repositorio de 166,1 GB. En el momento de redactar esta ficha cuenta con 1.177 descargas y 1 "like", y no se han publicado idiomas soportados en la metadata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con torre de vision Pixtral y cabeza MTP de decodificacion especulativa |
| Parametros totales | 95B (segun nomenclatura del modelo) |
| Parametros activos | 7B (segun nomenclatura del modelo) |
| Longitud de contexto | 524.288 tokens en `h406`; 1.048.576 tokens en `h382` (capacidad de cache KV FP8: 860.224 y 1.056.544 tokens) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con tronco denso en IQ8R rotado (`g128`), 24 de 29 capas MoE en MXFP4 nativo, cabeza MTP en 2 bits, cache KV FP8 |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (identificador `other` en Hugging Face) |
| Formato de pesos | `.rad` (formato propietario de Radiance, con plugin `radiance-ktq`); tamano de repo 166,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 95B de parametros totales y 7B activos por token, equipado con una torre de vision Pixtral en BF16 (segun la model card, "the complete BF16 Pixtral vision tower") que se mantiene en RAM del host. El build cuantizado aplica KTQ-v1 (*Knapsack Trellis Quant*) sobre el tronco denso y las lineales MTP, dejando intactas las capas de expertos enrutados en MXFP4 nativo en 24 de las 29 capas MoE. Ademas incorpora una cabeza de borrador MTP (Multi-Token Prediction) de 98.304 tokens en 2 bits con rerank exacto en `int8`, que habilita decodificacion especulativa configurable (`num-speculative-tokens: 3` en los YAML de ejemplo).

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible: no hay numero de tokens, composicion del dataset ni mencion explicita de RLHF, DPO u otras etapas de alineamiento. Si se sabe que la variante ha sido sometida a abliteration (eliminacion del mecanismo de rechazo) y marcada como "uncensored", segun los tags y el nombre del modelo base `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`. La innovacion tecnica destacable en esta publicacion es precisamente la receta de cuantizacion: el autor desglosa que cuantizar solo el tronco denso a IQ8R de 8 bits (sin tocar los expertos MXFP4) aporta +0,00513 de delta KLD y -3,25 puntos de Top-1, mientras que la compresion KTQ-v1 del MoE en si anade solo +0,00209 en `h406` y +0,00511 en `h382`.

## Capacidades

- Generacion de texto con razonamiento de multiples pasos; el servidor expone `reasoning-effort: high` como parametro de divorcio de esfuerzo de razonamiento.
- Comprension de imagenes y texto (`pipeline_tag: image-text-to-text`) mediante torre de vision Pixtral en BF16.
- Procesamiento de contextos muy largos: hasta 524.288 tokens en `h406` y hasta 1.048.576 tokens en `h382`.
- Decodificacion especulativa nativa mediante cabeza MTP (98.304 tokens) con rerank `int8`, configurable a traves de `num-speculative-tokens`, `draft-suffix` y, en versiones futuras de Radiance, `draft-depth` adaptativo.
- Comportamiento sin censura y sin rechazos: es un modelo "uncensored" y "abliterated", por lo que se espera que atienda peticiones que el modelo base se negaria a responder.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no se indica de forma explicita en la model card; la via de integracion es a traves del motor Radiance y su API tipo chat completions.

## Casos de uso

- **Despliegue en estaciones de trabajo AMD de altas prestaciones (RDNA 4)**: el modelo esta optimizado explicitamente para dos `R9700` de 32 GiB con `placement: all_vram` y `max-num-batched-tokens: 4096`, por lo que es un candidato claro para equipos con 64 GB de VRAM AMD donde no cabe un 95B en cuantizaciones mas tradicionales.
- **Analisis de documentos largos con imagenes**: `h382` mantiene 1M de contexto en VRAM con 1.056.544 tokens de cache KV FP8, permitiendo introducir informes de cientos de paginas con tablas y figuras para resumen, extraccion estructurada y Q&A.
- **RAG multimodal de gran escala**: la combinacion de torre Pixtral y 512K-1M de contexto permite construir pipelines de recuperacion aumentada donde cada consulta arrastra un corpus largo y varios diagramas, sin necesidad de comprimir agresivamente las evidencias.
- **Generacion de codigo y analisis de repositorios completos**: con 1M de contexto y expertos MoE activos de 7B, resulta viable pasar repositorios grandes o logs extensos de CI junto con la instruccion; el razonamiento en modo `reasoning-effort: high` sirve para tareas de depuracion de multiples pasos.
- **Investigacion sobre cuantizacion de MoE**: la publicacion reporta delta KLD por componente (tronco denso frente a expertos), lo que la convierte en una referencia util para experimentos propios sobre IQ8R, MXFP4 y KTQ-v1 en el motor Radiance.
- **Aplicaciones creativas sin filtros editoriales**: el modelo es "uncensored" y "abliterated", por lo que se orienta a usos donde el operador quiere control total sobre las restricciones de generacion (por ejemplo, generacion creativa para adultos o simulacion con personajes que el modelo base rechazaria).
- **Evaluacion de rendimiento de decodificacion especulativa**: los YAML de ejemplo incluyen `num-speculative-tokens`, `draft-suffix` y un bloque de `draft-depth` adaptativo comentado hasta que Radiance v2.12.1+ incluya el soporte de `draft-coupling`; es una configuracion natural para benchmark de throughput de generacion con MTP.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas de calidad de cuantizacion frente al modelo original, no benchmarks de tareas (no hay MMLU, HumanEval, GSM8K ni similares).

| Modelo | Tamano | Top-1 wikitext-2 | Delta KLD vs MXFP4 | Delta Top-1 vs MXFP4 | PPL wikitext-2 |
|---|---:|---:|---:|---:|---:|
| `h406` (KTQ-v1) | 53,07 GiB | 96,16 % | +0,00722 | -3,84 pp | 7,8300 |
| `h382` (KTQ-v1) | 50,70 GiB | 95,56 % | +0,01024 | -4,44 pp | 7,8540 |
| Original BF16 + expertos MXFP4 | 58,80 GiB | no disponible | referencia | referencia | 7,8154 |
| Solo tronco cuantizado a IQ8R (referencia del autor) | 55,02 GiB | no disponible | +0,00513 | -3,25 pp | no disponible |

## Requisitos de hardware

- VRAM: los builds ocupan 53,07 GiB (`h406`) y 50,70 GiB (`h382`) en pesos; con cache KV en FP8 y placement completo en VRAM, ambos caben en 2 x 32 GiB.
- GPU recomendadas: `AMD Radeon AI PRO R9700` (RDNA 4, `gfx1201`) en configuracion `tp: 2` (`R9700 TP2`); los kernels usados son `libr4d_nemochonk`, `libr4d`, `libgeneric`, `libavx`, `ktqi` y `spechub`, todos orientados a ROCm/RDNA 4.
- GPU consumer: no es un modelo apto para GPU de consumo; el requisito minimo documentado es 64 GB de VRAM repartidos en dos tarjetas de 32 GiB. No hay datos de ejecucion en una sola GPU consumer.
- Memoria de sistema: la torre de vision Pixtral en BF16 se mantiene en RAM del host (`vision-tower-placement: ram`), y las embeddings tambien (`embedding-placement: ram`); no se especifica cantidad exacta de RAM.
- Opciones de despliegue: motor **Radiance** (`stilldeadcode/radiance:2.12.0` o superior) con el plugin `keptn42/radiance-ktq` (minimo `ktq-2.12.0-r0.7.5`). La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servicio: `tp: 2`, `p2p: on` (o `p2p: off` en sistemas sin peer-to-peer, que pasa a usar host-mailbox all-reduce), `kv-cache-dtype: fp8`, `state-cache-dtype: f32`, `max-num-seqs: 8`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 3`, `prefill-span: 8`.
- Throughput y latencia: no disponibles; la model card no publica numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ktquant/nemochonk-nano-95B-a7b-uncensored-ktq (`h406`/`h382`) | 95B totales / 7B activos | 512K / 1M | `.rad` (Radiance) | mistral-5-ecosystem-open-weight-license | Cuantizacion KTQ-v1; 24 de 29 capas MoE en MXFP4 nativo; optimizado para 2 x R9700 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible en la informacion | BF16 + expertos MXFP4 | misma familia (heredada) | Modelo base; 58,80 GiB; PPL wikitext-2 7,8154; no cabe en 2 x 32 GiB con 1M de contexto |
| Tronco con solo IQ8R (referencia del autor) | 95B totales / 7B activos | no disponible | `.rad` | no disponible | 55,02 GiB; delta KLD +0,00513 frente a MXFP4 |
| Otras alternativas abiertas comparables de 90-100B MoE | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada para establecer una comparativa con terceros |

## Limitaciones y advertencias

- **Abliteration y ausencia de filtros**: el modelo esta marcado como "uncensored" y "abliterated", por lo que no aplica las salvaguardas del modelo base y el operador debe asumir la responsabilidad del filtrado en produccion.
- **Licencia restrictiva**: la licencia `mistral-5-ecosystem-open-weight-license` (identificador `other` en Hugging Face) impone condiciones de uso que no se detallan en la model card; es obligatorio revisar el texto integro antes de cualquier uso comercial o distribucion.
- **Soporte exclusivo de runtime**: los pesos `.rad` solo son cargables con Radiance y el plugin `radiance-ktq` en versiones concretas (minimo `radiance:2.12.0`, `ktq-2.12.0-r0.7.5`); no hay conversion a GGUF, safetensors ni otros formatos en la informacion proporcionada.
- **Bug conocido en Radiance v2.12.0**: la model card advierte de que en la version 2.12.0 debe mantenerse `draft-coupling: off` en YAML de servicio con modelos de vocabulario corto (`--draft-vocab`); el bloque comentado de coupling adaptativo no puede activarse hasta que se resuelva el issue upstream `#1596` en la 2.12.1 o posterior.
- **Pérdida de calidad medible**: la cuantizacion introduce penalizaciones de +0,00722 a +0,01024 de delta KLD y -3,84 a -4,44 puntos porcentuales de Top-1 sobre `wikitext-2`; en tareas sensibles a fidelidad puede ser necesario elegir `h406` en lugar de `h382`.
- **Riesgo de alucinacion**: no hay benchmarks publicados de fidelidad ni tasas de alucinacion; el modelo base no ha sido evaluado en la model card con conjuntos estandar.
- **Idiomas y sesgos**: no se han publicado datos sobre idiomas cubiertos ni sesgos conocidos; la ausencia de alineamiento de rechazo suele correlacionar con mayor probabilidad de contenido sesgado o inapropiado.
- **Hardware limitado**: no se documentan opciones para NVIDIA, CPU-only ni Apple Silicon; la ejecucion en una unica GPU de 32 GiB o en GPU de consumo de 24 GiB no esta soportada segun la model card.
- **Contexto maximo muy alto y cache KV**: los 1.056.544 tokens de cache KV FP8 en `h382` estan justos (`1,01x` sobre 1M), por lo que el margen para batch concurrente (`max-num-seqs: 8`) con contextos maximos es reducido.
- **Traduccion/calidad en castellano**: no hay datos; no se puede garantizar calidad en castellano sin evaluacion propria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin `radiance-ktq` (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplos de servicio de `radiance-ktq`: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Checksums SHA256: https://huggingface.co/ktquant/nemochonk-nano-95B-a7b-uncensored-ktq/tree/main/SHA256SUMS
