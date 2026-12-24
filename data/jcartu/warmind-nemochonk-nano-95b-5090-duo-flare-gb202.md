# jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202

## Resumen

WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202 es un checkpoint derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo de la familia Mistral 5 con arquitectura Mixture-of-Experts de ~95B parametros totales y ~7B activos) optimizado por jcartu para ejecutarse en configuraciones de dos GPU RTX 5090 de 32 GB (64 GB de VRAM total). El modelo se distribuye en formato propietario del runtime `flare`, con pesos en safetensors cuantizados en 8 bits y cuantizacion a nivel de bloque MXFP4/MXFP8 para los tensores de mayor peso.

La contribucion tecnica principal es el encapsulado especifico para Blackwell `sm120` con grafos CUDA pre-compilados a un presupuesto estricto de `SM<=170` y `cluster4<=164`, logrando cargar el modelo completo en GPU ocupando ~27.34 GiB por tarjeta. Incluye embeddings residentes en RAM del host (`--host-embeddings`), paralelismo de contexto PCIe `DCP=2`, ventana local MTP de 256 tokens y decodificacion especulativa adaptativa (`D=3 W=64`). Ademas, incorpora "steering" inyectado por megakernel para eliminar rechazos benignos (metricas propias: 77/100 a 1/100 en Refusal-100) y guardrails opcionales activables por peticion.

Es relevante ahora por su propuesta de servir un modelo de ~95B parametros en GPUs de consumo con throughput reportado de 400+ tok/s por usuario y capacidad teorica de KV superior a 1.5M tokens en 2 tarjetas, algo inusual para esta clase de modelos y que solo es posible gracias a la combinacion de MoE disperso, cuantizacion agresiva y kernels especificos de la arquitectura Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) derivada de Mistral 5, con decodificacion especulativa MTP local |
| Parametros totales | ~95B (segun el identificador del modelo base; no verificado por el autor) |
| Parametros activos | ~7B (segun el identificador del modelo base; no verificado por el autor) |
| Longitud de contexto | Hasta 262.144 tokens con `--kv-cache-limit 262144`; capacidad KV teorica ~1.5M+ tokens en 2x 32 GB segun el autor |
| Tipos de cuantizacion | 8-bit con MXFP4/MXFP8 para tensores de mayor peso; embeddings residentes en RAM host |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre especifico) |
| Formato de pesos | safetensors |
| Runtime | `flare` (v0.7.7 o superior) |
| Tamano del repositorio | 65.9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (~95B parametros totales, ~7B activos por token) e incorpora las modificaciones del runtime `flare` para ejecucion en Blackwell `sm120`: grafos CUDA re-exportados con `max_sm=170` y `cluster4<=164` (52 de 52 grafos verificados), kernels de megakernel para inyeccion de steering por token y una ventana local MTP (`--mtp-local-window 256`) que permite decodificacion especulativa adaptativa (`D=3`, `W=64`) sin pesos de overlay compilados.

El modelo soporta paralelismo de contexto PCIe `DCP=2` con cuantizacion FP8 para prefill y `MXFP8` para fill, manteniendo los embeddings de vocabulario (3.0 GiB) en RAM del host para liberar VRAM en las tarjetas. Dado que es un checkpoint de inferencia derivado, no se documenta entrenamiento adicional, datos de entrenamiento ni procesos de RLHF/DPO en la informacion proporcionada; las cifras de calidad proceden del modelo base y de las metricas internas del autor.

## Capacidades

- Generacion de texto unicamente (text-only): el autor redirige explicitamente a otro checkpoint para capacidades de vision con Pixtral.
- Razonamiento y generacion en lenguaje natural en una arquitectura MoE de ~95B con ~7B activos por token.
- Decodificacion especulativa adaptativa activada por defecto (`D=3 W=64`) con ventana local MTP de 256 tokens.
- Steering por peticion mediante `--core-parameter steering_scale=1.0` (valores 0.0 = stock, 1.0 = WARMIND) con aislamiento de cache de prefijos entre modos.
- Guardrails opcionales activables por peticion mediante `atlas_stir_scale` (0.0-1.0) y `atlas_stir_tool` (0-3); por defecto dormidos con 0 ULP de coste.
- Embeddings en RAM del host (`--host-embeddings`) para ampliar el presupuesto de KV cache en GPU.
- Soporte de contexto extenso (hasta 262.144 tokens configurados y capacidad teorica superior a 1.5M tokens de KV en 2 tarjetas).
- Tool calling y capacidades de agente: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Despliegue local de un modelo de ~95B en un workstation de dos RTX 5090 con capacidad de atender peticiones de un solo usuario a 400+ tok/s segun el autor, sin necesidad de infraestructura en la nube.
- Investigacion de decodificacion especulativa y paralelismo de contexto PCIe `DCP=2`: sirve como banco de pruebas reproducible con grafos CUDA verificados para comparar politicas de decodificacion en Blackwell `sm120`.
- Evaluacion de tecnicas de steering por peticion: el parametro `steering_scale` permite alternar entre comportamiento stock y WARMIND a nivel de peticion sin proxy intermedio, util para estudiar el efecto del megakernel de steering en calidad y rechazos.
- Pruebas de guardrails activables a nivel de turno: `atlas_stir_scale` y `atlas_stir_tool` permiten experimentar con filtros opcionales sin coste cuando estan dormidos, adecuado para laboratorios de alineacion.
- Servicio interno de generacion de texto con contexto muy largo (hasta 262K tokens documentados) en entornos con dos GPU de 32 GB, como analisis de documentos extensos o resumen de corpus.
- Benchmarking de kernel fusionado para MoE (router DSMEM, indexer DSA, fills MXFP8) en SM120: el repositorio cita contribuciones de la comunidad verificadas, lo que lo hace util como referencia para desarrolladores de kernels.
- Uso como linea base de comparacion frente a servidores convencionales (vLLM, TGI) cuando se quiere medir el efecto de optimizaciones especificas de arquitectura Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta unicamente metricas internas de comportamiento: Refusal-100 pasa de 77/100 a 1/100 con `steering_scale=1.0`, drift stock 0.000000, bleed de prefijos 0/0 y 8/8 de paridad en `C=8` mixto (7/7 gates DUO de texto en PASS). No hay cifras de MMLU, HumanEval, GSM8K ni otros benchmarks publicos.

