# ichibanm/Qwen4-35B-A3B-XENO

## Resumen

Qwen4-35B-A3B-XENO es una release de pesos comprimidos del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y empaquetado por Romain Abdel-Aal (usuario ichibanm). No se trata de un nuevo modelo ni de un fine-tune: es el checkpoint completo de Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales con 3B activos) reempaquetado tensor a tensor con el codec XENO BF16, que reduce el peso en disco de 113,65 GB a 75,38 GB (66,32 %) manteniendo el payload BF16 bit a bit identico al original.

La propuesta es relevante porque no hay cuantizacion de por medio: los pesos descomprimidos son los originales, verificados por sha256 y memcmp por tensor, de modo que no existe perdida de perplejidad a cambio de la reduccion de espacio. El repositorio incluye los 33 shards en formato `.xnt`, el tokenizer, la configuracion y un loader de streaming con mmap que descomprime directamente en memoria de PyTorch/transformers sin escribir `.safetensors` descomprimidos en disco.

El modelo base es multimodal (pipeline image-text-to-text) y esta publicado bajo licencia Apache-2.0. La release esta pensada para replicacion en hardware de terceros: el autor pide explicitamente que quienes lo prueben reporten resultados de verificacion, tiempos de carga, VRAM pico y throughput.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), segun tags `qwen4_moe` |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno; compresion lossless BF16 (codec XENO, no cuantiza) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors.xnt` (contenedor XNT1, 33 shards); reconstruible a `.safetensors` estandar |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token, con capacidad multimodal image-text-to-text segun los tags del repositorio. Esta release no introduce cambios en los pesos ni en el entrenamiento: es un reempaquetado del checkpoint original de Qwen, por lo que los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) corresponden al modelo base y no se detallan en la informacion disponible.

La innovacion tecnica esta en la capa de compresion. El codec XENO BF16 (version `v0.9.1`, combinacion XENO x SuperSpear) opera tensor a tensor sobre el payload BF16 y registra un sha256 por tensor verificado en el momento del empaquetado; el loader puede re-verificar cualquier shard en carga con `verify=True`. El ratio medido es del 66,32 % sobre el total (113,65 GB a 75,38 GB), con una banda observada por shard del 66,2-67,1 %; el shard 33 pasa de 1.775.812.056 B a 1,19 GB con 617 tensores y 0 discrepancias. El codec incluye kernels SIMD AVX2 para x86_64 y un fallback escalar para Arm64 (DGX Spark / Grace), ademas de un modo opcional de computo en CPU desde RAM comprimida (`XenoV3Linear` Mode 0x07, 72,47-72,54 % de RAM viva; almacenamiento tANS-11 zero-aware al 66,40 %). El loader usa mmap y decodificacion SIMD shard a shard, con 0 B de `.safetensors` descomprimidos escritos en disco.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (segun el tag de pipeline del repositorio).
- Carga con verificacion de integridad bit a bit por tensor (`verify=True`), util para auditoria de pesos.
- Streaming de pesos con mmap directamente a RAM/VRAM sin materializar ficheros intermedios.
- Reconstruccion opcional de shards `.safetensors` estandar para motores de inferencia convencionales.
- Computo opcional en CPU desde pesos BF16 comprimidos en RAM (motor upstream `xeno-2765`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, thinking mode o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Distribucion de checkpoints de gran tamano con menos ancho de banda: el repositorio ocupa 77,9 GB frente a los ~114 GB del checkpoint BF16 original, lo que reduce costes de descarga y almacenamiento en espejos y entornos de investigacion.
- Auditoria de integridad de pesos: el sha256 por tensor y la re-verificacion en carga permiten comprobar que un checkpoint desplegado coincide bit a bit con el original, util en pipelines de validacion de modelos.
- Despliegue en entornos con disco limitado: el loader escribe 0 B de `.safetensors` descomprimidos, de modo que un nodo con GPU grande pero disco reducido puede servir el modelo en streaming.
- Investigacion en compresion lossless de pesos: el repositorio define explicitamente el protocolo de replicacion (GPU/VRAM, resultado de `verify=True`, tiempo de carga, VRAM pico, tokens/s, motor) para que terceros caractericen el codec en hardware distinto.
- Servido en motores estandar tras reconstruccion: `python qwen4_xnt.py unpack --shards 1-33` regenera shards `.safetensors` para vLLM, SGLang u Ollama, integrable en pipelines de despliegue existentes.
- Experimentacion con computo en CPU desde RAM comprimida: el motor upstream permite ejecutar capas lineales sin materializar matrices completas, adecuado para hosts sin GPU suficiente para los ~114 GB de pesos BF16.
- Pruebas parciales en GPU consumer: la verificacion bit a bit es por tensor, por lo que se pueden cargar y validar shards individuales en GPUs de menor VRAM sin ejecutar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de compresion y verificacion:

| Metrica | Resultado |
|---|---|
| Tamano total, 33/33 shards | 113,65 GB a 75,38 GB (66,32 %) |
| Shard 33 | 1.775.812.056 B a 1,19 GB (67,11 %), 617 tensores, 0 discrepancias |
| Banda observada por shard | 66,2-67,1 % |
| Codec generico de fichero (`xeno c`), shard 33 | 93,53 % (el path BF16 por tensor es el que aporta la reduccion del ~33 %) |
| RAM viva, `XenoV3Linear` Mode 0x07 (CPU) | 72,47-72,54 % |
| Almacenamiento tANS-11 zero-aware (CPU) | 66,40 % |
| Tests del motor upstream | 21/21 CTest y 7/7 CI en verde |

## Requisitos de hardware

- Los pesos BF16 descomprimidos ocupan ~114 GB; ejecutar el modelo completo requiere aproximadamente esa cantidad de memoria de dispositivo, por ejemplo una H100 de 141 GB o sharding entre varias GPUs.
- El loader reduce el espacio en disco a 75,38 GB, pero no reduce los pesos una vez decodificados en memoria.
- GPU consumer: no cabe el modelo completo en GPUs de 24-48 GB; es posible cargar y verificar shards individuales (la verificacion es por tensor) y usar el path de CPU con RAM comprimida.
- GPU recomendadas: H100 de 141 GB para el modelo completo en una sola tarjeta; configuraciones multi-GPU para alternativas.
- Despliegue: transformers con el loader incluido (`load_xnt_into_model`), vLLM, SGLang u Ollama tras reconstruir shards estandar con `unpack`.
- CPU: fallback escalar en Arm64 (DGX Spark / Grace) y kernels AVX2 automaticos en x86_64; modo de computo desde RAM comprimida en el motor upstream.
- Latencia y throughput: no disponibles; el autor solicita a la comunidad medir tokens/s con `max_new_tokens=64, batch=1` y reportarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO | 35B totales, 3B activos | no disponible | `.xnt` lossless BF16 (66,32 % del original) | Apache-2.0 | Hugging Face, 388 descargas |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | `.safetensors` BF16 (~114 GB) | Apache-2.0 | Hugging Face |
| Cuantizaciones tipicas del modelo base (GGUF/AWQ/GPTQ) | 35B totales, 3B activos | no disponible | cuantizacion con perdida | segun publicador | no disponible en la informacion proporcionada |

La diferencia clave frente a cuantizaciones es que XENO no altera los pesos: no hay perdida de calidad a cambio de tamano, mientras que las cuantizaciones reducen mucho mas el espacio pero introducen degradacion. Los datos de rendimiento comparado con alternativas no estan disponibles.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: hereda integramente el comportamiento, sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B.
- La compresion reduce disco, no VRAM: ejecutar el modelo completo sigue requiriendo ~114 GB de memoria de dispositivo.
- El codec y el loader son codigo de terceros (`qwen4_xnt.py`, `trust_remote_code=True` en los ejemplos); conviene auditar el codigo antes de usarlo en produccion.
- El fallback Arm64 es escalar y mas lento que los kernels AVX2 de x86_64.
- El rendimiento del loader y del codec no esta caracterizado en hardware distinto al del autor; la release se publica precisamente para replicacion.
- Idiomas soportados y longitud de contexto no estan documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- Solo 2 likes y 388 descargas en el momento de la consulta: ecosistema de validacion muy reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo del codec: https://github.com/bahira/xeno-2765
- Release v0.9.1: https://github.com/bahira/xeno-2765/releases/tag/v0.9.1
- Issues del motor: https://github.com/bahira/xeno-2765/issues
