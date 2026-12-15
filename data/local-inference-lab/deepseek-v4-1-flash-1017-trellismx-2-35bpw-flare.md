# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE es un paquete de runtime multimodal publicado por local-inference-lab sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. Se trata de una compresion Hybrid TrellisMX a 2,350 bits por peso (2,389 bpw incluyendo escalas CSF inline sin perdida) obtenida mediante destilacion con conciencia de cuantizacion (QAD-v5) de rango completo, que preserva los 384 expertos enrutados por capa (sin poda de expertos) y la vision multimodal completa.

El paquete esta disenado para ejecutarse en el runtime propietario Flare (Rust nativo de NVIDIA, sin Python ni compilacion en tiempo de ejecucion) sobre GPUs SM120 de 96 GB, con soporte unificado para TP=1 y TP=2 sin duplicacion de pesos. No es un checkpoint cuantizado en formatos estandar: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

Su relevancia radica en que demuestra inferencia multimodal de un modelo MoE de gran escala en un unico core gb202 de 370,52 GiB, con cifras de rendimiento verificadas (hasta 1.144 tok/s en decode agregado con C=16 en TP=2) y estrategias de offload jerarquico para estaciones con RAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con 384 expertos enrutados por capa; detalles de la arquitectura base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K tokens verificados en prefill y decode; KV cache de 7,03M tokens (11,8 GiB) en TP=2 resident |
| Tipos de cuantizacion | Hybrid TrellisMX 2,35 bpw (2,389 bpw con escalas CSF inline); formatos e2m1, e4m3, mxfp8, nvfp4, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime Flare propietario (revision `gb202`, core de 370,52 GiB); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 384 expertos enrutados por capa. Esta publicacion no contiene el checkpoint original, sino un core de runtime comprimido a 2,35 bpw mediante Hybrid TrellisMX, con escalas CSF inline sin perdida y destilacion con conciencia de cuantizacion QAD-v5 de rango completo que conserva todos los expertos y la torre de vision completa. El core unificado usa pesos compartidos con LCM=2 canonico, de modo que TP=1 y TP=2 no duplican pesos.

El runtime Flare emplea kernels SM120 optimizados (integraciones de flashinfer y hyperflare-recipes), chunks de prefill de 8.192 tokens, muestreo con paralelismo de vocabulario y, en configuraciones con offload, swap DEV_TO_HOST de dos niveles, colocacion disjunta de expertos en RAM y un predictor de expertos V3 aprendido. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modalidad image-text-to-text (multimodal con vision).
- Procesamiento de imagenes junto con texto en una unica peticion.
- Contexto largo verificado hasta 128K tokens.
- Decodificacion por lotes concurrentes (C=1 hasta C=16) con throughput agregado escalable.
- Ejecucion en TP=1 (una GPU de 96 GB con offload) y TP=2 (dos GPUs de 96 GB, residente o con pool de offload).
- Offload jerarquico a VRAM, RAM y disco (Engram) para estaciones con memoria limitada.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Inferencia multimodal de contexto largo en produccion: el modelo procesa imagenes y texto con ventanas de hasta 128K tokens y KV cache de hasta 7,03M tokens en TP=2 residente, adecuado para analisis de documentos extensos con imagenes intercaladas.
- Servicio de chat concurrente de alto rendimiento: con C=16 sostenido alcanza 1.123-1.144 tok/s agregados en TP=2 residente, lo que permite atender multiples sesiones simultaneas en un solo nodo de dos GPUs.
- Despliegue en estaciones de trabajo con RAM limitada: las configuraciones TP=2-pool y TP=1-pool con swap DEV_TO_HOST y colocacion disjunta en RAM permiten ejecutar el modelo en equipos de 128-192 GiB de RAM sin thrashing de NVMe.
- Evaluacion de modelos MoE masivos en una sola GPU: la configuracion TP=1-pool cabe en una GPU SM120 de 96 GB con 9,5-9,6 GiB de KV cache (11,45M-11,59M tokens), util para laboratorios con un unico acelerador.
- Prefill de prompts muy largos: con 23.977 tok/s de prefill frio a 128K en TP=2-pool, es viable procesar documentos de gran extension en segundos antes de la generacion.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible de QAD-v5 a 2,35 bpw con verificacion de KLD (0,106979 en B200 FP64, Top-1 90,34%), util para estudiar el impacto de la compresion en modelos MoE.

