# gostar77/inkling2-mini-i8-dspark-radiance

## Resumen

Inkling 2 Mini int8 + DSpark — Radiance es un contenedor de pesos cuantizados en formato `.rad` para el modelo base Inkling 2 Mini (`inkling2_loop`) de Thinking Machines, publicado por el usuario gostar77. No se trata de un checkpoint de Transformers, ni de un GGUF, ni de un safetensors: es un artefacto nativo del motor de inferencia Radiance, pensado para servirse exclusivamente con dicha pila (Radiance 2.3.0 o superior). El paquete incluye el tronco del modelo en int8 con los expertos NVFP4 tal como se almacenan en la release original, un drafter especulativo DSpark de 3 capas y una torre de visión en bf16, todo en un único fichero de 19,14 GB.

El modelo base es un transformer de mezcla de expertos (MoE) con atención recurrente por bucles (`inkling2_loop`), aunque el número exacto de parámetros totales y activos no se detalla en la información disponible. La relevancia de esta ficha radica en que muestra una ruta de despliegue cuantizada agresiva (int8 con rotación Hadamard y NVFP4) sobre hardware AMD RDNA4 (Radeon AI PRO R9700), con decodificación especulativa integrada y soporte multimodal texto-imagen.

El contenedor está pensado para escenarios de producción donde se prioriza el throughput y la huella de VRAM sobre la fidelidad absoluta al modelo en bf16, y donde el hardware de destino son GPUs AMD de la generación RDNA4. La licencia del contenedor es Apache-2.0, heredada del modelo base, sin derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención por bucles (`inkling2_loop`), tronco int8 + expertos NVFP4/MXFP8, drafter especulativo DSpark y torre de visión ViT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, número de expertos no detallado) |
| Longitud de contexto | 131.072 tokens (`max-model-len: 131072` en la configuración de serving) |
| Tipos de cuantizacion | int8 con rotación Hadamard (`i8a8h`) en lineales de atención y expertos MXFP8; NVFP4 leído como `nvfp4a8i8` en 20 capas de expertos; lm_head int8 plano; torre de visión bf16; embedding, router, controladores de bucle, convoluciones, normas y queries AttnRes en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base; el contenedor no otorga derechos adicionales) |
| Formato de pesos | `.rad` (contenedor nativo de Radiance), 19,14 GB / 17,83 GiB |

## Arquitectura y entrenamiento

El contenedor parte de Inkling 2 Mini, un modelo MoE con atención por bucles (`inkling2_loop`). La cuantización se aplica de forma selectiva: las 20 capas de expertos NVFP4 (0–19) se conservan exactamente como en la release original (códigos e2m1, escala e4m3 por cada 16 de K, nivel por experto) y se leen como `nvfp4a8i8` contra activaciones int8. Las 4 capas de expertos MXFP8 (20–23) y los lineales de atención (q, k, v, r, la puerta de salida y o) se rotan a int8 (`i8a8h`) con una escala bf16 por (fila, 128 de K) y rotación Hadamard no normalizada. El `lm_head` es int8 plano con escala bf16 por (fila, 128). Embedding, router, controladores de bucle, convoluciones, normas y queries AttnRes mantienen su precisión de almacenamiento.

El drafter DSpark (`mtp.safetensors`) es un block drafter de 3 capas que propone 7 tokens con una cabeza Markov recurrente; sus parámetros `fuse_alpha` y la cabeza plegada se derivan en tiempo de conversión. La torre de visión se mantiene en bf16: 23 bloques ViT de 1024, tabla de posiciones remuestreada bilinealmente a la rejilla de cada imagen y un merge 2×2 hacia el stream de 2304. Las imágenes no se redimensionan; se rellenan a celdas completas de 40 píxeles.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo decoder-only con contexto largo (hasta 131.072 tokens).
- Procesamiento de imágenes: la torre ViT de 23 bloques permite responder preguntas sobre imágenes (smoke tests: imagen roja 64×64 respondida como "Red"; imagen 300×170 partida rojo/azul respondida como "Left: red; right: blue.").
- Decodificación especulativa integrada mediante el drafter DSpark de 3 capas, con 7 tokens propuestos y ventana adaptativa.
- Razonamiento multi-paso y generación de código (el benchmark de velocidad reporta decodificación en modo código y prosa).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat con contexto largo en hardware AMD RDNA4: el contenedor está optimizado para Radeon AI PRO R9700 y permite servir conversaciones multi-turno de hasta 131.072 tokens con KV cache en int8, reduciendo la huella de VRAM frente a un checkpoint bf16.
- Asistencia de código en producción: la decodificación a 217 tok/s en modo código (TP1) y 224 tok/s (TP2) con el drafter activo lo hace adecuado para autocompletado y generación de parches en pipelines de CI/CD, siempre que el backend sea Radiance.
- Análisis de imágenes en flujo texto-imagen: la torre ViT en bf16 permite responder preguntas sobre imágenes sin redimensionarlas, útil para inspección de capturas, diagramas o documentos escaneados en formato nativo.
- Despliegue en clústeres de 2 GPUs con TP2: la configuración `tp: 2` con `tp-wire: exact` mantiene una KL media de 0,00328 y mejora el throughput de prefill a ~6.490 tok/s, adecuado para cargas de trabajo con prompts largos.
- Servicio con modo solo texto y ahorro de VRAM: `vision-tower-placement: ram` mantiene la torre de visión (0,6 GiB) en memoria de host, liberando VRAM para el tronco y el KV cache en despliegues con GPUs de 24–32 GB.
- Evaluación comparativa de cuantización: el contenedor sirve como referencia para medir el impacto de NVFP4 + int8 rotado frente a bf16, con métricas de KL, acuerdo top-1 y perplejidad ya publicadas (PPL 6,361 frente a 6,376 de referencia).
- Investigación en decodificación especulativa: el drafter DSpark con ventana adaptativa y tasas de aceptación del 84%/64% (TP1) y 59%/49% (TP2) permite estudiar el equilibrio entre velocidad y aceptación en distintos tipos de texto.

