# jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202

## Resumen

WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202 es un checkpoint derivado de `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo MoE multimodal de 422.000 millones de parametros totales y 24.000 millones activos, con 512 expertos enrutados en MXFP4, ventana de contexto de 1M tokens y vision nativa Pixtral. Lo publica el usuario jcartu bajo licencia Apache 2.0 y se distribuye como nucleo precompilado para el runtime Flare (libreria `flare`, version v0.7.7 o superior) sobre GPUs Blackwell SM120 en topologia tensor-parallel de 4 GPUs.

La variante MXFP8 aplica cuantizacion online MXFP8 a los pesos no enrutados y a las cabezas de borrador de decodificacion especulativa, manteniendo intactos los 512 expertos enrutados en MXFP4. Segun la model card, esto reduce el tamano cargado a 245,5 GiB (65,64 GiB por GPU), mejora un 21% la decodificacion con concurrencia 1 y amplia la capacidad residente de KV a 3,34M tokens.

Su rasgo diferenciador es el interruptor DUO de steering por peticion (`steering_scale`), que alterna entre el modelo base sin modificar (0.0) y el modo WARMIND (1.0) sin recargar pesos ni perder rendimiento, con aislamiento completo de sesion y de cache de prefijo entre ambos modos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (base Mistral 5 / NemoChonk) con vision nativa Pixtral |
| Parametros totales | 422B (segun model card; recuento sin verificar) |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | 1M tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | MXFP8 online (pesos no enrutados y cabezas de borrador), MXFP4 (512 expertos enrutados, sin modificar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nucleo Flare precompilado, `gb202-tp4`) |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 422B parametros totales con 24B activos por token y 512 expertos enrutados cuantizados en MXFP4, acompanado de un codificador de vision Pixtral nativo y una ventana de contexto de 1M tokens. Sobre esa base, este checkpoint no reentrena pesos: es un nucleo Flare compilado para el contrato `gb202-tp4` (4 GPUs Blackwell SM120 de 96 GB), con `max_concurrency = 16`, `prefill_chunk_size = 4096`, `image_concurrency = 4`, `mtp_draft_tokens = 3`, `speculative_token_capacity = 64` y `draft_head_quantization = mxfp8`.

Las innovaciones tecnicas declaradas por el autor incluyen cuantizacion online MXFP8 de pesos no enrutados, absorcion de MTP solo en KV (referencia interna REC#543), decodificacion especulativa con cabezas de borrador cuantizadas en MXFP8 que preservan la tasa de aceptacion, y un mecanismo de steering por peticion (DUO) con `steering_scale` como parametro de nucleo. Los kernels de MoE SM120, prefill con Tensor Cores FP8 y steering inline son propios del runtime Flare. No se dispone de datos sobre el dataset de entrenamiento del modelo base, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala con 24B parametros activos.
- Vision nativa Pixtral, con `image_concurrency = 4` en el contrato compilado y verificacion de 12/12 tareas de vision en ambos modos de steering.
- Contexto largo de hasta 1M tokens, con capacidad residente de KV de 3,34M tokens en la variante MXFP8.
- Decodificacion especulativa con MTP (3 tokens de borrador, capacidad de 64 tokens especulativos).
- Steering conmutable por peticion: `steering_scale = 0.0` (modelo base intacto) o `1.0` (modo WARMIND), con aislamiento de sesion y de cache de prefijo.
- Servidor compatible con API de tipo OpenAI mediante `flare run` con `--served-model-name` y `--host`/`--port`.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio dual stock/WARMIND en un solo nodo de 4x96 GB: con `steering_scale` por peticion se atienden solicitudes con el comportamiento original de Mistral y solicitudes en modo WARMIND sin recargar el modelo ni duplicar el despliegue.
- Analisis de documentos e imagenes de gran extension: la ventana de 1M tokens y la vision Pixtral permiten procesar informes extensos con figuras, tablas escaneadas y capturas en una sola llamada, con `image_concurrency = 4` para lotes de imagenes.
- Asistentes de codigo sobre repositorios completos: el contexto de 1M tokens permite incluir arboles de proyecto y multiples ficheros, y la decodificacion especulativa con MTP reduce la latencia en generacion de codigo larga.
- Evaluacion comparativa de seguridad y alineacion: el interruptor DUO permite medir en el mismo servidor la tasa de rechazos con `steering_scale = 0.0` frente a `1.0` (la model card reporta 85/100 -> 0/100) manteniendo pruebas de benignidad (19/20 -> 19/20 y 20/20 -> 20/20).
- Inferencia de alta concurrencia en produccion: con `max_concurrency = 16` y 1.748 tok/s de pico en decodificacion con C=16, es adecuado para endpoints de chat o generacion por lotes en un nodo dedicado.
- Procesamiento por lotes de prefill largo: con 10.273 tok/s de prefill a 32K y 9.848 tok/s a 128K, sirve para indexar, resumir o clasificar corpus extensos en pipelines offline.
- Investigacion sobre tecnicas de steering en arquitecturas Mistral 5: el checkpoint expone un mecanismo de control por peticion con verificacion de deriva de logprob nula en modo stock (0.000000), util para estudiar efectos de steering sin contaminar sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de rendimiento del runtime y verificaciones del mecanismo DUO:

| Metrica (4x96 GB SM120, `gb202-tp4`) | BF16 nativo | MXFP8 online |
|---|---:|---:|
| Tamano cargado | 256,9 GiB (68,58 GiB/GPU) | 245,5 GiB (65,64 GiB/GPU) |
| Tiempo de arranque | 36,7 s | 29,6 s |
| Capacidad residente de KV | 2,99M tokens (102,3 GiB) | 3,34M tokens (114,0 GiB) |
| Prefill 32K (tok/s) | 9.672 | 10.273 |
| Prefill 128K (tok/s) | 9.295 | 9.848 |
| Decode C=1, 0K / 64K / 128K (tok/s) | 238,4 / 234,7 / 233,7 | 288,6 / 278,4 / 269,7 |
| Decode pico C=16 (tok/s) | 1.570 | 1.748 |

| Verificacion DUO | BF16 nativo | MXFP8 online | Estado |
|---|---|---|---|
| Modo stock (`0.0 == omitir`) | deriva max logprob 0,000000 | deriva max logprob 0,000000 | PASS |
| Aislamiento de cache de prefijo | 0 / 0 | 0 / 0 | PASS |
| Lote concurrente de escalas mixtas | 8/8 paridad exacta | 8/8 paridad exacta | PASS |
| Cambio de rechazos (0.0 -> 1.0) | 85/100 -> 0/100 | 85/100 -> 0/100 | PASS |
| Sanidad benigna (0.0 -> 1.0) | 19/20 -> 19/20 | 20/20 -> 20/20 | PASS |
| Vision Pixtral nativa (s0 y s1) | 12/12 y 12/12 | 12/12 y 12/12 | PASS |
| Estabilidad de hardware | XID_DELTA = 0 | XID_DELTA = 0 | PASS |

## Requisitos de hardware

- VRAM: 245,5 GiB cargados en total (65,64 GiB por GPU) para la variante MXFP8; 256,9 GiB (68,58 GiB por GPU) para la variante BF16 nativa.
- Topologia obligatoria: 4 GPUs de 96 GB en tensor parallel (`gb202-tp4`), es decir, NVIDIA B200/GB200 (Blackwell SM120). El contrato compilado esta fijado a esa configuracion.
- No cabe en GPUs de consumo: ni RTX 4090 (24 GB) ni RTX 5090 (32 GB) pueden alojar este checkpoint. El autor remite a variantes Nano de 95B para 1x/2x 96 GB o 2x RTX 5090.
- Despliegue: runtime Flare v0.7.7 o superior con `flare run`, `--deployment gb202-tp4`, `--gpus 0,1,2,3` y verificacion de firma Ed25519 mediante `--publisher-keys`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput y latencia: prefill de 10.273 tok/s a 32K y 9.848 tok/s a 128K; decode C=1 de 288,6 tok/s en vacio y 269,7 tok/s con 128K de contexto; pico de 1.748 tok/s con C=16.
- Requisito de red y almacenamiento: el repositorio ocupa 263,5 GB en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202 | 422B totales / 24B activos | 1M | Apache 2.0 | Repo HF (0 descargas, 0 likes) | Nucleo Flare para 4x96 GB SM120, steering DUO, MXFP8 online |
| WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202 | 422B / 24B activos | 1M | Apache 2.0 | Repo HF | Variante BF16 nativa, 256,9 GiB, sin cuantizacion MXFP8 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | 1M | no disponible en la informacion | Repo HF | Modelo base sin steering ni compilacion SM120 |
| WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202 | 95B (segun nombre) | no disponible | no disponible | Repo HF | Variante reducida para 1x/2x 96 GB |

## Limitaciones y advertencias

- El recuento de parametros esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM; los datos de tamano cargado proceden de la model card.
- El modelo esta compilado exclusivamente para el contrato `gb202-tp4` sobre Blackwell SM120; no es portable a otras topologias ni a runtime distinto de Flare.
- La variante MXFP8 introduce cuantizacion en pesos no enrutados y cabezas de borrador; aunque la model card reporta paridad exacta en las pruebas DUO, no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto de la cuantizacion.
- El modo WARMIND (`steering_scale = 1.0`) suprime rechazos (85/100 -> 0/100 segun el autor); su uso en produccion requiere evaluacion propia de seguridad, cumplimiento y politicas de contenido.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- Idiomas soportados: no disponible.
- El modelo base es un preview de Mistral, por lo que su comportamiento puede cambiar en versiones posteriores.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de validacion independiente.
- La licencia Apache 2.0 se declara en los metadatos, pero no se detallan restricciones adicionales del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Variante BF16 nativa: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Variante Nano 95B: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Variante Nano 95B para 2x RTX 5090: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview (referenciado en los metadatos; URL no proporcionada)
