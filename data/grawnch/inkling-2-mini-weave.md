# Grawnch/Inkling-2-Mini-Weave

## Resumen

Inkling-2-Mini-Weave es un paquete de inferencia optimizado y cuantizado del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Grawnch bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un runtime y un conjunto de pesos preparados específicamente para GPU Blackwell (`sm_120` / `sm_120a`), con soporte de vision multimodal (imagen + texto a texto), decodificacion especulativa integrada y un servidor local compatible con las APIs de OpenAI y Anthropic.

El paquete incluye pesos en safetensors (10,12 GB en disco, 9,43 GiB en VRAM con vision en BF16), un runtime Python 3.13 con kernels SASS precompilados y un servidor HTTP (`qfn-inkling2-serve`). Su propuesta principal es ejecutar el modelo base con 16 GB de VRAM (contexto de 32K a 128K) o con un modo de streaming CPU-GPU de 8 GB (presupuesto maximo de 6,80 GiB), manteniendo paridad bit a bit entre ambos modos.

Es relevante ahora porque demuestra que un modelo MoE multimodal con ventana de hasta 1.048.576 tokens puede servirse en GPUs de consumo (RTX 5060 Ti de 16 GB) con velocidades superiores a 100 tok/s, y porque documenta mediciones verificadas de throughput, prefill y recuperacion needle-in-a-haystack a 1M de contexto sobre A100-80GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal con vision encoder BF16 y decodificacion especulativa MTP; runtime nativo `sm_120` / `sm_120a` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (`model_max_length` en config.json); ejecucion practica documentada de 32K a 128K en 16 GB y 1M en A100-80GB |
| Tipos de cuantizacion | Pesos cuantizados incluidos en el checkpoint (formato propietario `mtp_wv63` y shards de capas); vision tower en BF16 sin cuantizar; KV cache en `bf16` o `q8_global` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`embed_head_global.safetensors`, `layers_00_05` a `layers_18_23`, `mtp_wv63.safetensors`, `vision_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, de arquitectura MoE con un modulo de vision multimodal y un cabezal MTP (multi-token prediction) para decodificacion especulativa. El paquete Weave reorganiza los pesos en 24 capas divididas en cuatro shards de seis capas cada uno, mas un shard de embedding/cabeza global y un shard especifico de MTP (`mtp_wv63.safetensors`). El vision encoder se mantiene en BF16 sin cuantizar (636,5 MB) para preservar paridad exacta de 0 ULP entre ejecucion residente en GPU y streaming por capas.

El runtime (`wv_runtime v1.5.24` / `qfn_inkling2_sm120==1.3.0`) implementa kernels CUDA especificos para Blackwell, atencion con log-scaling (`n_floor=8192, alpha=0.1`) para contextos de hasta 1M de tokens, y un modo de tiering que transmite capas desde CPU a GPU con un presupuesto estricto de 6,80 GiB. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esos datos corresponderian a la model card de `thinkingmachines/Inkling-2-Mini`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`chat_template.jinja`).
- Entrada multimodal imagen + texto a texto mediante `vision_bf16.safetensors`; soporta `image_url` (OpenAI), `image` (Anthropic) e `input_image` (Responses API).
- Decodificacion especulativa con MTP-8, con tasas de aceptacion medidas (`tau` medio de 3,683 a 3,803 en contexto de 1M).
- Contexto largo verificado hasta 1.048.576 tokens con recuperacion needle-in-a-haystack 3/3 en posiciones 10%, 50% y 90%.
- Servidor local compatible con APIs OpenAI y Anthropic (`qfn-inkling2-serve`), con streaming SSE y batching continuo.
- Soporte de batching (`B=1` hasta `B=32` en RTX PRO 6000).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con una RTX 5060 Ti de 16 GB se puede servir el modelo en modo `all_vram` con contexto de 128K y vision activa, gestionando conversaciones multi-turno con imagenes adjuntas a 101,85 tok/s.
- Procesamiento de documentos largos con imagenes: el contexto de hasta 1M tokens permite analizar contratos, informes o expedientes completos junto con capturas o escaneos, con recall verificado en posiciones aleatorias del documento.
- Servidor interno compatible con OpenAI/Anthropic: al exponer `qfn-inkling2-serve` con los mismos endpoints que las APIs comerciales, se puede sustituir el backend de aplicaciones existentes sin reescribir el cliente.
- Despliegue en GPUs de 8 GB: el modo `8gb_tiered` con presupuesto de 6,80 GiB permite ejecutar el modelo con vision en tarjetas de gama media-baja, a 123,05 tok/s en decodificacion especulativa.
- Analisis de imagenes en pipelines de datos: el vision tower en BF16 sin cuantizar, con paridad exacta entre modos, es adecuado para tareas de extraccion de informacion de imagenes donde pequenos errores de cuantizacion serian criticos.
- Evaluacion comparativa de decodificacion especulativa: el paquete incluye metricas detalladas de `tau`, throughput por tipo de prompt (codigo, matematicas, JSON, prosa) y paridad greedy, util para investigacion sobre tecnicas de aceleracion.
- Servicio de chat concurrente: con batching continuo (`B=32` a 1.603,3 tok/s en RTX PRO 6000) y 4 streams SSE concurrentes en 2,89 s, es viable para equipos pequenos con varias sesiones simultaneas.

## Benchmarks y rendimiento

Calidad (validacion ciega de 16.376 tokens no vistos):

| Metrica | Valor |
|---|---|
| KLD vs profesor FP/referencia | 0,068819 |
| Acuerdo Top-1 | 92,422% |
| Perplejidad `All_Val` | Profesor 5,30031 -> cuantizado 5,39794 |
| Perplejidad `C4` | 10,98 -> 11,52 |
| Perplejidad `Math` | 4,69 -> 4,89 |
| Perplejidad `Code` | 2,116 -> 2,123 |
| Perplejidad `Chat` | 7,24 -> 7,10 |
| Paridad `16 GB` vs `8 GB` | `max_abs_diff` 0,0 en 408 tokens (100% match greedy) |

Throughput en RTX PRO 6000 Blackwell (`sm_120a`, `v1.5.1`):

| Metrica | Contexto / batch | Valor |
|---|---|---|
| Decode `M=1` plano | `B=1` | 205,17 tok/s |
| Decode especulativo | `B=1` | codigo 275,18; matematicas 340,03; JSON 287,52; prosa 294,81; code_cont_512 646,90; code_cont_2048 550,11 tok/s |
| Decode batcheado | `B=4` / `B=8` / `B=16` (2K ctx) | 682,9 / 1.150,4 / 1.143,3 tok/s |
| Prefill | S=512 / 2048 / 8192 / 32768 | 8.268,2 / 11.868,3 / 12.411,1 / 11.304,3 tok/s |

Otras mediciones:

| Escenario | Valor |
|---|---|
| RTX 5060 Ti 16 GB, `all_vram`, 128K asignados | 101,85 tok/s; 13,65 GiB VRAM pico |
| RTX PRO 6000, `B=1` greedy | 145,96 tok/s |
| RTX PRO 6000, especulativo `B=1` | 232,91 tok/s (media 3 prompts); 264,78 tok/s muestreado |
| RTX PRO 6000, batching continuo `B=32` | 1.603,3 tok/s |
| Modo 8 GB (`8gb_tiered`) | 6,55 GiB VRAM pico; 123,05 tok/s especulativo |
| Servidor HTTP (`qfn-inkling2-serve`) | 273,8+ tok/s (Chat JSON especulativo); 4 streams SSE en 2,89 s |

Needle-in-a-haystack a 1M tokens en A100-SXM4-80GB (`wv_runtime v1.3.1`, MTP-8 greedy):

| Modo KV global | Recall | VRAM | Prefill 1M | Decode 1M | `tau` medio |
|---|---|---|---|---|---|
| `bf16` | 3/3 | 48,41 GiB | 994,20 s (1.054,7 tok/s) | 14,89 tok/s | 3,803 |
| `q8_global` | 3/3 | 30,97 GiB | 1.008,15 s (1.040,1 tok/s) | 13,20 tok/s | 3,683 |

## Requisitos de hardware

- VRAM para inferencia en modo `all_vram`: aproximadamente 9,43 GiB en pesos con vision BF16; pico medido de 13,65 GiB con 128K de contexto asignado en RTX 5060 Ti.
- VRAM en modo `8gb_tiered`: pico medido de 6,55 GiB con presupuesto forzado de 6,80 GiB.
- Contexto de 1M en A100-80GB: 48,41 GiB (KV `bf16`) o 30,97 GiB (KV `q8_global`, cabe en GPUs de 32 GB).
- GPUs recomendadas: NVIDIA RTX PRO 6000 Blackwell (`sm_120a`) para maximo throughput; RTX 5060 Ti 16 GB para uso en consumo; A100-SXM4-80GB para contexto de 1M.
- Consumer GPU: si, en tarjetas Blackwell de 16 GB (RTX 5060 Ti 16 GB verificado) y, en modo tiered, en GPUs con 8 GB.
- Opciones de despliegue: runtime propietario `wv_runtime` (`wv-serve`), servidor HTTP `qfn-inkling2-serve`, wheels SASS para `win_amd64` y `linux_x86_64` en Python 3.13. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 61,92 ms para 512 tokens y 660,06 ms para 8.192 tokens en RTX PRO 6000; decode de 205,17 tok/s en `B=1` plano.

## Comparativa con modelos similares

La informacion disponible no incluye datos de modelos comparables de la misma categoria (MoE multimodal con contexto de 1M y empaquetado para Blackwell). El modelo base `thinkingmachines/Inkling-2-Mini` seria el unico punto de comparacion natural, pero no se han proporcionado sus especificaciones ni benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Los datos de parametros totales, parametros activos e idiomas no estan disponibles en la informacion proporcionada.
- El runtime esta restringido a GPUs NVIDIA Blackwell (`sm_120` / `sm_120a`) para el paquete principal; el runtime universal `wv_runtime` cubre `sm_70` y `sm_75..sm_120a`, pero el rendimiento verificado se limita a las GPUs citadas.
- Requiere Python 3.13 (`cp313`); las wheels son SASS precompiladas, lo que limita la portabilidad a otras versiones de CUDA o Python.
- El contexto de 1M solo se ha verificado en A100-80GB con un test needle-in-a-haystack de 3 agujas; no hay evaluacion exhaustiva de calidad a esa longitud.
- La cuantizacion introduce degradacion medible: perplejidad `C4` sube de 10,98 a 11,52 y `Math` de 4,69 a 4,89; el acuerdo Top-1 con el profesor es del 92,422%.
- No se documenta soporte de tool calling, function calling ni modo thinking; si una aplicacion depende de esas capacidades, no estan garantizadas.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime tienen autores distintos; conviene revisar las condiciones de `thinkingmachines/Inkling-2-Mini` y de `Grawnch/wv-runtime-binaries`.
- El paquete depende de binarios y wheels alojados en el repositorio `Grawnch/wv-runtime-binaries`, lo que introduce una dependencia externa para el despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Inkling-2-Mini-Weave
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requirements del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
