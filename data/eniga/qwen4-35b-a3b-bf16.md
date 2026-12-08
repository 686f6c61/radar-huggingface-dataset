# eniga/qwen4-35b-a3b-bf16

## Resumen

Qwen4-35B-A3B BF16 (Radiance) es un reempaquetado sin cuantizar del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario eniga el 8 de diciembre de 2026. No se trata de un fine-tune ni de una modificacion de pesos: es una conversion del checkpoint original de Qwen (revision e45bb9529f, release del 7 de diciembre de 2026 con pesos MTP actualizados) a un contenedor propietario del formato Radiance, un servidor de inferencia para GPUs AMD.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. Incluye torre de vision, cabecera MTP (multi-token prediction) nativa en el bloque 40 y una tabla n-gram PLE de 38,2 GiB en bf16. El pipeline declarado es image-text-to-text, con soporte para ingles y chino.

La relevancia de esta publicacion es instrumental: sirve como referencia exacta en bf16 para medir la degradacion de contenedores cuantizados mediante KL divergence, y permite servir el modelo tal cual lo publico Qwen sobre hardware AMD con ROCm. No es un artefacto para uso general: el propio autor advierte que no carga en transformers, vLLM ni llama.cpp, y recomienda su variante IQ8R GPTQ para servicio diario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y cabecera MTP nativa |
| Parametros totales | 35B (aproximado por nomenclatura; no confirmado en la model card) |
| Parametros activos | 3B (aproximado por nomenclatura; no confirmado en la model card) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; el contenedor se planifica con max-ctx 32768 en la conversion y se sirve con max-model-len 500000 |
| Tipos de cuantizacion | Ninguna: bf16 puro (105,8 GiB de pesos). Existe una variante IQ8R GPTQ del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base Qwen4-35B-A3B) |
| Formato de pesos | Contenedor Radiance (.rad), no compatible con safetensors, GGUF ni formatos estandar |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), disenado por Qwen, con 35B parametros totales y 3B activos por token. Incluye una torre de vision para entrada image-text-to-text, una cabecera nativa de multi-token prediction (MTP) situada en el bloque 40 y una tabla n-gram PLE de 38,2 GiB en bf16. El checkpoint repackeado conserva todos los tensores en su dtype original (bf16), incluidos los 31 tensores MTP que Qwen actualizo en la revision del 7 de diciembre de 2026; el tronco, los expertos y la torre de vision son byte-identicos a la revision anterior.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La conversion a Radiance se realizo con la herramienta rad-convert en 81 segundos, usando los limites --max-spec 7, --max-ctx 32768 y --max-tok 2048 como cotas de planificacion offline; sin esos limites el conversor planifica para el contexto completo de 1M y rechaza la operacion. La innovacion tecnica destacable del contenedor es la posibilidad de activar RADIANCE_HC_QUANT_E4M3=1, que redondea las matrices de mezcla de hiperconexion a E4M3 en carga, con un coste de KL 0.025 frente al fichero sin modificar y una ganancia del 9 % en decodificacion de un solo stream.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Razonamiento matematico: el autor reporta GSM8K de 99 sobre 100 preguntas con temperatura 0.
- Decodificacion especulativa nativa mediante la cabecera MTP (num-speculative-tokens 2 en la configuracion de servicio).
- Soporte de contexto largo: el modelo base admite hasta 1M tokens; el contenedor se sirve con max-model-len 500000.
- Capacidades multimodales heredadas del modelo base Qwen4-35B-A3B.
- No se dispone de informacion sobre tool calling, function calling ni comportamiento agentico en la model card proporcionada.

## Casos de uso

- Referencia de calibracion KL: el fichero sirve para grabar una referencia de vocabulario completo (kld-record, 53 GB para 102.000 posiciones) contra la que se puntuan otros contenedores cuantizados con kld-ref. Es el uso principal declarado por el autor y el que respalda las cifras KL de la variante IQ8R.
- Servicio exacto del modelo tal como lo publico Qwen: cuando se necesita reproducir bit a bit el comportamiento del checkpoint original, este contenedor evita cualquier perdida por cuantizacion.
- Evaluacion de hardware AMD en ROCm: permite medir el rendimiento real de Qwen4-35B-A3B sobre GPUs Radeon AI PRO R9700 con Radiance 2.6.0, con decodificacion de 143 t/s y TTFT p50 de 66 ms en la configuracion reportada.
- Pruebas de decodificacion especulativa: al incluir la cabecera MTP nativa, sirve para validar pipelines de speculative decoding con 2 tokens especulativos sobre el modelo completo.
- Benchmarking multimodal: al conservar la torre de vision, se puede usar como baseline bf16 en tareas image-text-to-text antes de evaluar variantes cuantizadas.
- Verificacion de integridad de conversiones: el SHA-256 publicado y la conservacion byte-identica del tronco permiten auditar que un proceso de repackeo no altera los pesos.

