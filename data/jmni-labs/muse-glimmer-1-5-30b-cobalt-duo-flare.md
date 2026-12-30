# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE es un paquete precompilado y firmado criptográficamente para el runtime NVIDIA Flare/Hyperflare, construido sobre el checkpoint `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` y el asistente `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`. Lo publica JMNI-Labs y su propósito es ofrecer una distribución lista para servir de un modelo multimodal de 30.000 millones de parámetros en una única GPU Blackwell (GB202, RTX 5090 de 32 GiB), con un núcleo precompilado de 3.824 kernels sobre 98 grafos y decodificación especulativa DFlash-2 de 15 tokens.

El componente diferencial es un sidecar de ajuste en tiempo de ejecución ("Cobalt runtime steering") basado en Shrinkage-LDA oblicua de rango 2 (esquema v2), aplicado en las capas 14 a 42 con `strength=1.15` y activado por defecto (`steering_scale=1.0`). Según el autor, el overhead medido es indistinguible de la varianza entre ejecuciones, y `steering_scale=0.0` restaura el comportamiento exacto del checkpoint base con una deriva de logprobs de 0,000000 en `tok0` top-5.

La relevancia inmediata es operativa: el repo empaqueta pesos NVFP4/MXFP8/FP8, caché KV calibrada de 52 capas, codificador de visión de 50 capas y un contexto máximo de 1.048.576 tokens con 8 peticiones concurrentes dentro de 23,00 GiB cargados. El tag `abliterated` en los metadatos indica que el steering tiene relación con la supresión de rechazos, lo que condiciona su uso en producción y debe evaluarse antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 52 bloques de texto, 50 capas de vision y decodificacion especulativa DFlash-2 de 15 tokens |
| Parametros totales | 30B (segun el nombre del modelo; el desglose por componentes no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens maximos; hasta 1.105.920 tokens en cache KV FP8 calibrada (7,33 GiB, 8.640 paginas KV, 117 slots de snapshot compartidos) |
| Tipos de cuantizacion | NVFP4 G16 (embeddings `embed_tokens` y MLPs W4A4), MXFP8 G32 (atencion y codificador de vision), FP8 con escalado por tensor (`lm_head`), FP8 calibrado (KV cache, `k_scale`/`v_scale`), W4A16-NVFP4 (DFlash-2) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `muse-glimmer-license` (enlace: `LICENSE.md` del repo) |
| Formato de pesos | safetensors (`model.safetensors`, digest SHA-256 firmado), empaquetado para el runtime `flare`/`hyperflare` |

Datos adicionales del repo: tamano total 83,9 GB; tamano en disco de los pesos servidos 20,99 GiB; vocabulario 202.048; `image_concurrency=4`; carga de pesos en 1,9 s y arranque en 3,6 s; chunks de prefill de 4.096 tokens; 8 peticiones concurrentes; 98 grafos con 3.824 kernels SM120.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con torre de texto de 52 bloques y un codificador de vision de 50 capas. El checkpoint base estácuantizado de forma mixta: embeddings en NVFP4 con bloque G16 y gather de filas en Triton bajo demanda, MLPs en W4A4 NVFP4 G16, atencion en MXFP8 G32, `lm_head` en FP8 con escalado por tensor y cache KV de 52 capas calibrada en FP8. La distribucion FLARE anade un pase de kernels fundidos para Blackwell (SM120): RMSNorm centrada fusionada con el ajuste de esquema v2, MLP SwiGLU-NVFP4 fusionada, QK-norm/RoPE fusionados, salida con gate fusionado y staging/commit de la cache KV FP8, con PDL (Programmatic Dependent Launch) activado.

El entrenamiento del checkpoint base (corpus, numero de tokens, uso de RLHF o DPO, composicion del dataset) no está documentado en la informacion disponible. Sobre el checkpoint base se ha anadido el sidecar "Cobalt", un ajuste de activaciones en tiempo de ejecucion de rango 2 con Shrinkage-LDA oblicua sobre las capas 14 a 42 (`strength=1.15`), junto con el asistente DFlash-2 de 15 tokens para decodificacion especulativa. El autor incluye pruebas de aislamiento de prefijos en caches (`0 -> 0 -> 1 -> 1 -> 0`, devolviendo `cached=[0, 2398, 0, 2398, 2398]`) y soporte de batching mixto `C=8` combinando `steering_scale=0.0` y `1.0`.

## Capacidades

- Generacion de texto y razonamiento en contextos muy largos, con recuperacion exacta verificada en pruebas de tipo needle-in-a-haystack de 16K a 256K a multiples profundidades (9/9 respuestas exactas).
- Entrada de imagenes (pipeline `image-text-to-text`) con torre de vision de 50 capas y concurrencia de imagen 4; validado con una imagen PNG rojo/azul de 64x32 con salida "Left: red. Right: blue.".
- Aritmetica basica verificada: `37 * 43 = 1591` con `steering_scale=0.0` y `1.0`.
- Decodificacion especulativa DFlash-2 de 15 tokens integrada en el runtime.
- Soporte de tool calling / function calling: no disponible en la informacion suministrada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Ajuste de comportamiento por peticion mediante `core_parameters.steering_scale` (valores `0.0` y `1.0` documentados), con caches de prefijo aisladas por valor.
- Etiquetas think / modo de razonamiento explicito: no disponible.

## Casos de uso

- Recuperacion de informacion en documentos muy largos: el modelo sostiene 1.048.576 tokens de contexto con 1.105.920 tokens de KV en FP8 calibrado y 9/9 aciertos exactos en NIAH entre 16K y 256K, lo que permite indexar expedientes, libros tecnicos o logs completos sin fragmentar en chunks y reordenar por relevancia.
- Servicio de chat multimodal en una sola GPU de consumo: con 23,00 GiB cargados y 8 peticiones concurrentes en una RTX 5090 de 32 GiB, es viable atender 850-913 tok/s agregados a `C=8` en una unica maquina en lugar de un cluster.
- Generacion de codigo de baja latencia: 253-285 tok/s a `C=1` con contexto vacio (pico de codificacion), adecuado para autocompletado asistido o generacion de parches en una estacion de desarrollo.
- Analisis de imagenes con texto asociado: la torre de vision de 50 capas en MXFP8 permite procesar capturas de pantalla, diagramas o fotografia de producto dentro de la misma ventana de contexto que el texto, con hasta 4 imagenes concurrentes.
- Procesamiento por lotes de 128K tokens en pipelines internos: el prefill frio a 128K ronda los 6.096 tok/s y el decode a 128K los 156 tok/s, una combinacion razonable para resumenes de contratos, informes o actas con audiencia reducida.
- Evaluacion comparativa de comportamiento con y sin ajuste: el selector `steering_scale` por peticion y el aislamiento de caches de prefijo permiten pruebas A/B reales entre el modelo ajustado (1.0) y el checkpoint stock (0.0) sobre la misma instancia, sin reiniciar el servidor.
- Despliegue como endpoint compatible con `image-text-to-text` en scripts de investigacion: la carga de pesos en 1,9 s y el arranque en 3,6 s reducen el tiempo de iteracion en entornos de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones propias de throughput y verificacion en vivo, reproducidas a continuacion.

| Carga de trabajo (1x RTX 5090 32 GiB) | Stock QAD (`0.0`) | Cobalt (`1.0`, por defecto) |
|---|---:|---:|
| Prefill frio 8K / 32K | 10.463,4 / 9.542,9 tok/s | 10.395,3 / 9.469,0 tok/s |
| Prefill frio 64K / 128K | 7.961,7 / 6.134,1 tok/s | 7.944,2 / 6.096,3 tok/s |
| Pico de codificacion `C=1 @ 0K` (mediana / maximo) | 266,1 / 268,6 tok/s | 253,0 / 285,2 tok/s |
| Decode `C=1 @ 32K` / `64K` / `128K` | 159,6 / 175,3 / 166,9 tok/s | 186,3 / 183,0 / 156,1 tok/s |
| Decode `C=8 @ 0K` agregado (e2e / decode) | 872,5 / 903,8 tok/s | 913,1 / 974,8 tok/s |
| Decode `C=8 @ 32K` agregado (e2e / decode) | 867,1 / 878,4 tok/s | 850,4 / 860,9 tok/s |
| Decode `C=8 @ 64K` agregado (e2e / decode) | no disponible | 708,8 / 716,3 tok/s |

| Comprobacion en vivo (`gb202-tp1`) | Resultado | Estado |
|---|---|---|
| Sin deriva (`0.0` frente a omitido, `tok0` top-5) | 0,000000 | Exacto bit a bit |
| Aislamiento de prefijo (`0 -> 0 -> 1 -> 1 -> 0`) | `cached=[0, 2398, 0, 2398, 2398]` | Correcto |
| Matematicas (`37 * 43 = 1591`) | 1591 en 0.0 y 1.0 | Correcto |
| Vision multimodal (PNG 64x32 rojo/azul) | "Left: red. Right: blue." | Correcto |
| Steering por defecto (1.0 con `core_parameters` omitido; 0.0 explicito) | Aplica 1.0; 0.0 restaura stock | Correcto |
| Needle-in-a-Haystack (16K-256K, 1.0) | 9/9 passkeys exactos | Correcto |

El autor declara que el overhead del steering queda dentro de la varianza entre ejecuciones: prefill frio dentro del 0,8 % y agregado `C=8` dentro de mas/menos 5 %.

## Requisitos de hardware

- VRAM estimada: 23,00 GiB cargados por GPU y 21,0 GiB de pesos (20,99 GiB en disco), mas una reserva de cache KV de 7,33 GiB que da cabida a 1.105.920 tokens FP8. Con `--memory-limit -512M --kv-cache-extend off` la ejecucion cabe en una GPU de 32 GiB.
- GPU objetivo declarada: 1x NVIDIA Blackwell GB202 (RTX 5090 de 32 GiB), configuracion `gb202-tp1`. Los kernels fundidos y la PDL son especificos de SM120.
- Otras GPU: no disponibles en la informacion suministrada. Las arquitecturas no Blackwell no estan soportadas por el paquete precompilado.
- Despliegue: runtime `flare` / `hyperflare` mediante `flare run JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill frio de 10.395,3 tok/s a 8K y 6.096,3 tok/s a 128K; decode de 253,0 tok/s a `C=1 @ 0K` (mediana), 186,3 tok/s a `C=1 @ 32K` y 974,8 tok/s de decode agregado a `C=8 @ 0K`. Arranque en 3,6 s y carga de pesos en 1,9 s.
- Limite de concurrencia: 8 peticiones concurrentes; chunk de prefill de 4.096 tokens; `image_concurrency=4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE (JMNI-Labs) | 30B | 1.048.576 | NVFP4 / MXFP8 / FP8 calibrado | `muse-glimmer-license` (`other`) | HF, runtime `flare`, solo Blackwell |
| original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD | 30B | no disponible | NVFP4 / MXFP8 / FP8 | no disponible en la informacion | HF, checkpoint base |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | 30B (asistente DFlash-2) | no disponible | W4A16-NVFP4 | no disponible en la informacion | HF, componente de decodificacion especulativa |

Comparacion con modelos de otras familias (Llama, Qwen, Mistral): no disponible en la informacion suministrada; no se han proporcionado benchmarks frente a alternativas. Los dos unicos modelos comparables documentados son las dependencias del propio paquete, por lo que la unica comparativa con sentido es internamente: FLARE respecto al checkpoint QAD base, con deriva de logprobs de 0,000000 a `steering_scale=0.0` y throughput equivalente dentro del 0,8 % en prefill frio.

## Limitaciones y advertencias

- El tag `abliterated` y el sidecar de steering indican supresion de rechazos y modificacion de comportamiento en capas 14 a 42. Debe validarse el cumplimiento de politicas de contenido antes de exponerlo a usuarios finales.
- El steering se aplica por defecto (`steering_scale=1.0`); las peticiones que no envían `core_parameters` recibiran la variante ajustada, no el checkpoint stock. Cualquier evaluacion de calidad debe fijar explicitamente `steering_scale=0.0`.
- Licencia `other` con nombre `muse-glimmer-license`: los terminos concretos de uso comercial no están detallados en la informacion proporcionada; es obligatorio revisar `LICENSE.md` antes de desplegar.
- Dependencia fuerte de hardware: los 3.824 kernels SM120 y la PDL estan precompilados para Blackwell GB202; no hay ruta de ejecucion documentada en GPU anteriores ni en CPU.
- La ventana maxima de 1.048.576 tokens solo es alcanzable con el presupuesto de cache indicado; con `--memory-limit -512M --kv-cache-extend off` la capacidad efectiva depende de los 7,33 GiB asignados a KV.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion: no hay benchmarks de fidelidad, calibracion ni tasas de error publicados; las unicas comprobaciones son NIAH 9/9, una multiplicacion y una imagen sintetica.
- Concurrencia limitada a 8 peticiones y chunk de prefill de 4.096 tokens; no se documentan politicas de prioridad ni de cola.
- Integridad: el peso servido se publica con digest SHA-256 firmado (`46afbb1a36d65f45ca...` en el texto truncado de la model card) y huella publica `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`. Conviene verificar la firma antes de usar el artefacto en produccion, especialmente porque las descargas registradas son 0 y los likes 1.
- El plano del repo es de 83,9 GB frente a los 20,99 GiB en disco de los pesos servidos: la descarga completa del repositorio requiere espacio en disco muy superior al de la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE
- Checkpoint base: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Licencia (`LICENSE.md` del repo): https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE/blob/main/LICENSE.md
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion suministrada.
