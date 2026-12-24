# allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10

## Resumen
DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 es un paquete de inferencia multimodal (image-text-to-text) publicado por el usuario allenc87, consistente en una cuantizacion híbrida TrellisMX de 2,35 bits por peso (bpw) de DeepSeek-V4.1-Flash-1214. No es un modelo entrenado desde cero, sino un reempaquetado nativo para el runtime Rust de NVIDIA Flare (Hyperflare), compilado con auto-tuning SM121 para dos NVIDIA DGX Spark / GB10 con memoria unificada de 128 GB y enlace dual-rail ConnectX-7 RoCEv2.

El paquete incluye los pesos «v5» QAD de 201,3 millones de tokens con cuantizacion hibrida pure-{k2, k3, k4} (2,35 bpw), escalas de expertos CSF, cabeza draft NVFP4, cabeza Markov FP8 y MLA en BF16, ademas de graficas CUDA y cubins precompilados. El autor reporta mejoras en eficiencia de tokens de razonamiento, aceptacion de speculation MTP y rendimiento de prefill y decodificacion sobre la revision anterior.

La relevancia del repositorio radica en que permite ejecutar un modelo multilingue de gran tamano con vision en hardware GB10 de forma empaquetada y lista para produccion, con hasta 1.048.576 tokens de contexto y capacidad de cache KV de 10.177.280 tokens. No obstante, es un artefacto altamente restringido: requiere exclusivamente Flare >= v0.7.5 y no es compatible con Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de DeepSeek-V4.1-Flash-1214, con MLA en BF16, expertos MoE vectorizados en formato TrellisMX híbrido (mezcla de k2, k3 y k4 bits) y cabeza de speculation MTP (DSpark) |
| Parametros totales | No disponible (el autor oscurece el recuento de parámetros; los pesos ocupan 588,4 GB empaquetados) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (con `--packed-prefill` desactivado) |
| Tipos de cuantizacion | TrellisMX híbrido pure-{k2, k3, k4} a 2,35 bpw (k2=10.781, k3=3.782, k4=797 expertos; p25=0); escalas de expertos CSF; draft head NVFP4; cabeza Markov FP8; MLA BF16 |
| Idiomas soportados | No disponibles (la model card enlaza a DeepSeek-V4.1-Flash-1214 como base; no se detalla listado) |
| Licencia | MIT |
| Formato de pesos | Safetensors + paquete de runtime propietario Flare (CUDA graphs y cubins compilados); no compatible con GGUF |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura transformers multimodal con Mixture-of-Experts y vision integrada, sobre la que el autor aplica una cuantizacion hibrida TrellisMX a 2,35 bpw. La mezcla combina bloques de 2, 3 y 4 bits por peso (k2, k3, k4 respectivamente) sin podar expertos ni usar grupos p25, preservando las 8 shards Engram nativas de 1214 y la torre de vision completa. El autor no detalla el dataset de entrenamiento original ni si hubo RLHF, DPO u otras etapas, si bien la nomenclatura QAD (Quantization-Aware Distillation) implica una etapa de destilacion con conciencia de cuantizacion de 201,3 millones de tokens para recuperar calidad frente al modelo sin cuantizar.

La innovacion tecnica principal del release v5 es de empaquetado e inferencia: se reexportan los pesos desde `local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE` (revision `41a528b85c67`) con modificaciones nativas para SM121 y TP=2, incluyendo optimizaciones RoCE de sincronizacion CuTe en un solo paso, fusion de post-Y RMSNorm y Sinkhorn sobre RoCE, y el FlashInfer parcheado (`prefill_mg` v24 y split-lagged sync). La speculation utiliza unicamente MTP (DSpark) con draft capacity de 96 tokens y verificacion adaptativa alpha=1.0.

