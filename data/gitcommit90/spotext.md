# gitcommit90/spotext

## Resumen

Spotext es un modelo de deteccion de texto generado por IA desarrollado por Joseph Yaksich (gitcommit90) como participacion en la competicion White Circle Halo (diciembre de 2026, track de post-entrenamiento). Se construye mediante post-entrenamiento de Qwen/Qwen3-4B-Instruct-2507 (4.022 millones de parametros, Apache-2.0) usando el framework White Circle Halo 1.3.0 con una cabeza de clasificacion de tokens de tres clases: Human, AI y AI-assisted.

El modelo aborda un problema economico concreto: la deteccion de texto IA en ambito educativo, donde segun datos citados en la model card el 68% de docentes estadounidenses usan detectores pero solo el 17% dispone de herramienta financiada por su centro, con contratos de distrito en torno a 207 USD por docente y ano. Spotext se disena para igualar o superar a Pangram 4 en sus benchmarks publicos manteniendo un tamano que permite ejecucion offline en navegador (build 4-bit de 2,64 GiB via WebGPU).

El modelo se distribuye en formato safetensors con licencia Apache-2.0, soporta unicamente ingles y esta orientado a token-classification, no a generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de token-classification de 3 clases |
| Parametros totales | 4.022.475.779 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de inferencia WIN = 512, STRIDE = 256) |
| Tipos de cuantizacion | 4-bit (build WebGPU de 2,64 GiB); BF16 en evaluacion |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | token-classification |
| Framework de entrenamiento | White Circle Halo 1.3.0 |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

Spotext parte de Qwen/Qwen3-4B-Instruct-2507 y anade una cabeza de clasificacion de tokens de tres clases (Human, AI, AI-assisted) mediante el framework White Circle Halo 1.3.0 (script `scripts/training/token_classification.py`). El entrenamiento emplea adaptadores LoRA de rango 32 y alpha 64 en fases escalonadas, fusionados en fp32 con un merge 50/50 en el paso 13.154. El fichero `model.safetensors` resultante tiene sha256 `ea6000b2850dce1a3b5ebd0c4bf0ad45f20b2c8f2428f0e6f85e4ba58ef1ae6a`.

La inferencia no usa directamente la cabeza del modelo, sino un "Locked Document Probe" (`l27l36-tok-3cls-probe-v8m-l23000.pt`): una regresion logistica multinomial (L2 = 3000, 10.252 dimensiones) entrenada sobre medias y desviaciones tipicas de los estados ocultos de las capas 27 y 36 mas 12 estadisticas de logits de token. El procedimiento de lectura usa ventana WIN = 512, paso STRIDE = 256, ventaneo Repeat2, ponderacion Ramp-128 (peso maximo 0,25) y umbral fijo t = 0,5025. El dataset de entrenamiento se publica como `gitcommit90/spotext`.

## Capacidades

- Clasificacion a nivel de token y documento para distinguir texto humano, generado por IA y asistido por IA.
- Deteccion de texto generado por multiples familias de modelos (GPT-5.4-Mini, Gemini-3-Flash, Claude-Haiku, Qwen-3.6-Plus segun los resultados publicados).
- Evaluacion de documentos cortos (protocolo `<50w`) y de texto manipulado o humanizado (StealthGPT, GEDESub Improved/Humanized, Perkins et al. Manipulated AI).
- Funcionamiento offline en navegador mediante build 4-bit WebGPU de 2,64 GiB.
- Soporte de inferencia con text-generation-inference y endpoints compatibles (segun tags del Hub).
- No dispone de capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo de clasificacion.

## Casos de uso

- Deteccion de trabajos academicos en centros educativos: el modelo clasifica redacciones y ensayos en tres categorias (humano, IA, asistido por IA) con umbral fijo t = 0,5025 y FPR de humanos de 0/7.968 en el benchmark T19 UChicago Humans, lo que reduce falsos positivos sobre alumnos.
- Herramienta local sin coste para docentes: la build 4-bit WebGPU de 2,64 GiB se ejecuta en el navegador sin conexion, adecuada para centros sin presupuesto para contratos de deteccion (207 USD/docente/ano segun datos citados en la model card).
- Revision editorial y peer review: el benchmark T28 Saha Peer Review reporta 0,0% de falsos positivos en humanos y 100/100/99,9 en casos BP-EP-HI, util para triaje de manuscritos antes de revision humana.
- Analisis de contenido en plataformas: clasificacion por ventanas de 512 tokens con paso 256 permite procesar documentos largos y localizar fragmentos asistidos por IA dentro de un texto mayoritariamente humano.
- Monitorizacion de integridad en pipelines de datos: el modelo puede filtrar corpus sinteticos en conjuntos de entrenamiento (benchmark T23 Epoch AI, FNR estricto de 2,36% en 594 documentos AI).
- Deteccion de evasion con texto humanizado: los benchmarks T18 UChicago StealthGPT y T21 GEDESub Improved/Humanized documentan recall sobre texto manipulado para evadir detectores, relevante en auditorias de integridad academica.
- Integracion en APIs compatibles con TGI: el tag endpoints_compatible permite desplegar el modelo como servicio de clasificacion en infraestructura existente.

## Benchmarks y rendimiento

Reproduccion 3 semillas sobre `eval_public`, Baby MELD (4.016 filas, 0 solapamiento):

