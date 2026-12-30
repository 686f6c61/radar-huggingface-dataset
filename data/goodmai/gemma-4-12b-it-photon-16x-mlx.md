# goodmai/gemma-4-12b-it-PHOTON-16x-MLX

## Resumen

`gemma-4-12b-it-PHOTON-16x-MLX` es una comprobacion experimental de tipo "work in progress" derivada de `google/gemma-4-12b-it`, desarrollada por el usuario `goodmai`. Se trata de un checkpoint con compresion jerarquica PHOTON (referencia arXiv:2512.20687) de 16x, destilado contra `google/gemma-4-31B-it` e integrado con un bypass SparseCopy de 2,95 M de parametros (0,02 % del total de pesos). El modelo base emplea 14.922.516.416 parametros segun los metadatos del Hub.

Segun la propia model card, la rama `main` publica el checkpoint `P206 u1024` en estado de entrenamiento activo y explicitamente no listo para produccion. Solo 4 de 13 gates de desarrollo han pasado; entre los fallos figuran llamadas falsas a herramientas, calibracion de parada y deriva KL (`ΔKL` superior al limite de 0,003). La relevancia actual es de investigacion: sirve como punto de control intermedio para estudiar compresion de contexto, destilacion y despliegue sobre Apple Silicon mediante la herramienta `basalt` con backend MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer jerarquico con compresion de contexto PHOTON (16x) y bypass SparseCopy |
| Parametros totales | 14.922.516.416 (metadatos del Hub) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos BF16; el backend es MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia de Gemma 4 enlazada por el autor) |
| Formato de pesos | safetensors (95 tensores en BRANCH de capa de convolucion MLX; el repo ocupa 90,6 GB) |

