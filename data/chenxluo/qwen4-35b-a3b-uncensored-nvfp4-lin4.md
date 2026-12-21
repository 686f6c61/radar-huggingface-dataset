# chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4-lin4 es un checkpoint cuantizado en NVFP4 derivado de benthecarman/Qwen4-35B-A3B-uncensored-NVFP4, que a su vez parte de un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura 35B-A3B). El autor, chenxluo, aplica cuantizacion RTN (round-to-nearest) W4A4 en formato NVFP4 a las 321 proyecciones lineales que el checkpoint upstream mantenia en BF16, incluyendo las proyecciones de atencion, GDN, indexador, experto compartido y `lm_head`.

El modelo es multimodal (pipeline image-text-to-text), esta "abliterated" (sin rechazos) y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que reduce el peso en GPU de 23,2 GiB a 20,6 GiB y multiplica el espacio de cache KV disponible (de 106.105 a 199.338 tokens en una RTX 5090 de 32 GB), con mejoras de throughput de hasta el 59% en decodificacion. Requiere kernels NVFP4, disponibles exclusivamente en GPUs Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4ExpForConditionalGeneration, model_type qwen4_exp) con cabezal MTP y torre de vision |
| Parametros totales | 35B (segun nomenclatura del ID; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del ID; recuento sin verificar) |
| Longitud de contexto | No disponible en la model card; configurado a 16.384 tokens en la evaluacion del autor |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16, escalas de bloque e4m3) en lineales; expertos en NVFP4 W4A4 y PLE en FP8 (heredados del upstream) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 44,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del checkpoint upstream: un transformer de mezcla de expertos con 35B parametros totales y 3B activos, torre de vision para entrada image-text-to-text, cabezal MTP (multi-token prediction) y una tabla PLE (probablemente parameter-level embeddings) en FP8. El checkpoint upstream ya incluia la modificacion "abliterated", que elimina los mecanismos de rechazo del modelo original.

La contribucion de este checkpoint es exclusivamente de cuantizacion: se aplica RTN sin calibracion a 321 proyecciones lineales que el upstream dejaba en BF16 (proyecciones de atencion, GDN, indexador, experto compartido y `lm_head`), con 16 pesos por grupo, escalas de bloque e4m3 y escala global `amax / 448 / 6`. Las shards que vLLM carga en una misma lineal comparten la mayor escala global del grupo. El script `rtn_nvfp4.py` incluido en el repositorio reproduce el proceso en unos 80 segundos en una RTX 5090. El resto de tensores (expertos, tabla PLE, torre de vision, cabezal MTP, tokenizer) son identicos byte a byte al upstream.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, anotacion estructurada con esquemas JSON.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen4; no evaluadas en este checkpoint).
- Salida estructurada mediante JSON schemas (usada en la evaluacion del autor).
- Modo sin censura (abliterated): no rechaza peticiones sobre contenido explicito, incluyendo contenido sexual explicito en imagenes y texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Anotacion y captioning de imagenes a escala: el checkpoint fue evaluado precisamente en un pipeline de anotacion de imagenes con 1.960 peticiones estructuradas con JSON schemas y 64 peticiones en vuelo, alcanzando 13,9 peticiones/s frente a 8,9 del upstream. Es adecuado por su soporte multimodal y su salida estructurada.
- Servicio de inferencia multimodal de alto throughput en Blackwell: con 2.730 tokens/s de salida a 48 peticiones en vuelo en una RTX 5090, es apto para servir cargas concurrentes de vision-lenguaje en una sola GPU consumer de gama alta.
- Procesamiento de documentos con contexto largo: los 199.338 tokens de cache KV disponibles en 32 GB permiten mantener conversaciones o documentos extensos en memoria sin offloading.
- Generacion de contenido para adultos: el modelo esta explicitamente orientado a contenido para adultos sin rechazos; aplicaciones de ficcion, roleplay o generacion de descripciones explicitas.
- Investigacion sobre cuantizacion NVFP4: el script `rtn_nvfp4.py` y la receta documentada permiten reproducir y estudiar el impacto de cuantizar lineales en BF16 a NVFP4 W4A4 con perdida medida de 0,042 NLL/token.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated con comportamiento documentado frente a un "refusal pack" de 116 imagenes, sirve para estudiar la eficacia de mecanismos de rechazo en modelos multimodales.
- Despliegue con vLLM en produccion: compatible con `vllm serve --quantization modelopt_mixed`, prefix caching y CUDA graphs de prefill, lo que facilita su integracion en stacks de serving existentes.

## Benchmarks y rendimiento

El autor publica mediciones de calidad (teacher-forced sobre 240 respuestas grabadas de un pipeline de anotacion de imagenes, 36k tokens, sin imagen como contexto) y de rendimiento en una RTX 5090 (32 GB, 575 W) con vLLM 0.35.0:

| Metrica | Upstream | Este checkpoint |
|---|---|---|
| NLL / token | 0,809 | 0,851 |
| Top-1 | 79,9% | 78,4% |
| Modelo en GPU | 23,2 GiB | 20,6 GiB |
| Cache KV | 106.105 tokens | 199.338 tokens |
| Tokens/s salida (1024 in / 256 out), 8 en vuelo | 879 | 1.126 |
| Tokens/s salida, 16 en vuelo | 1.382 | 1.795 |
| Tokens/s salida, 32 en vuelo | 1.689 | 2.468 |
| Tokens/s salida, 48 en vuelo | 1.718 | 2.730 |
| Paso de decodificacion a 16 tokens | 10,00 ms | 8,17 ms |
| Paso de decodificacion a 32 tokens | 11,28 ms | 9,06 ms |
| Captioning de imagenes (64 en vuelo) | 8,9 req/s | 13,9 req/s |

En el "refusal pack" (116 imagenes), ninguno de los dos modelos rechaza; el contenido explicito se nombra en 10 de las 90 imagenes pertinentes en ambos casos. Las descripciones son un 7% mas cortas en este checkpoint. No se publicaron resultados de lm-eval ni de la pipeline completa.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,6 GiB de pesos en GPU segun la medicion del autor en RTX 5090 con `--max-model-len 16384` y cache KV en FP8 (indexer) y bfloat16 (mamba-ssm).
- GPUs compatibles: exclusivamente Blackwell para los kernels NVFP4 (RTX 5090, RTX PRO 6000, B200, DGX Spark). No hay kernels NVFP4 para arquitecturas anteriores.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con `--gpu-memory-utilization 0.95` (o 0.97 con captura de la torre de vision).
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_mixed --trust-remote-code`; el autor usa un fork propio (chenxluo/vllm, rama `mgbc`, parche 0002) con `VLLM_MARLIN_USE_ATOMIC_ADD=1`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de decodificacion de 8,17 ms a 16 tokens y 9,06 ms a 32 tokens; hasta 2.730 tokens/s de salida a 48 peticiones en vuelo; 13,9 a 15,1 peticiones/s en captioning con 64 en vuelo (la segunda cifra con padding de prompts a multiplo de pagina KV y captura CUDA graph de la torre de vision).
- Ajustes recomendados: `--compilation-config.max_prefill_cudagraph_capture_tokens 4096` para captioning; `--enable-prefix-caching --disable-extensible-kv-cache --mamba-ssm-cache-dtype bfloat16 --attention-config.indexer_kv_dtype fp8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4 | 35B totales / 3B activos (sin verificar) | No disponible (16.384 en evaluacion) | NVFP4 W4A4 en lineales + expertos, PLE FP8 | Apache 2.0 | Hugging Face, 56 descargas |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 35B totales / 3B activos (sin verificar) | No disponible | Expertos NVFP4 W4A4, PLE FP8, lineales en BF16 | Apache 2.0 | Hugging Face (upstream) |
| Qwen4-35B-A3B (base, censurado) | 35B totales / 3B activos (sin verificar) | No disponible | BF16 (presumible) | No disponible | No disponible en la informacion |

Frente al upstream, este checkpoint reduce el peso en GPU un 11% (23,2 a 20,6 GiB), casi duplica la cache KV y mejora el throughput entre un 28% y un 59%, a costa de 0,042 NLL/token y 1,5 puntos de top-1. Frente al Qwen4 base, la diferencia principal es la eliminacion de rechazos y la cuantizacion NVFP4.

## Limitaciones y advertencias

- Contenido explicito: es un modelo abliterated que describe contenido sexual explicito en lugar de rechazarlo; solo apto para adultos y con responsabilidad del usuario sobre su uso.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion W4A4 introduce degradacion medible (0,042 NLL/token, -1,5 puntos top-1) que puede aumentar en tareas fuera de la distribucion evaluada.
- Restriccion de hardware: los kernels NVFP4 solo existen en Blackwell; el modelo no es ejecutable en GPUs Ampere, Ada ni Hopper sin reconvertir pesos.
- Dependencia de un fork de vLLM: las cifras publicadas requieren el fork chenxluo/vllm (rama `mgbc`, parche 0002) y vLLM 0.35.0; el comportamiento en vLLM upstream no esta documentado.
- Evaluacion limitada: solo se midio calidad teacher-forced en 240 respuestas de un pipeline concreto y un refusal pack; no hay lm-eval ni evaluacion de la pipeline completa.
- Idiomas soportados no documentados; no hay garantia de rendimiento multilingue.
- El recuento de parametros del ID (35B-A3B) no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede estar sujeto a normativa sobre material para adultos y a las politicas de la plataforma de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/chenxluo/Qwen4-35B-A3B-uncensored-NVFP4-lin4
- Modelo base (upstream): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Fork de vLLM del autor: https://github.com/chenxluo/vllm (rama `mgbc`)
- Script de reproduccion: `rtn_nvfp4.py` en el repositorio del modelo
- Model card upstream conservada: `README-upstream.md` en el repositorio del modelo
