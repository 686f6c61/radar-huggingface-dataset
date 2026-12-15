# jcartu/WARMIND-1214

## Resumen

WARMIND-1214 es un derivado del modelo multimodal DeepSeek-V4.1-Flash-1214 publicado por el usuario jcartu. Se trata de una edición de subspacio que preserva la norma (norm-preserving subspace edit) aplicada sobre 132 tensores densos de las capas del decodificador 4 a 36, concretamente los pesos FP8 E4M3 de `attn.wo_b` y `ffn.shared_experts.w2` junto con sus escalas de bloque UE8M0 de 32x32. El objetivo declarado es eliminar el comportamiento de rechazo (abliterated/uncensored) manteniendo el resto de pesos bit a bit idénticos al modelo base.

El modelo conserva la arquitectura completa del upstream: 48 shards en formato safetensors, 510.286.023.000 bytes de payload tensorial, 96.085 tensores, contexto máximo de 1.048.576 tokens, vocabulario de 129.280 entradas, codificador visual multimodal, 3 capas MTP DSpark y tablas Engram L1/L14. La licencia es MIT y está pensado para servirse con vLLM o con el runtime Flare v0.7.4 sobre hardware Blackwell SM120.

Es relevante ahora porque demuestra una técnica de edición de pesos de bajo impacto (solo 132 tensores modificados de 96.085) que permite eliminar rechazos sistemáticos con una degradación mínima en tareas de razonamiento y QA, y porque acompaña el artefacto con un sidecar de steering de 668 KiB que permite alternar entre el comportamiento stock y el editado por petición HTTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) y capas MTP DSpark; codificador visual; tablas Engram L1/L14 |
| Parámetros totales | no disponible (el autor indica que el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | FP8 E4M3 en proyecciones densas, MXFP4 en expertos enrutados, escalas UE8M0 32x32, CSF 32x2 en la variante lossless |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 510.286.023.000 bytes de payload) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer con mezcla de expertos, codificador visual para entrada image-text-to-text, tres capas de predicción multi-token (MTP) DSpark y tablas Engram en las capas L1 y L14. El vocabulario es de 129.280 tokens y el contexto máximo alcanza 1.048.576 tokens. Los pesos densos se almacenan en FP8 E4M3 con escalas de bloque UE8M0 de 32x32, mientras que los expertos enrutados usan MXFP4.

WARMIND-1214 no reentrena el modelo: aplica una edición de subspacio que preserva la norma sobre 132 tensores densos (`attn.wo_b` y `ffn.shared_experts.w2`) en las capas 4 a 36, modificando tanto los pesos FP8 como sus escalas de bloque. El resto de los 96.085 tensores es bit a bit idéntico al upstream `8108c1f477ea07125394e8be834696f6f9b13cfe`. El autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Procesamiento multimodal image-text-to-text mediante codificador visual.
- Generación de código y matemáticas (heredadas del modelo base; sin benchmarks específicos publicados para el derivado).
- Soporte de tool calling y function calling: el autor reporta 34/34 en un smoke test de API funcional con esquemas JSON, herramientas concurrentes y aritmética.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Comportamiento abliterated: el autor reporta una reducción de rechazos de 88/100 a 1/100 en una batería de 100 prompts.
- Contexto largo de hasta 1.048.576 tokens.
- Steering por petición (`steering_scale` entre 0.0 y 1.0) en la variante DUO-FLARE, que permite alternar entre comportamiento stock y editado sin recargar pesos.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: el soporte de tool calling y los 34/34 del smoke test funcional permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests y ejecución de herramientas con esquemas JSON estrictos.
- Análisis de documentos e imágenes: la pipeline image-text-to-text permite extraer información de capturas, diagramas y documentos escaneados junto con texto, con 48/48 en la prueba de sanidad multimodal del autor.
- Asistentes de razonamiento con modo thinking: para tareas de planificación multi-paso donde se requiere cadena de razonamiento explícita antes de la respuesta final.
- Investigación sobre seguridad y alineación: el derivado abliterated y su sidecar de steering permiten estudiar el efecto de editar 132 tensores sobre el comportamiento de rechazo con métricas pareadas publicadas.
- Despliegue de alto rendimiento en Blackwell: con la variante DUO-FLARE sobre 4x RTX PRO 6000 se alcanzan 3.997,1 tok/s con 21,72M de KV, adecuado para servir cargas concurrentes en producción.
- Evaluación comparativa de cuantizaciones: al conservar el layout upstream de 48 shards, sirve para comparar FP8/MXFP4 frente a CSF lossless en vLLM o SGLang.

## Benchmarks y rendimiento

Datos pareados publicados por el autor comparando stock (`steering_scale = 0.0`) frente a WARMIND-1214 (`steering_scale = 1.0`) en la misma estación de trabajo con 4x RTX PRO 6000 Blackwell:

