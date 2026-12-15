# Grawnch/Inkling-2-Mini-WV-SM120-Staging

## Resumen

Inkling-2-Mini-WV-SM120-Staging es una compilación cuantizada y empaquetada para inferencia nativa en GPU Blackwell (`sm_120` / `sm_120a`) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Grawnch. El paquete incluye pesos en formato safetensors (shards por bloques de capas, cabeza de embedding, torre de visión en BF16 y pesos MTP para decodificación especulativa), junto con un runtime propietario denominado Weave (`wv_runtime`, versión 1.5.24) y un servidor local compatible con las APIs de OpenAI y Anthropic.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad image-text-to-text, contexto configurado en `config.json` de hasta 1.048.576 tokens y licencia Apache-2.0. La relevancia de esta publicación radica en que demuestra ejecución completa en VRAM de 16 GB (con contexto de 32K a 128K) y un modo escalonado de 8 GB con streaming CPU-GPU, además de decodificación especulativa integrada y soporte de visión en BF16 sin cuantizar.

El repositorio ocupa 19,2 GB, de los cuales los pesos del modelo suman 10,12 GB. No se dispone de información pública sobre el número exacto de parámetros totales o activos del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión BF16 y cabezas MTP para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (`model_max_length` en `config.json`); ejecución verificada en 32K-128K en 16 GB y 1M en A100-80GB |
| Tipos de cuantizacion | Pesos cuantizados (quantized base model); torre de visión en BF16; KV cache en `bf16` o `q8_global` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards: `embed_head_global.safetensors`, `layers_00_05.safetensors`, `layers_06_11.safetensors`, `layers_12_17.safetensors`, `layers_18_23.safetensors`, `mtp_wv63.safetensors`, `vision_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text. Esta publicación concreta no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de capas totales, aunque los shards de pesos sugieren al menos 24 capas (`layers_00_05` hasta `layers_18_23`).

La innovación técnica destacable de este empaquetado es el runtime Weave (`wv_runtime v1.5.24`), que ofrece: ejecución nativa en Blackwell con kernels SASS precompilados para Python 3.13 (`cp313`), decodificación especulativa mediante cabezas MTP (`mtp_wv63.safetensors`), escalado logarítmico de atención (`n_floor=8192`, `alpha=0.1`) para contextos de hasta 1M tokens, y un modo de streaming por capas CPU-GPU que permite ejecutar el modelo en GPUs de 8 GB con un presupuesto máximo de 6,80 GiB de VRAM. La torre de visión se mantiene en BF16 sin cuantizar (636,5 MB) con paridad exacta de 0 ULP entre el modo residente en GPU y el modo con streaming de capas.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento y generación de código, matemáticas y JSON, con rendimiento medido en decodificación especulativa por dominio (código, matemáticas, JSON, prosa).
- Decodificación especulativa integrada mediante cabezas MTP, con factores de aceleración medidos de hasta 646,90 tok/s en continuación de código de 512 tokens.
- Soporte de contexto extremadamente largo: hasta 1.048.576 tokens con recuperación verificada 3/3 en prueba needle-in-a-haystack en posiciones 10%, 50% y 90%.
- Servidor local compatible con las APIs de OpenAI y Anthropic, incluyendo streaming SSE concurrente (4 flujos verificados) y entrada de imagen en formatos `image_url`, `image` (Anthropic) e `input_image` (Responses).
- Capacidad conversacional (`conversational` en tags) con plantilla de chat (`chat_template.jinja`).
- Ejecución en dos modos de memoria: `all_vram` (16 GB) y `8gb_tiered` (presupuesto de 6,80 GiB con streaming de capas).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 1M tokens de contexto combinando texto e imágenes, lo que permite analizar informes extensos, contratos o expedientes con figuras intercaladas sin truncar el contenido.
- Asistente de código local en estación de trabajo: con decodificación especulativa medida en 275-647 tok/s en tareas de código y continuación de código, es adecuado para autocompletado y generación de código en un servidor local compatible con la API de OpenAI, integrándose en plugins de IDE.
- Servidor de inferencia multimodal autoalojado: el servidor `qfn-inkling2-serve` expone endpoints compatibles con OpenAI y Anthropic, permitiendo sustituir llamadas a APIs en la nube por inferencia local en GPUs Blackwell de 16 GB o en modo escalonado de 8 GB.
- Procesamiento por lotes de alto rendimiento: con batching continuo medido en 1.603,3 tok/s a B=32 en RTX PRO 6000, es adecuado para tareas de clasificación, resumen o extracción de información sobre grandes volúmenes de documentos con imágenes.
- Recuperación de información en corpus masivos (RAG de contexto largo): la recuperación verificada 3/3 en 1M tokens permite construir pipelines de pregunta-respuesta sobre corpus que no caben en ventanas de contexto convencionales, con KV cache en `q8_global` para reducir VRAM a 30,97 GiB.
- Despliegue en GPUs de consumo con 8 GB: el modo `8gb_tiered` con streaming de capas permite ejecutar el modelo completo, incluyendo visión, en GPUs de 8 GB con 123,05 tok/s en decodificación especulativa, habilitando prototipado y demos locales.
- Evaluación comparativa de cuantizaciones: las métricas de calidad publicadas (KLD 0,068819 frente al profesor FP, perplejidad 5,39794 frente a 5,30031) permiten usar este paquete como referencia para evaluar el impacto de la cuantización en modelos MoE multimodales.

## Benchmarks y rendimiento

Rendimiento medido en `NVIDIA RTX PRO 6000 Blackwell` (`sm_120a`, `v1.5.1`):

| Metrica | Contexto / Batch | Valor medido |
|---|---|---|
| Decodificacion simple `M=1` | B=1 | 205,17 tok/s |
| Decodificacion especulativa (codigo) | B=1 | 275,18 tok/s |
| Decodificacion especulativa (matematicas) | B=1 | 340,03 tok/s |
| Decodificacion especulativa (JSON) | B=1 | 287,52 tok/s |
| Decodificacion especulativa (prosa) | B=1 | 294,81 tok/s |
| Decodificacion especulativa (continuacion codigo 512) | B=1 | 646,90 tok/s |
| Decodificacion especulativa (continuacion codigo 2048) | B=1 | 550,11 tok/s |
| Decodificacion por lotes | B=4 / B=8 / B=16 (2K ctx) | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill | S=512 / 2048 / 8192 / 32768 | 8268,2 / 11868,3 / 12411,1 / 11304,3 tok/s |

Calidad frente al profesor de referencia (validación ciega de 16.376 tokens no vistos):

| Metrica | Profesor | Cuantizado |
|---|---|---|
| KLD | — | 0,068819 (92,422% acuerdo Top-1) |
| Perplejidad All_Val | 5,30031 | 5,39794 |
| Perplejidad C4 | 10,98 | 11,52 |
| Perplejidad Math | 4,69 | 4,89 |
| Perplejidad Code | 2,116 | 2,123 |
| Perplejidad Chat | 7,24 | 7,10 |

Prueba needle-in-a-haystack a 1.048.576 tokens en `NVIDIA A100-SXM4-80GB` (`sm_80`):

| Modo KV | Recall | VRAM | Prefill 1M | Decode 1M (MTP-8) | tau medio |
|---|---|---|---|---|---|
| `bf16` | 3/3 | 48,41 GiB | 994,20 s (1.054,7 tok/s) | 14,89 tok/s | 3,803 |
| `q8_global` | 3/3 | 30,97 GiB | 1.008,15 s (1.040,1 tok/s) | 13,20 tok/s | 3,683 |

Rendimiento en otras GPUs:

| GPU / Modo | Metrica | Valor |
|---|---|---|
| RTX 5060 Ti 16 GB (`all_vram`, 128K) | Decodificacion | 101,85 tok/s (temp=1.0, top_p=0.95); ~115-130+ tok/s a temp=0.6 |
| RTX PRO 6000 Blackwell (`all_vram`) | Decodificacion B=1 greedy | 145,96 tok/s |
| RTX PRO 6000 Blackwell | Decodificacion especulativa B=1 | 232,91 tok/s (media 3 prompts) / 264,78 tok/s (muestreo) |
| RTX PRO 6000 Blackwell | B=32 batching continuo | 1.603,3 tok/s |
| Modo 8 GB (`8gb_tiered`, cap 6,80 GiB) | Decodificacion especulativa | 123,05 tok/s; 6,55 GiB pico de VRAM |
| Servidor HTTP (`qfn-inkling2-serve` v1.3.0) | Chat JSON especulativo | 273,8+ tok/s; 4 flujos SSE concurrentes en 2,89 s |

## Requisitos de hardware

- VRAM estimada: 13,65 GiB de pico en modo `all_vram` con 128K de contexto asignado; 6,55 GiB de pico en modo `8gb_tiered` (presupuesto impuesto de 6,80 GiB); 48,41 GiB (KV `bf16`) o 30,97 GiB (KV `q8_global`) para contexto de 1M tokens.
- GPU recomendadas: NVIDIA Blackwell (`sm_120` / `sm_120a`) como RTX PRO 6000 o RTX 5060 Ti 16 GB para el runtime nativo; NVIDIA A100-SXM4-80GB (`sm_80`) verificada para contexto de 1M tokens.
- Compatibilidad con GPUs de consumo: sí, en RTX 5060 Ti 16 GB (101,85 tok/s a 128K) y en GPUs de 8 GB mediante el modo escalonado con streaming de capas.
- Opciones de despliegue: runtime Weave (`wv_runtime v1.5.24`, instalable con `pip install -r requirements.txt` desde `Grawnch/wv-runtime-binaries`), servidor `wv-serve` y `qfn-inkling2-serve`; ruedas SASS precompiladas para `win_amd64` y `linux_x86_64` en Python 3.13 (`cp313`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 61,92 ms para 512 tokens y 2.898,73 ms para 32.768 tokens en RTX PRO 6000; decodificación de 101,85 a 1.603,3 tok/s según GPU, batch y modo de decodificación (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120-Staging | no disponible (MoE) | Hasta 1.048.576 tokens | Apache-2.0 | Hugging Face (280 descargas) | Runtime propietario Weave, solo GPUs `sm_70`-`sm_120a` |
| thinkingmachines/Inkling-2-Mini | no disponible | Hasta 1.048.576 tokens (heredado) | Apache-2.0 | Hugging Face (modelo base) | Pesos sin empaquetar; runtime estándar |
| Alternativas multimodales MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El runtime Weave (`wv_runtime`) y el servidor `qfn-inkling2-serve` son componentes propietarios de Grawnch; la licencia Apache-2.0 cubre el modelo base, pero no queda claro en la información disponible si cubre el runtime y los binarios SASS.
- Dependencia fuerte de hardware NVIDIA: el runtime solo soporta arquitecturas `sm_70` y `sm_75`-`sm_120a`; no hay soporte documentado para AMD, Apple Silicon ni CPU pura.
- Dependencia de Python 3.13 (`cp313`) y de ruedas SASS precompiladas para `win_amd64` y `linux_x86_64`; otras plataformas o versiones de Python no están cubiertas.
- El modo de 8 GB impone un presupuesto estricto de 6,80 GiB con streaming de capas, lo que puede degradar la latencia en comparación con la ejecución completa en VRAM.
- El contexto de 1M tokens requiere 30,97-48,41 GiB de VRAM y tiempos de prefill de aproximadamente 16,5 minutos en A100, lo que limita su uso interactivo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación proporcionada.
- El repositorio tiene 0 likes y 280 descargas, lo que indica una validación comunitaria muy limitada; conviene tratar las métricas publicadas como mediciones del autor no replicadas de forma independiente.
- El estado "Staging" en el nombre del repositorio sugiere que el empaquetado puede no ser definitivo.
- La cuantización introduce una degradación medible: perplejidad en C4 sube de 10,98 a 11,52 y en Math de 4,69 a 4,89 frente al profesor de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120-Staging
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Binarios del runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos de instalación del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
