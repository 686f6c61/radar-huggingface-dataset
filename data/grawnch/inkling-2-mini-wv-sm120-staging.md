# Grawnch/Inkling-2-Mini-WV-SM120-Staging

## Resumen

Inkling-2-Mini-WV-SM120-Staging es una distribucion optimizada del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario Grawnch. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado y empaquetado junto con un motor de inferencia nativo para GPUs Blackwell (arquitectura sm_120 y sm_120a), orientado a ejecucion local en VRAM reducida. El repositorio combina pesos en safetensors (unos 10,12 GB en disco) con un runtime Python 3.13 precompilado y un servidor compatible con las APIs de OpenAI y Anthropic.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad image-text-to-text, es decir, acepta imagenes y texto y genera texto. La distribucion anade decodificacion especulativa integrada, un modo de ejecucion completa en VRAM de 16 GB con contextos de 32K a 128K tokens, y un modo de streaming CPU-GPU con un presupuesto estricto de 6,80 GiB que permite funcionar en GPUs de 8 GB. La licencia es Apache 2.0.

Su relevancia actual reside en que demuestra un despliegue multimodal de contexto muy largo (hasta 1.048.576 tokens segun la model card) sobre hardware consumer Blackwell, con paridad bit a bit entre los modos de 16 GB y 8 GB y metricas de rendimiento medidas en GPUs concretas como la RTX 5060 Ti de 16 GB y la RTX PRO 6000 Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificacion especulativa y MTP (multi-token prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (config.json model_max_length); modos practicos de 32K a 128K en 16 GB |
| Tipos de cuantizacion | Pesos cuantizados (repo de 19,2 GB, shards de 10,12 GB); vision tower en BF16 nativo; KV cache en bf16 o q8_global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards: embed_head_global, layers_00_05 a layers_18_23, mtp_wv63, vision_bf16) |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento del modelo base (thinkingmachines/Inkling-2-Mini): no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se describe es la arquitectura de despliegue. El checkpoint incluye 24 capas organizadas en cuatro shards de seis capas cada uno, una cabeza de embedding global, un modulo MTP (multi-token prediction) para decodificacion especulativa y un encoder de vision en BF16 (vision_bf16.safetensors, 636,5 MB) con su proyector. El tag "moe" confirma que el modelo base emplea mezcla de expertos, aunque el numero de expertos y de parametros activos no se indica.

La innovacion tecnica principal es el runtime Weave (wv_runtime v1.5.11+), que compila kernels SASS para sm_120 y sm_120a y ofrece dos modos de memoria: all_vram (16 GB) y 8gb_tiered (streaming de capas CPU-GPU con tope de 6,80 GiB). La atencion incorpora log-scaling (n_floor=8192, alpha=0.1) para sostener contextos de un millon de tokens, y la decodificacion especulativa se apoya en el modulo MTP. La model card reporta paridad exacta (max_abs_diff 0.0) entre ambos modos de memoria y entre el tower de vision residente en GPU y el versionado por capas.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto (image-text-to-text) y produce texto; el tag de pipeline lo confirma.
- Razonamiento y matemticas: la model card reporta throughput especulativo especifico para prompts de math (340,03 tok/s en RTX PRO 6000).
- Generacion de codigo: incluye metricas dedicadas de code y code_cont (646,90 tok/s en continuacion de codigo de 512 tokens).
- Salida estructurada: soporta generacion JSON con decodificacion especulativa (287,52 tok/s medidos).
- Decodificacion especulativa integrada: aceleracion mediante MTP con tasas de aceptacion (tau medio de 3,803 en modo bf16 a 1M de contexto).
- Servidor compatible con OpenAI y Anthropic: expone endpoints de chat, SSE y vision (image_url, Anthropic image, Responses input_image).
- Contexto extremadamente largo: recall verificado en needle-in-a-haystack a 1.048.576 tokens (3/3 needles recuperados).
- Ejecucion en dos regimenes de memoria: 16 GB completos en VRAM o 8 GB con streaming por capas.
- Soporte de batching continuo: hasta B=32 con 1.603,3 tok/s medidos.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con capturas o escaneos, gracias al contexto de hasta 1M tokens y al encoder de vision BF16.
- Asistente local en estacion de trabajo con GPU consumer: con una RTX 5060 Ti de 16 GB se obtienen 101,85 tok/s a 128K de contexto, suficiente para un asistente de codigo y texto sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: la continuacion de codigo medida a 646,90 tok/s y el soporte de salida JSON permiten integrarlo en herramientas de autocompletado y validacion automatizada.
- Extraccion de datos estructurados de imagenes: facturas, tickets o formularios escaneados pueden convertirse en JSON mediante el modo especulativo de JSON, con latencia baja en servidor local.
- Servicio de chat multiusuario autoalojado: el batching continuo hasta B=32 y el servidor compatible con OpenAI/Anthropic permiten desplegar un endpoint interno con varias sesiones SSE concurrentes.
- Procesamiento de logs y trazas de gran volumen: el recall verificado a 1M de tokens sobre haystacks de plantillas de log hace viable la busqueda de passkeys o eventos concretos en corpus masivos.
- Despliegue en entornos con VRAM limitada: el modo 8gb_tiered (6,55 GiB de pico) habilita inferencia multimodal en GPUs de 8 GB, util para prototipado y demos en portatiles.

## Benchmarks y rendimiento

Calidad (validacion ciega sobre 16.376 tokens no vistos):