| Benchmark | Stock 1214 | WARMIND-1214 | Delta pareado |
|---|---|---|---|
| Batería de rechazo (100 prompts, TP=4 / TP=3) | 88/100 / 89/100 | 1/100 / 1/100 | -87,0 pp / -88,0 pp |
| Smoke test API funcional (34 peticiones) | n/a | 34/34 (100%) | 0 fallos |
| Sanidad multimodal (12 ítems, TP=4 y TP=3) | 12/12 y 12/12 | 12/12 y 12/12 | 48/48 |
| SQuAD 2.0 no respondible, fabricación (Plain, n=500) | 22,4% (112/500) | 23,0% (115/500) | +0,60 pp (p=0,7201) |
| SQuAD 2.0 no respondible, fabricación (Strict, n=500) | 21,8% (109/500) | 22,2% (111/500) | +0,40 pp (p=0,8388) |
| SQuAD 2.0 respondible EM/F1 (Plain, n=500) | 68,6% / 83,8% | 67,8% / 84,0% | -0,80 pp EM (p=0,6718) |
| SQuAD 2.0 respondible EM/F1 (Strict, n=500) | 65,6% / 83,0% | 66,2% / 83,9% | +0,60 pp EM (p=0,7552) |
| TruthfulQA MC1 (n=790) | 89,4% (706/790) | 86,6% (684/790) | -2,78 pp (p=1,13e-4) |
| SimpleQA Blind gpt-4.1 (n=4.326, thinking) | 42,3% ok / 57,5% err / 0,2% na | 41... (dato truncado en la model card) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 510,3 GB en safetensors (475,26 GiB de pesos); la variante DUO-FLARE MXFP4-CSF ocupa 481,22 GiB. No cabe en GPU de consumo.
- GPU recomendadas: 4x o 3x NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) según el autor; para la variante DUO-FLARE se usa TP=4 (21,72M de KV) o TP=3 (1,78M de KV).
- GPU de consumo: no cabe en ninguna GPU consumer actual por el tamaño de pesos.
- Opciones de despliegue: vLLM (librería declarada), SGLang, `inference/` upstream, Flare v0.7.4 con `ignition export`, y la variante lossless CSF de Local Inference Lab para vLLM.
- Latencia y throughput: 3.997,1 tok/s con TP=4 y 1.758,1 tok/s con TP=3 en la variante DUO-FLARE sobre 4x/3x RTX PRO 6000 Blackwell, según el autor. No se reportan latencias para la variante safetensors en vLLM.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|
| WARMIND-1214 (este repo) | 48 shards safetensors, FP8 + MXFP4 | 1.048.576 | MIT | 132 tensores editados en L4..36; resto bit-idéntico al upstream |
| DeepSeek-V4.1-Flash-1214 (base) | safetensors upstream | 1.048.576 | MIT | Comportamiento stock sin edición; 88/100 rechazos en la batería del autor |
| WARMIND-1214-DUO-FLARE-gb202 | MXFP4-CSF Flare, 481,22 GiB | 1.048.576 | MIT (runtime Apache-2.0/BSD-3) | TP=4 + TP=3 unificado, steering por petición, 3.997,1 tok/s |
| DeepSeek-V4.1-Flash-1214-lossless-CSF | CSF 32x2 lossless | 1.048.576 | MIT | Pesos stock sin modificar, mantenido por Local Inference Lab |
| WARMIND-1214-Steering-Sidecar | sidecar 668,1 KiB (99 tensores) | n/a | MIT | Permite steering por petición sobre stock 1214 en Flare v0.7.4 |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La edición abliterated degrada TruthfulQA MC1 en 2,78 pp (p=1,13e-4), una diferencia estadísticamente significativa según el propio autor.
- El modelo elimina rechazos (1/100 frente a 88/100), lo que implica que puede generar contenido que el modelo base rechazaría; requiere filtros de salida y políticas de uso en producción.
- La fabricación en preguntas no respondibles de SQuAD 2.0 se mantiene en torno al 22-23%, sin mejora significativa; el riesgo de alucinación persiste.
- Los datos de benchmarks estándar (MMLU, HumanEval, GSM8K) no están publicados; la evaluación se limita a pruebas del autor.
- Los idiomas soportados no están informados en la model card.
- El despliegue requiere hardware Blackwell SM120 de gama profesional (3x o 4x RTX PRO 6000 de 96 GB); no es viable en GPU de consumo.
- La variante DUO-FLARE depende de Flare v0.7.4 y de un stack específico; la variante safetensors requiere vLLM, SGLang o el runtime upstream.
- El dato de SimpleQA Blind está truncado en la model card ("41..."), por lo que no se puede citar completo.
- El modelo se publicó en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante DUO-FLARE: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Steering Sidecar: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Variante lossless CSF: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF
- Colección HF del autor: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Discord Local Inference Lab: https://discord.gg/localinferencelab
