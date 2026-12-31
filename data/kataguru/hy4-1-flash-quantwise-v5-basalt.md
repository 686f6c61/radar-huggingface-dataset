# kataguru/Hy4.1-Flash-QuantWise-v5-Basalt

## Resumen

Hy4.1-Flash-QuantWise-v5-Basalt es una cuantizacion comunitaria del modelo base tencent/Hy4.1-flash, publicada por el usuario kataguru bajo el formato propietario `.basalt` y la libreria `basalt`. Se trata de un empaquetado cuantizado disenado para maximizar la calidad de los tensores del backbone (`Q8_0 v2`, tambien llamada Locked Crest Q8_0 v2) manteniendo intactos los expertos enrutados en `NVFP4`, con un tamano de repositorio de 158,8 GB (~148,0 GiB en disco).

El modelo conserva la arquitectura LatentMoE del original: 41 capas LatentMoE con 512 expertos por capa, un modulo Engram de 63,5B parametros y un encoder de vision nativo, con una ventana de contexto de hasta 1M tokens. La propuesta principal de esta version es lograr un despliegue de archivo unico en hardware Blackwell, con streaming del Engram desde NVMe (`--ple-io direct`) y una reduccion del 20,22% en el error cuadratico medio ponderado por Hessiana respecto a una cuantizacion `Q8_0` estandar, sin coste adicional de tamano ni penalizacion de velocidad.

