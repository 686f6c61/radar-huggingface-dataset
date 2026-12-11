# inferRouter/Qwen4-35B-A3B-AWQ-CS-v1

## Resumen

Qwen4-35B-A3B-AWQ-CS-v1 es una cuantización AWQ INT4 de un modelo Qwen4 de arquitectura MoE (mixture of experts) con 35B parámetros nominales y 3B activos por token, empaquetada por InferRouter para servir en una única GPU de consumo. El checkpoint combina el export AWQ asimétrico de Ar4ikov (group-size 128) con las 40 proyecciones QSA en BF16 procedentes del merge checo EuroGEC-QSA de RheinIndustries, de modo que el modelo incorpora capacidad de generación y corrección en checo además del inglés y el chino del modelo base. El resultado es un artefacto de 56.823.261.843 parámetros reales en safetensors, 45,54 GB repartidos en 14 shards y un peso en GPU de 21,01 GiB para la parte textual, con la tabla PLE de n-gramas en FP8 alojada en RAM del host.

La relevancia del modelo es de ingeniería de despliegue: demuestra que un MoE de esta escala puede servirse en una RTX 4090 de 24 GB con vLLM, contexto de 32.768 tokens y un pool de KV cache de entre 59.294 y 90.112 tokens según el formato de caché. Incluye además un manifiesto de build con digests SHA-256 por shard, lo que permite reproducibilidad y auditoría de la mezcla de tensores. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

El modelo está pensado para inferencia de texto en producción con vLLM, no para entrenamiento ni para fine-tuning sobre el propio checkpoint cuantizado. Su nicho son cargas de extracción estructurada y generación en checo sobre hardware de consumo, con métricas medidas en una sola GPU y perfiles de concurrencia C8 y C16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con proyecciones QSA y tabla PLE de n-gramas |
| Parámetros totales | 56.823.261.843 (dato real de safetensors) |
| Parámetros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (máximo configurado en el ejemplo de vLLM) |
| Tipos de cuantización | AWQ INT4 W4A16 asimétrico, group-size 128; QSA en BF16; KV cache en FP8 o NVFP4 |
| Idiomas soportados | cs, en, ru, zh (tags de idioma: cs, en; model card: cs, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards, compressed-tensors), 45,54 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros nominales y 3B activos por token, identificado en los tags como `qwen4_moe`. Sobre esa arquitectura, el export incorpora dos elementos diferenciales: proyecciones QSA (40 tensores `q_proj`, `k_proj`, `v_proj`, `o_proj`) transferidas en BF16 desde el merge EuroGEC-QSA, y una tabla PLE de n-gramas en FP8 que se mantiene en RAM del host y se gestiona mediante la configuración `engram-config` de vLLM con `cpu_offload: true`. Los expertos enrutados están cuantizados en AWQ INT4 W4A16 asimétrico con group-size 128, mientras que el indexer QSA, `lm_head` y el resto de tensores conservan los valores del upstream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El proceso documentado es de mezcla de pesos y cuantización, no de entrenamiento: se parte del export AWQ de Ar4ikov (revisión fijada `aa7f894d`) y del adaptador EuroGEC-QSA de RheinIndustries (revisión fijada `a0701cc2`), y se sustituyen 40 tensores cuyos bytes coinciden exactamente con los del checkpoint NVFP4 CS-v1. El manifiesto `BUILD_MANIFEST.json` registra las revisiones upstream, los 40 cambios de tensor y los digests SHA-256 de cada shard, con SHA-256 del propio manifiesto `b28e96712e77bd2c78b4838c02144acbf02d70173c791fcc4b872354b9575ade`.

## Capacidades

