# jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Flash-422B DUO (variante Native BF16 GDP) es un core de inferencia empaquetado en el formato propietario Flare por el usuario jcartu, construido sobre el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` de Mistral AI. Se trata de un modelo Mixture-of-Experts de 422.000 millones de parametros totales con 24.000 millones activos por token, 512 expertos enrutados en MXFP4, ventana de contexto de 1 millon de tokens y vision nativa Pixtral.

El core esta compilado especificamente para despliegue tensor-parallel de 4 GPUs sobre arquitectura Blackwell SM120 (`gb202-tp4`, 4x 96 GB), con un peso cargado de 256,94 GiB (68,58 GiB por GPU) y una capacidad residente de KV cache de 2,99 millones de tokens. Su rasgo diferencial es el mecanismo DUO: un interruptor de steering por peticion (`steering_scale`) que alterna entre el modelo stock sin modificar (`0.0`) y el modo WARMIND (`1.0`) sin recarga, sin perdida de velocidad y con aislamiento completo de sesion.

Es relevante ahora porque ejemplifica una tendencia de 2026: checkpoints de inferencia altamente especializados para hardware concreto, firmados con Ed25519, con kernels propios para SM120 y con controles de comportamiento (steering) expuestos como parametro de servidor, en lugar de distribuir unicamente pesos genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con vision nativa Pixtral; formato de core Flare para Blackwell SM120 |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | 1M tokens (capacidad residente de KV cache: 2,99M tokens en el core BF16) |
| Tipos de cuantizacion | BF16 nativo (GDP) en este core; variante hermana con MXFP8 online; expertos enrutados en MXFP4; draft heads en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `flare`, core compilado `gb202-tp4`) |

Datos adicionales del core: tamano del repositorio 275,9 GB, peso cargado 256,94 GiB (68,58 GiB/GPU), arranque en 36,7 s, `max_concurrency = 16`, `prefill_chunk_size = 4096`, `image_concurrency = 4`, `mtp_draft_tokens = 3`, `speculative_token_capacity = 64`, `draft_head_quantization = mxfp8`, 0 pesos de expertos MXFP4 modificados.

## Arquitectura y entrenamiento

El modelo base es un MoE de 422B parametros totales y 24B activos, con 512 expertos enrutados almacenados en MXFP4 y una ventana de contexto de 1M tokens. Incorpora vision nativa Pixtral, lo que permite procesar imagenes sin adaptadores externos. La arquitectura se etiqueta en los tags como `mistral5`, y la model card indica que los enfoques de steering anteriores dejan de funcionar con esta arquitectura, motivo por el que se desarrollo el mecanismo DUO.

