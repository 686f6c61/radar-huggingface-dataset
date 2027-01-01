# Cloak121210/GPT-X3.1-150M-LiteRT-LM

## Resumen

GPT-X3.1-150M-LiteRT-LM es la conversión al formato `.litertlm` del modelo base AxiomicLabs/GPT-X3.1-150M, un transformer híbrido de 149,4 millones de parámetros (arquitectura TX5 con 18 capas GDN2 de atención lineal y 6 capas gated GQA) publicado por el usuario Cloak121210. El paquete está pensado para ejecutarse en el runtime LiteRT-LM de Google AI Edge y en Android mediante Google AI Edge Gallery, con ventana de contexto de 2.048 tokens y cuantizaciones INT8 e INT4 mixta.

El modelo resuelve el despliegue en dispositivo (on-device) de un LM de generación de texto aproximadamente en 100-155 MiB, con estado híbrido estático exportado (12 tensores de KV-cache global y 36 tensores de estado convolucional/recurrente GDN2) y tokenizador LFM2.5 de 65k vocabulario.

Es relevante porque ofrece una receta de cuantización reproducible y métricas de degradación frente a FP32 sobre WikiText-2 y C-ARC. En la fecha de la ficha el repositorio tiene 0 descargas y 0 likes, por lo que debe tratarse como una publicación muy reciente y sin validación de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido TX5: 18 capas GDN2 (atención lineal) + 6 capas gated GQA |
| Parámetros totales | 149,4 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`decode` + `prefill_32`) |
| Tipos de cuantización | INT8 dinámica per-channel (activaciones FP32); INT4 mixta (blockwise-32 + per-channel); FP32 de referencia |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite); `model.safetensors` en el modelo base |
| Librería | `litert-lm` |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido TX5 denominado `GPTX3ForCausalLM`, con 24 capas: 18 capas GDN2, exportadas como atención lineal con estado constitucional fusionado `kv_cache_c_*` (`[1, 1728, 3]`) y recurrente `kv_cache_r_*` (`[1, 9, 64, 64]`), y 6 capas gated GQA con KV-cache global estándar (`kv_cache_k_*`/`kv_cache_v_*`, `sequence_axis=2`, longitud 2048). El vocabulario es de 65.536 tokens con embeddings y LM head atados de dimensión 576. En la conversión se reescribió el grafo en forma funcional sin estado y se usaron máscaras de relleno a la derecha en `prefill_32` (`pad_token_id = 0`) para no corromper los estados convolucionales y recurrentes.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El proceso de conversión empleó `litert-torch 0.11.1`, `litert-quantizer 0.12.0`, `litert-lm-builder 0.20.1` y `litert-lm 0.20.1`, con empaquetado `weights_in_model_graph=True`. En la variante INT4 mixta, `MLP.w_down` (dimensión de entrada 1584, no divisible por 32) usa INT4 per-channel, el resto de lineales blockwise-32 INT4 y los embeddings/LM head atados se mantienen en INT8; 4.367 bloques INT4 de ceros con escala 0,0 se elevaron a `2^-14` para que el delegado XNNPACK cargue correctamente.

## Capacidades

- Generación de texto autoregresiva de completación, sin plantilla de chat: es un modelo base.
- Continuación de prefijos y generación condicionada en inglés.
- Inferencia en dispositivo con backend CPU mediante LiteRT-LM y en Android con Google AI Edge Gallery.
- Soporte de ejecución con estado híbrido prerrellenado (`prefill_32`) y decodificación incremental.
- Capacidades multilingües: solo inglés.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades de visión, audio ni matemáticas especializadas.

## Casos de uso

- Autocompletado y completación de texto en aplicaciones móviles Android: el paquete int8 (154,47 MiB) se importa en AI Edge Gallery o se integra en una app con LiteRT-LM y ofrece 23,51 tok/s de decodificación en CPU de 2 núcleos, sin dependencia de red.
- Prototipado de asistentes embebidos sin conexión: con 2.048 tokens de contexto y un tiempo de inicialización de 0,374 s, el modelo puede cargarse y responder de forma interactiva en dispositivos con RAM limitada.
- Evaluación de pipelines de cuantización: los datos publicados de PPL, KL y acuerdo top-1/top-5 entre FP32, INT8 e INT4 sirven como línea base reproducible para estudios de cuantización post-entrenamiento en formatos TFLite/LiteRT.
- Filtrado y clasificación de texto ligero mediante puntuación log-likelihood: el modelo admite comparación de verosimilitud normalizada por longitud, el método usado en las pruebas de C-ARC.
- Investigación educativa sobre arquitecturas híbridas atención lineal + GQA: la exportación explícita de estados permite inspeccionar cómo se gestionan los tensores recurrentes y de KV-cache.
- Integración en automatismos de Raspberry Pi o mini-PC x86 para generación corta de texto (resúmenes de una frase, plantillas, etiquetado) con el backend CPU de `litert-lm`.

## Benchmarks y rendimiento

Evaluación frente a PyTorch FP32 de referencia sobre una muestra de 256 tokens de `wikitext-2-raw-v1` (test) y 50 preguntas de C-ARC (25 ARC-Easy y 25 ARC-Challenge):