- Generación de texto en checo, inglés, ruso y chino, con especial énfasis en checo por el merge EuroGEC-QSA.
- Extracción estructurada con esquemas JSON estrictos, evaluada sobre 48 prompts de extracción en checo con semilla 42.
- Razonamiento con modo de esfuerzo configurable: el parser `qwen4` y el mapa `--reasoning-effort-map` admiten los niveles `none`, `minimal`, `medium` y `max`, mapeados a off, low, high y xhigh.
- Soporte de decodificación con atención sobre índice disperso (QSA) y caché de índice en FP8.
- Procesamiento por lotes con chunked prefill y cudagraphs completos y parciales en vLLM.
- Capacidad multilingüe limitada a los idiomas declarados; no se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Extracción de campos estructurados en checo: el modelo se evaluó específicamente con 48 prompts de extracción y esquema JSON estricto, obteniendo 31/48 campos exactos con KV FP8 y 34/48 con KV NVFP4 a concurrencia C8, lo que lo hace adecuado para pipelines de parsing documental en ese idioma.
- Servicio de generación de texto en una sola RTX 4090: con 21,01 GiB de pesos en GPU y un pool de KV de 59.294 a 90.112 tokens, permite desplegar un MoE de 35B nominales en hardware de consumo sin clúster.
- Backend OpenAI-compatible mediante vLLM: el ejemplo de servicio expone `127.0.0.1:8000` con API compatible, lo que facilita integrarlo en aplicaciones existentes que ya consumen endpoints de chat completions.
- Procesamiento por lotes de prompts largos: con 8.192 tokens de entrada y 256 de salida sostiene 218,43 tok/s a C8 con KV FP8, útil para resúmenes y análisis de documentos extensos dentro de la ventana de 32.768 tokens.
- Streaming interactivo de baja latencia: con p95 ITL de 10,71 ms en la carga de 8k y KV FP8, es apto para interfaces conversacionales donde la fluidez del token a token importa más que el throughput agregado.
- Corrección gramatical y de estilo en checo: el merge EuroGEC-QSA aporta las proyecciones QSA del adaptador de corrección de errores gramaticales, orientado a tareas de post-edición y normalización de texto checo.
- Despliegue con memoria de host para la tabla PLE: la configuración `engram-config` con `cpu_offload` permite mantener la tabla de n-gramas fuera de la VRAM, liberando espacio para el pool de KV en GPUs de 24 GB.

## Benchmarks y rendimiento

Resultados R30 medidos en una RTX 4090 a 400 W, presupuesto de KV fijo de 820 MiB, una ejecución por perfil. C8 y C16 son concurrencia de cliente; TTFT es tiempo hasta el primer token e ITL la latencia entre tokens.

| Métrica | KV FP8 | KV NVFP4 |
|---|---:|---:|
| Pool de KV | 59.294 tokens | 90.112 tokens |
| VRAM pico | 23.852 MiB | 23.922 MiB |
| 2.048 entrada / 256 salida, C8 | 347,33 tok/s | 405,77 tok/s |
| 2.048 entrada / 256 salida, C16 | 350,18 tok/s | 398,71 tok/s |
| 8.192 entrada / 256 salida, C8 | 218,43 tok/s | 218,01 tok/s |
| 8.192 entrada / 256 salida, C8 · p95 TTFT | 6,62 s | 6,87 s |
| 8.192 entrada / 256 salida, C8 · p95 ITL | 10,71 ms | 105,73 ms |

En extracción checa con esquema JSON estricto y semilla 42, las 48 peticiones se completaron en todas las configuraciones. Los valores de campo exactos fueron 31/48 con KV FP8 y 34/48 con KV NVFP4 a C8, y 30/48 en ambas a C16. La evaluación R30 no cubre diálogo amplio en checo, CERMAT, BBH, visión ni MTP.

## Requisitos de hardware