## Requisitos de hardware

- VRAM: 27.33-27.34 GiB por GPU en configuracion de 2x RTX 5090 (64 GB totales) segun telemetria del autor; el repo pesa 65.9 GB.
- GPUs objetivo: 2x NVIDIA RTX 5090 de 32 GB con computo `sm120` y presupuesto `SM<=170`.
- No esta disenado para ejecutarse en una unica GPU de consumo; los grafos estan compilados para 2 tarjetas con `DCP=2`.
- GPU con display activo: el autor provee flags `--memory-limit -2G --kv-cache-limit 262144` para reservar 2 GiB cuando la GPU 0 conduce el escritorio.
- Despliegue: runtime `flare` >= v0.7.7 con `CUDA_DEVICE_MAX_CONNECTIONS=32`; no es compatible de fabrica con llama.cpp, vLLM, Ollama ni TGI dado el formato propietario y los grafos pre-compilados.
- Latencia y throughput: 400+ tok/s por usuario reportados por el autor con decodificacion especulativa adaptativa activa.
- Capacidad KV: ~1.5M+ tokens teoricos en 2x 32 GB con 675.840 B/token a 128 tokens por peticion.
- Exportacion a otro numero de SM (por ejemplo, RTX PRO 5000 con 110 SM) requiere seguir la guia `FLARE_SM_COUNT_REEXPORT_GUIDE.md` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/runtime | Licencia | Notas |
|---|---|---|---|---|---|
| jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202 (este) | ~95B totales / ~7B activos | 262K configurados, ~1.5M KV teoricos | safetensors + flare | mistral-5-ecosystem-open-weight-license | 2x RTX 5090, text-only, steering y guardrails opcionales |
| jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202 (v3.5.1) | ~95B / ~7B activos | no disponible | safetensors + flare | mistral-5-ecosystem-open-weight-license | Variante con vision Pixtral para 1x o 2x 96 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | ~95B / ~7B activos | no disponible | safetensors | mistral-5-ecosystem-open-weight-license | Checkpoint de referencia; sin optimizaciones para 2x 5090 |
| WARMIND-NemoChonk-Nano-95B-5090 DUO v3.0 | ~95B / ~7B activos | no disponible | safetensors + flare | mistral-5-ecosystem-open-weight-license | Version previa preservada con tag `@v3.0` |

## Limitaciones y advertencias

- Modelo text-only: no provee capacidades de vision; el autor recomienda el checkpoint `DUO-FLARE-gb202` v3.5.1 para vision Pixtral, con requisitos de 1x o 2x 96 GB.
- Idoneidad de hardware muy acotada: las cifras de VRAM y el rendimiento asumen 2x RTX 5090 con `sm120` y presupuesto `SM<=170`; ejecutar en cualquier otra configuracion requiere re-exportar los grafos.
- El tamano del repo es de 65.9 GB, por lo que el modelo se reparte entre VRAM y RAM del host via `--host-embeddings`; con poca RAM del sistema se degrada la experiencia.
- Steering y guardrails modifican el comportamiento respecto al modelo base; el propio autor reporta cambios en tasas de rechazo (77/100 a 1/100 en su metrica Refusal-100), lo que debe considerarse antes de usos sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicos de calidad en la informacion disponible, por lo que cualquier afirmacion sobre rendimiento debe validarse internamente.
- Idiomas soportados no declarados; no hay garantia documentada de cobertura multilingue.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"): es necesario revisar el texto de la licencia del modelo base antes de uso comercial.
- Es un checkpoint de investigacion ("Black Armory") con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de despliegues en produccion ni soporte de la comunidad.
- Depende de un runtime propietario (`flare` v0.7.7+) y de claves de publicacion Ed25519 (`--publisher-keys ./publisher.json`) para verificar firmas; integrarlo en pipelines convencionales (vLLM, TGI, Ollama) no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
- Variante con vision Pixtral (v3.5.1): https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Guia de re-exportacion por SM: https://github.com/jcartu/WARMIND/blob/main/docs/FLARE_SM_COUNT_REEXPORT_GUIDE.md