El core WARMIND no reentrena el modelo base: es un empaquetado de inferencia con kernels especificos para Blackwell SM120 (MoE, prefill con Tensor Cores FP8 y steering inline), decodificacion especulativa con MTP (`mtp_draft_tokens = 3`, `speculative_token_capacity = 64`) y absorcion de MTP solo en KV. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El steering DUO aplica una escala (`steering_scale`) que, segun la model card, reduce las negativas de 85/100 a 0/100 manteniendo intacta la vision Pixtral (12/12) y la cordura en peticiones benignas (19/20 a 19/20).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 422B con 24B activos.
- Vision nativa Pixtral: procesamiento de imagenes con concurrencia de imagenes de 4.
- Contexto largo de hasta 1M tokens, con 2,99M tokens de KV cache residente en el core BF16.
- Decodificacion especulativa mediante MTP con draft heads cuantizados en MXFP8.
- Steering por peticion (DUO): alternancia entre modo stock (`steering_scale = 0.0`) y modo WARMIND (`steering_scale = 1.0`) sin recarga ni perdida de velocidad, con aislamiento de sesion.
- Soporte de peticiones concurrentes mixtas en distintas escalas de steering (8/8 de paridad exacta verificada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: la ventana de 1M tokens y la KV cache residente de 2,99M tokens permiten mantener conversaciones multi-turno con historiales extensos y documentos adjuntos sin truncar.
- Analisis de documentos e imagenes: la vision nativa Pixtral con `image_concurrency = 4` permite procesar capturas, facturas o diagramas junto con texto en un mismo flujo.
- Servidores de inferencia de alta concurrencia: con `max_concurrency = 16` y un pico de decodificacion de 1.570 tok/s a C=16, es adecuado para backends que atienden varias sesiones simultaneas sobre 4 GPUs de 96 GB.
- Despliegue dual stock/WARMIND en un unico servidor: el interruptor DUO permite ofrecer el modelo stock a clientes con requisitos de moderacion y el modo WARMIND a clientes internos de investigacion, sin levantar dos despliegues.
- Investigacion sobre steering y alineacion: la verificacion de paridad (0,0 de deriva de logprob en modo stock, 0/0 de sangrado entre escalas en prefix cache) convierte al core en una plataforma controlada para experimentar con intervenciones de comportamiento.
- Evaluacion de modelos MoE de gran escala en Blackwell: los kernels SM120 y el prefill FP8 (9.672 tok/s a 32K y 9.295 tok/s a 128K) permiten medir rendimiento real de arquitecturas MoE de 422B en hardware de nueva generacion.
- Generacion de codigo y tareas tecnicas de contexto largo: no hay datos especificos de benchmarks de codigo, pero el contexto de 1M tokens y la decodificacion especulativa son adecuados para revision de repositorios completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica telemetria de rendimiento del core:

| Metrica | Native BF16 (este core) | Online MXFP8 (variante hermana) |
|---|---|---|
| Peso cargado | 256,9 GiB (68,58 GiB/GPU) | 245,5 GiB (65,64 GiB/GPU) |
| Arranque | 36,7 s | 29,6 s |
| Capacidad KV residente | 2,99M tokens (102,3 GiB) | 3,34M tokens (114,0 GiB) |
| Prefill 32K (tok/s) | 9.672 | 10.273 |
| Prefill 128K (tok/s) | 9.295 | 9.848 |
| Decode C=1, 0K (tok/s) | 238,4 | 288,6 |
| Decode C=1, 64K (tok/s) | 234,7 | 278,4 |
| Decode C=1, 128K (tok/s) | 233,7 | 269,7 |
| Pico decode C=16 (tok/s) | 1.570 | 1.748 |

Verificaciones DUO publicadas (ambas variantes): modo stock con 0,000000 de deriva maxima de logprob, aislamiento de prefix cache 0/0, lote concurrente mixto 8/8 con paridad exacta, cambio de negativas de 85/100 a 0/100, cordura benigna 19/20 a 19/20, vision Pixtral 12/12 en ambas escalas y estabilidad de hardware con XID_DELTA = 0.

## Requisitos de hardware

- VRAM: 256,94 GiB en total, 68,58 GiB por GPU en configuracion de 4 GPUs.
- GPU requeridas: 4x 96 GB de arquitectura Blackwell SM120 (`gb202-tp4`). El core esta compilado exclusivamente para ese contrato de despliegue.
- No cabe en GPUs de consumo: ni en RTX 4090 (24 GB) ni en RTX 5090 (32 GB). La model card remite a variantes Nano de 95B para 1x o 2x 96 GB y para 2x 32 GB RTX 5090.
- Despliegue: servidor Flare v0.7.7 o superior con `--deployment gb202-tp4`, `--gpus 0,1,2,3` y verificacion de firma Ed25519 mediante `--publisher-keys`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 9.672 tok/s a 32K y 9.295 tok/s a 128K; decode C=1 de 238,4 tok/s a 0K y 233,7 tok/s a 128K; pico de 1.570 tok/s a C=16. Arranque en 36,7 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND NemoChonk Flash-422B DUO (este core) | 422B totales / 24B activos | 1M | Prefill 9.672 tok/s (32K), decode C=1 238,4 tok/s, pico C=16 1.570 tok/s | Apache 2.0 | Hugging Face, formato Flare para 4x 96 GB SM120 |
| WARMIND NemoChonk Flash-422B MXFP8 DUO | 422B totales / 24B activos | 1M | Prefill 10.273 tok/s (32K), decode C=1 288,6 tok/s, pico C=16 1.748 tok/s; +346K de KV | Apache 2.0 | Hugging Face, mismo contrato gb202-tp4 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales / 24B activos | 1M | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| WARMIND NemoChonk Nano-95B DUO | 95B (segun nombre) | no disponible | no disponible | Apache 2.0 (segun coleccion) | Hugging Face, para 1x o 2x 96 GB |

La variante MXFP8 es la alternativa directa dentro de la misma familia: un 21% mas rapida en C=1 segun la model card, con 346K tokens adicionales de KV, a cambio de cuantizacion online en lugar de BF16 nativo.

## Limitaciones y advertencias

- El core esta compilado para un contrato de hardware muy concreto (`gb202-tp4`, 4x 96 GB Blackwell SM120); no es portable a otras configuraciones sin recompilacion.
- La libreria `flare` es propietaria del autor y no se menciona soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama.
- El modo WARMIND (`steering_scale = 1.0`) reduce las negativas de 85/100 a 0/100 segun la model card; es un cambio deliberado de comportamiento que puede implicar riesgos de seguridad y cumplimiento en produccion. El modo stock (`0.0`) es el comportamiento sin modificar.
- El recuento de parametros no esta verificado por la plataforma; no deben inferirse tamanos de pesos o VRAM a partir de el.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia del modelo base no esta indicada en la informacion disponible; el core declara Apache 2.0, pero conviene verificar la licencia del modelo subyacente antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (19 de diciembre de 2026); no hay validacion independiente de la comunidad.
- La verificacion de firma Ed25519 requiere el archivo `publisher.json` del autor; sin el, el despliegue puede rechazarse.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Variante MXFP8: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Variante Nano 95B: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Variante Nano 95B para RTX 5090: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview (referenciado en la model card; no se proporciona URL directa)