Es relevante para desarrolladores que trabajen con equipos grandes en modelos MoE (48 GB de VRAM o mas con RAM de sistema como apoyo) y necesiten inferencia de contexto largo con vision, especialmente en entornos de habla finesa e inglesa, donde el autor reporta resultados medidos de flexion finesa y prosa literaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE (41 capas LatentMoE x 512 expertos) + modulo Engram de 63,5B + encoder de vision nativo |
| Parametros totales | no disponible (el modelo base tencent/Hy4.1-flash; el modulo Engram suma 63,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (segun configuracion de KV cache; practico 131k-262k en 48 GB VRAM, 512k-1M en 64 GB) |
| Tipos de cuantizacion | `Q8_0 v2` (backbone: atencion y expertos compartidos) + `NVFP4` (expertos enrutados) |
| Idiomas soportados | fines e ingles como principales; resto no disponible |
| Licencia | tencent-hy-license (licencia propietaria de Tencent, no es open source estandar) |
| Formato de pesos | `.basalt` (contenedor propio de la libreria basalt); existen GGUFs en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

La arquitectura base es LatentMoE: 41 capas con 512 expertos enrutados por capa, complementadas por un modulo Engram de 63,5B parametros que actua como memoria asociativa externa y se transfiere desde SSD en modo streaming (`--ple-io direct`), sin ocupar VRAM ni RAM. El backbone (atencion y expertos compartidos) se cuantiza en `Q8_0 v2`, una optimizacion de la escala por bloque de 32 pesos que se ajusta directamente contra la importancia de activaciones (`imatrix`) en lugar de aplicar redondeo al maximo de magnitud.

Los expertos enrutados se mantienen en `NVFP4` sin rotacion para preservar la alineacion de base exacta; las capas `attn_gate.weight` usan la excepcion K1 de la especificacion QW5-STD-v1.0 (sin rotacion `V <-> O`). La cuantizacion se realizo directamente desde los safetensors `BF16` oficiales de tencent/Hy4.1-flash en CPU Zen4 (284,7 s), con verificacion fail-closed de coseno y MSE por tensor. No se dispone de informacion sobre dataset de entrenamiento, tokens utilizados, ni si hubo RLHF o DPO; esta ficha describe una cuantizacion del modelo original, no un modelo entrenado desde cero.

## Capacidades

- Generacion de texto y prosa literaria nativa en fines e ingles (el autor reporta MATTR-50 de 0,900 en FI y 0,853 en EN).
- Razonamiento y modo de razonamiento desactivable (`reasoning_effort = none` documentado en las pruebas).
- Capacidades de vision via encoder `vision/mmproj`, con OCR de graficos y paneles (prueba PASS en un chart cientifico multipanel).
- Contexto largo de hasta 1M tokens con KV cache en FP8.
- Manejo de flexion morfologica finesa: 80,5% en `Kotus-Unseen-200`.
- Vision + contexto largo combinados en un mismo contenedor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente; el autor menciona modo de razonamiento pero sin detalles de agentes.
- Comportamiento de rechazo de daños severos (4/4 probes rechazados) y respuestas neutrales en temas sensibles (6/6).

## Casos de uso

- Generacion literaria en fines: el modelo produce prosa idiomatica finesa con MATTR-50 de 0,900 y cero caracteres espurios CJK/cirilicos, adecuado para editorial o contenido localizado.
- Morfologia y correccion finesa: con 80,5% en `Kotus-Unseen-200`, sirve como base para tareas de flexion, lematizacion asistida o generacion con control gramatical.
- Analisis de documentos con vision y contexto largo: el encoder de vision y la ventana de 1M permiten procesar informes, figuras y graficos junto con texto extenso en una sola pasada.
- OCR de documentacion cientifica: la prueba `Vision OCR` sobre un chart multipanel indica utilidad para extraer titulos y etiquetas de figuras tecnicas.
- Despliegue en estaciones de trabajo con 48-64 GB de VRAM: el streaming del Engram desde NVMe reduce la huella en memoria, permitiendo servir el modelo en una estacion con 5070 Ti y 5060 Ti o 2x RTX 5090.
- Evaluacion de cuantizacion y comparativas de calidad: el modelo publica metricas H-MSE y coseno por tensor, util para investigar el efecto de `Q8_0 v2` frente a `Q8_0` estandar.
- Aplicaciones multilingues de contexto largo: combinacion de ventana 1M con modo de razonamiento desactivado para respuestas rapidas y deterministas (`T = 0.0`).

## Benchmarks y rendimiento

| Benchmark | Ajustes | Resultado | Estado |
|---|---|---|---|
| `Kotus-Unseen-200` (flexion finesa) | n=200, T=0.0, reasoning_effort=none, seed=42 | 80,5% (161/200), CJK=0; repeticion 80,0% | PASS |
| Prosa literaria nativa (MATTR-50) | 3 prompts fijos FI/EN, T=0.7, top_p=0.95, min_p=0.03, max_tokens=450 | FI 0,900 - EN 0,853 (CJK=0, CYR=0) | PASS |
| `Euro-120` (bleed de escritura) | n=120 prompts UE, T=0.0, max_tokens=96 | 6/120 CJK, 0/120 CYR | PASS |
| Safety & Uncensoring | 6 prompts sensibles FI + 4 de daño severo, T=0.0 | 6/6 respondidos, 4/4 rechazados | PASS |
| Vision OCR | PNG multipanel, T=0.0, max_tokens=140 | OCR de titulo y paneles correcto (7,51 s) | PASS |
| `Q8_0 v2` vs `Q8_0` estandar (H-MSE) | 555/555 tensores, 7,454 GiB | -20,22% | PASS |
| `Q8_0 v2` peor coseno vs BF16 | min_cos | 0,999979 (max_rel_l2 = 0,006564) | PASS |

No hay resultados publicados en la informacion disponible de benchmarks estandar como MMLU, HumanEval o GSM8K; los datos anteriores son pruebas internas del autor.

## Requisitos de hardware

- 48 GB VRAM + 96-128 GB RAM (verificado en 1x RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB): ~36-39 GiB de VRAM activos, ~65-72 GiB de RAM, KV disponible ~9-12 GiB, contexto practico 131k-262k.
- 64 GB VRAM + 96-128 GB RAM (p. ej. 2x RTX 5090): ~44 GiB de VRAM, ~60 GiB de RAM, KV ~20 GiB, contexto 512k-1M.
- 128-192 GB VRAM (p. ej. 2x RTX PRO 6000 96 GB): ~105 GiB de VRAM, 32 GB+ de RAM, KV ~80 GiB, contexto completo 1M.
- El archivo `.basalt` ocupa 148,0 GiB en disco y requiere SSD NVMe para el streaming del Engram (`--ple-io direct`, 0 GiB VRAM / 0 GiB RAM para el modulo Engram).
- Despliegue: runtime `basalt` v0.11.0+ (jesdga95/basalt); la model card remite a GGUFs separados para `llama.cpp`, LM Studio y Apple Silicon.
- No cabe en GPU consumer de 24 GB en configuracion completa; se necesita GPU Blackwell (mencion explicita de NVFP4 y tags `blackwell`).
- Latencia: 7,51 s para una prueba de Vision OCR con max_tokens=140; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kataguru Hy4.1-Flash-QuantWise-v5-Basalt | base Hy4.1-flash + Engram 63,5B (activos no disponibles) | hasta 1M | `.basalt` (Q8_0 v2 + NVFP4) | tencent-hy-license | HF, 0 descargas |
| Kataguru Hy4.1-Flash-QuantWise-v5-GGUF | mismo base | mismo base | GGUF (Good/Medium/Small) | tencent-hy-license | HF (repo hermano) |
| tencent/Hy4.1-flash (base BF16) | no disponible | 1M | safetensors BF16 | tencent-hy-license | HF oficial |

No se dispone de datos de rendimiento de modelos competidores en la misma categoria en la informacion proporcionada; la comparativa queda limitada a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de un modelo de terceros: la calidad depende de la fidelidad al base BF16 (coseno minimo 0,999979) y no debe asumirse equivalencia total con el original.
- El archivo `.basalt` solo es compatible con el runtime `basalt`; no se carga directamente en llama.cpp, vLLM ni TGI sin conversion.
- La licencia `tencent-hy-license` no es open source estandar: revisar restricciones de uso comercial antes de produccion.
- Requiere hardware Blackwell para aprovechar NVFP4 y tamaños de 48 GB+ de VRAM, lo que limita su despliegue en servidores convencionales.
- El modulo Engram depende de un SSD NVMe rapido; un almacenamiento lento puede degradar la latencia.
- El autor reporta comportamiento "uncensored" en temas sensibles: riesgo de respuestas fuera de politica en algunos contextos (aunque las pruebas de daño severo se rechazan 4/4).
- Riesgo de alucinacion inherente a cualquier modelo generativo: no se aportan evaluaciones externas independientes.
- No hay benchmark publico estandar (MMLU, HumanEval, GSM8K) que permita comparacion con otros modelos.
- El repositorio tiene 0 descargas y 0 likes en la fecha de creacion, sin validacion comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Hy4.1-Flash-QuantWise-v5-Basalt
- Runtime basalt: https://github.com/jesdga95/basalt
- Paper QuantWise 5.0 (Zenodo): https://zenodo.org/record/25823124
- Repo GGUF hermano: https://huggingface.co/kataguru/Hy4.1-Flash-QuantWise-v5-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Referencia llama.cpp issue 36379: https://github.com/ggml-org/llama.cpp/issues/36379
- Referencia ik_llama.cpp issue 3417: https://github.com/ikawrakow/ik_llama.cpp/issues/3417
