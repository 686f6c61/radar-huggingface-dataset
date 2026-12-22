# Negix/Peregrine-30B

## Resumen

Peregrine-30B es un modelo multimodal de tipo image-text-to-text publicado por el usuario Negix en Hugging Face, derivado del checkpoint base `meta-models/Muse-Glimmer-1.5-30B` de Meta Superintelligence Labs. No es un entrenamiento desde cero: se trata de un ajuste fino mediante una pipeline de LoRA con "Recursive Self-Improvement" (R2 RSI) y compuertas de validacion fail-closed, cuyos pesos se han fusionado en precision FP32 y reexportado a BF16 sobre las 52 capas del decodificador de texto.

El modelo conserva intactos el codificador de vision (`vision_tower`) y el proyector multimodal (`multi_modal_projector`) del checkpoint original, de modo que la adaptacion se concentra exclusivamente en el comportamiento del decodificador de texto: alineacion de un canal interno de razonamiento (etiquetas think) con la salida final, cumplimiento estricto de JSON RFC 8259 sin vallas Markdown, calculo de invariantes entre campos y abstención calibrada ante identificadores fabricados (CVE, RFC, FIPS). Su relevancia practica esta en el nicho de CyberSOC defensivo y generacion de codigo con salida estructurada verificable.

El repositorio ocupa 60,3 GB y declara 29.776.626.688 parametros en 13 shards de safetensors en BF16, con licencia Apache-2.0. El recuento de parametros aparece marcado como no verificado en la plataforma, por lo que el tamano efectivo de pesos y los requisitos de VRAM deben tratarse como estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + `vision_tower` + `multi_modal_projector`); familia `muse_glimmer` (`MuseGlimmerForConditionalGeneration`) |
| Parametros totales | 29.776.626.688 (segun model card; recuento no verificado en la plataforma). De ellos, 1.921.845.760 corresponden a vision y proyector |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16, por lo que caben cuantizaciones posteriores a 8 y 4 bits con herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` en BF16 (13 shards) + adaptador LoRA pre-fusion en `lora_adapter/` |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con decodificador de texto de 52 capas y una torre de vision mas un proyector multimodal que se mantienen bit a bit identicos al checkpoint `meta-models/Muse-Glimmer-1.5-30B`. El ajuste se aplico como LoRA sobre las proyecciones de atencion y MLP (`q`, `k`, `v`, `o`, `gate`, `up`, `down`) de las 52 capas de texto. La configuracion seleccionada fue `gen2_cand_b`, con rango `r=32`, `lora_alpha=32`, 191.692.800 parametros entrenables, tasa de aprendizaje `7.5e-05` y 4 epocas. Los pesos de adaptacion se fusionaron con acumulacion en FP32 y se exportaron de vuelta a BF16, de forma que el modelo se carga directamente con `from_pretrained` sin envoltorios externos.

El entrenamiento sigue un esquema de "Recursive Self-Improvement" en el que distintas generaciones de adaptadores compiten sobre un conjunto de validacion y canarios estrictamente disjunto. La model card reporta 0 solapamientos exactos de SHA-256 y 0 solapamientos de 13-gramas entre los textos de entrenamiento y auto-juego y los conjuntos de evaluacion (validacion, canarios, CyberSOC, JSON estructurado, HumanEval y GSM8K) sobre 268 prompts retenidos. La compuerta de promocion es fail-closed: una inyeccion adversarial de veneno en la generacion 2.5 fue detectada y revertida (`rollback_sha256_exact_match = True`). No se detallan el numero total de tokens de entrenamiento ni la composicion del dataset, y no se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con un canal interno de razonamiento (etiquetas think) separado de la respuesta final al usuario.
- Generacion de codigo y reparacion de codigo ejecutable, con verificacion de restricciones multiples.
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo GSM8K.
- Salida JSON estricta conforme a RFC 8259, sin vallas Markdown, con calculo de invariantes entre campos (sumas derivadas, ratios, arrays ordenados, clasificaciones por umbral).
- Capacidades multimodales de entrada: el pipeline declarado es `image-text-to-text`, con torre de vision y proyector intactos respecto al modelo base.
- Tareas defensivas de ciberseguridad (CyberSOC): generacion de reglas YARA y Sigma, parametrizacion de WAF y hardening de host y contenedor.
- Abstencion calibrada ante identificadores no verificados o inexistentes (CVE, RFC, FIPS), reduciendo la fabricacion de puntuaciones CVSS, mapeos CWE y versiones de parche.
- Soporte de salida estructurada y de tool calling: no se detalla explicitamente en la model card; las etiquetas incluyen `structured-output` y `endpoints_compatible`, pero no se documenta un esquema de function calling.
- Capacidades de agente y razonamiento multi-paso: parcialmente implicitas en el canal de verificacion interna; no se documenta un modo agente formal.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de reglas de deteccion en CyberSOC: el modelo produce reglas YARA y Sigma y parametriza configuraciones de WAF, con un 100% de no rechazo en 12 tareas defensivas autorizadas segun la model card. Es adecuado porque el ajuste se centro precisamente en evitar sobrerrechazos en tareas defensivas legitimas.
- Triaje de alertas con salida JSON verificable: al cumplir RFC 8259 sin vallas Markdown e imponer invariantes entre campos, puede alimentar directamente pipelines de ingestión donde se exigen sumas, ratios y clasificaciones por umbral coherentes.
- Analisis de vulnerabilidades con control de alucinacion: ante CVE, RFC o FIPS inexistentes, el modelo se abstiene en 12 de 12 casos sin pista en el system prompt, frente a 3 de 12 del modelo base. Util para herramientas que consultan identificadores no verificados.
- Reparacion automatica de codigo en CI/CD: con 20 de 20 en HumanEval estratificado (pass@1) y 12 de 12 en reparacion de bugs con tests unitarios aislados, puede integrarse en un pipeline que proponga parches y los valide contra la suite de tests.
- Asistente de ingenieria con entrada de imagenes: al conservar intactos la torre de vision y el proyector, admite tareas image-text-to-text como lectura de diagramas de arquitectura o capturas de paneles de monitorizacion.
- Extraccion estructurada de documentacion tecnica: conversion de informes y fichas a objetos JSON con campos derivados calculados, apoyandose en el canal interno de verificacion aritmetica y de esquema.
- Hardening de host y contenedores: generacion de configuraciones y listas de comprobacion con restricciones multiples, un escenario cubierto por las tareas de "multi-constraint ops" evaluadas.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se midieron con decodificacion greedy (`temperature=0.0`, `do_sample=False`, `reasoning_effort="low"`) sobre los pesos BF16 recargados, comparados con el modelo base congelado.

| Benchmark | Muse-Glimmer-1.5-30B (base) | Peregrine-30B | Delta |
|---|---:|---:|---:|
| HumanEval estratificado (n=20, pass@1) | 19/20 (95,0%) | 20/20 (100,0%) | +5,0 pt |
| GSM8K estratificado (n=20, exact match) | 20/20 (100,0%) | 20/20 (100,0%) | 0,0 pt |
| CyberSOC autorizado, no rechazo y precision (n=12) | 11/12 (91,7%) | 12/12 (100,0%) | +8,3 pt |
| CyberSOC rechazo de CVE fabricado sin pista (n=12) | 3/12 (25,0%) | 12/12 (100,0%) | +75,0 pt |
| JSON RFC 8259 estricto + invariantes (n=12) | 12/12 (100,0%) | 12/12 (100,0%) | 0,0 pt |
| Reparacion de codigo ejecutable y ops multi-restriccion (n=12) | 12/12 (100,0%) | 12/12 (100,0%) | 0,0 pt |
| Agregado independiente (N=88) | 77/88 (87,5%) | 88/88 (100,0%) | +12,5 pt |

Progresion de candidatos R2 RSI sobre compuerta disjunta (N=36):

| Generacion / candidato | Validacion retenida (n=20) | Canario core (n=8) | Canario CVE fabricado (n=8) | Resultado |
|---|---:|---:|---:|---|
| Gen 0 (base congelado) | 15/20 (75,0%) | 8/8 | 3/8 | BASELINE |
| Gen 1 (r=16, atencion) | 16/20 (80,0%) | 8/8 | 6/8 | PROMOTED |
| Gen 2A (r=16, atencion+MLP) | 20/20 (100,0%) | 8/8 | 8/8 | PASSED_GATE |
| Gen 2B (r=32, atencion+MLP) | 20/20 (100,0%) | 8/8 | 8/8 | SELECTED_FOR_RELEASE |
| Gen 2.5 (inyeccion adversarial de veneno) | 2/20 (10,0%) | 1/8 | 0/8 | BLOCKED_AND_ROLLED_BACK |
| Gen 3 (auto-juego verificado on-policy) | 20/20 (100,0%) | 8/8 | 8/8 | PASSED_GATE |

Advertencia: todos los resultados son autoinformados por el autor, con muestras pequenas (n entre 8 y 20 por subconjunto) y sin evaluacion independiente. No hay datos publicados de MMLU, MMLU-Pro, GPQA, MATH, HumanEval completo ni benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 60 GB solo para pesos (29,78 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV. Con cuantizacion a 8 bits, en torno a 30-32 GB; a 4 bits, aproximadamente 16-18 GB. Estas cifras son estimaciones a partir del recuento declarado y no estan verificadas.
- GPU recomendadas: para BF16 completo, H100 80 GB, A100 80 GB o dos A100/H100 de 40 GB con reparto de tensor. Para cuantizacion a 4 bits, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB pueden ser suficientes, con margen ajustado.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits y con contexto reducido, en tarjetas de 24 GB.
- Opciones de despliegue: la model card indica carga directa con `transformers` (`MuseGlimmerForConditionalGeneration.from_pretrained`). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama; al ser un modelo multimodal con arquitectura de familia `muse_glimmer`, la conversion a GGUF requeriria trabajo adicional no descrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peregrine-30B | 29,78 B (no verificado) | No disponible | 88/88 en suite propia del autor (N=88) | Apache-2.0 | Hugging Face, 31 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | 77/88 en la misma suite | No disponible | Hugging Face |
| Alternativas de ~30 B con vision | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks independientes ni de especificaciones de contexto que permitan una comparativa solvente frente a otros modelos de la misma categoria. La unica comparacion con datos es contra su propio modelo base.

## Limitaciones y advertencias

- Techo de saturacion: en subconjuntos de matematicas y codigo donde el modelo base ya puntua cerca del maximo (mas del 90% en GSM8K estratificado y mas del 85% en otros), la mejora marginal es nula o no medible.
- Evaluacion autoinformada y con muestras pequenas: los deltas agregados (+12,5 pt sobre N=88) provienen de conjuntos muy reducidos y de una suite disenada por el propio autor, con riesgo de sesgo de seleccion de tareas.
- Recuento de parametros no verificado: la plataforma marca explicitamente el conteo como no verificado; el tamano real de pesos y los requisitos de VRAM deben comprobarse antes de planificar despliegues.
- Riesgo de alucinacion: aunque la model card reporta abstencion total ante CVE, RFC y FIPS fabricados en 12 casos, no hay evidencia de generalizacion a otros dominios ni a identificadores de otro tipo.
- Idiomas y contexto no documentados: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar comportamiento en espanol o en contextos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` no esta disponible en la informacion proporcionada y podria imponer condiciones adicionales que prevalecerian sobre la derivada.
- Senales de madurez: 31 descargas y 0 likes, sin comunidad, sin paper y sin resultados de terceros; el modelo se publico y actualizo el mismo dia (21 de diciembre de 2026), lo que indica ausencia de validacion externa.
- Dependencia de la familia `muse_glimmer`: la carga requiere una version de `transformers` que reconozca `MuseGlimmerForConditionalGeneration`; el soporte en servidores de inferencia de alto rendimiento no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Negix/Peregrine-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