## Benchmarks y rendimiento

Calidad (teacher-forced sobre el corpus KLD de contexto largo, 6.028 posiciones, KV cache bf16):

| Configuración | KL media | Acuerdo top-1 | PPL | PPL de referencia |
|---|---:|---:|---:|---:|
| TP1 | 0,00328 | 96,8% | 6,361 | 6,376 |
| TP2 (`tp-wire: exact`) | 0,00328 | 97,2% | 6,363 | 6,376 |

Velocidad (Radeon AI PRO R9700, KV cache i8, 4.096 tokens generados desde prompt de 32K, drafter 7 en ventana adaptativa):

| Configuración | Decode código | Decode prosa | Tokens de draft aceptados |
|---|---:|---:|---:|
| TP1 | 217 tok/s | 156 tok/s | 84% / 64% |
| TP2 (`tp-wire: exact`) | 224 tok/s | 185 tok/s | 59% / 49% |

Sin drafter (`num-speculative-tokens: 0`): 87 tok/s en TP1 y 112 tok/s en TP2. Prefill de 32K tokens: ~4.980 tok/s en TP1 y ~6.490 tok/s en TP2. La aceptación depende del texto, por lo que la velocidad con drafting varía más que estas ejecuciones individuales.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero `.rad` ocupa 17,83 GiB; con KV cache en int8 y contexto de 131.072 tokens, la VRAM necesaria supera ampliamente los 24 GB, por lo que se recomienda TP2 para contextos largos.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) es el hardware de referencia en el que se han medido los benchmarks; TP2 implica dos de estas GPUs.
- Compatibilidad con consumer GPU: no disponible; el contenedor está orientado a GPUs AMD RDNA4 profesionales y no se documenta soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: exclusivamente Radiance 2.3.0 o superior (incluye el plugin `arch/inkling2` y los kernels `libr4d`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` no es estándar.
- Latencia y throughput: 217 tok/s (código) y 156 tok/s (prosa) en TP1 con drafter; 224 / 185 tok/s en TP2; prefill de ~4.980 / ~6.490 tok/s a 32K tokens.
- Configuración de serving: `kernels: libr4d`, `kv-cache-dtype: i8`, `max-model-len: 131072`, `num-speculative-tokens: 7`, `draft-window: adaptive`, `tp: 1` o `2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware | Rendimiento |
|---|---|---|---|---|---|---|
| Inkling 2 Mini int8 + DSpark (este) | no disponible (MoE) | 131.072 | `.rad` | Apache-2.0 | AMD RDNA4 (R9700) | 217 tok/s código, 156 tok/s prosa (TP1) |
| Inkling 2 Mini (bf16, base) | no disponible (MoE) | no disponible | safetensors (presumible) | Apache-2.0 | GPU genérica | Referencia de calidad (PPL 6,376) |
| Alternativas cuantizadas int8 en formato estándar (GGUF/AWQ) | variable | variable | GGUF / safetensors | variable | NVIDIA/AMD consumer y datacenter | no disponible para comparación directa |

No se dispone de datos de benchmarks estándar ni de modelos comparables de la misma categoría en la información proporcionada; la comparación se limita al modelo base bf16 y a alternativas cuantizadas genéricas sin cifras verificables.

## Limitaciones y advertencias

- El contenedor solo funciona con Radiance 2.3.0 o superior; no es un checkpoint de Transformers, GGUF ni safetensors, por lo que no puede cargarse con vLLM, llama.cpp, Ollama, TGI ni la librería `transformers` estándar.
- La cuantización int8 + NVFP4 introduce una degradación medible: KL media de 0,00328 y acuerdo top-1 del 96,8–97,2% frente al contenedor bf16; en tareas sensibles a la fidelidad numérica puede ser insuficiente.
- La torre de visión se ha validado solo con smoke tests (imagen roja 64×64 y 300×170 partida rojo/azul) y una comprobación de referencia float32 con L2 relativa 3,9e-2 en una imagen de 630×410; no hay benchmark de imagen publicado.
- La velocidad con drafter depende del texto: las tasas de aceptación (84%/64% en TP1, 59%/49% en TP2) varían y el throughput real puede ser inferior al de las ejecuciones individuales reportadas.
- El número de parámetros totales y activos, los idiomas soportados y las capacidades de tool calling o agente no se detallan en la información disponible.
- La licencia Apache-2.0 se hereda del modelo base; el contenedor es una obra derivada cuantizada y no otorga derechos adicionales. Cualquier uso comercial debe atenerse a los términos upstream.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia del modelo base.
- El modelo tiene 10 descargas y 5 likes en Hugging Face; es un artefacto de nicho con validación comunitaria limitada.

## Enlaces

- Hugging Face del contenedor: https://huggingface.co/gostar77/inkling2-mini-i8-dspark-radiance
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pull request de desarrollo del plugin (Radiance #584): https://codeberg.org/StillDeadcode/radiance/pulls/584
- Pull request de desarrollo del plugin (Radiance #585): https://codeberg.org/StillDeadcode/radiance/pulls/585
- Pull request de desarrollo del plugin (Radiance #586): https://codeberg.org/StillDeadcode/radiance/pulls/586
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
