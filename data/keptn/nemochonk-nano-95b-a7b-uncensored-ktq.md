# keptn/nemochonk-nano-95B-a7b-uncensored-ktq

## Resumen

`keptn/nemochonk-nano-95B-a7b-uncensored-ktq` es una cuantizacion KTQ-v1 (Knapsack Trellis Quant) del modelo `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, un modelo MoE multimodal (texto e imagen) de 95.000 millones de parametros totales con 7.000 millones activos por token, derivado de la familia Nemo/Mistral. Lo publica el usuario `keptn` en diciembre de 2026 y esta disenado especificamente para ejecutarse en GPUs AMD RDNA 4 (`gfx1201`) mediante el runtime Radiance y su plugin `radiance-ktq`.

El aporte principal es la compresion: el tronco denso se cuantiza a 8 bits con `IQ8R` (grupo 128) mientras que 24 de las 29 capas MoE conservan sus expertos enrutados en MXFP4 nativo OCP, lo que permite cargar todo el modelo en VRAM en dos tarjetas de 32 GiB (`R9700 TP2`) con contexto de 512K a 1M tokens y un coste de degradacion medido de `+0.00722` a `+0.01024` de KLD frente a la referencia MXFP4. Es relevante porque demuestra inferencia de un MoE de 95B con vision y contexto de un millon de tokens 100% en VRAM sobre hardware AMD consumer/prosumer, un escenario historicamente dominado por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con torre de vision Pixtral (BF16) y cabeza MTP de borrador |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo, sufijo `a7b`) |
| Longitud de contexto | 524.288 tokens (`h406`) / 1.048.576 tokens (`h382`) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant): tronco denso `IQ8R` g128, expertos enrutados en MXFP4 nativo OCP, torre de vision en BF16, cabeza MTP en 2 bits, KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | `.rad` (formato Radiance), repo total 166,1 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con torre de vision Pixtral en BF16 y una cabeza de decodificacion especulativa MTP (multi-token prediction) de 98.304 tokens en 2 bits con rerank exacto en int8. La cuantizacion KTQ-v1 aplica un esquema de trellis con asignacion tipo knapsack: el tronco denso y las lineales MTP se rotan y cuantizan a `IQ8R` con grupo 128 de forma uniforme (216/216), mientras que los expertos enrutados de 24 de las 29 capas MoE se mantienen byte-exactos en MXFP4 nativo. La torre de vision y los embeddings se colocan en RAM del host, no en VRAM.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada. El modelo base esta marcado como `uncensored` y `abliterated`, lo que indica que se le han eliminado las capas de rechazo mediante tecnicas de abliteration, aunque no se detalla el procedimiento. La cuantizacion se evalua con perplejidad en `wikitext-2`: la referencia oficial MXFP4 obtiene PPL 7,8154, `h406` obtiene 7,8300 (Delta KLD +0,00722, Top-1 96,16%) y `h382` obtiene 7,8540 (Delta KLD +0,01024, Top-1 95,56%). El autor desglosa que cuantizar solo el tronco denso a IQ8R ya supone +0,00513 de KLD, por lo que la compresion MoE anade solo +0,00209 (`h406`) y +0,00511 (`h382`).

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`), con torre de vision Pixtral.
- Modo de razonamiento configurable mediante `reasoning-effort: high` en el YAML de servicio.
- Decodificacion especulativa con cabeza MTP de 98.304 tokens y rerank int8, con `num-speculative-tokens: 3`.
- Soporte de contexto largo: 512K en `h406` y 1M en `h382`, con KV cache en FP8.
- Modelo sin censura (abliterated): no aplica filtros de rechazo por defecto.
- Capacidad MoE con 7B parametros activos, orientada a throughput alto en inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente, aunque el modo de razonamiento y el contexto de 1M lo permiten.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 512K a 1M tokens permite procesar informes completos, contratos o manuales tecnicos con figuras incrustadas en una sola pasada, sin troceado ni perdida de referencias cruzadas.
- Inspeccion visual de capturas y diagramas en pipelines de QA: la torre Pixtral en BF16 procesa imagenes junto a texto, adecuada para revision de interfaces, diagramas de arquitectura o capturas de error en herramientas de desarrollo.
- Generacion de codigo asistida en entornos con hardware AMD: al ejecutarse en Radiance sobre RDNA 4, encaja en estaciones de trabajo con GPUs R9700 donde no hay CUDA disponible.
- Razonamiento de varios pasos con presupuesto alto: el ajuste `reasoning-effort: high` y la cabeza MTP aceleran tareas de planificacion, analisis matematico o depuracion compleja con decodificacion especulativa.
- Investigacion sobre cuantizacion MoE: el modelo sirve como caso de estudio reproducible de KTQ-v1 frente a MXFP4, con recetas canonicas en `recipes/` y checksums en `SHA256SUMS`.
- Despliegue de un modelo de 95B en dos GPUs de 32 GiB: para equipos que necesitan un MoE grande con vision y contexto de un millon de tokens sin recurrir a clusters de varias maquinas.
- Evaluacion de modelos abliterated en entornos controlados: util para estudiar el comportamiento de modelos sin capas de rechazo en tareas de red teaming o analisis de sesgos.