## Capacidades
- Generacion de texto y razonamiento de multiples pasos (modo thinking con etiquetas think, según el comportamiento esperado de la arquitectura).
- Comprension de imagenes y entrada multimodal image-text-to-text.
- Tool calling / function calling: la model card reporta resultados en `tool-eval-bench` hardmode con cero fallos reales de seguridad.
- Analisis de contexto largo: hasta 1.048.576 tokens de ventana y cache KV de 10.177.280 tokens, apto para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa MTP con hasta 5 draft tokens.
- Capacidades multilingues: la model card no detalla el conjunto, pero hereda las de DeepSeek-V4.1-Flash-1214.
- Capacidades de vision concurrentes (`--image-concurrency 4`).
- Ejecucion TP=2 sobre doble GB10 con paralelismo de filas de prefill y atencion.

## Casos de uso
- Atencion al cliente automatizada: con 1.048.576 tokens de contexto y cache KV de mas de 10 millones de tokens, permite mantener conversaciones multi-turno muy largas con historial completo sin truncar, usando Flare con `--max-concurrency 16`.
- Analisis de imagenes y documentos digitalizados: la modalidad image-text-to-text con `--image-concurrency 4` permite procesar capturas, diagramas o fotografias junto a texto de forma concurrente en un nodo dual-GB10.
- Generacion de codigo asistida en flujos locales: al soportar tool calling y contextos de 1M, se puede integrar como backend de un asistente de programacion local que consulte herramientas y ficheros grandes.
- Investigacion y desarrollo con datos privados: al ser un ejercicio de inferencia local en DGX Spark, permite razonar sobre corpus extensos internos sin salida a la nube, adecuado para sectores regulados.
- Chat multi-usuario: con concurrencia 16 y 269,8 tok/s de decode agregado (segun el autor), es viable un asistente interno de baja latencia para equipos de desarrollo.
- Evaluacion comparativa de cuantizaciones: util como referencia reproducible frente a la revision base sin cuantizar o frente a la release previa TrelisMX 2,35 bpw, dado que el autor incluye metricas de aceptacion y KLD frente a upstream.
- Vision industrial a pie de linea: la composicion multimodal y el bajo consumo energetico de GB10 lo hace apto para clasificacion de imagenes en entornos con presupuesto de espacio reducido.

## Benchmarks y rendimiento
Segun la model card, el paquete v5 reporta las siguientes métricas sobre el upstream (no son benchmarks publicos completos, sino resultados de validacion del autor):

| Metrica | Valor reportado |
|---|---|
| GPQA Diamond accuracy | 91,41 % (181/198) |
| Reduccion de tokens de razonamiento en GPQA Diamond | -8,5 % a -10,8 % (p90 -17,2 %) |
| KLD a 8K frente a upstream | 0,1334 → 0,0995 (-25,4 %) |
| `tool-eval-bench` hardmode | `final_score` 91 (90 previo); rubrica 197/216 (194/216 previo); fallos reales de seguridad 2 → 0 |
| Aceptacion MTP depth 4/5 | +6,0 / +5,6 pp |
| Prefill en frio | hasta 7.404 tok/s (+4,6 % a +11,1 %) |
| Decode multi-usuario (C=16) | hasta 269,8 tok/s (+4,1 % a +12,3 %) |
| Decode 128K C=1 | 52,3 tok/s (+24,5 %) |
| Vision 4 vias | -18,7 % de tiempo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada: 90,93 GiB de GPU por rank en el nodo GB10, más cache KV de 10.177.280 tokens (79.510 paginas) con `--memory-limit=-6GiB`, 385,1 MiB de memoria mapeada del host y cache Engram en disco de 2 GiB. Espacio de disco necesario: 588,4 GB para el repositorio completo.
- GPU recomendadas: 2 x NVIDIA GB10 (SM121) en configuracion DGX Spark o ASUS Ascent GX10, con 128 GB de memoria unificada y doble enlace ConnectX-7 RoCEv2. El paquete esta compilado especificamente para SM121 y no esta pensado para H100, A100 ni RTX.
- Encaje en consumer GPU: no. No cabe en RTX 4090 (24 GB), RTX 5090 ni ninguna GPU de consumo individual; requiere dos nodos DGX Spark.
- Opciones de despliegue: exclusivamente el runtime NVIDIA Flare >= v0.7.5 (Hyperflare). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato. Arranque en caliente ~27,3 s entre los dos nodos.
- Latencia y throughput: hasta 7.404 tok/s de prefill en frio, 269,8 tok/s de decode con concurrencia 16 y 52,3 tok/s en 128K con concurrencia 1, segun el autor.
- Configuracion de sampling fija: temperature 1,0, top_p 1,0, top_k -1, min_p 0,0; repetition_penalty 1,0–1,1; seed controlado por peticion.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10 | No disponible (2,35 bpw; 588,4 GB en disco) | 1.048.576 tokens | GPQA 91,41 %; KLD 8K 0,0995; MTP +6 pp en aceptacion | MIT | Exclusivo runtime Flare >= v0.7.5 en 2x GB10 |
| local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE | No disponible | No disponible | Revision base; KLD 8K 0,1334 | MIT | Repositorio publico local-inference-lab; runtime Flare |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | Modelo base sin cuantizar; referencia para KLD y razonamiento | MIT | Hugging Face (modelo original) |