Otros datos relevantes del repo: libreria `transformers`, pipeline `text-generation`, compatible con endpoints, creado el 2026-12-24 y actualizado el 2026-12-30, con 1937 descargas y 1 like.

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12b-it` y aplica una transformacion jerarquica denominada PHOTON (arXiv:2512.20687), que comprime representaciones de contexto 16x. Sobre esta base se anade un modulo SparseCopy de 2,95 M de parametros (0,02 % del total) que actua como bypass, permitiendo recuperar informacion literal sin pasar por la compresion. Segun la checkcard, la publicacion `P206 u1024` corresponde a 368 adaptadores LoRA de rango 64 y alpha 64 fusionados en FP32 sobre los pesos base `P159` y convertidos de vuelta a BF16, junto con 10 tensores SparseCopy sustituidos por convoluciones `k_conv` con layout MLX `[128,4,1]`. El SHA-256 del adaptador fusionado es `f3eb676f971d22fa40edea10555d91bbf0b2a816727676e433416fe97b2d2507`.

El entrenamiento combina destilacion contra `google/gemma-4-31B-it`. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La etiqueta inmutable de la base `p159-base` corresponde al commit `fe36b46baf07a162974f5692654914088e2c61e8`.

## Capacidades

- Generacion de texto conversacional en un solo turno (pipeline `text-generation`).
- Capacidad de llamada a herramientas (tool calling) en primera vuelta: 13 llamadas no vacias sobre un conjunto de evaluacion, aunque las llamadas exactas (5/12) y las llamadas falsas (12/12) fallan los gates.
- Recuperacion de passkey en contexto largo: 27/32 exactas en la evaluacion de desarrollo.
- Soporte de compresion de contexto 16x mediante PHOTON y recuperacion literal mediante SparseCopy.
- Ejecucion optimizada en Apple Silicon con MLX a traves de la CLI `basalt`.
- No se documentan capacidades de vision, audio ni modo "thinking" con etiquetas think.

## Casos de uso

- Investigacion en compresion de contexto: usar el checkpoint como referencia en estudios sobre PHOTON y SparseCopy, comparando derivas KL y calidad de recuperacion frente a checkpoints previos como `P197-C`.
- Laboratorio de destilacion: analizar el efecto de destilar `gemma-4-12b-it` hacia un modelo comprimido frente a un profesor de 31B, midiendo la deriva de logits (`ΔKL` mix 0,00676; math 0,00566).
- Pruebas de extraccion de passkey: evaluar la fidelidad de recuperacion de cadenas literales en contexto largo (27/32 exactas), validando el mecanismo SparseCopy.
- Evaluacion de tool calling en fase temprana: monitorizar tasas de llamadas falsas y exactas en un entorno controlado antes de considerar integracion en agentes.
- Despliegue experimental en Apple Silicon: probar la CLI `basalt` y el backend MLX en equipos con chip Apple para analizar latencia y consumo de memoria en inferencia.
- Analisis de calibracion de parada y repeticion: usar los fallos de clean stop (104/119) y `seq-rep-3` (0,06566) como senal para investigar ajustes de destilacion en la fase `P210`.

## Benchmarks y rendimiento

Metricas de desarrollo no fusionadas del checkpoint `P206 u1024` frente a la referencia `P197-C`:

| Metrica | `P197-C` (ref. dev) | `P206 u1024` (sin fusionar) | Resultado |
|---|---:|---:|---|
| Dev pass (/119) | 30 | 33 (+3) | PASS |
| Long-passkey exact (/32) | 24 | 27 (+3) | PASS |
| First-turn non-empty tool calls | 5 | 13 | PASS |
| Exact tool calls (/12) | 6 | 5 | FAIL |
| Clean stop (/119) | 106 | 104 | FAIL |
| `seq-rep-3` | 0,05366 | 0,06566 | FAIL (objetivo <= 0,05512) |
| Dev false calls (/12) | 11 | 12 | FAIL |
| Alias false calls (/48) | 28 | 36 | FAIL |
| `ΔKL` mix / math vs `P197-C` | 0,000 / 0,000 | +0,00676 / +0,00566 | FAIL (tope 0,003) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los metadatos del Hub indican 14.922.516.416 parametros y un tamano de repo de 90,6 GB, compatible con despliegues en precision completa en GPUs de alta capacidad o con cuantizacion adicional no documentada.
- GPU recomendadas: no disponibles; el autor orienta el despliegue a Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el repo ocupa 90,6 GB, lo que excede la VRAM tipica de una RTX 4090 sin cuantizar.
- Opciones de despliegue: CLI `basalt` (`basalt models inspect ...`, `basalt serve --rest --model ...`) con runtime MLX; tambien es compatible con libreria `transformers` y con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---:|---|---|---|
| `goodmai/gemma-4-12b-it-PHOTON-16x-MLX` | 14.922.516.416 | no disponible | Apache 2.0 | En entrenamiento (P206) |
| `google/gemma-4-12b-it` (base) | no disponible en la ficha | no disponible | no disponible | Disponible |
| `google/gemma-4-31B-it` (profesor de destilacion) | no disponible en la ficha | no disponible | no disponible | Disponible |

No se han proporcionado datos comparativos de benchmarks frente a modelos de la misma categoria.

## Limitaciones y advertencias

- Estado experimental: la model card declara explicitamente que el checkpoint no es apto para produccion ("Active Training — Phase P206 ... NOT production-ready yet").
- Tool calling inestable: 12/12 llamadas falsas en el conjunto de desarrollo y 36/48 en alias; solo 5/12 llamadas exactas.
- Mala calibracion de parada (104/119) y repeticion elevada (`seq-rep-3` = 0,06566, por encima del objetivo).
- Deriva KL en mix (+0,00676) y math (+0,00566) por encima del tope de 0,003.
- Metadatos de idiomas no disponibles; no se documentan sesgos ni riesgos de alucinacion especificos mas alla de los fallos observados.
- Licencia Apache 2.0 declarada en tags, aunque la model card enlaza la licencia de Gemma 4; conviene revisar ambas por posibles incompatibilidades para uso comercial.
- La verificacion MLX tras la fusion estaba pendiente en el momento de la ficha.
- No apto como base de productos sin un checkpoint posterior (fase P210 o sucesivas).

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/gemma-4-12b-it-PHOTON-16x-MLX
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Profesor de destilacion: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper PHOTON: arXiv:2512.20687
- Commit inmutable de base: fe36b46baf07a162974f5692654914088e2c61e8