## Benchmarks y rendimiento

| Metrica | h406 | h382 | Referencia MXFP4 |
|---|---|---|---|
| Tamano exacto | 53,07 GiB | 50,70 GiB | 58,80 GiB (tronco BF16) |
| Capacidad KV FP8 | 860.224 tokens (1,6x 512K) | 1.056.544 tokens (1,01x 1M) | no disponible |
| `wikitext-2` Top-1 | 96,16% | 95,56% | no disponible |
| Delta KLD vs MXFP4 | +0,00722 | +0,01024 | referencia |
| Delta Top-1 vs MXFP4 | -3,84 pp | -4,44 pp | referencia |
| `wikitext-2` PPL | 7,8300 | 7,8540 | 7,8154 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son las metricas de perplejidad y KLD frente a la referencia MXFP4.

## Requisitos de hardware

- VRAM: 53,07 GiB (`h406`) o 50,70 GiB (`h382`) para pesos en VRAM, mas KV cache FP8; el modelo esta disenado para `placement: all_vram` con `host-pool-mib: 0`.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 de 32 GiB (`R9700 TP2`), arquitectura RDNA 4 (`gfx1201`). No se mencionan GPUs NVIDIA; el runtime Radiance y los kernels `libr4d_nemochonk` son especificos de AMD ROCm.
- Consumer GPU: no cabe en una sola GPU consumer; requiere dos tarjetas de 32 GiB. No se indica soporte para GPUs de 24 GiB.
- Opciones de despliegue: Radiance `v2.12.0` o superior (`stilldeadcode/radiance:2.12.0`) con el plugin `keptn42/radiance-ktq` (minimo `ktq-2.12.0-r0.7.5`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Memoria del host: la torre de vision Pixtral en BF16 y los embeddings se colocan en RAM; no se especifica la cantidad exacta.
- Latencia y throughput: no se proporcionan cifras. El YAML usa `max-num-batched-tokens: 4096`, `max-num-seqs: 8`, `num-speculative-tokens: 3` y `prefill-span: 8`.
- Nota de interconexion: en sistemas sin PCIe peer-to-peer se debe poner `p2p: off`; los gemelos de all-reduce por buzon de host se seleccionan automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keptn/nemochonk-nano-95B-a7b-uncensored-ktq` | 95B totales / 7B activos | 512K o 1M | PPL 7,8300-7,8540 en `wikitext-2` | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.rad` |
| `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (base) | 95B totales / 7B activos | no disponible | PPL 7,8154 en `wikitext-2` | no disponible | Hugging Face, tronco BF16 + MXFP4 |
| Referencia MXFP4 (variante del base) | 95B totales / 7B activos | no disponible | PPL 7,8154, 58,80 GiB | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La unica comparativa documentada es frente al modelo base y su variante MXFP4, con la que comparte arquitectura y difiere solo en el esquema de cuantizacion.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica filtros de rechazo, por lo que puede generar contenido inapropiado o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la perplejidad de 7,83 no informa sobre veracidad.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Licencia `mistral-5-ecosystem-open-weight-license` con etiqueta `other`: hay que revisar los terminos exactos antes de uso comercial; no se detallan restricciones en la informacion disponible.
- Dependencia fuerte de AMD RDNA 4 y del runtime Radiance: no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Requiere dos GPUs de 32 GiB: no cabe en una sola tarjeta consumer.
- En Radiance `v2.12.0` hay que mantener `draft-coupling: off` por el bug upstream `#1596`; el bloque de decodificacion acoplada adaptativa solo se debe activar en `v2.12.1+`.
- La torre de vision en BF16 reside en RAM del host, lo que anade latencia de transferencia en prefill multimodal.
- La cuantizacion introduce una degradacion medible: -3,84 pp de Top-1 (`h406`) y -4,44 pp (`h382`) frente a MXFP4.
- El repo ocupa 166,1 GB en total, aunque cada build individual pesa 50-53 GiB; hay que descargar solo el archivo `.rad` necesario.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplos de serving: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Checksums: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq/blob/main/SHA256SUMS
- Recetas de cuantizacion: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-uncensored-ktq/tree/main/recipes