| Variante | Tamaño | WikiText-2 PPL | BPB | Logit MAE | Cosine Sim | Mean KL | Top-1 agree | Top-5 agree | C-ARC-E | C-ARC-C |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| PyTorch FP32 (ref.) | 569,97 MiB | 30,80 | 1,1477 | 0,0000 | 1,00000 | 0,0000 | 100,0 % | 100,0 % | 60,0 % | 40,0 % |
| LiteRT INT8 | 154,47 MiB | 32,83 | 1,1690 | 0,3150 | 0,99906 | 0,0407 | 83,59 % | 99,61 % | 60,0 % | 40,0 % |
| LiteRT INT4 mixta | 102,83 MiB | 58,94 | 1,3650 | 2,7260 | 0,97756 | 0,5908 | 53,12 % | 87,89 % | 60,0 % | 40,0 % |

Rendimiento en CPU con `litert-lm 0.20.1` (`-p 128 -d 64 --max-num-tokens 2048 --runs 2 --backend cpu`, Intel Xeon Platinum 8481C de 2 núcleos):

| Paquete | Init | Prefill (128 tok) | Decode (64 tok) | TTFT (128 tok) |
|---|---:|---:|---:|---:|
| INT8 | 0,374 s | 167,58 tok/s | 23,51 tok/s | 0,807 s |
| INT4 mixta | 0,472 s | 159,90 tok/s | 25,24 tok/s | 0,840 s |

No se han publicado resultados de benchmarks estándar de conocimiento (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el paquete INT8 ocupa 154,47 MiB y el INT4 mixto 102,83 MiB; el modelo FP32 de referencia ocupa unos 570 MiB. Conviene reservar aproximadamente el doble de esa cifra para estados de contexto y sobrecarga del runtime.
- GPU recomendadas: no se indica ninguna; las pruebas publicadas son con backend CPU (Xeon Platinum 8481C, 2 núcleos). Existe delegado XNNPACK GPU/CPU en LiteRT, pero no hay mediciones publicadas.
- Caben sin dificultad en cualquier GPU consumer (RTX 4090, RTX 3060) y en escritorios, móviles Android y SBC modernas.
- Opciones de despliegue: `litert-lm` (CLI y librería, `pip install litert-lm`), Google AI Edge Gallery en Android y el runtime LiteRT-LM de Google AI Edge. No hay versión GGUF publicada para llama.cpp ni pesos para vLLM/TGI.
- Latencia y throughput: TTFT de 0,81 s para 128 tokens, 23,51 tok/s de decodificación y 167,58 tok/s de prefill en el paquete INT8 con 2 núcleos; 25,24 tok/s y 159,90 tok/s respectivamente en INT4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| GPT-X3.1-150M-LiteRT-LM (INT8) | 149,4 M | 2.048 | Apache-2.0 | `.litertlm` | 154,47 MiB, 32,83 PPL en WikiText-2 |
| GPT-X3.1-150M (base AxiomicLabs) | 149,4 M | No disponible | Apache-2.0 | safetensors | 597,66 MB, FP32 de referencia (30,80 PPL) |
| Llama 3.2 1B Instruct | 1.240 M | 128k | Llama 3.2 Community | GGUF/safetensors | No comparable en tamaño; requiere más recursos |
| Qwen2.5-0.5B | 0,5 B | 32k | Apache-2.0 | GGUF/safetensors | Sustancialmente mayor |

La comparación directa por rendimiento con otros modelos del mismo rango de tamaño no está disponible en la información proporcionada; los únicos datos publicados son frente a su propia referencia FP32.

## Limitaciones y advertencias

- Es un modelo base sin alineamiento instruct ni plantilla de chat; las respuestas no están formateadas para conversación y pueden derivar en continuación de texto no deseada.
- Solo soporta inglés; no hay evaluación en castellano ni otros idiomas.
- Riesgo alto de alucinación inherente a un modelo de 149,4 M y ventana corta de 2.048 tokens.
- La cuantización INT4 mixta degrada notablemente la calidad: la PPL casi se duplica (58,94 frente a 30,80) y la coincidencia top-1 cae al 53,12 %. El autor recomienda usar INT8 como opción por defecto.
- No se han publicado estudios de sesgo, toxicidad ni evaluación de seguridad.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; debe revisarse el aviso de la licencia del modelo base AxiomicLabs/GPT-X3.1-150M.
- Repositorio con 0 descargas y 0 likes: material muy reciente y no contrastado por terceros.
- Las mediciones de rendimiento son de un único entorno (2 núcleos Xeon) y no representan necesariamente el rendimiento en móviles o GPU.
- No se documenta el estado del entrenamiento del modelo base ni el origen de los datos; los resultados de C-ARC (60 %/40 %) son muy bajos y su interpretación estadística es limitada con 25 preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cloak121210/GPT-X3.1-150M-LiteRT-LM
- Modelo base: https://huggingface.co/AxiomicLabs/GPT-X3.1-150M
- Dataset C-ARC: https://huggingface.co/AxiomicLabs/C-ARC
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Dataset WikiText-2 (handoff): https://huggingface.co/datasets/Salesforce/wikitext
- Otro modelo del autor: https://huggingface.co/Cloak121210/Drishi_v0.9_50M
