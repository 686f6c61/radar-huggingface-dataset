# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 es un núcleo de ejecución (runtime core) firmado por JMNI-Labs para el framework NVIDIA Hyperflare/Flare, construido a partir del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y del sidecar de steering jcartu/WARMIND-1214-Steering-Sidecar. No es un modelo entrenado desde cero, sino un artefacto de despliegue cuantizado y empaquetado para un perfil de hardware muy concreto: 4 nodos NVIDIA DGX Spark / GB10 (SM121) con 128 GB de memoria unificada cada uno, interconectados mediante doble rail ConnectX-7 RoCEv2 y ejecutados con paralelismo tensorial TP=4.

Su principal innovación es el modo DUO: un único núcleo TP=4 sirve tanto el modelo stock DeepSeek-V4.1-Flash-1214 sin deriva (steering_scale = 0.0) como el modo steerado WARMIND-1214 (steering_scale = 1.0), seleccionable por petición HTTP dentro del mismo lote de decodificación, con aislamiento de caché de prefijo mediante salado de parámetros. Esto permite alternar comportamiento base y comportamiento modificado sin recargar pesos ni duplicar el despliegue.

La relevancia actual radica en que demuestra un patrón de empaquetado reproducible para modelos grandes en clústeres de memoria unificada de bajo consumo (DGX Spark), con cuantización MXFP4-CSF, decodificación especulativa MTP y una ventana de contexto declarada de 1.048.576 tokens, todo bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (Multi-head Latent Attention), cabezas MTP, draft head NVFP4 y cabeza Markov FP8; runtime Hyperflare/Flare TP=4 |
| Parámetros totales | 16.988.185 (según metadatos del Hub; no disponible el desglose completo del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (declarada); capacidad de KV cache de 37.008.512 tokens |
| Tipos de cuantización | MXFP4-CSF (expert scale compression), NVFP4 (draft head), FP8 (Markov head), BF16 (MLA); etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería flare) |
| Hardware objetivo | 4× NVIDIA GB10 (SM121, DGX Spark / ASUS Ascent GX10), dual-rail CX7 RoCEv2 |
| Paralelismo | TP=4 con row-shard-prefill, row-shard-attention y vocabulary-parallel-sampling |
| Decodificación especulativa | MTP-only, 5 draft tokens, capacidad 192, presupuesto de grafo 80, verificación adaptativa alpha=1.0 |
| Concurrencia y prefill | max-concurrency 32, prefill-chunk-size 8192 |
| Huella GPU fija | 74,3 GiB por rank (478,4 MiB host mapeado, 133 grafos, 8.486 kernels) |
| Arranque en caliente | 27–28 s en los 4 nodos |
| Stack upstream | hyperflare-inference 15547d84, hyperflare-recipes ee53dbb, flashinfer 03328b4a, torch 2.14.1+cu132, triton 3.8.0 |
| Firma del publicador | JMNI-Labs Ed25519 (SHA-256 db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d) |

## Arquitectura y entrenamiento

El artefacto es un runtime cuantizado y firmado, no un entrenamiento nuevo. Se construye sobre el checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522) y el sidecar de steering jcartu/WARMIND-1214-Steering-Sidecar (warmind-1214-steering.safetensors, 668,1 KiB, SHA-256 eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f). La arquitectura subyacente combina MLA en BF16 con cabezas MTP para decodificación especulativa, una draft head NVFP4 y una cabeza Markov FP8, con cuantización MXFP4-CSF aplicada a los expertos.

La innovación técnica principal es el mecanismo DUO de steering por petición: el parámetro core_parameters.steering_scale controla si se aplica el sidecar (1.0) o se sirve el modelo stock (0.0, valor por defecto cuando se omite). La verificación reportada indica 0.000000 de deriva en top-3 logprobs entre omitir core_parameters y pasar steering_scale=0.0, y aislamiento de caché de prefijo mediante salado de parámetros (un valor 1.5 se recorta al bucket 1.0, con hit=3061). También se documenta una caché de filas Engram respaldada en disco de 1 GiB y una capacidad de KV cache de 37.008.512 tokens (30,8 GiB, 289.129 páginas, 8.756 slots de snapshot compartidos) con --memory-limit=-4GiB. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado image-text-to-text).
- Soporte de plantilla de chat 1214 y round-trip de tool calling verificado (llamada a función y bloque de lista tool_result).
- Decodificación especulativa MTP con verificación adaptativa para reducir latencia.
- Modo DUO: alternancia por petición entre comportamiento stock y comportamiento steerado WARMIND-1214.
- Ventana de contexto extensa declarada de 1.048.576 tokens, con prueba de aguja en pajar a 32K superada.
- Capacidad de razonamiento con modo thinking habilitado (usado en el benchmark de codificación Tetris).
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Servicio de inferencia en clúster DGX Spark: desplegar el modelo en 4 nodos GB10 con TP=4 para servir cargas de trabajo de hasta 1M de tokens de contexto, aprovechando la KV cache de 37 millones de tokens para sesiones largas concurrentes.
- Atención al cliente multi-turno: gestionar conversaciones extensas con contexto persistente gracias a la ventana de 1.048.576 tokens y a la concurrencia de 32 peticiones simultáneas.
- Asistentes de código en producción: usar el modo thinking y el tool calling verificado para integrar el modelo en pipelines de CI/CD que requieran generación de código con llamadas a herramientas.
- A/B testing de comportamiento sin duplicar despliegue: comparar en la misma GPU y lote el modelo stock (steering_scale=0.0) frente al steerado (1.0) para evaluar el efecto del sidecar WARMIND-1214 en producción.
- Procesamiento de documentos largos con entrada de imagen y texto: el pipeline image-text-to-text permite extraer y razonar sobre documentos escaneados junto a texto de contexto extenso.
- Investigación sobre steering de modelos: el mecanismo DUO con aislamiento de caché por parámetros permite experimentar con modificaciones de comportamiento sin reiniciar el runtime (arranque en caliente de 27–28 s).
- Evaluación de rendimiento en hardware de memoria unificada: usar los benchmarks de prefill y decode como referencia para dimensionar despliegues en GB10.

