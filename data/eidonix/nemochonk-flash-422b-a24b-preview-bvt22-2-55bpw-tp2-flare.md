# eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 422.000 millones de parametros totales y 24.000 millones activos por token. Esta ficha corresponde a una cuantizacion de investigacion publicada por el usuario eidonix, que reduce el modelo base a 2,55 bits por peso (bpw) mediante una codificacion propietaria denominada Blackwell-Vernier-Trellis (BVT v2.7) combinada con una espina dorsal MXFP8 en las capas no-MoE.

La relevancia de esta variante radica en que permite ejecutar un modelo de 422B en dos GPU de consumo profesional (2x RTX PRO 6000 Blackwell de 96 GB) o en un cluster de dos DGX Spark, con un peso en disco de 155 GiB y una fidelidad declarada frente al modelo nativo MXFP4 de 0,0245 KL y 95,70 % de coincidencia Top-1. Incluye vision (Pixtral con OCR), decodificacion especulativa MTP-5 y soporte de `reasoning_effort`.

Se trata de una research preview orientada a evaluacion comunitaria, no a produccion, y depende de un runtime especifico (Flare CLI 0.7.7+) y de hardware Blackwell (sm_120 o sm_121).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision Pixtral y MTP (multi-token prediction) |
| Parametros totales | 422B |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | No disponible en la model card; el pool KV medido alcanza 2,67M tokens en 2x RTX PRO 6000 y 5,03M en 2x DGX Spark |
| Tipos de cuantizacion | 2,55 bpw BVT v2.7 en shards MoE enrutados; MXFP8 en espina no-MoE (40 GDP + 36 shared + 4 dense FFNs); BF12 en lm_head; NVFP4 en draft_head |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | No especificado explicitamente; 115 archivos, 155 GiB en disco, 523,7 GB de tamano de repo |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 422B parametros totales con 24B activos por token. La variante de eidonix no reentrena el modelo: aplica una recodificacion de pesos en dos niveles. Los shards MoE enrutados (72/72) se comprimen a 2,55 bpw con BVT v2.7, una codificacion mixta que emplea kernels nativos QMMA de Blackwell (e4m3 x e2m1) con fusion de W1 + clamped_relu2 + H128 + MXFP8 y PDL para sm_120/sm_121. La espina no-MoE (40 capas GDP, 36 shared y 4 dense FFNs) se cuantiza a MXFP8, mientras que el lm_head se mantiene en BF12 bit-exacto y el draft_head en NVFP4 sin perdida declarada.

La innovacion tecnica principal es la combinacion de cuantizacion extrema con decodificacion especulativa MTP-5 (multi-token prediction con 5 tokens de borrador), que acelera la decodificacion entre un 18 % y un 36 % en gb202 y entre un 17 % y un 25 % en gb10 respecto a la version BVT v2.6. El modelo conserva la torre de vision Pixtral con sharding TP2 y soporta el parametro `reasoning_effort`. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento, con soporte del parametro `reasoning_effort` para ajustar el esfuerzo de razonamiento.
- Comprension de imagenes y OCR mediante la torre de vision Pixtral con sharding TP2 (pipeline image-text-to-text).
- Decodificacion especulativa MTP-5 (multi-token prediction) para acelerar la generacion, con modo MTP-0 alternativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento configurable via `reasoning_effort`.

## Casos de uso

- Evaluacion de cuantizacion extrema en investigacion: el modelo sirve para medir la perdida de fidelidad de BVT v2.7 a 2,55 bpw frente al modelo nativo MXFP4, con metricas publicadas de 0,0245 KL y 95,70 % Top-1 en gb202, lo que permite validar tecnicas de compresion antes de aplicarlas a modelos de produccion.
- OCR y extraccion de documentos: la torre Pixtral con sharding TP2 procesa imagenes con OCR en 0,22 s en gb202 y 1,17 s en gb10, adecuado para pipelines de digitalizacion de documentos en entornos con dos GPU Blackwell.
- Inferencia de alta concurrencia en servidor: con 2,67M tokens de pool KV en gb202 y hasta 395,5 tok/s de decodificacion a concurrencia 16, el modelo puede atender sesiones multi-turno largas en un unico par de GPU de 96 GB.
- Despliegue en cluster de bajo consumo: en 2x DGX Spark (121 GiB de memoria unificada por nodo) el modelo ofrece hasta 5,03M tokens de KV en vivo y 118,4 tok/s a concurrencia 16, lo que permite servir un 422B en hardware de escritorio conectado por 200GbE.
- Generacion de codigo interactiva: con 134,3 tok/s en modo coding C=1 en gb202 y decodificacion especulativa MTP-5, es viable para asistentes de codigo en tiempo real sobre hardware local.
- Investigacion de decodificacion especulativa: el modelo incluye tanto MTP-5 como MTP-0, lo que permite comparar ganancias de throughput (+18 % a +36 %) y el coste en tokens KV adicionales en un entorno reproducible.
- Prefill de contextos largos: con 6.472 tok/s a 2K y 6.212 tok/s a 32K en gb202, es adecuado para tareas de analisis de documentos extensos donde el coste de prefill domina la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de fidelidad y rendimiento de inferencia:

| Metrica | gb202 (2x RTX PRO 6000) | gb10 (2x DGX Spark) |
|---|---|---|
| Fidelidad KL vs. MXFP4 nativo (EidoCat ctrl32) | 0,0245 | 0,0293 |
| Coincidencia Top-1 | 95,70 % | 96,09 % |
| OCR Pixtral (latencia) | 0,22 s | 1,17 s |
| Prefill 2K (MTP-5) | 6.472 tok/s | no disponible |
| Prefill 8K / 32K (MTP-5) | 6.301 / 6.212 tok/s | 2.116 / 2.099 tok/s |
| Decode C=1 estandar (MTP-5) | 125,8 tok/s | 25,6 tok/s |
| Decode C=1 coding (MTP-5) | 134,3 tok/s | 27,6 tok/s |
| Decode C=16 (MTP-5) | 395,5 tok/s | 118,4 tok/s |
| Pool KV en vivo (MTP-5) | 2.669.056 tokens | 5.029.888 tokens |

## Requisitos de hardware

- VRAM estimada: 82,37 GiB por rango en estatico y 82,48 GiB por GPU cargado en gb202; 82,32 GiB por rango estatico y 84,76 GiB por GPU cargado con MTP-5 en gb10.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell de 96 GB (sm_120, Server o Max-Q) con P2P PCIe nativo, o 2x NVIDIA DGX Spark (GB10, sm_121, 121 GiB de LPDDR5X unificada por nodo) con ConnectX-7 RoCEv2 de 200GbE.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB): requiere al menos dos aceleradores de 96 GB o un cluster de dos nodos DGX Spark.
- Almacenamiento: aproximadamente 160 GiB en SSD NVMe local (155 GiB en disco, 115 archivos).
- Software: driver NVIDIA 595+ (CUDA 13.2) y runtime Flare CLI 0.7.7+ (el runtime no es vLLM, llama.cpp ni Ollama).
- Opciones de despliegue: Flare CLI con `--revision gb202 --deployment gb202-tp2` o `--revision gb10 --deployment gb10-tp2-cluster`, con tensor parallel 2 y DCP2.
- Throughput estimado: 125,8 a 395,5 tok/s de decodificacion en gb202 segun concurrencia; 25,6 a 118,4 tok/s en gb10; prefill de 6.212 a 6.472 tok/s en gb202.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware minimo | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview BVT22 2.55bpw (esta variante) | 422B totales / 24B activos | No disponible (pool KV de 2,67M a 5,03M tokens) | mistral-5-ecosystem-open-weight-license | 2x RTX PRO 6000 96 GB o 2x DGX Spark | Hugging Face, runtime Flare |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | No disponible en la informacion | Hugging Face |
| Otras variantes BVT del mismo autor (v2.6) | 422B totales / 24B activos | No disponible | mistral-5-ecosystem-open-weight-license | 2x RTX PRO 6000 o 2x DGX Spark | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una research preview para evaluacion comunitaria, no un modelo validado para produccion.
- La cuantizacion a 2,55 bpw introduce perdida de fidelidad medible (KL de 0,0245 a 0,0293 y Top-1 del 95,70 % al 96,09 % frente al MXFP4 nativo); no es equivalente al modelo sin cuantizar.
- Depende de hardware Blackwell (sm_120 o sm_121) y de kernels especificos; no funciona en GPU Ampere, Ada ni Hopper sin adaptacion.
- Requiere el runtime Flare CLI 0.7.7+ y no es compatible con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI segun la informacion disponible.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- No se proporcionan datos sobre sesgos, idiomas soportados, riesgo de alucinacion ni evaluaciones de seguridad.
- El modelo ocupa 155 GiB en disco y exige aproximadamente 160 GiB de NVMe local, lo que limita su despliegue a infraestructura dedicada.
- Las metricas de rendimiento se midieron con un limite de potencia de 300 W Max-Q en gb202; el rendimiento real dependera de la configuracion termica y de la interconexion.
- El pool KV de 2,67M a 5,03M tokens es una medicion de memoria disponible, no la longitud de contexto nominal del modelo, que no se especifica.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT22-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
