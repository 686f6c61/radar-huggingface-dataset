# kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3-FP8-PLE

## Resumen

Qwen4-35B-A3B-OBLITERATED-EXLR8-K3-FP8-PLE es una cuantizacion del checkpoint comunitario OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, publicada por el usuario kethcode. Se trata de una variante de la familia Qwen4 con arquitectura Mixture of Experts (MoE), 35.000 millones de parametros totales y 3.000 millones activos por token, que ademas incorpora torre de vision (pipeline image-text-to-text). El autor aplica cuantizacion EXLR8 de 3 bits a los expertos enrutados en las 40 capas MoE y almacena la tabla de embeddings n-gram (PLE, probablemente "parallel look-up embedding") en FP8 escalado.

La relevancia de esta publicacion es fundamentalmente practica: reduce el peso del repositorio a 41,04 GB y permite ejecutar el modelo en una GPU de consumo de 24 GiB (RTX 3090) mediante el runtime Tessera v0.6.4, con contexto de 2.048 tokens y KV cache en FP8. El cambio respecto a la release K3 con tabla BF16 consiste unicamente en el almacenamiento de la tabla PLE, que pasa de 40,96 GB a 20,48 GB, manteniendo pesos densos, expertos enrutados, torre de vision, tokenizer y cabeza MTP nativa.

No obstante, el propio autor documenta que el modelo es experimental: en sus pruebas, ambos builds (BF16 y FP8) superaron solo 5 de 12 comprobaciones de formato exacto de chat, y con razonamiento `xhigh` y limite de 1.024 tokens todas las pruebas de prosa agotaron el presupuesto en razonamiento sin emitir respuesta visible. Es, por tanto, un artefacto para evaluacion e investigacion, no para produccion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision y cabeza MTP nativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 2.048 tokens en la configuracion de prueba documentada; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Expertos enrutados en EXLR8 de 3 bits; tabla PLE en FP8 E4M3FN escalado; KV cache FP8; cabeza en int4_g32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards binarios propios del runtime Tessera (`ple/exlr8-ple-L001.bin` y cinco shards FP8), con SHA256SUMS y manifiesto k3 |
| Tamano del repositorio | 41,04 GB |
| Capas MoE | 40 |
| Error de reconstruccion de la tabla PLE | 2,64015% RMS relativo frente al origen BF16 |
| Pesos PLE codificados | 20.480.458.752 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas de expertos enrutados, 35B parametros totales y 3B activos, al que se anade una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) nativa tomada de la revision `849378c8` del checkpoint oficial Qwen/Qwen4-35B-A3B. El modelo base es OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un checkpoint comunitario derivado de Qwen4-35B-A3B; los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta release es exclusivamente de compresion: los 128 tensores de la tabla PLE se leen del checkpoint BF16, se dividen por `0,005126953125` y se redondean al valor E4M3FN mas cercano con desempate a par; el primer shard almacena el multiplicador como escalar BF16. El autor verifica que los 20.480.458.752 pesos codificados coinciden con una conversion independiente y que todos los pesos de origen caben en rango. El resultado es una tabla de la mitad de tamano con un error RMS relativo del 2,64%. Los pesos densos, expertos enrutados, torre de vision, tokenizer y cabeza MTP son identicos a la release K3 original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo `xhigh` (el autor documenta que consume presupuesto de salida de forma intensiva).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text, torre de vision incluida).
- Prediccion multi-token mediante cabeza MTP nativa, orientada a decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modo de razonamiento extendido sugiere uso en tareas de cadena de pensamiento, pero sin garantias de formato.
- Salida en formatos estructurados (numeros, JSON): posible, aunque el autor advierte que puede venir envuelta en Markdown y romper parsers estrictos.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para medir el impacto de EXLR8 de 3 bits y FP8 en la tabla PLE sobre la calidad de respuesta, comparando contra la release K3 con tabla BF16 (62 de 500 respuestas cambiadas en el test del autor).
- Inferencia en GPU de consumo: con 41 GB de repositorio y configuracion de 2.048 tokens, KV cache FP8 y cabeza int4_g32, permite ejecutar un MoE de 35B en una RTX 3090 de 24 GiB mediante Tessera, algo inviable con el checkpoint BF16 completo.
- Investigacion sobre embeddings n-gram: la tabla PLE es el objeto del experimento, por lo que el modelo es adecuado para estudiar el efecto de la precision de esta tabla en tareas de recuperacion y generacion.
- Pruebas de robustez de parsers en pipelines: dado que el autor documenta salidas envueltas en Markdown que rompen parsers estrictos, sirve para validar capas de post-procesado y extraccion estructurada antes de adoptar modelos mayores.
- Desarrollo de prototipos multimodales en local: la torre de vision incluida permite experimentar con tareas image-text-to-text en hardware de gama alta de consumo, sin depender de APIs.
- Benchmarking de runtimes: util para comparar el rendimiento de Tessera v0.6.4 frente a otras alternativas (llama.cpp, vLLM) en un modelo MoE cuantizado, usando las cifras de throughput publicadas como referencia.
- Analisis de decodificacion especulativa: la cabeza MTP nativa permite estudiar el impacto de la prediccion multi-token en latencia y throughput en un modelo de este tamano.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento son internos del runtime:

| Metrica | Tabla BF16 | Tabla FP8 | Variacion |
|---|---|---|---|
| Prosa natural (tokens/s) | 212,43 | 213,88 | +0,7% |
| Decodificacion mixta (tokens/s) | 251,70 | 239,37 | -4,9% |
| Respuestas cambiadas en 500 prompts de opcion multiple | referencia | 62 | 12,4% |
| Comprobaciones de formato exacto superadas | 5 de 12 | 5 de 12 | sin cambio |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor prueba en una RTX 3090 de 24 GiB con contexto de 2.048 tokens, KV cache FP8 y cabeza int4_g32. El repositorio ocupa 41,04 GB, por lo que la carga requiere gestion de memoria fuera de VRAM o el esquema de offload del runtime Tessera.
- GPU recomendadas: RTX 3090 (24 GiB) validada por el autor; A100 y H100 no estan documentadas para esta release concreta.
- GPU de consumo: si cabe en RTX 3090 con la configuracion indicada; el resto de consumer GPUs no esta documentado.
- Despliegue: Tessera v0.6.4 es el runtime validado (`tesserax --model ./qwen4-k3-fp8-ple serve --manifest k3 --max-model-len 2048 --slots 1 --kv-dtype fp8 --head-dtype int4_g32`). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput: 213,88 tokens/s en prosa natural y 239,37 tokens/s en decodificacion mixta sobre un build ajustado de RTX 3090 con cabeza MTP distinta.
- Advertencia de descarga: es necesario descargar en un directorio limpio; un `ple/exlr8-ple-L001.bin` residual de la release BF16 sobrescribe los cinco shards FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-EXLR8-K3-FP8-PLE | 35B | 3B | 2.048 tokens (config. probada) | Apache 2.0 | Hugging Face, runtime Tessera |
| Qwen4-35B-A3B-OBLITERATED-EXLR8-K3 (tabla BF16) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B | 3B | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia; no se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de formato deficiente: solo 5 de 12 comprobaciones de chat en formato exacto superadas en ambos builds, segun el autor.
- Riesgo de respuestas vacias en modo de razonamiento: con `xhigh` y limite de 1.024 tokens, las seis pruebas de prosa agotaron el presupuesto en razonamiento sin respuesta visible.
- Salidas envueltas en Markdown: numeros o JSON pueden venir con formato Markdown, rompiendo parsers estrictos.
- Deriva de respuestas: 62 de 500 prompts de opcion multiple cambian de respuesta respecto a la tabla BF16, lo que indica sensibilidad a la cuantizacion.
- Error de reconstruccion de la tabla PLE del 2,64% RMS relativo; todos los pesos estan en rango, pero la perdida es medible.
- Contexto limitado en la configuracion validada (2.048 tokens); el contexto nativo no esta documentado.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Tool calling y uso en agentes no documentados.
- Modelo comunitario derivado de un checkpoint "OBLITERATED" no oficial: no hay garantia de equivalencia funcional con Qwen4-35B-A3B original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones anteriores desaconsejan produccion sin evaluacion previa.
- Riesgo de alucinacion: no cuantificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3-FP8-PLE
- Release K3 con tabla BF16: https://huggingface.co/kethcode/Qwen4-35B-A3B-OBLITERATED-EXLR8-K3
- Checkpoint base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/tree/e933657bd3d583d63f6f45333f68a47b7f87408f
- Checkpoint oficial Qwen4-35B-A3B (revision 849378c8): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime Tessera v0.6.4: https://github.com/kindlingai/tessera/releases/tag/v0.6.4