## Limitaciones y advertencias
- Formato no portable: los pesos solo se cargan con Flare >= v0.7.5 en dos GB10; no es posible ejecutarlo en vLLM, SGLang, llama.cpp ni Transformers, lo que limita su uso a infraestructura muy especifica.
- Parametros no verificados: el autor declara que el recuento de parametros no esta verificado y recomienda no inferir el tamano ni la VRAM a partir de la cifra de parametros; los datos de VRAM indicados son los que reporta la model card.
- Benchmarks limitados: no se publican resultados de MMLU, HumanEval, GSM8K ni de idiomas; los datos de rendimiento provienen de autoinforme del autor y pueden no ser directamente comparables con otros formatos.
- Licencia: MIT sobre el paquete, pero el modelo base y los componentes de terceros (FlashInfer, Hyperflare, FlashAttention) tienen sus propias condiciones que deben revisarse para uso comercial.
- Idioma y sesgos: no se documenta la composicion idiomatica del dataset de entrenamiento original ni los sesgos conocidos, por lo que la calidad multilingue fuera del ingles y el chino puede degradarse y no es auditable con la informacion disponible.
- Riesgo de alucinacion: cuantizacion agresiva a 2,35 bpw; aunque el autor reporta recuperacion via QAD, el modelo es susceptible a errores en tareas de razonamiento muy largas o de baja frecuencia, especialmente con temperatures altas (el sampling queda fijado a temperature 1,0 y top_p 1,0).
- Dependencia de parches: el paquete exige PRs especificos de hyperflare-recipes y flashinfer, con la advertencia de que se necesita la build concreta de FlashInfer para evitar el deadlock `prefill_mg` v24; desplegarlo sin esa version degrada la estabilidad.
- Sin garantia de actualizaciones: la release v5 lleva fecha de diciembre de 2026 sobre un modelo base publicado en 2026, y el autor podria no mantener el paquete; el estado del runtime Flare debe verificarse antes de produccion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/allenc87/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE-GB10
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado de referencia: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-TrellisMX-2.35bpw-FLARE
- Runtime NVIDIA Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- PR de synchronizacion CuTe RoCE: https://github.com/NVIDIA/hyperflare-inference/pull/1146
- Recetas Hyperflare PR #459: https://github.com/local-inference-lab/hyperflare-recipes/pull/459
- Recetas Hyperflare PR #475: https://github.com/local-inference-lab/hyperflare-recipes/pull/475
- Recetas Hyperflare PR #476: https://github.com/local-inference-lab/hyperflare-recipes/pull/476
- Recetas Hyperflare PR #478: https://github.com/local-inference-lab/hyperflare-recipes/pull/478
- Recetas Hyperflare PR #483: https://github.com/local-inference-lab/hyperflare-recipes/pull/483
- FlashInfer PR #540: https://github.com/local-inference-lab/flashinfer/pull/540
- FlashInfer PR #556: https://github.com/local-inference-lab/flashinfer/pull/556