## Benchmarks y rendimiento

Resultados reportados por el autor en 4× GB10 TP=4, dual-rail CX7 RoCEv2 y Engram en disco de 1 GiB.

Cold prefill (llm-decode-bench v0.8.0 / LIL 0.9.1):

| Contexto | Tokens de prompt | TTFT (s) | tok/s cliente | Gate de estrés 5× |
|---|---:|---:|---:|---|
| 8K | 8.189 | 0,82 | 9.991 | — |
| 32K | 32.254 | 2,81 | 11.470 | 5/5 PASS (11.269–11.332) |
| 64K | 64.353 | 5,61 | 11.463 | 5/5 PASS (11.415–11.435) |
| 128K | 128.520 | 11,02 | 11.659 | 5/5 PASS (11.644–11.766) |

Decode agregado sostenido (tok/s, temperature=1.0, duración 20 s):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|---:|
| 0K | 75,0 | 110,9 | 170,5 | 237,1 | 340,8 | 495,9 |
| 8K | 74,4 | 108,6 | 171,8 | 248,1 | 347,7 | 509,1 |
| 64K | 74,8 | — | — | — | 354,6 | — |
| 128K | 67,5 | — | — | — | 335,5 | — |

Benchmark de codificación Tetris (max_tokens=16384, thinking habilitado):

| Carga | tok/s por petición | tok/s agregado | Calidad |
|---|---:|---:|---|
| C=1 (3 ejecuciones) | 114,24 mediana (122,54 pico) | 114,24 | Hasta 10/11 características |
| Wave 4 (C=4) | 61,53 media (63,35 pico) | 228,9 | 7,14/11 características medias (2/7 stop) |

Verificación y cualificación adicionales: 5/5 PASS en estrés de cold prefill (35 prefills a 32K/64K/128K, cero errores); barrido de concurrencia 100 % limpio (1/1, 4/4, 8/8, 16/16, 32/32); determinismo de primer token 24/24 con 0,0000 nats de KL media; NLL teacher-forced (historia -1,4059; ciencia -1,1497; geografía -1,1064; código -4,1967; literatura -0,1058; hechos -1,0409); aguja fría a 32K (30.576 tokens, cached_tokens=0) PASS con TTFT de 2,748 s (11.128 tok/s); verificación DUO 4/4 PASS.

## Requisitos de hardware

- VRAM/unified memory: huella fija de 74,3 GiB por rank GPU en 4 nodos (478,4 MiB de host mapeado), con KV cache adicional de 30,8 GiB y caché Engram en disco de 1 GiB.
- GPU recomendadas: 4× NVIDIA DGX Spark / GB10 (SM121, 128 GB de memoria unificada por nodo). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el artefacto está empaquetado específicamente para GB10 con TP=4 y no se indica compatibilidad con GPUs consumer.
- Opciones de despliegue: runtime NVIDIA Hyperflare/Flare (librería flare) con el comando flare run y los flags recomendados (--memory-limit=-4GiB, --max-concurrency 32, --mtp-draft-tokens 5, --mtp-adaptive-verification, --embedding-table-storage disk, entre otros). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,82 s a 8K y 11,02 s a 128K en cold prefill; decode agregado de 495,9 tok/s a C=32 en contexto 0K y 509,1 tok/s a C=32 en 8K; arranque en caliente de 27–28 s en los 4 nodos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 (este) | 16.988.185 (metadatos Hub) | 1.048.576 | MIT | Hugging Face, runtime Flare TP=4 GB10 | Artefacto cuantizado firmado con modo DUO |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face | Modelo base upstream |
| jcartu/WARMIND-1214-Steering-Sidecar | 668,1 KiB (sidecar) | no disponible | no disponible | Hugging Face | Sidecar de steering, no es un modelo completo |

No se dispone de datos de benchmarks ni especificaciones de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El artefacto está acoplado a hardware y runtime muy específicos (4× GB10 SM121, Hyperflare/Flare TP=4, doble rail CX7 RoCEv2); no se documenta portabilidad a otras GPUs ni a otros motores de inferencia.
- El número de parámetros reportado por el Hub (16.988.185) es inusualmente bajo para un modelo con contexto de 1M y no se aclara si corresponde a un subconjunto o a un error de metadatos; el desglose real no está disponible.
- No se declaran idiomas soportados ni datos de entrenamiento, por lo que el comportamiento multilingüe y los sesgos son desconocidos.
- Riesgo de alucinación no cuantificado; solo se reportan métricas de NLL teacher-forced y determinismo, no evaluaciones de veracidad.
- El modo steerado WARMIND-1214 modifica los logits de forma medible; su efecto en calidad, seguridad y sesgos no está caracterizado más allá de la verificación de que el steering funciona y de que el modo 0.0 no deriva respecto al stock.
- La licencia MIT del artefacto no aclara necesariamente los términos de los modelos base y del sidecar, cuyas licencias no están disponibles en la información proporcionada; conviene verificar antes de uso comercial.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar publicados o que los metadatos están incompletos.
- El benchmark de codificación Tetris muestra una tasa de parada de 2/7 en la carga Wave 4, lo que indica que el modo thinking puede no completar todas las tareas en configuraciones concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime NVIDIA Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
