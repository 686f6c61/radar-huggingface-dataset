# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 es un paquete de inferencia firmado por JMNI-Labs que empaqueta el modelo multimodal DeepSeek-V4.1-Flash-1214 (de DeepSeek) junto con un sidecar de control de dirección (steering) denominado WARMIND-1214, en un formato optimizado para el runtime NVIDIA Hyperflare/Flare. El objetivo es servir el modelo en un clúster de 4 nodos NVIDIA DGX Spark / GB10 (SM121) con paralelismo de tensor TP=4 sobre ConnectX-7 RoCEv2, con una huella de memoria fija de 74,31 GiB por rango y una caché KV de más de 37 millones de tokens.

Lo relevante de este empaquetado es que permite alternar por petición HTTP entre el modelo base sin modificar (steering_scale = 0.0) y la variante "dirigida" WARMIND (steering_scale = 1.0), con aislamiento de caché de prefijo por sal, dentro del mismo lote de decodificación. El paquete está cuantizado en MXFP4-CSF con cabezas NVFP4/FP8 y MLA en BF16, e incluye decodificación especulativa MTP con 5 tokens de borrador. Su licencia es MIT, aunque el modelo base pertenece a DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con MLA; detalles internos del backbone no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (contexto configurado en el runtime) |
| Tipos de cuantizacion | MXFP4-CSF (escalas de experto comprimidas), NVFP4 (cabeza de borrador), FP8 (cabeza Markov), BF16 (MLA) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria flare, empaquetado para Hyperflare) |

## Arquitectura y entrenamiento

El paquete se construye sobre DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522) y añade un sidecar de steering de 668,1 KiB (warmind-1214-steering.safetensors, SHA-256 eef3a7cb...). El runtime emplea paralelismo de tensor TP=4 con sharding por filas en prefill y atención, muestreo paralelo de vocabulario, y decodificación especulativa MTP con 5 tokens de borrador, capacidad especulativa de 192 tokens y presupuesto de grafo de 80, con verificación adaptativa alpha=1.0. Incluye una caché de filas Engram respaldada en disco de 1 GiB.

