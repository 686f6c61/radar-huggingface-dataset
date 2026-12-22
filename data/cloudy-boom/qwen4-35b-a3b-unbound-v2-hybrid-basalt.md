# Cloudy-Boom/Qwen4-35B-A3B-Unbound-v2-Hybrid-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-v2-Hybrid-Basalt es un empaquetado experimental de precisión mixta del modelo Qwen4-35B-A3B en su variante sin censura "Unbound v2.0" (nokeepai), creado por el usuario Cloudy-Boom para el motor de inferencia Basalt sobre GPUs Blackwell (sm_120). El objetivo del pack es explorar si mantener únicamente las capas MoE más sensibles en MXFP8 nativo y dejar las capas intermedias en NVFP4 permite conservar la calidad de 8 bits con mejor velocidad y huella de memoria que un MXFP8 completo.

El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos por token, con torre de visión y capacidades image-text-to-text. Este pack concreto pesa 40,46 GiB en disco y distribuye las 40 capas de expertos enrutados en tres tramos: L00–L15 en MXFP8, L16–L31 en NVFP4 calibrado y L32–L39 en MXFP8, más tensores compartidos en dense_i8, head_i8, hc_fp8 y una tabla n-gram PLE en IQ4_NL de 10,7 GiB.

Su relevancia radica en que documenta empíricamente qué capas del MoE son críticas para la cuantización: proteger las capas tempranas y finales en 8 bits mejora los resultados frente a un esquema back-loaded equivalente en tamaño. El pack está pensado para hardware Blackwell y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de visión y capas GDN |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 3 × 128K en la configuración de referencia (basalt:v0.10.0, --kv int8) |
| Tipos de cuantizacion | MXFP8 (E4M3 + UE8M0, bloques de 32), NVFP4 (E2M1 + UE4M3, bloques de 16), dense_i8, head_i8, hc_fp8, IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt), 40,46 GiB en disco; librería basalt |
| Pipeline | image-text-to-text |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (v2.0), Qwen/Qwen4-35B-A3B |
| Tamano del repo | 43,4 GB |
| Memoria cargada | 57,5 GiB con --ple-io ram; ~46,8 GiB con --ple-io direct |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, 35B parámetros totales y 3B activos, complementado con una torre de visión para entrada image-text-to-text. Incluye capas GDN (atención lineal de tipo gated delta), expertos compartidos y un mecanismo PLE (per-layer n-gram table) que en este pack se cuantiza a IQ4_NL y ocupa 10,7 GiB. El pack incorpora también drafters DFlash 2 y MTP para decodificación especulativa.

El pack no reentrena el modelo: es una cuantización derivada del checkpoint BF16 de Unbound v2.0 (a su vez derivado de Qwen4-35B-A3B). La innovación técnica es el reparto de precisión por capas: L00–L15 y L32–L39 en MXFP8 nativo y L16–L31 en NVFP4 calibrado, manteniendo el 100% de las capas en rutas nativas FP4/FP8 de tensor cores Blackwell. Los tensores no experto (atención, GDN, experto compartido, head, hc) se cuantizan a 8 bits. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con modo de pensamiento (etiquetas think) documentado en el modelo base.
- Generación de código y resolución de problemas matemáticos: el pack reporta resultados en AIME 24–26, BigCodeBench-Hard y GPQA Diamond.
- Entrada image-text-to-text mediante torre de visión (pipeline_tag image-text-to-text).
- Soporte multilingüe: el pack evalúa Multilingual-32 con 32/32 (100%, 0 leaks).
- Tool calling y function calling: evaluado con BFCL Live (40 problemas, 67,5% en las tres variantes).
- Decodificación especulativa mediante drafters DFlash 2 y MTP (--spec 10 --suffix-draft 3).
- Variante "uncensored": según la model card, responde directamente a prompts sensibles sin rechazos de seguridad por capas.
- Contexto largo: configuración de referencia con 3 × 128K y KV en int8.

## Casos de uso

- Inferencia local en DGX Spark o GPU Blackwell sm_120: el pack está diseñado para basalt:v0.10.0 y aprovecha rutas nativas FP4/FP8; con --ple-io direct ocupa ~46,8 GiB, encajando en los 121 GiB de RAM unificada de GB10.
- Razonamiento matemático y científico en producción: el pack obtiene 74,4% en AIME 24–26 (67/90) y 86,9% en GPQA-198 (172/198), adecuado para pipelines de resolución de problemas con verificación posterior.
- Generación de código asistida: soporta tool calling y se evalúa en BigCodeBench-Hard (14,2%, 21/148) y BFCL Live (67,5%, 27/40), útil como backend de agentes de código con llamadas a herramientas.
- Atención al cliente multilingüe: el modelo puntúa 32/32 en Multilingual-32 y soporta contexto de 3 × 128K, lo que permite conversaciones multi-turno con historial extenso.
- Análisis de documentos con imágenes: al ser image-text-to-text con torre de visión, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Servicio de inferencia de alto rendimiento en una sola GPU: con 84,6 t/s en decodificación c=1 y 5.721 t/s de prefill a 76K, es viable para cargas interactivas en un único nodo.
- Evaluación comparativa de cuantizaciones: el pack sirve como referencia reproducible (basalt a temp=0.0 es determinista bit a bit) para estudiar el impacto de MXFP8 frente a NVFP4 en modelos MoE.

