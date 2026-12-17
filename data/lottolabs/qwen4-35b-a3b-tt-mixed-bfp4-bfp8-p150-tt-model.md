# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model es un paquete de despliegue (serving bundle) publicado por Lottolabs para ejecutar el modelo base Qwen/Qwen4-35B-A3B sobre un unico chip Tenstorrent Blackhole P150 con 32 GiB de DRAM. No es un modelo entrenado desde cero, sino una distribucion optimizada de pesos y configuracion para la pila `tt-model`/`vllm` de Tenstorrent, con cuantizacion mixta BFP4/BFP8 y perfiles de ejecucion precompilados.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto multimodal (texto, vision e imagen/video en los perfiles habilitados). La ficha se centra en la revision `r7`, que corrige defectos de las revisiones `r1`-`r6` (expertos compartidos sin calibrar, fallo de arranque en perfiles de vision y corrupcion de cache de prefijos) e incorpora muestreo Gumbel-max en dispositivo, perfiles de contexto largo optativos (hasta 524K experimental) y soporte nativo de video.

Su relevancia radica en que demuestra inferencia de un MoE de 35B en hardware no-GPU (accelerator Tenstorrent Blackhole) con velocidades de decodificacion de ~116 tok/s en perfil single y cuantizacion de 4 y 8 bits, lo que abre la evaluacion de alternativas de hardware para despliegue de LLM en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B; vision tower BF16 en dispositivo |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | ~3B (segun nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 131K por defecto; perfiles optativos 262K y 524K (experimental) |
| Tipos de cuantizacion | Mixta BFP4 (expertos compartidos GPTQ calibrados a 131K) y BFP8 (KV cache e indexer key cache E4M3 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tensorbin` (formato propietario Tenstorrent); repo de 9,7 GB |

## Arquitectura y entrenamiento

El paquete distribuye los pesos del modelo base Qwen/Qwen4-35B-A3B en formato `.tensorbin` para el acelerador Tenstorrent Blackhole P150. La arquitectura subyacente es un transformer MoE con 35B parametros totales y ~3B activos, con atencion densa en prefill y, en los perfiles de contexto largo optativos, decodificacion con atencion dispersa QSA (`QWEN4_QSA_DECODE=1`) que selecciona los top-512 grupos (presupuesto de 2.048 tokens de atencion por paso) mediante seleccion radix `uint32` exacta sobre una cache de indices de 8 bits E4M3.

La cuantizacion mixta combina BFP4 en los expertos compartidos, calibrados con GPTQ a 131K de contexto (`shared_bfp4_gptq_131k/`, 67,55 MiB, 80 archivos `.tensorbin`), y BFP8 en la KV cache. La revision `r7` corrige que las revisiones `r1`-`r6` arrancaban con expertos compartidos en BFP4 por redondeo simple (RTN) en lugar de los calibrados, lo que degradaba la calidad (KL 0,0632 frente a 0,0573 en la puerta de 42K). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO en la informacion proporcionada. Innovaciones tecnicas destacables del bundle: muestreo Gumbel-max en dispositivo con reproducibilidad bit-identica entre host y dispositivo (distancia TV <= 5,1e-5), y torre de vision BF16 en dispositivo (`tt_bf16`, HiFi4, 0,95 GiB de DRAM, 11 buckets de precompilacion).

## Capacidades

- Generacion de texto en modo estandar y modo razonamiento (`reasoning_effort=high`).
- Capacidades multimodales: entrada de imagen (perfiles `single-vision`, `multi-vision`) y video nativo (perfiles `single-video`, `multi-video`, `single-262k-video`) con decodificacion `cv2` directa sin subproceso `ffmpeg`.
- Contexto largo: 131K por defecto, 262K y 524K optativos con atencion dispersa QSA.
- Muestreo configurable: temperatura, top-k, top-p, presence penalty, y muestreo Gumbel-max en dispositivo con reproducibilidad por semilla entre modos `single`, `multi` (B=1..4) y `multi-vision` (70/70 exactos).
- Reutilizacion de cache de prefijos (prefix reuse) con la correccion de corrupcion introducida en `r5.1` y mantenida en `r7`.
- Batched inference multi-request (perfiles `multi`, B=1..4) y decodificacion especulativa MTP (perfil `single-no-mtp` como alternativa sin drafting).
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Inferencia de LLM en hardware no-GPU: despliegue de un MoE de 35B sobre un unico chip Tenstorrent Blackhole P150 con 32 GiB de DRAM, util para evaluar alternativas a GPU en entornos con restricciones de suministro o consumo.
- Asistente conversacional de contexto largo: el perfil por defecto de 131K tokens permite mantener conversaciones multi-turno extensas con reutilizacion de cache de prefijos, evitando recomputar el historial en cada turno.
- Analisis de documentos extensos: los perfiles `single-262k` y `single-524k` (experimental) permiten recuperar hechos distantes en entradas de cientos de miles de tokens; el bundle reporta 3/3 en recuperacion de hechos distantes a 524K en posiciones 10%/50%/90%.
- Procesamiento de video con texto en pantalla: los perfiles `-video` con `QWEN4_VIDEO_MAX_PIXELS` configurable permiten transcribir o responder preguntas sobre texto fino en clips; con 75M px se obtiene 7/8 (87,5%) en un benchmark de needle de 8 clips de 3 minutos frente a 3/8 con el valor por defecto de 25,17M px.
- Servicio de generacion de texto de baja latencia: en perfil `single` con decodificacion Gumbel-max en dispositivo se miden 116,28-116,83 tok/s en regimen no-thinking y 111,51 tok/s en regimen high, adecuado para aplicaciones interactivas.
- Despliegue por lotes en produccion: los perfiles `multi` (B=1..4) permiten atender varias peticiones concurrentes en un solo chip con reproducibilidad por semilla entre tamanos de batch.
- Evaluacion comparativa de cuantizacion: el bundle documenta metricas de calidad (KL, Top-1, dPPL) por profundidad de contexto (2K/8K/32K/131K), util para validar el impacto de BFP4/BFP8 antes de pasar a produccion.

## Benchmarks y rendimiento

Metricas de calidad reportadas por el autor para `r7` (con expertos compartidos GPTQ-BFP4 calibrados a 131K):

| Metrica | Valor |
|---|---|
| Puerta 42K assistant-masked (KL) | 0,0573 |
| Puerta 42K assistant-masked (Top-1) | 93,75% |
| Puerta 42K assistant-masked (dPPL) | +1,40% |
| Profundidad densa 2K (KL) | 0,0289 |
| Profundidad densa 8K (KL) | 0,0275 |
| Profundidad densa 32K (KL) | 0,0615 |
| Profundidad densa 131K (KL) | 0,0722 |
| Profundidad densa 131K (Top-1) | 93,16% |

Rendimiento de decodificacion (perfil `single`, `tt-model serve`, 30 prompts por regimen):

| Regimen | r7 | r6 | Delta |
|---|---|---|---|
| no-thinking (T=0,7, top_k=20, top_p=0,8) | 116,28-116,83 tok/s | 106,32-107,06 tok/s | +9,13% a +9,37% |
| reasoning_effort=high (T=1,0, top_k=20, top_p=0,95) | 111,51 tok/s | 104,50 tok/s | +6,71% |
| greedy (T=0,0) | 116,59-117,02 tok/s | 117,15-117,37 tok/s | -0,11% a -0,66% (dentro de ruido) |

Otros datos: prefill en frio de 509.952 tokens en perfil `single-524k` tarda 451,7 s (7,5 min); la seleccion radix top-512 es exacta 512/512 a 131K, 262K y 524K; reproducibilidad cross-mode 70/70 exacta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: un unico chip Tenstorrent Blackhole P150 con 32 GiB de DRAM; el repo ocupa 9,7 GB.
- Torre de vision: 0,95 GiB de DRAM adicionales en BF16 (`tt_bf16`, HiFi4).
- No se indica compatibilidad con GPU NVIDIA/AMD; el bundle es especifico de Tenstorrent (`tt-model serve` sobre `vllm`).
- Opciones de despliegue: `tt-model serve` (pila Tenstorrent/vLLM); 12 perfiles precompilados (`single`, `single-no-mtp`, `multi`, `single-vision`, `multi-vision`, `single-video`, `multi-video`, `single-262k`, `single-262k-video`, `single-524k`, entre otros).
- Throughput medido: ~116 tok/s en perfil single no-thinking y greedy; ~111,5 tok/s en modo razonamiento high.
- Latencia de prefill: 12,22 s en frio para ~12.553 tokens de prompt (video, 25,17M px); 31,80 s para ~37.393 tokens (video, 75M px); 451,7 s para 509.952 tokens en perfil 524K.
- No se proporcionan estimaciones de VRAM para GPU ni recomendaciones de modelos de GPU concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (este) | 35B totales / ~3B activos | 131K (262K/524K optativos) | Apache 2.0 | Tenstorrent Blackhole P150 (32 GiB DRAM) | Hugging Face (Lottolabs), 0 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en la informacion | no disponible en la informacion | GPU estandar (formato original) | Hugging Face (Qwen) |
| Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 r6 | 35B totales / ~3B activos | 131K | Apache 2.0 | Tenstorrent Blackhole P150 | Revision anterior del mismo repo |

No se dispone de datos de benchmarks comparativos con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle es especifico de hardware Tenstorrent Blackhole P150; no es portable a GPU sin reconversion de pesos desde el modelo base.
- La revision `single-524k` es experimental: solo se valido en recuperacion de hechos distantes (3/3) y seleccion radix, no en perplejidad/KL de vocabulario completo por encima de 131K; el autor recomienda `single-262k` para produccion.
- Las revisiones `r1`-`r6` tienen defectos conocidos: expertos compartidos sin calibrar (calidad inferior a la publicada), fallo de arranque en perfiles de vision en `r6` y corrupcion de cache de prefijos en `r3`-`r5`; debe usarse `r7` o superior.
- Las salidas con semilla y greedy de `r7` difieren de `r6` por el cambio a Gumbel-max y a expertos calibrados; no son comparables bit a bit entre revisiones.
- En video, el valor por defecto de `QWEN4_VIDEO_MAX_PIXELS` (25,17M px) degrada la resolucion por fotograma en clips largos y reduce la precision en texto pequeno (3/8 frente a 7/8 con 75M px).
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de alucinacion en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, no detallada en la informacion disponible.
- El repo tiene 0 descargas y 2 likes; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos `r7`: commit `8a24f0e34ee432b8e340cdab617d8e74dec632d4` (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