La cuantización combina MXFP4-CSF para las escalas de experto, NVFP4 para la cabeza de borrador, FP8 para la cabeza Markov y BF16 para MLA. El paquete se reexportó el 15 de diciembre de 2026 con un parche de FlashInfer (PR #540) que corrige un deadlock de fase mbarrier en el kernel UnifiedPrefillMGKernel en SM121 bajo swa32_pipe. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Modo de pensamiento (thinking) habilitado, según el benchmark Tetris Coding.
- Decodificación especulativa MTP para acelerar la generación.
- Control de dirección por petición mediante core_parameters.steering_scale (0.0 = stock, 1.0 = WARMIND).
- Aislamiento de caché de prefijo por sal de parámetros para mezclar modos en el mismo lote.
- Capacidad de contexto muy largo (hasta 1.048.576 tokens configurados; needle a 256K verificado).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento multimodal de contexto largo: el modelo puede procesar imágenes y texto con ventanas de hasta 1M de tokens, útil para análisis de documentos extensos con figuras o informes técnicos completos.
- Atención al cliente multi-turno: con 37,2 millones de tokens de capacidad KV y concurrencia máxima de 32, puede mantener muchas conversaciones simultáneas con historial largo sin degradar el throughput.
- Generación de código en pipelines de CI/CD: el benchmark Tetris Coding con thinking habilitado muestra 120,83 tok/s por petición a C=1, adecuado para tareas de generación y revisión de código.
- Agentes autónomos con memoria extendida: la caché Engram respaldada en disco de 1 GiB y el contexto de 1M permiten mantener estado entre pasos de un agente de múltiples iteraciones.
- Evaluación de variantes de comportamiento: la alternancia por petición entre stock y WARMIND permite comparar respuestas del modelo base frente al dirigido en el mismo clúster sin re-desplegar.
- Procesamiento de documentos legales o científicos: el needle a 256K verificado (TTFT de 20,67 s, 11.881 tok/s) permite recuperar información en corpus muy largos.
- Servicio de inferencia de alta concurrencia: con 529,2 tok/s agregados a C=32 en contexto 0K, es viable para cargas de producción con muchos usuarios simultáneos.

## Benchmarks y rendimiento

Los datos provienen del clúster de 4× GB10 TP=4 con arranque limpio, doble rail CX7 RoCEv2 y Engram en disco de 1 GiB.

Prefill en frío (llm-decode-bench v0.8.0):

| Contexto | Tokens de prompt | TTFT (s) | tok/s cliente | Notas |
|---|---:|---:|---:|---|
| 8K | 8.190 | 0,86 | 9.548 | LIL 0.9.1 |
| 32K | 32.253 | 2,86 | 11.290 | 5/5 PASS |
| 64K | 64.348 | 5,50 | 11.695 | 5/5 PASS |
| 128K | 128.512 | 11,01 | 11.673 | 5/5 PASS |
| 256K (needle) | 245.585 | 20,67 | 11.881 | Cold needle PASS |

Throughput agregado sostenido (tok/s, temperature=1.0, 20 s):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|---:|
| 0K | 76,0 | 115,3 | 174,0 | 261,7 | 363,2 | 529,2 |
| 8K | 75,1 | 112,2 | 167,7 | 254,5 | 373,0 | 545,1 |
| 64K | 72,7 | — | — | — | 360,1 | — |
| 128K | 74,5 | — | — | — | 371,0 | — |

Tetris Coding (max_tokens=16384, thinking activado): 120,83 tok/s mediana por petición a C=1 (pico 121,75, mínimo 117,83, stdev 2,05).

## Requisitos de hardware

- VRAM: huella fija de 74,31 GiB por rango en 4 nodos (más 478,4 MiB de host mapeado y 1 GiB de caché Engram en disco).
- GPU recomendadas: 4× NVIDIA GB10 (SM121) en DGX Spark o ASUS Ascent GX10, con doble rail ConnectX-7 RoCEv2.
- Cabe en GPU de consumo: no; requiere el clúster GB10 de 4 nodos.
- Despliegue: runtime NVIDIA Hyperflare/Flare (flare run), con flags específicos de memoria, concurrencia y MTP.
- Arranque en caliente: 24-28 s en los 4 nodos.
- Caché KV: 37.224.448 tokens (31,0 GiB, 290.816 páginas, 8.805 slots de snapshot compartido).
- Latencia: TTFT de 0,86 s a 8K y 20,67 s a 256K en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 | No disponible | 1.048.576 | 529,2 tok/s agregado a C=32 (0K) | MIT | Hugging Face (JMNI-Labs) |
| DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-abliterated-FLARE | No disponible | No disponible | No disponible | No disponible | Hugging Face (JMNI-Labs) |
| DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10 | No disponible | No disponible | No disponible | No disponible | Hugging Face (JMNI-Labs) |

## Limitaciones y advertencias

- El paquete está diseñado exclusivamente para 4× GB10 SM121 con TP=4; no es portable a otras configuraciones sin reempaquetar.
- El recuento de parámetros del repo no está verificado; no se debe inferir el tamaño del modelo a partir de él.
- El modo WARMIND (steering_scale = 1.0) modifica el comportamiento del modelo base; su efecto debe validarse antes de uso en producción.
- Riesgo de alucinación: no se han publicado métricas de fiabilidad en la información disponible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La licencia MIT aplica al empaquetado, pero el modelo base DeepSeek puede tener condiciones propias que deben revisarse.
- El paquete depende de versiones concretas de Hyperflare, FlashInfer, PyTorch y Triton; cambios de versión pueden romper la compatibilidad.
- Los benchmarks se han medido en un clúster concreto con arranque limpio; el rendimiento en otros entornos puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Parche FlashInfer PR #540: https://github.com/local-inference-lab/flashinfer/pull/540
- Variante relacionada: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-abliterated-FLARE
- Variante DUO: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10
