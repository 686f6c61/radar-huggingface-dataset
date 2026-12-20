# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf es un paquete de pesos cuantizados en formato propietario `.faf` (FastAsFuck) derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `abliter8-ai`. Se trata de una arquitectura Mixture of Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token, orientada a generacion de texto e inferencia de baja latencia sobre hardware AMD Strix Halo (`gfx1151`) con ROCm.

La particularidad de este repositorio es que sustituye los 15 tensores del drafter MTP (Multi-Token Prediction) empaquetados por un drafter especulativo propio de profundidad 5, denominado `c4-d5-r3b`, destilado sobre rollouts de un objetivo GSQ-RCO propio. Los 913 tensores restantes del modelo base (tronco denso HT4, cabeza y latentes en `Q8_G64`, expertos nativos en `MXFP4`) se preservan sin modificaciones respecto al paquete upstream de Cheblan.

El modelo es relevante porque demuestra una via de despliegue de un MoE de 95B en un SoC de memoria unificada con decodificacion especulativa nativa, alcanzando entre 67 y 75 tok/s agregados en configuracion de un solo flujo y hasta 142 tok/s con concurrencia 8 en pruebas del autor. El repositorio es de reciente creacion (diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con tronco denso HT4 y drafter MTP de profundidad 5 |
| Parametros totales | 95B (segun denominacion del modelo base) |
| Parametros activos | 7B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Paquete `.faf`: tronco denso HT4, cabeza y latentes `Q8_G64`, expertos nativos `MXFP4`; existe variante GGUF en repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | `.faf` (FastAsFuck); variante portable GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95B parametros totales y 7B activos, con tronco denso empaquetado en `HT4`, cabeza y capas latentes en `Q8_G64` y expertos en `MXFP4` nativo. El paquete `.faf` mantiene intactos los 913 tensores base y los 512 sesgos de router en FP32 (verificados byte a byte), de modo que la salida greedy (`T=0.0`) reproduce los hashes SHA-256 del paquete upstream `speedy-ht4` version 2.0.0 en 6 de 6 casos.

La innovacion principal del repositorio es el drafter MTP de profundidad 5, nombrado `c4-d5-r3b`, destilado sobre rollouts generados por un objetivo GSQ-RCO propio (Crucible `C4`). Este drafter sustituye los 15 tensores MTP empaquetados del paquete original y se usa para decodificacion especulativa en inferencia. El autor no proporciona datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa (7B activos sobre 95B totales).
- Decodificacion especulativa nativa mediante drafter MTP de profundidad 5 (`c4-d5-r3b`), que acelera la generacion al proponer varios tokens por paso de verificacion.
- Soporte de tool calling observado en las pruebas del autor: en el panel de 59 prompts se registraron 5 llamadas a herramientas.
- Servicio concurrente por lotes (batched decode) con arbitraje justo de prefill, integrado en `Cheblan/fastasfuck` mediante el PR #111.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento o thinking: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Servidor de inferencia local en AMD Strix Halo: el paquete esta disenado explicitamente para `gfx1151` con ROCm y el runtime `fastasfuck`, por lo que su caso principal es desplegar un MoE de 95B en un SoC de memoria unificada obteniendo entre 67 y 75 tok/s en un flujo y hasta 142 tok/s agregados con concurrencia 8.
- Asistentes con tool calling en produccion: las pruebas del autor confirman 5 llamadas a herramientas correctas en un panel de 59 prompts, lo que permite integrar el modelo en flujos de agentes que invocan APIs externas.
- Generacion de codigo asistida por especulacion: el drafter MTP de profundidad 5 reduce la latencia por token en tareas de generacion larga; el panel de pruebas completo 54 de 59 respuestas hasta el limite de 256 tokens.
- Atencion a usuarios concurrentes: con el parche de arbitraje justo de prefill, el modelo reduce la pausa simultanea de prefill de 8K de 4,29 s a 0,87 s, lo que lo hace apto para servidores con varias sesiones largas en paralelo.
- Experimentacion en cuantizacion y decodificacion especulativa: el repositorio sirve como referencia reproducible (929 de 929 hashes de tensores verificados) para investigadores que estudian drafters MTP y esquemas de cuantizacion mixta HT4/Q8_G64/MXFP4.
- Despliegue portable en entornos sin ROCm: el repositorio hermano `Mistral-NanoChonk-95B-A7B-GSQ-RCO` ofrece pesos GGUF para `llama.cpp`, lo que permite servir el mismo modelo en equipos con otras GPU o en CPU.
- Evaluacion comparativa de schedulers de batching: los datos de concurrencia (C=1, 2, 4 y 8 con entradas de 8K) permiten reproducir y comparar politicas de planificacion de prefill y decode en un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta metricas de rendimiento de inferencia propias sobre AMD Strix Halo (`gfx1151`, ROCm), con MTP a profundidad 2:

| Prueba | Configuracion | Agregado (tok/s) | Mediana por flujo (tok/s) | TTFT p50 / p95 (s) |
|---|---|---:|---:|---:|
| Panel de 59 prompts | Drafter Depth-5 `c4-d5-r3b` | 75,60 | 75,98 | no disponible |
| Panel de 59 prompts | Referencia `r3d` | 75,11 | 74,84 | no disponible |
| Concurrencia C=1, 512 tokens | Depth-5 | 71,92 | 71,88 | 0,20 / 0,20 |
| Concurrencia C=8, 512 tokens | Depth-5 | 142,12 | 19,52 | 1,13 / 1,53 |
| Cold 8K, C=1 | Fair scheduling | 67,05 | 66,75 | 4,24 / 4,26 |
| Cold 8K, C=8 | Fair scheduling | 52,40 | 15,23 | 49,37 / 53,87 |

En el panel de 59 prompts, el drafter Depth-5 completo 54 respuestas de 256 tokens, genero 14.441 tokens de decode y registro 1 flag de repeticion (frente a 0 en la referencia `r3d`). El texto visible coincidio en 49 de 57 respuestas comparables.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 54,06 GB (50,34 GiB), por lo que requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos; no se dispone de cifras de memoria adicional para el contexto KV cache.
- GPU objetivo: AMD Strix Halo (`gfx1151`) con ROCm, unica plataforma validada por el autor.
- Otras GPU (A100, H100, RTX 4090): no disponible; el formato `.faf` y el runtime `fastasfuck` estan orientados a ROCm sobre Strix Halo.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU de consumo; el peso de 54 GB excede la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una sola unidad sin offload.
- Opciones de despliegue: runtime `Cheblan/fastasfuck` (rama `main`, con el PR #111 fusionado) para `.faf`; `llama.cpp` mediante el repositorio hermano GGUF.
- Latencia y throughput: 67-75 tok/s en un flujo y hasta 142 tok/s agregados con concurrencia 8 segun las pruebas del autor; TTFT p50 de 0,20 s en prompts cortos y de 4,24 s en prefill de 8K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf (este) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | `.faf` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B | 7B | no disponible | no disponible | safetensors (presumible) |
| Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf | 95B | 7B | no disponible | no disponible | `.faf` |
| abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO (GGUF) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF |

La diferencia entre este repositorio y el paquete upstream de Cheblan es exclusivamente el drafter MTP (15 tensores sustituidos); el resto de pesos es identico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta evaluaciones de sesgo o toxicidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en el panel de pruebas se observo 1 flag de repeticion con el drafter Depth-5 frente a 0 con la referencia `r3d`.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan informados en la model card.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`), por lo que las condiciones de uso comercial deben consultarse en el texto de la licencia antes de desplegar en produccion.
- Dependencia de hardware: el paquete `.faf` esta disenado para AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en CUDA ni en otras GPU.
- Dependencia de runtime: requiere compilar `Cheblan/fastasfuck` y disponer de `tekken.json` del modelo base para el tokenizador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion externa independiente.
- El autor no proporciona datos de entrenamiento del modelo base ni del drafter (tokens, dataset, RLHF/DPO), lo que limita la evaluacion de su procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete upstream `.faf`: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Runtime FastAsFuck: https://github.com/Cheblan/fastasfuck
- PR de batched decode y fair scheduling: https://github.com/Cheblan/fastasfuck/pull/111
- Fork del autor: https://github.com/abliter8-ai/fastasfuck/tree/perf/mistral5-batched-decode
- Coleccion GSQ-RCO: https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco
- Overlays Crucible y drafters: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Variante GGUF portable: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Hub de scripts y recetas: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Articulos referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649 (no se dispone de sus titulos en la informacion proporcionada)
