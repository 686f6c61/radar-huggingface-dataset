# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO es una cuantización GGUF de precisión mixta del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture-of-Experts de 95.192.439.439 parámetros totales que activa aproximadamente 7B parámetros por token. La publica el usuario abliter8-ai y está pensada para ejecutarse en `llama.cpp` estándar (upstream) sobre AMD Vulkan, NVIDIA CUDA y configuraciones con desbordamiento parcial de expertos a RAM del sistema.

El objetivo declarado no es reducir el tamaño del archivo —el repo ocupa 51,8 GB frente a los 53,4 GB del GGUF `Q8_0` original— sino reducir el ancho de banda de memoria leído por token generado: mantiene los 56 tensores de expertos enrutados en el formato nativo `MXFP4` de Mistral y comprime únicamente las capas densas y compartidas (proyecciones de atención, expertos compartidos y lineales auxiliares) con GSQ-RCO, pasando de unos 5,5 GB/token a unos 3,8 GB/token.

La relevancia práctica está en que, en sistemas de memoria unificada (AMD Strix Halo, NVIDIA DGX Spark GB10) y GPUs de consumo con expertos en RAM, la velocidad de decodificación de una sola petición está dominada por el ancho de banda y no por el cómputo. El autor reporta entre un 29% y un 35% más de velocidad de generación con pérdida mínima de calidad (KLD 0,0188-0,0190 y 94,8% de acuerdo top-1 frente al GGUF denso `Q8_0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; 28 capas MoE, 56 tensores de expertos enrutados en `MXFP4` |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO de precisión mixta: perfil `mix-d200` / `A4` con mezcla `Q3_K` / `Q4_0` / `Q5_0` / `Q8_0` en capas densas y compartidas; expertos enrutados en `MXFP4` nativo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (compatible con `llama.cpp` upstream), repo de 51,8 GB (51,66 GB / 48,11 GiB según la model card) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros con aproximadamente 7B activos por token y 28 capas MoE. Los 56 tensores de expertos enrutados se conservan en el formato `MXFP4` nativo de Mistral para que el archivo cargue en `llama.cpp` estándar sin kernels de expertos personalizados. Sobre esa base, la cuantización aplica dos técnicas publicadas por ISTA-DASLab:

- **GSQ (Gumbel-Softmax Quantization)**, arXiv:2604.18556: aprende asignaciones discretas a la rejilla de cuantización por coordenada y escalas por grupo mediante una relajación Gumbel-Softmax, manteniendo formatos escalares simétricos por grupo directamente compatibles con GGUF y `llama.cpp`.
- **RCO (Riemannian Constrained Optimization)**, arXiv:2605.00649: formula la asignación mixta de precisión con presupuesto exacto como optimización sobre una subvariedad riemanniana suave en espacio logit, resolviendo la mezcla óptima de anchos de bit por tensor bajo un presupuesto exacto de bytes por token, en lugar de anchos uniformes o penalizaciones aproximadas.

El repo incluye además un drafter MTP (multi-token prediction) calibrado a profundidad 5 para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, composición ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base, no detalladas en la información disponible.
- Decodificación especulativa mediante drafter MTP de profundidad 5 incluido en el repo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte multilingüe: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente, visión o audio: no disponible.

## Casos de uso

- **Inferencia local en estaciones de memoria unificada (AMD Strix Halo, NVIDIA DGX Spark GB10):** el perfil `mix-d200` reduce el ancho de banda por token de ~5,5 GB a ~3,8 GB, lo que se traduce en un 29-35% más de velocidad de generación en una sola petición con `llama.cpp` estándar. Es el escenario principal para el que se diseñó la cuantización.
- **GPUs de consumo con desbordamiento de expertos a RAM:** en equipos con VRAM insuficiente para los 95B completos, los expertos enrutados en `MXFP4` pueden residir en RAM del sistema mientras las capas densas comprimidas permanecen en GPU, reduciendo el tráfico por paso de decodificación.
- **Servidores de 64 GB de memoria unificada:** el ahorro de 1,72 GB frente al GGUF `Q8_0` deja más margen para la caché KV y para el sistema operativo, permitiendo contextos más largos en dispositivos con 64 GB.
- **Despliegue con decodificación especulativa:** el drafter MTP de profundidad 5 incluido permite acelerar la generación en `llama.cpp`; los repos complementarios `-cruc` y `-faf` reportan hasta 100,1 tok/s en Strix Halo.
- **Integración en pipelines existentes de `llama.cpp`:** al mantener los expertos en `MXFP4` nativo y las capas densas en formatos GGUF estándar (`Q3_K`/`Q4_0`/`Q5_0`/`Q8_0`), el archivo se carga sin parches ni kernels personalizados, lo que simplifica su adopción en infraestructura ya desplegada.
- **Evaluación de técnicas de cuantización de precisión mixta:** el repo sirve como referencia reproducible de GSQ-RCO con métricas publicadas (KLD 0,0188-0,0190, 94,8% de acuerdo top-1), útil para investigadores que comparen métodos de asignación de bits bajo presupuesto exacto.

## Benchmarks y rendimiento

Datos publicados en la model card (KLD y velocidad; no se reportan benchmarks de tareas como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| KLD del perfil `mix-d200` / `A4` frente al GGUF denso `Q8_0` | 0,0188-0,0190 |
| Acuerdo top-1 de tokens frente al GGUF denso `Q8_0` | 94,8% |
| Ancho de banda por token (antes / después) | ~5,5 GB / ~3,8 GB |
| Mejora de velocidad de generación (una petición, `llama.cpp` upstream) | +29% a +35% |
| Tamano del archivo (GGUF `Q8_0` original / GSQ-RCO) | 53,4 GB / 51,66 GB (48,11 GiB) |
| Velocidad en Strix Halo con overlays `-cruc` y drafter Depth-5 | hasta 100,1 tok/s |

Aviso de la model card sobre NVIDIA Blackwell (RTX 50-series y DGX Spark GB10): el valor por defecto de `llama.cpp` CUDA usa activaciones MXFP4 de 4 bits para expertos MoE `MXFP4`, lo que no mejora la velocidad y degrada la calidad aproximadamente 2,5 veces. La tabla parcial publicada muestra, para el GGUF denso `Q8_0` original, KLD de 0,0014 con `GGML_CUDA_MMQ_PREC=q8` frente a 0,0304 con el valor por defecto del motor, con velocidades de 35,6 y 35,8 tok/s respectivamente. La fila correspondiente al archivo GSQ-RCO `mix-d200` aparece truncada en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia:** el repo ocupa 51,66 GB (48,11 GiB); se necesita al menos esa cantidad de memoria combinada (VRAM + RAM) más espacio para la caché KV. En dispositivos de 64 GB de memoria unificada queda margen para KV y sistema operativo.
- **GPUs recomendadas:** no se especifican modelos concretos; la model card menciona AMD Vulkan, NVIDIA CUDA, AMD Strix Halo (memoria unificada), NVIDIA DGX Spark GB10 y GPUs de consumo con desbordamiento de expertos a RAM.
- **Cabe en GPU de consumo:** sí, con desbordamiento parcial de expertos a RAM del sistema; no cabe completo en GPUs de consumo de 24 GB.
- **Opciones de despliegue:** `llama.cpp` upstream (stock), con backend Vulkan o CUDA; variantes `-cruc` (overlays Strix Halo y drafters Depth-5) y `-faf` (pesos empaquetados con drafter fusionado); forks `crucible-strix-halo` (rama `abliter8/gsq-rco-v049`) y `fastasfuck` (PR #111).
- **Latencia y throughput:** +29% a +35% de velocidad de generación en una petición frente al GGUF `Q8_0` con `llama.cpp` estándar; hasta 100,1 tok/s en Strix Halo con los repos complementarios; 35,6-35,8 tok/s en DGX Spark GB10 / RTX 50-series para el GGUF denso `Q8_0` de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO (este) | 95B totales, ~7B activos | no disponible | KLD 0,0188-0,0190; 94,8% top-1; +29-35% velocidad | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, `llama.cpp` |
| GGUF denso `Q8_0` del mismo base (referencia) | 95B totales, ~7B activos | no disponible | KLD 0,0014 con `q8` en Blackwell; 53,4 GB; ~5,5 GB/token | misma licencia | GGUF en Hugging Face |
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc | 95B totales, ~7B activos | no disponible | hasta 100,1 tok/s en Strix Halo | misma licencia | GGUF + overlays, `llama.cpp` |
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf | 95B totales, ~7B activos | no disponible | pesos empaquetados con drafter Depth-5 fusionado | misma licencia | GGUF, `llama.cpp` |

No se dispone de datos de benchmarks de tareas ni de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- **Calidad frente al `Q8_0` denso:** la cuantización introduce una pérdida medible; el perfil `mix-d200` se sitúa en KLD 0,0188-0,0190 frente a 0,0014 del `Q8_0` denso con `GGML_CUDA_MMQ_PREC=q8` en Blackwell. No es un reemplazo sin pérdida.
- **Configuración crítica en Blackwell:** en RTX 50-series y DGX Spark GB10, el valor por defecto de `llama.cpp` CUDA (activaciones MXFP4 de 4 bits para expertos MoE) degrada la calidad aproximadamente 2,5 veces sin ganar velocidad; es necesario ajustar `GGML_CUDA_MMQ_PREC=q8`.
- **Licencia:** `mistral-5-ecosystem-open-weight-license`, etiquetada como `other` en el Hub. No es una licencia open source estándar; deben revisarse las condiciones de uso comercial antes de desplegar en producción.
- **Idiomas:** no disponibles en los metadatos; no se puede asumir cobertura multilingüe.
- **Contexto:** longitud de contexto no disponible en la información proporcionada.
- **Sesgos y alucinación:** no hay información publicada sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base ni de esta cuantización.
- **Madurez del repo:** 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-19; es un artefacto reciente sin validación comunitaria.
- **Dependencia de forks:** las velocidades más altas (hasta 100,1 tok/s) requieren los repos `-cruc` o `-faf` y forks específicos, no `llama.cpp` upstream sin cambios.

## Enlaces

- Repo Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion GSQ-RCO: https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco
- Repo complementario `-cruc`: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Repo complementario `-faf`: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Hub GitHub con scripts y recetas: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Fork `crucible-strix-halo` (rama `abliter8/gsq-rco-v049`): https://github.com/abliter8-ai/crucible-strix-halo/tree/abliter8/gsq-rco-v049
- PR de `fastasfuck`: https://github.com/Cheblan/fastasfuck/pull/111
- Archivo del fork `fastasfuck`: https://github.com/abliter8-ai/fastasfuck/tree/perf/mistral5-batched-decode
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