| Modelo | TPR @ 1% FPR | AUROC | FPR humano @ t | FNR IA @ t |
|---|---:|---:|---:|---:|
| Baseline Qwen3-4B-Instruct-2507 (cabeza sin entrenar) | 3,7356% ± 3,24 | 52,1008% ± 11,73 | 20,1667% | 71,9054% |
| Spotext (probe bloqueado) | 99,9668% ± 0,00 | 99,9908% ± 0,00 | 0,0000% (0/1.000) | 0,0332% (1/3.016) |

Comparativa con Pangram 4 (protocolos del informe tecnico arXiv:2607.27183, BF16, 0 solapamiento):

| Benchmark | Metrica | Spotext | Pangram 4 |
|---|---|---:|---:|
| T25-26 Full MELD (227.998 filas) | TPR @ 1% FPR | 99,995% (11 FN) | 99,990% (21 FN) |
| T18 UChicago Standard | Full length TPR @ 1% (AUROC) | 99,86% (99,99%) | 100,00% (99,9997%) |
| T18 UChicago Standard <50w | TPR @ 1% (AUROC) | 97,42% (99,82%) | 99,70% (99,9888%) |
| T18 UChicago StealthGPT | Full / <50w TPR @ 1% | 87,87% / 47,26% | 98,93% / 73,32% |
| T19 UChicago Humans (7.968 docs) | FPR humano | 0/7.968 (0,00%) | 0/7.968 (0,00%) |
| T20 VUB (40 docs AI) | Recall IA completa | 100,0% (40/40) | 100,0% (39/39) |
| T21 GEDESub (569 docs) | Overall / Full / Improved / Humanized TPR @ 1% | 99,16 / 100,0 / 98,42 / 98,94% | 100,0 / 100,0 / 100,0 / 100,0% |
| T22 Perkins et al. (114 docs) | Baseline / Manipulated AI accuracy | 100,0% / 96,9% | 100,0% / 94,1% |
| T23 Epoch AI (1.089 docs) | Non-human FNR / Strict AI-only FNR / Human FPR | 0,67% / 2,36% / 0,61% | no disponible / 2,86% / 0,00% |
| T24 DetectRL (72.548 filas) | Avg F1 / Human-Writing F1 | 94,07 / 93,60 | 95,30 / 90,77 |
| T24 DetectRL | AUROC Multi-Domain / Multi-LLM / Multi-Attack | 99,18 / 98,75 / 98,93 | 97,02 / 97,32 / 97,22 |
| T27 Sem-Detect | AUROC / TPR @ 1% / TPR @ 0,1% | 99,874% / 96,28% / 82,73% | 97,8% / 95,5% / 95,5% |
| T28 Saha Peer Review | Human FP / Easy BP-EP-HI / Hard BP-EP-HI | 0,0% / 100-100-99,9 / 100-100-99,6% | 0,0% / 98,2-100-96,3 / 100-100-98,9% |

## Requisitos de hardware

- VRAM estimada: 2,64 GiB en cuantizacion 4-bit (build WebGPU citada en la model card); aproximadamente 8 GB en BF16 para los 4.022 millones de parametros.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM en 4-bit es suficiente.
- Cabe en GPU consumer: si, en cuantizacion 4-bit (2,64 GiB) y en BF16 en tarjetas de 8 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints compatibles; ejecucion offline en navegador via WebGPU.
- Latencia y throughput: no disponibles. El procedimiento de lectura usa ventana de 512 tokens con paso 256, lo que implica procesar documentos largos en multiples ventanas solapadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TPR @ 1% FPR (Full MELD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotext | 4.022 M | no disponible (ventana 512) | 99,995% | Apache-2.0 | Hugging Face, build WebGPU offline |
| Pangram 4 | no disponible | no disponible | 99,990% | comercial (API de pago) | API comercial (~20 USD/mes, 0,05 USD/100 palabras) |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 3,7356% (cabeza sin entrenar) | Apache-2.0 | Hugging Face |

Spotext iguala o supera a Pangram 4 en Full MELD, T22 Perkins, T24 DetectRL AUROC y T27 Sem-Detect, pero queda por debajo en T18 UChicago StealthGPT (87,87% frente a 98,93% en texto completo; 47,26% frente a 73,32% en textos de menos de 50 palabras), T21 GEDESub y T24 DetectRL Avg F1.

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se ha validado en otros idiomas.
- Rendimiento notablemente inferior a Pangram 4 en textos evasivos (StealthGPT) y en documentos de menos de 50 palabras, donde el TPR @ 1% cae al 47,26%.
- El umbral de decision es fijo (t = 0,5025) y depende de un probe de regresion logistica bloqueado; cualquier cambio de distribucion en los datos puede afectar la calibracion.
- Riesgo de falsos positivos en textos humanos atipicos: aunque los benchmarks reportan 0/7.968 en UChicago Humans, el FPR en T23 Epoch AI es del 0,61% (3/495).
- La model card cita datos de terceros (CDT, NPR, DonorsChoose) sobre el coste de los detectores; conviene verificar esas cifras antes de citarlas.
- El modelo esta vinculado a una competicion concreta (White Circle Halo, diciembre de 2026) y su mantenimiento futuro no esta garantizado.
- Uso comercial permitido por Apache-2.0, pero la deteccion de texto IA en ambito educativo puede tener implicaciones legales y eticas (decisiones disciplinarias) que requieren supervision humana.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitcommit90/spotext
- Writeup y technical report (Space): https://huggingface.co/spaces/gitcommit90/spotext
- Dataset de entrenamiento: https://huggingface.co/datasets/gitcommit90/spotext
- Fork de Halo (rama work): https://github.com/gitcommit90/halo/tree/work
- Sitio web: https://spotext.com
- Informe tecnico de Pangram 4 (referencia): arXiv:2607.27183
