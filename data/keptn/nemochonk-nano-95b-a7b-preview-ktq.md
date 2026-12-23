# keptn/nemochonk-nano-95B-a7b-preview-ktq

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo multimodal de tipo imagen-texto desarrollado por Mistral AI, con arquitectura Mixture-of-Experts (MoE) de 95B parametros totales y 7B activos. Esta ficha cubre la build cuantizada publicada por el usuario keptn bajo el identificador `keptn/nemochonk-nano-95b-a7b-preview-ktq`, orientada al runtime Radiance sobre GPU AMD RDNA 4 (`gfx1201`).

La aportacion principal de esta publicacion es la cuantizacion hibrida KTQ-v1 (Knapsack Trellis Quant), que combina un tronco denso en IQ8R rotado con expertos MoE en MXFP4 nativo y una cabeza de borrador MTP de 2 bits para decodificacion especulativa. El objetivo es ejecutar el modelo completo en VRAM (100% All-VRAM) sobre dos tarjetas de 32 GiB (R9700 en TP2), manteniendo contextos de hasta 1M de tokens con cache KV en FP8.

Es relevante ahora porque demuestra que modelos MoE de ~95B con torre de vision pueden servirse integramente en hardware consumer/prosumer AMD de gama alta, con perdidas de calidad medidas y acotadas frente al baseline sin cuantizar (delta KLD de +0.00211 en wikitext-2 para la variante h406).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con torre de vision Pixtral (pipeline image-text-to-text) |
| Parametros totales | 95B (segun denominacion del modelo) |
| Parametros activos | 7B (segun denominacion del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens en la build h382; 524.288 tokens en la build h406 |
| Tipos de cuantizacion | KTQ-v1 hibrida: IQ8R rotado (g128) en tronco denso y lineales MTP; MXFP4 nativo en 24 de 29 capas MoE (h406); cabeza MTP de 2 bits; cache KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | Formato `.rad` nativo de Radiance (builds h406 y h382); tamano del repo 386,6 GB |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un transformer MoE multimodal con 95B parametros totales y 7B activos, que integra una torre de vision Pixtral para entrada de imagenes junto con texto. La build KTQ-v1 mantiene el tronco denso y los lineales MTP en IQ8R rotado con grupo de cuantizacion g128, conserva los expertos enrutados en MXFP4 nativo OCP en 24 de las 29 capas MoE (en la variante h406) y anade una cabeza de borrador MTP de 2 bits con 98.304 tokens de vocabulario y rerank exacto en int8.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la receta de cuantizacion KTQ-v1 (Knapsack Trellis Quant), que asigna presupuesto de bits de forma no uniforme entre componentes del modelo para maximizar la calidad bajo una restriccion estricta de VRAM, junto con la decodificacion especulativa mediante la cabeza MTP incluida.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto), con pipeline `image-text-to-text`.
- Soporte de modo de razonamiento configurable (`reasoning-effort: high` en los YAML de ejemplo).
- Decodificacion especulativa con cabeza MTP de 2 bits y rerank int8 exacto (`num-speculative-tokens: 3`).
- Procesamiento de imagenes mediante torre de vision Pixtral completa en BF16, alojada en RAM del host.
- Contexto largo: hasta 524.288 tokens (h406) o 1.048.576 tokens (h382) con cache KV en FP8.
- Servicio por lotes con `max-num-seqs: 8` y `max-num-batched-tokens: 4096`.
- Soporte de tensor paralelismo (TP2) con comunicacion P2P o mediante mailbox en host si no hay P2P por PCIe.
- Soporte de checkpointing de estado (`checkpoint-slots: 32`, `checkpoint-dtype: bf16`) y prefilling con spans.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: la build h382 permite 1M de tokens de contexto en VRAM, adecuada para procesar informes extensos con figuras y tablas en una sola pasada sin truncar.
- Revision de codigo asistida por capturas: el pipeline image-text-to-text permite pasar diagramas de arquitectura o errores en pantalla y obtener explicaciones tecnicas junto con el contexto del repositorio.
- Atencion al cliente multimodal: conversaciones multi-turno con adjuntos de imagen (capturas, recibos) aprovechando el contexto de 512K-1M tokens y el modo de razonamiento alto.
- Extraccion estructurada de informacion de formularios y facturas escaneadas: la torre Pixtral en BF16 preserva calidad de vision mientras los expertos cuantizados reducen el coste de inferencia.
- Despliegue on-premise en hardware AMD RDNA 4: organizaciones con estaciones R9700 (2x 32 GiB) pueden servir el modelo integramente en VRAM con Radiance, sin depender de GPUs NVIDIA.
- Evaluacion comparativa de cuantizaciones: las dos builds (h406 y h382) con deltas KLD y PPL publicados permiten medir el compromiso calidad-contexto en pipelines de investigacion sobre cuantizacion MoE.
- Generacion de codigo y matematicas con razonamiento extendido: el ajuste `reasoning-effort: high` y la decodificacion especulativa aceleran respuestas de cadena de pensamiento (etiquetas think) en tareas complejas.