## Benchmarks y rendimiento

Mediciones del autor sobre dos AMD Radeon AI PRO R9700 (32 GB, power cap 210 W, sin PCIe peer-to-peer), Radiance 2.6.0, benchmark BetterBench quick a 16 secuencias, sin peticiones fallidas.

| Metrica | Este fichero | Con RADIANCE_HC_QUANT_E4M3=1 | IQ8R GPTQ (DFlash2) |
|---|---:|---:|---:|
| Decodificacion (t/s) | 143 | 157 | 319 |
| Concurrencia 1 / 2 / 4 / 8 (t/s) | 136 / 202 / 291 / 375 | 148 / 214 / 307 / 378 | 295 / 430 / 600 / 808 |
| TTFT p50 (ms) | 66 | 69 | 38 |
| Prefill 2k / 64k (t/s) | 6.7k / 8.5k | 6.7k / 8.5k | 11.8k / 10.9k |
| GSM8K (100, temp 0) | 99 | no disponible | 99 |

El autor indica que la variante IQ8R GPTQ queda a menos del 0,05 % de perplejidad respecto a este fichero y es aproximadamente 2,3 veces mas rapida en dos tarjetas de 32 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM: 105,8 GiB de pesos en bf16; no cabe en dos tarjetas de 32 GB. Los expertos enrutados que no caben permanecen en memoria host fijada (pinned) y la tabla n-gram se lee de disco.
- GPUs recomendadas: dos AMD Radeon AI PRO R9700 (32 GB) segun la configuracion medida por el autor, con ROCm. No se documenta soporte para NVIDIA.
- GPU de consumo: no cabe en ninguna GPU de consumo actual por el tamano del checkpoint.
- Memoria host: unos 70 GB de RAM libre para el pool y el embedding fijado; con el pool por defecto o ngram-placement: ram el servidor aborta con "out of memory" en una maquina de 128 GB.
- Despliegue: exclusivamente mediante Radiance 2.6.0 (servidor de inferencia para AMD GPUs). No carga en transformers, vLLM ni llama.cpp.
- Configuracion de servicio: tp 2, placement expert_tiered, host-pool-mib 65536, weights-disk-tier true, ngram-placement disk, max-num-seqs 16, max-model-len 500000, kv-cache-dtype i6r, checkpoint-slots 32, num-speculative-tokens 2.
- Latencia y throughput: decodificacion de 143 t/s (157 con E4M3), TTFT p50 de 66 ms, prefill de 6,7k t/s a 2k y 8,5k t/s a 64k en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion (t/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (bf16 Radiance) | 35B totales / 3B activos | hasta 500k en servicio; 1M en base | 143 | Apache-2.0 | Radiance unicamente |
| eniga/qwen4-35b-a3b-iq8r-gptq | 35B totales / 3B activos | no disponible | 319 | Apache-2.0 | Radiance (DFlash2) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | no disponible | Apache-2.0 | Ecosistema estandar (transformers, vLLM, llama.cpp) |

La variante IQ8R GPTQ del mismo autor es la alternativa directa: misma perplejidad practicamente, 2,3 veces mas rapida y con soporte de decodificacion DFlash2. El checkpoint base de Qwen ofrece la misma arquitectura con compatibilidad de herramientas estandar, a costa de no estar disponible en formato Radiance.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: los pesos son de Qwen, reempaquetados sin cambios; cualquier sesgo o limitacion del modelo base aplica integramente.
- Formato propietario: el fichero .rad no carga en transformers, vLLM ni llama.cpp, lo que limita su uso a Radiance sobre AMD.
- Requisitos de memoria severos: 105,8 GiB de pesos, ~70 GB de RAM host libre y lectura de la tabla n-gram desde disco; no cabe en GPUs de consumo.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta documentado.
- La activacion de RADIANCE_HC_QUANT_E4M3=1 introduce un error de KL 0.025 (top-1 94,9 %, perplejidad x1.0008) y deja de ser una referencia exacta.
- El autor recomienda explicitamente no usar este fichero para servicio diario, sino la variante IQ8R GPTQ.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y la model card de Qwen sigue aplicando.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eniga/qwen4-35b-a3b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Variante cuantizada recomendada: https://huggingface.co/eniga/qwen4-35b-a3b-iq8r-gptq
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