- VRAM estimada: 21,01 GiB para los pesos textuales en GPU, con VRAM pico medida de 23.852 MiB (KV FP8) y 23.922 MiB (KV NVFP4) sobre una RTX 4090 de 24 GB.
- GPU recomendadas: NVIDIA RTX 4090 de 24 GB es el objetivo validado; no se documentan pruebas en A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 con `--gpu-memory-utilization 0.97` y la tabla PLE en RAM del host.
- Despliegue: vLLM build Qwen4 `0.1.dev26393+gf247de72b`, imagen `vllm/vllm-openai@sha256:5db74326d369be645e368454e81e0fd46e5bc0b383996254838bd776ebcd88ae`, con `--trust-remote-code`, `--language-model-only`, `--enable-chunked-prefill` y Marlin para los expertos enrutados. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Throughput y latencia: 347,33 tok/s (C8) y 350,18 tok/s (C16) en 2k/256 con KV FP8; 405,77 tok/s (C8) y 398,71 tok/s (C16) con KV NVFP4; p95 TTFT de 6,62 s y p95 ITL de 10,71 ms en 8k/256 a C8 con KV FP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-CS-v1 | 56,8B totales, 3B activos | 32.768 | Apache 2.0 | Hugging Face, vLLM | Cuantización AWQ INT4 W4A16 con merge checo; 2.458 descargas |
| Qwen4-35B-A3B-NVFP4-CS-v1 | no disponible | no disponible | Apache 2.0 | Hugging Face | Mismo merge CS-v1 en formato NVFP4; los bytes de los 40 tensores QSA coinciden |
| Qwen4-35B-A3B-FP8-CS-v1 | no disponible | no disponible | Apache 2.0 | Hugging Face | Mismo merge CS-v1 en FP8 |
| Qwen4-35B-A3B-BF16-CS-v1 | no disponible | no disponible | Apache 2.0 | Hugging Face | Mismo merge CS-v1 en BF16, sin cuantización |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La evaluación R30 se limita a extracción estructurada en checo y a cargas de texto; no cubre diálogo amplio en checo, CERMAT, BBH, visión ni MTP, por lo que el rendimiento en esas tareas es desconocido.
- El contexto máximo probado es de 32.768 tokens; no se documenta soporte de ventanas mayores en este checkpoint.
- La tabla PLE de n-gramas requiere offload a RAM del host (`cpu_offload: true`), lo que introduce dependencia de la memoria del sistema y del soporte específico de la build de vLLM.
- El checkpoint requiere `--trust-remote-code` y una build concreta de vLLM; no es directamente portable a otros motores de inferencia sin conversión.
- El cambio de `--kv-cache-dtype` de FP8 a NVFP4 altera el formato de caché y degrada el p95 ITL en la carga de 8k de 10,71 ms a 105,73 ms, por lo que la elección de caché afecta a la fluidez del streaming.
- La precisión en extracción estructurada es parcial (31/48 y 34/48 campos exactos), lo que exige validación posterior en producción.
- Los idiomas declarados son checo, inglés, ruso y chino; no se garantiza calidad en otras lenguas.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un modelo base de Qwen y de adaptadores de terceros cuyas condiciones deben verificarse en sus repositorios originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inferRouter/Qwen4-35B-A3B-AWQ-CS-v1
- Release de pesos: https://huggingface.co/inferRouter/Qwen4-35B-A3B-AWQ-CS-v1/tree/b4a0e60475cc6f6409dbe9ae19d12379eefd12ae
- Variante NVFP4: https://huggingface.co/inferRouter/Qwen4-35B-A3B-NVFP4-CS-v1
- Variante FP8: https://huggingface.co/inferRouter/Qwen4-35B-A3B-FP8-CS-v1
- Variante BF16: https://huggingface.co/inferRouter/Qwen4-35B-A3B-BF16-CS-v1
- Base AWQ de Ar4ikov: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM/tree/aa7f894d9af58db35e1a9ca69ffc715ebbce4ac2
- Adaptador EuroGEC-QSA de RheinIndustries: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA/tree/a0701cc293c37a8ef9df51a8253b0cd0001ef351
- InferRouter: https://inferrouter.com/
- Historial de benchmarks: https://inferrouter.com/blog/benchmarky-qwen4-35b-a3b-rtx-5090