## Benchmarks y rendimiento

| Metrica | TP=2 residente (2x96 GB) | TP=2 pool (--pool-vram 60G) | TP=1 pool (--pool-vram 64G) |
|---|---|---|---|
| KV cache | 11,8 GiB (7,03M tokens) | 42,8-42,9 GiB (25,72M-25,79M tokens) | 9,5-9,6 GiB (11,45M-11,59M tokens) |
| Prefill frio 128K | no disponible | 23.977 tok/s | 11.392 tok/s |
| Decode C=1 | 264 tok/s | no disponible | no disponible |
| Decode C=4 | 568 tok/s | no disponible | 175 tok/s |
| Decode C=8 | 803 tok/s | no disponible | 186 tok/s |
| Decode C=16 | 1.123-1.144 tok/s | 1.022-1.045 tok/s | 238-243 tok/s |

Verificacion adicional: KLD FP64 sellado en B200 (128 x 8.192) de 0,106979 con Top-1 del 90,34%. En TP=2 residente se superaron 10/10 ejecuciones de verificacion consecutivas (2x estonia 30/30, 2x hotel 30/30, 2x lavd 10/10, 2x vision 12/12, 2x llm_maxc C=16: 1.144 a 0K y 1.139 a 32K) sin errores ni bloqueos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU: exclusivamente SM120 (gb202) de 96 GB; TP=2 residente requiere 2x96 GB, TP=2-pool 2x96 GB con --pool-vram 60G, TP=1-pool 1x96 GB con --pool-vram 64G.
- VRAM fija en offload: 12,08 GiB/GPU en TP=2-pool y 19,89 GiB en TP=1-pool.
- RAM: las configuraciones pool estan pensadas para estaciones de 128-192 GiB de RAM; con --pool-ram 60G o 120G se evita el thrashing de NVMe.
- No cabe en GPUs de consumo (RTX 4090, etc.): el core ocupa 370,52 GiB y el runtime exige SM120.
- Despliegue: unicamente el runtime Flare (imagen ghcr.io/local-inference-lab/flare:release v0.7.4, Rust nativo); no es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Throughput y latencia: ver tabla de benchmarks (hasta 1.144 tok/s agregados en C=16 y 31,8K tok/s de prefill frio en TP=2 residente).

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (MoE multimodal de gran escala con cuantizacion extrema) en la informacion disponible.

## Limitaciones y advertencias

- Solo se puede ejecutar con el runtime Flare en GPUs SM120; cualquier otro stack de inferencia (vLLM, llama.cpp, Transformers, SGLang) no puede cargar el formato.
- El repositorio publica unicamente el core de runtime; no incluye checkpoints cuantizados en bruto ni scripts de cuantizacion, lo que limita la reproducibilidad externa.
- La cuantizacion a 2,35 bpw, aunque validada con QAD-v5 y KLD de 0,106979, implica perdida de precision frente al modelo base en tareas no cubiertas por la verificacion publicada.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la documentacion proporcionada.
- Las cifras de rendimiento corresponden a configuraciones de hardware muy especificas (SM120, 96 GB, RAM concreta); no son extrapolables a otros entornos.
- Licencia MIT, sin restricciones comerciales declaradas, pero la dependencia del runtime propietario Flare condiciona el uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Revision gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- PR hyperflare-recipes#366: https://github.com/local-inference-lab/hyperflare-recipes/pull/366
- PR hyperflare-recipes#385: https://github.com/local-inference-lab/hyperflare-recipes/pull/385
- PR hyperflare-recipes#281: https://github.com/local-inference-lab/hyperflare-recipes/pull/281
- PR flashinfer#444: https://github.com/local-inference-lab/flashinfer/pull/444
- PR flashinfer#381: https://github.com/local-inference-lab/flashinfer/pull/381
- PR flashinfer#476: https://github.com/local-inference-lab/flashinfer/pull/476