## Benchmarks y rendimiento

| Metrica | h406 (53,07 GiB) | h382 (50,70 GiB) | Baseline iq8r-rtn (55,16 GiB) |
|---|---|---|---|
| Capacidad KV FP8 | 860.224 tokens (1,6x 512K) | 1.056.544 tokens (1,01x 1M) | no disponible |
| wikitext-2 Top-1 | 96,20% | 95,60% | 96,73% |
| Delta KLD vs iq8r-rtn | +0,00211 | +0,00505 | referencia |
| Delta Top-1 vs iq8r-rtn | -0,53 pp | -1,13 pp | referencia |
| wikitext-2 PPL | 7,7353 | 7,7515 | 7,7225 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: 53,07 GiB (build h406) o 50,70 GiB (build h382), en configuracion 100% All-VRAM con cache KV FP8.
- GPU objetivo: 2x AMD Radeon R9700 de 32 GiB (RDNA 4, `gfx1201`) en TP2, con `max-num-batched-tokens: 4096` y `max-num-seqs: 8`.
- No cabe en una unica GPU consumer; requiere dos tarjetas de 32 GiB o superiores.
- La torre de vision en BF16, los embeddings y la cabeza de borrador se pueden alojar en RAM del host (`vision-tower-placement: ram`, `embedding-placement: ram`).
- Opciones de despliegue: runtime Radiance `v2.12.0` o superior con el plugin `keptn42/radiance-ktq` (minimo `ktq-2.12.0-r0.7.5`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Si el sistema no dispone de P2P por PCIe, se configura `p2p: off` y se seleccionan automaticamente los twins de all-reduce por mailbox en host.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| keptn/nemochonk-nano-95B-a7b-preview-ktq (h406) | 95B totales / 7B activos | 524.288 tokens | `.rad`, mistral-5-ecosystem-open-weight-license | 53,07 GiB, Top-1 96,20% en wikitext-2 |
| keptn/nemochonk-nano-95B-a7b-preview-ktq (h382) | 95B totales / 7B activos | 1.048.576 tokens | `.rad`, mistral-5-ecosystem-open-weight-license | 50,70 GiB, Top-1 95,60% en wikitext-2 |
| StillDeadcode/mistral-5-nano-iq8r-rtn (baseline) | 95B totales / 7B activos | no disponible | `.rad`, no disponible | 55,16 GiB, MXFP4 nativo sin tocar, Top-1 96,73% en wikitext-2 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | pesos originales, mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: -0,53 pp de Top-1 en h406 y -1,13 pp en h382 frente al baseline sin cuantizar.
- La build h406 no alcanza 1M de contexto real (se queda en 860.224 tokens KV FP8); solo h382 soporta 1M completo.
- Dependencia estricta de un runtime especifico (Radiance v2.12.0+) y un plugin externo (`keptn42/radiance-ktq`), lo que limita la portabilidad a otros ecosistemas de inferencia.
- Salvaguarda conocida en Radiance v2.12.0 (upstream #1596): mantener `draft-coupling: off` con modelos de shortlist `--draft-vocab` hasta que llegue la correccion en v2.12.1+.
- Requiere hardware AMD RDNA 4 (`gfx1201`) para el rendimiento previsto; no se documenta funcionamiento en otras arquitecturas.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar sus terminos antes de uso comercial; no es una licencia permisiva estandar.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- El tamano del repositorio (386,6 GB) implica requisitos de almacenamiento considerables y tiempos de descarga elevados.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemochonk-nano-95B-a7b-preview-ktq
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin Radiance KTQ (releases): https://codeberg.org/keptn42/radiance-ktq/releases
- Ejemplos de serving Radiance KTQ: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Baseline de referencia: `StillDeadcode/mistral-5-nano-iq8r-rtn.rad` (referenciado en la model card, sin URL directa en la informacion disponible)
