# Dat-Ng/Fillertuned-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-v2

## Resumen

Fillertuned-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-v2 es una exportación cuantizada en NVFP4 de un fine-tune del modelo NVIDIA Nemotron-3.5-Transcribe-30B-A4B, publicado por el usuario Dat-Ng en Hugging Face. El modelo base es un sistema de transcripción de voz de NVIDIA con un decoder mixto de expertos (MoE) de 30B parámetros y 4B activos (A4B), combinado con el front end de audio "Transcribe" de la familia Nemotron. Esta versión concreta aplica una cuantización de precisión mixta mediante ModelOpt, siguiendo el esquema de la propia release NVFP4 de NVIDIA.

El interés de esta ficha reside en dos aspectos. Por un lado, la cuantización NVFP4 reduce el peso del decoder a 4 bits de coma flotante, con proyecciones Mamba en FP8 y cabezas de audio en FP8/BF16, lo que permite servir un modelo de transcripción de gran tamaño en una sola GPU con un consumo de memoria contenido. Por otro lado, la model card documenta con inusual detalle el comportamiento de determinismo del motor vLLM: identifica el kernel de expertos FlashInfer CUTLASS NVFP4 como fuente de variación entre peticiones idénticas y demuestra que el backend `cutlass` de VLLM restaura la reproducibilidad (1.522 de 1.522 peticiones idénticas en un conjunto de 80 clips).