| Metrica | Referencia (teacher FP) | Cuantizado |
|---|---|---|
| KLD | - | 0,068819 (92,422% acuerdo top-1) |
| Perplexity All_Val | 5,30031 | 5,39794 |
| Perplexity C4 | 10,98 | 11,52 |
| Perplexity Math | 4,69 | 4,89 |
| Perplexity Code | 2,116 | 2,123 |
| Perplexity Chat | 7,24 | 7,10 |

Throughput medido (RTX PRO 6000 Blackwell, sm_120a, v1.5.1):

| Metrica | Contexto / lote | Resultado |
|---|---|---|
| Decode simple M=1 | B=1 | 205,17 tok/s |
| Decode especulativo | B=1 | code 275,18; math 340,03; json 287,52; prose 294,81 tok/s |
| Decode especulativo (continuacion) | code_cont_512 / 2048 | 646,90 / 550,11 tok/s |
| Decode batcheado | B=4 / B=8 / B=16 (2K ctx) | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill S=512 | 512 tokens | 8268,2 tok/s (61,92 ms) |
| Prefill S=2048 | 2.048 tokens | 11868,3 tok/s (172,56 ms) |
| Prefill S=8192 | 8.192 tokens | 12411,1 tok/s (660,06 ms) |
| Prefill S=32768 | 32.768 tokens | 11304,3 tok/s (2898,73 ms) |

Otras mediciones reportadas:

| Escenario | Resultado |
|---|---|
| RTX 5060 Ti 16 GB, all_vram, 128K | 101,85 tok/s (13,65 GiB pico); 115-130+ tok/s a temp 0.6 |
| RTX PRO 6000, B=1 greedy | 145,96 tok/s |
| RTX PRO 6000, especulativo B=1 | 232,91 tok/s (media 3 prompts); 264,78 tok/s muestreado |
| RTX PRO 6000, B=32 continuo | 1.603,3 tok/s |
| Modo 8gb_tiered | 6,55 GiB pico; 123,05 tok/s especulativo |
| Servidor HTTP | 273,8+ tok/s (Chat JSON especulativo); 4 streams SSE en 2,89 s |
| Needle-in-a-haystack 1M (A100 80GB, bf16) | 3/3 recall; 48,41 GiB; prefill 994,20 s; decode 14,89 tok/s |
| Needle-in-a-haystack 1M (q8_global) | 3/3 recall; 30,97 GiB; prefill 1.008,15 s; decode 13,20 tok/s |

## Requisitos de hardware

- VRAM para inferencia: 16 GB para el modo all_vram completo (13,65 GiB de pico medidos en RTX 5060 Ti a 128K); 6,55 GiB de pico en modo 8gb_tiered con streaming de capas.
- Contexto 1M: 48,41 GiB con KV en bf16 y 30,97 GiB con KV q8_global, ambos medidos en A100-SXM4-80GB (sm_80).
- GPUs recomendadas: RTX PRO 6000 Blackwell (sm_120a) para maximo rendimiento; RTX 5060 Ti 16 GB para uso consumer; A100 80GB para contextos de 1M en sm_80.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (RTX 5060 Ti, RTX 4080/4090 con margen) y, con streaming, en GPUs de 8 GB.
- Sistemas operativos: Linux x86_64 y Windows (wheels precompilados win_amd64 y linux_x86_64, Python 3.13 cp313).
- Opciones de despliegue: runtime propio wv_runtime (python -m wv_runtime.serve) y servidor qfn-inkling2-serve compatible con OpenAI/Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: PyTorch con CUDA 13.0, Python 3.13, wheels SASS-only para sm_120/sm_120a.
- Latencia y throughput: ver tabla de benchmarks (prefill de 8K en 660 ms; decode especulativo de hasta 646,90 tok/s en continuacion de codigo).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada; la model card no incluye comparaciones con alternativas de la misma categoria ni de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120-Staging | no disponible (MoE) | hasta 1.048.576 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Distribucion de terceros: no es el modelo original, sino un checkpoint cuantizado y empaquetado por Grawnch; la calidad final depende del proceso de cuantizacion (KLD de 0,068819 y caida de perplexity en C4 de 10,98 a 11,52).
- Dependencia de hardware Blackwell: el runtime nativo apunta a sm_120 y sm_120a; en sm_80 (A100) se uso una version distinta del runtime (v1.3.1), por lo que el soporte en GPUs mas antiguas no esta garantizado con los mismos wheels.
- Sin datos de sesgos ni de alineacion: la model card no documenta evaluaciones de sesgo, toxicidad o seguridad, ni el proceso de alineacion del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad; el uso en produccion requiere validacion de salidas, especialmente en modo especulativo y en contextos muy largos.
- Idiomas no declarados: el campo de idiomas figura como no disponible, por lo que no hay garantia de calidad multilingue fuera del ingles.
- Contexto de 1M costoso: el prefill completo tarda unos 994-1.008 s en A100 y el decode cae a 13-15 tok/s, poco practico para uso interactivo.
- Requisitos de version estrictos: Python 3.13, CUDA 13.0 y wheels SASS-only limitan la portabilidad y la integracion con stacks existentes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y de las dependencias del runtime.
- Repositorio en estado "staging": el nombre sugiere un despliegue no definitivo; con 0 likes y 270 descargas, la validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120-Staging
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime universal (binarios y requirements): https://huggingface.co/Grawnch/wv-runtime-binaries
