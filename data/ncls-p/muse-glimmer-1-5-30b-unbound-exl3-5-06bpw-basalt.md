# ncls-p/Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt es una cuantización EXL3 de 5,06 bits por peso (codebook `mul1`) del modelo Muse-Glimmer-1.5-30B-Unbound de nokeep, derivado a su vez de meta-models/Muse-Glimmer-1.5-30B (Apache-2.0). El trabajo lo publica el usuario ncls-p y empaqueta los pesos en un único archivo `.basalt` de 19,624 GiB para el runtime jesdga95/basalt, con soporte nativo de EXL3 denso.

El modelo base es un transformer denso de 30B parámetros y 52 capas con capacidades de visión (pipeline image-text-to-text) y una variante sin censura ("Unbound") que elimina las capas de rechazo del modelo original. La cuantización reduce el peso en GPU a 17,98 GiB, incluyendo un drafter DFlash-2 de 5 capas y el encoder de visión ViT-G/14, lo que permite ejecutarlo en una única GPU de 24 o 32 GB con contexto de hasta 1M tokens y 16 slots concurrentes.

Su relevancia radica en que combina cuantización de alta fidelidad (SQNR de 37,92 dB en la capa 50 y 38,80 dB en la 51), decodificación especulativa integrada y un parche de optimización lossless que aumenta la velocidad de decodificación un 54 % sin diferencias de bits. Está orientado a despliegues locales de alta concurrencia en GPUs Blackwell (RTX 5090, sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con encoder de visión ViT-G/14 y drafter DFlash-2 de 5 capas |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (1.490.063 posiciones KV en VRAM con KV int8) |
| Tipos de cuantizacion | EXL3 5,06 bpw (`mul1`), 6 bpw en `self_attn.o_proj` y 5 bpw en el resto de proyecciones |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (EXL3 nativo, 416 tensores en sección `stq` de 14,824 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas y 30B parámetros. La cuantización se realizó directamente desde los pesos BF16 completos de Muse-Glimmer-1.5-30B-Unbound usando ExLlamaV3 1.7.5 sobre sm_120, con 512K tokens de calibración (250 × 2048), `--out_scales auto` y Hessian LDLQ escalado. Se aplicó 6 bpw (`k2=12`) a las 52 proyecciones `self_attn.o_proj` (las de mayor sensibilidad KL) y 5 bpw (`k2=10`) al resto de las 364 proyecciones, con MLP fusionado uniforme 5/5/5 y atención uniforme 5/5/5/5 para maximizar el throughput de decodificación en SM120. Se transplantaron 209 normas BF16 exactas del checkpoint Unbound.

El paquete `.basalt` incluye además un drafter DFlash-2 de 5 capas (1,74 GiB en GPU, `spec=16`, 95 % de aceptación en ediciones estructuradas de código), el encoder de visión ViT-G/14 (1,62 GiB en RAM paginada con `--vision dynamic`), el tokenizer exacto y los canales nativos de razonamiento y herramientas de `muse_glimmer`. Se incluye un parche opcional de Basalt que fusiona las 4 proyecciones de entrada de atención EXL3 (`q/agate/k/v`) en un solo lanzamiento y amplía el staging SMEM a `kSubs=2, kTiles=4`, con kernels EXL3 de 16 filas y banda única (8 bloques/SM, 0 spills), logrando un +54 % de velocidad de decodificación con 0 bits de diferencia en T=1..64.

## Capacidades

- Generación de texto y razonamiento con canales nativos de razonamiento (`muse_glimmer`) y etiquetas think.
- Capacidades de visión e imagen-texto (pipeline image-text-to-text) mediante el encoder ViT-G/14 integrado, con staging dinámico en RAM.
- Soporte de tool calling / function calling con streaming OpenAI-compatible (`tool_calls` verificado).
- Decodificación especulativa mediante el drafter DFlash-2 embebido (`spec=16`).
- Capacidades multilingües (etiqueta `multilingual`), con inglés como idioma principal.
- Comportamiento sin censura ("uncensored"/"unbound"): sigue instrucciones que el modelo original rechaza, sin capa de seguridad añadida.
- Contexto largo de hasta 1M tokens con KV en int8 residente en VRAM.

## Casos de uso

- Asistente de código local: el modelo puede ejecutar ediciones estructuradas de código a 645 tok/s con prompt lookup y DFlash-2, y 215,8 tok/s en generación de código Rust desde cero, adecuado para entornos de desarrollo en una sola GPU de 32 GB.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 1M tokens y 16 slots concurrentes, permitiendo mantener historiales largos y múltiples sesiones simultáneas sin recargar el modelo.
- Análisis de documentos extensos (needle-in-a-haystack): con 100 % de acierto en pruebas a 49K y 148K tokens y sin degradación de decodificación a 148K, es adecuado para búsqueda y extracción sobre documentos largos.
- Procesamiento de imágenes y OCR: el encoder ViT-G/14 integrado permite tareas de visión como OCR con coincidencia exacta verificada, útil para digitalización y extracción de datos de documentos.
- Agentes con tool calling: el soporte nativo de `tool_calls` con streaming OpenAI-compatible permite integrarlo en pipelines de agentes multi-paso y automatización de flujos.
- Despliegue de alto rendimiento en producción: con 4 slots concurrentes a 12K de contexto alcanza 83 tok/s agregados y 56 tok/s por slot, adecuado para servicios con múltiples usuarios en hardware Blackwell.
- Investigación en modelos sin censura: para estudios sobre comportamiento de modelos sin capas de seguridad, con la advertencia de que requiere moderación propia antes de exponerlo a usuarios finales.

## Benchmarks y rendimiento

Resultados en RTX 5090 32 GB a 400 W con `basalt-bench` (`--kv int8 --max-context 131072 --vision`):

| Métrica | Basalt stock PR #4033 | Con parche speedup | Ganancia |
|---|---:|---:|---:|
| Decode `--spec 0` (tg conv) | 48,6 tok/s | 76,0 tok/s | +56,4 % |
| Decode `--spec 16` Conv (tg conv) | 124,0 tok/s (acc 17,3 %) | 191,3 tok/s (acc 19,3 %) | +54,3 % |
| Decode `--spec 16` Struct (tg struct) | 521,0 tok/s (acc 95,0 %) | 731,5–745,6 tok/s (acc 95,3 %) | +40–43 % |
| Decode `--spec 16` Prose (tg prose) | 97,0 tok/s (acc 11,9 %) | 137,2–146,5 tok/s (acc 12,0–12,8 %) | +41–51 % |
| Prefill 16K (pp16384) | 5.238 tok/s | 5.167–5.238 tok/s | — |
| Prefill 64K (pp65536) | 4.620 tok/s | 4.605–4.621 tok/s | — |

Resultados en serving en vivo (`basalt serve`, 1M de contexto, 16 slots, `--kv int8 --spec 16 --vision dynamic`):

| Escenario | Resultado |
|---|---|
| VRAM en GPU | 21,85 GiB / 32 GiB (17,98 GiB pesos + drafter, 9,81 GiB pool KV int8 = 1.490.063 posiciones) |
| Coding solo (Rust, t=0) | 215,8 tok/s generación (184,0 tok/s wall, TTFT 0,41 s) |
| Code-Edit 3K | 645,2 tok/s generación (500,8 tok/s wall, TTFT 0,72 s) |
| Needle 49K | 4.828 tok/s prefill, 136,5 tok/s decode, 100 % acierto |
| Needle 148K | 3.749 tok/s prefill, 138,9 tok/s decode, 100 % acierto |
| 4 slots concurrentes @ 12K | 83,0 tok/s agregados (56,0 tok/s por slot) |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 17,98 GiB de pesos + drafter en GPU; 21,85 GiB totales cargados con KV int8 y contexto de 1M (1.490.063 posiciones).
- GPU recomendadas: RTX 5090 32 GB (sm_120, verificada con resultados de benchmarks); cabe en GPUs de 24 GB o 32 GB según la documentación del autor.
- Cabe en GPU de consumo: sí, en una sola RTX 5090 de 32 GB o GPU de 24 GB.
- Opciones de despliegue: runtime Basalt (jesdga95/basalt, PR #4033 o superior) con `basalt serve`; el archivo `.basalt` es específico de este runtime.
- Latencia y throughput: TTFT de 0,41 s en coding solo; 76,0 tok/s en decodificación sin especulación y hasta 745,6 tok/s en decodificación estructurada con DFlash-2 y el parche de speedup.
- El encoder de visión ViT-G/14 (1,62 GiB) se puede mantener en RAM paginada con `--vision dynamic` para liberar VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt | 30B | 1M | `.basalt` (EXL3) | Apache-2.0 | Cuantización 5,06 bpw con visión y DFlash-2 |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 30B | no disponible | BF16 | Apache-2.0 (según base) | Modelo base sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | no disponible | Apache-2.0 | Modelo original con capas de seguridad |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: hereda el comportamiento "Unbound" y sigue instrucciones que el modelo original rechaza, sin capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de benchmarks de calidad estándar.
- Contexto e idioma: aunque soporta hasta 1M tokens, el idioma principal es inglés; el soporte multilingüe está etiquetado pero sin datos de rendimiento por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de un modelo sin censura cuyas implicaciones de uso responsable deben evaluarse.
- Dependencia de runtime: el formato `.basalt` y el parche de speedup son específicos de Basalt y de GPUs Blackwell (sm_120); no es portable a otros runtimes como llama.cpp o vLLM sin conversión.
- El parche de speedup es opcional y debe aplicarse manualmente; sin él, el rendimiento cae entre un 40 % y un 56 % según el escenario.

## Enlaces

- Hugging Face: https://huggingface.co/ncls-p/Muse-Glimmer-1.5-30B-Unbound-EXL3-5.06bpw-Basalt
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Basalt: https://github.com/jesdga95/basalt
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor del modelo base: https://nokeep.ai