## Benchmarks y rendimiento

Resultados del pack frente a las variantes NVFP4 y MXFP8 completas del mismo modelo base (basalt:v0.10.0, temp=0.0, c=3, --kv int8, --ple-io ram, --spec 10 --suffix-draft 3, DGX Spark GB10):

| Pack (Unbound v2.0) | RAM cargada | c=1 | Prefill 76K | Suite c=3 (agg/dec) | AIME 24–26 (90) | GPQA 198 | BCB 148 | BFCL 40 | Total (476) |
|---|---|---|---|---|---|---|---|---|---|
| NVFP4 (IQ4_NL PLE) | 42,9 GiB | 109,0 t/s | 7.310 t/s | 293,7 / 107,1 t/s | 77,8% (70) | 83,3% (165) | 15,5% (23) | 67,5% (27) | 285/476 (59,9%) |
| B2-Early (este pack) | 57,5 GiB | 84,6 t/s | 5.721 t/s | 217,7 / 79,0 t/s | 74,4% (67) | 86,9% (172) | 14,2% (21) | 67,5% (27) | 287/476 (60,3%) |
| MXFP8 completo (Q8_0 PLE) | 72,6 GiB | 69,0 t/s | 5.800 t/s | 189,6 / 68,9 t/s | 81,1% (73) | 84,8% (168) | 16,2% (24) | 67,5% (27) | 292/476 (61,3%) |

Comparación de layouts equivalentes en tamaño (40,5 GiB) con 24/40 capas en MXFP8:

| Variante | Capas MXFP8 | Capas NVFP4 | AIME24 | GPQA50 | BCB40 | Prefill 76K |
|---|---|---|---|---|---|---|
| Back-Loaded (B2) | L16–L39 (24) | L00–L15 (16) | 86,7% | 84,0% | 17,5% | 4.051 t/s |
| Sandwiched (B2-Early, este pack) | L00–15, L32–39 (24) | L16–L31 (16) | 90,0% | 90,0% | 20,0% | 5.721 t/s |

Pruebas de McNemar sobre 436 problemas de razonamiento y código: B2-Early vs NVFP4 +27/-25 (neto +2, p=0,89); MXFP8 completo vs NVFP4 +29/-22 (neto +7, p=0,40). Los tres packs obtienen 100,0% (32/32) en Multilingual-32.

## Requisitos de hardware

- VRAM/RAM: 57,5 GiB cargados con --ple-io ram; ~46,8 GiB con --ple-io direct. El archivo en disco ocupa 40,46 GiB (repo 43,4 GB).
- GPU recomendada: NVIDIA Blackwell sm_120, probado en NVIDIA DGX Spark (GB10, 121 GiB de RAM unificada). Requiere rutas nativas FP4/FP8 de tensor cores Blackwell.
- GPU consumer: no disponible; el pack está orientado a sm_120 y no se documenta compatibilidad con RTX 4090 u otras arquitecturas.
- Despliegue: motor Basalt (basalt:v0.10.0) con flags --kv int8, --ple-io ram o direct, --spec 10 --suffix-draft 3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 84,6 t/s en decodificación c=1; 5.721 t/s de prefill a 76K; 217,7 t/s agregado y 79,0 t/s de decodificación en suite c=3. Frente a MXFP8 completo, +15% en decodificación y 15 GiB menos de RAM; frente a NVFP4, -26% en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (total 476) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v2.0 NVFP4 | 35B totales / 3B activos | 3 × 128K (config. referencia) | 285/476 (59,9%) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound v2.0 MXFP8 completo | 35B totales / 3B activos | 3 × 128K (config. referencia) | 292/476 (61,3%) | Apache 2.0 | Hugging Face |
| Este pack (B2-Early híbrido) | 35B totales / 3B activos | 3 × 128K (config. referencia) | 287/476 (60,3%) | Apache 2.0 | Hugging Face |

Las tres variantes comparten modelo base y licencia; difieren en precisión por capas, RAM cargada (42,9 / 57,5 / 72,6 GiB) y velocidad de decodificación (109,0 / 84,6 / 69,0 t/s). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es un pack experimental: la model card lo describe como exploración de precisión mixta, no como versión estable para producción.
- Dependencia de hardware: requiere GPU Blackwell sm_120 y el motor Basalt; no hay soporte documentado para otras arquitecturas ni runtimes.
- Variante sin censura: el modelo base Unbound v2.0 responde directamente a prompts sensibles, lo que implica riesgos de contenido inapropiado y necesidad de filtros externos en producción.
- Riesgo de alucinación: no se han publicado tasas de alucinación; los benchmarks de razonamiento (AIME 24–26 al 74,4%) muestran margen de error considerable.
- Rendimiento en código limitado: BigCodeBench-Hard al 14,2% (21/148) es bajo para tareas de código complejas.
- Idiomas: la lista de idiomas no está disponible; solo se documenta la evaluación Multilingual-32.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el pack derivado deben cumplir las condiciones de atribución.
- Sin datos de entrenamiento ni de sesgos del modelo base en la información disponible.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-22) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Cloudy-Boom/Qwen4-35B-A3B-Unbound-v2-Hybrid-Basalt
- Modelo base Unbound v2.0: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