El repositorio ocupa 21,6 GB y contiene los pesos en safetensors junto con los artefactos auxiliares (encoder de percepción, cabeza CTC en BF16, cabeza MTP en FP8). La licencia es OpenMDW-1.1, la misma del modelo base de NVIDIA. El pipeline no está declarado en la ficha de Hugging Face, aunque la arquitectura `nemo_speechlm` y la configuración de servicio apuntan a un uso de reconocimiento automático de voz (ASR) con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder MoE (A4B) con proyecciones Mamba y front end de audio Transcribe; arquitectura `nemo_speechlm` |
| Parametros totales | 18.710.697.253 (según safetensors); el nombre comercial indica 30B |
| Parametros activos | 4B (variante A4B) |
| Longitud de contexto | 65.536 tokens (`--max-model-len 65536` en la configuración de servicio) |
| Tipos de cuantizacion | NVFP4 (decoder), FP8 (proyecciones Mamba in/out, encoder de audio, cabeza MTP, KV cache), BF16 (cabeza CTC) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (dos shards del decoder, `perception.safetensors`, `model-ctc-bf16.safetensors`, `model-mtp-fp8.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint NVIDIA Nemotron-3.5-Transcribe-30B-A4B. La arquitectura combina un decoder de mezcla de expertos con 30B parámetros totales y 4B activos por token, proyecciones Mamba (con backend FlashInfer y modo de caché `none` en la configuración documentada) y un front end de audio específico para transcripción. Incluye una cabeza CTC en BF16 para alineamiento temporal y una cabeza MTP (multi-token prediction) en FP8, lo que sugiere soporte de decodificación especulativa mediante el draft DFlash2 de NVIDIA.

La cuantización sigue el esquema NVFP4 de ModelOpt: pesos del decoder en NVFP4, proyecciones Mamba de entrada y salida en FP8, encoder de audio y cabeza MTP en FP8, y cabeza CTC preservada en BF16. La KV cache se sirve en FP8, pero requiere selección explícita (`--kv-cache-dtype fp8`), ya que el valor `auto` no la activa. No se dispone de información sobre el dataset de fine-tune, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; la model card se centra en el layout de precisión y en la reproducibilidad del servicio.

La innovación técnica más destacable documentada es el análisis de determinismo: la variación entre peticiones idénticas (1 a 4 nats en logprobs del texto de instrucción fijo) se atribuye al kernel de expertos FlashInfer CUTLASS NVFP4, y se elimina seleccionando explícitamente `--moe-backend cutlass`. Otras palancas probadas (desactivar DFlash2, `--enforce-eager`, flags deterministas de torch, backends triton o marlin) no eliminaron la variación; `VLLM_BATCH_INVARIANT=1` no es utilizable porque vLLM rechaza el arranque con MAMBA2_ATTN.

## Capacidades

- Transcripción de audio a texto (ASR) con el front end Transcribe y contexto de hasta 65.536 tokens.
- Procesamiento de audio de larga duración: la configuración de servicio admite clips de hasta 180 MB y decodificación de audio de hasta 3.600 segundos (`VLLM_MAX_AUDIO_DECODE_DURATION_S=3600`).
- Procesamiento multi-audio por prompt: hasta 6 elementos de audio (`--limit-mm-per-prompt '{"audio":{"count":6,...}}'`).
- Alineamiento temporal mediante cabeza CTC (desactivable vía `--hf-overrides '{"ctc_timestamps":{"enabled":false}}'` cuando se usa decodificación especulativa DFlash2, que no soporta timestamps por palabra).
- Decodificación especulativa con draft DFlash2 (7 tokens especulativos) para acelerar la generación.
- Parser de razonamiento `nemotron_v3` disponible en el motor de servicio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio de hasta una hora por clip y mantener contexto de 65.536 tokens, lo que permite transcribir sesiones completas y generar resúmenes en la misma pasada sin trocear el audio.
- Subtitulado y alineamiento temporal: la cabeza CTC en BF16 permite obtener marcas de tiempo por palabra o segmento, adecuado para generar subtítulos sincronizados en pipelines de postproducción.
- Atención al cliente con voz: integrado en un servicio vLLM con `--max-num-seqs 16`, puede gestionar varias conversaciones de voz concurrentes con transcripción en tiempo casi real y contexto multi-turno.
- Análisis de llamadas y cumplimiento normativo: la ventana de contexto larga y el procesamiento multi-audio (hasta 6 clips por prompt) permiten analizar grabaciones completas de llamadas y extraer entidades o incidencias en una sola inferencia.
- Investigación en ASR: el detalle de determinismo y la configuración de kernels documentada lo convierten en una base reproducible para experimentos que requieran resultados idénticos entre ejecuciones, algo poco habitual en modelos cuantizados.
- Despliegue en una sola GPU: con `--gpu-memory-utilization 0.30` y KV cache de 2 GiB en FP8, el modelo cabe en GPUs de gama alta de un solo dispositivo, lo que facilita entornos de inferencia con presupuesto de memoria ajustado.
- Generación de transcripciones en lote con decodificación especulativa: el draft DFlash2 con 7 tokens especulativos acelera el throughput en cargas de trabajo de transcripción masiva donde los timestamps no son necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de determinismo: en un conjunto de 80 clips con seis pasadas idénticas, el backend `--moe-backend cutlass` produjo 1.522 de 1.522 peticiones idénticas, mientras que otras configuraciones dejaron entre 37 y 45 clips con variación.

## Requisitos de hardware

- VRAM estimada: el repo pesa 21,6 GB; con `--gpu-memory-utilization 0.30` y `--kv-cache-memory-bytes 2147483648` (2 GiB) la configuración documentada sugiere un consumo efectivo en torno a 24-30 GB, dependiendo de la GPU y del número de secuencias.
- GPU recomendadas: una sola GPU de gama alta con al menos 24-32 GB de VRAM; la configuración de referencia usa `--max-num-seqs 16` y `--max-model-len 65536`.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización NVFP4 y límites de contexto reducidos, aunque no está confirmado en la información disponible; en GPUs de 16 GB no es viable con la configuración documentada.
- Opciones de despliegue: vLLM con el plugin `nemo_speechlm` (`VLLM_PLUGINS=nemo_speechlm`), backend Mamba FlashInfer, backend MoE CUTLASS y decodificación especulativa DFlash2. Requiere `--trust-remote-code` y un logits processor externo (`script_mask_logits_processor:ScriptMaskLogitsProcessor`) en el `PYTHONPATH`.
- Latencia y throughput: no disponible. La decodificación especulativa con 7 tokens y el procesamiento por chunks (`--enable-chunked-prefill`) están orientados a mejorar el throughput en audio largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fillertuned-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-v2 | 18,7B reales (30B nominales, 4B activos) | 65.536 | NVFP4 + FP8 + BF16 | OpenMDW-1.1 | Hugging Face (16 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (base) | 30B (4B activos) | no disponible | BF16 (presumiblemente) | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| Whisper large-v3 | ~1,55B | 30 s por ventana | FP16/INT8 | MIT | Hugging Face, OpenAI |
| Otros ASR MoE de gran tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper large-v3 es orientativa: este último es un modelo denso de 1,55B parámetros con ventanas de 30 segundos, mientras que el modelo de la ficha es un MoE de 30B con contexto de 65.536 tokens, lo que cambia radicalmente el régimen de uso (audio largo frente a fragmentos cortos). No se dispone de datos de benchmarks que permitan comparar calidad de transcripción entre ambos.

## Limitaciones y advertencias

- Determinismo dependiente del kernel: sin `--moe-backend cutlass`, peticiones idénticas pueden devolver transcripciones distintas (variación de 1 a 4 nats en logprobs); es imprescindible fijar el backend para producción reproducible.
- Dependencia de un logits processor externo: la configuración documentada requiere `script_mask_logits_processor:ScriptMaskLogitsProcessor` en el `PYTHONPATH`; sin él hay que eliminar también la entrada `--logits-processors`.
- DFlash2 no soporta timestamps por palabra: si se usa decodificación especulativa, hay que desactivar la alineación CTC vía `--hf-overrides`.
- `--kv-cache-dtype fp8` debe seleccionarse explícitamente; `auto` no activa la caché FP8, lo que puede degradar el rendimiento y el uso de memoria.
- `VLLM_BATCH_INVARIANT=1` no es compatible con MAMBA2_ATTN: vLLM rechaza el arranque.
- Licencia OpenMDW-1.1: es una licencia con términos específicos; conviene revisar las condiciones de uso comercial en el enlace oficial antes de desplegar en producción.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- Sesgos y alucinaciones: no hay información específica en la model card; al ser un modelo de transcripción, el riesgo principal es la inserción de texto no presente en el audio, especialmente con audio ruidoso o acentos no representados en el fine-tune.
- Fine-tune de autor individual con 16 descargas y 0 likes: no hay validación comunitaria ni benchmarks independientes que respalden la calidad del fine-tune frente al modelo base de NVIDIA.
- El nombre comercial indica 30B pero los safetensors suman 18,7B parámetros; conviene verificar la discrepancia antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dat-Ng/Fillertuned-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Draft DFlash2: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-DFlash2 (revisión `4172ee5b7bfe55f59e784922878c1bd9bdfeb6ba`)
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NeMo Speech (commit de referencia): `906f17e9df74207ad7c075f7437ac146931fb8c6`
