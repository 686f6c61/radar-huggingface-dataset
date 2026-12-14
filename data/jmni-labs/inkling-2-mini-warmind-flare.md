# JMNI-Labs/Inkling-2-Mini-WARMIND-FLARE

## Resumen

Inkling 2 Mini WARMIND FLARE es un paquete de inferencia precompilado por JMNI-Labs que sirve el modelo `jcartu/Inkling-2-Mini-WARMIND`, una variante ORTH4C con preservación de abstención derivada del modelo multimodal `thinkingmachines/Inkling-2-Mini`. El paquete no es un modelo nuevo en sentido estricto: es un artefacto de despliegue optimizado con el runtime Flare (hyperflare-inference de NVIDIA) que combina el modelo objetivo con un drafter de difusión por bloques de cinco capas, `incoai/Inkling-2-Mini-DFlash2`, para decodificación especulativa de siete tokens por ronda.

La arquitectura subyacente es un transformer con bucles (looped transformer) de tipo MoE: 24 capas físicas que se despliegan como 48 capas lógicas, con capacidades de visión y uso de herramientas TML. El paquete FLARE incluye dos ramas de hardware: `gb202-tp1` para una única RTX 5090 (32 GiB, SM120) y `gb10-tp1` para una DGX Spark (GB10, SM121, 121 GiB). Ambas preservan la precisión del checkpoint original (BF16 en `lm_head`, MXFP8 en las capas L20-23 y expertos NVFP4) y aplican caché KV en formato NVFP4 `4o6k`.

La relevancia actual reside en que demuestra inferencia de un MoE multimodal con contexto declarado de 1M tokens sobre hardware de consumo (RTX 5090), con throughput agregado medido de hasta 1.528,8 tok/s a concurrencia 16 y una tasa de acierto de 188/200 en GSM8K emparejado. El repositorio ocupa 20,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) MoE, 24 capas fisicas a 48 logicas, con vision y tool use TML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin desglose publicado) |
| Longitud de contexto | 1M tokens (declarado); validado con passkey hasta 855K |
| Tipos de cuantizacion | MXFP8 (capas L20-23), NVFP4 (expertos), NVFP4 `4o6k` para KV cache, `--online-mxfp8`, BF16 en `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Flare (ramas `gb202-tp1` y `gb10-tp1`); pesos base derivados de safetensors del modelo original |

## Arquitectura y entrenamiento

El modelo objetivo es una variante ORTH4C de `thinkingmachines/Inkling-2-Mini` (commit `f6a35774`), un transformer con bucles en el que 24 capas fisicas se ejecutan como 48 capas logicas, con mezcla de expertos (MoE) y capacidades multimodales (image-text-to-text). La variante WARMIND anade preservacion de abstención, es decir, el modelo mantiene la capacidad de no responder cuando no dispone de información suficiente. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El paquete FLARE incorpora innovaciones de inferencia destacables: decodificación especulativa con un drafter de difusión por bloques de cinco capas (DFlash2) que propone siete tokens por ronda; kernels `b12x.moe.situ_moe` con escalas CSF inline sin pérdida; atención relativa 4D-TMA para SM120; Split-K QKV en Tensor Cores para decodificación; `VecResidualMixKernel`; commit de verificación por lotes; y poda de cubins. En la rama `gb10-tp1` se anaden convoluciones causales de decodificación fusionadas con compuertas de bucle y verificación estocástica fusionada en Triton.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento en streaming (etiquetas think).
- Generación de código: validado en pruebas de coding peak y en el conjunto `code2` de abbench.
- Matemáticas: 188/200 en GSM8K emparejado y 30/30 en MATH20/HARD10 en verificación exacta greedy.
- Visión: pipeline image-text-to-text, suite de visión con 5/5 PASS.
- Uso de herramientas (tool calling) mediante el sistema TML, con prueba de tool use superada.
- Recuperación de contexto largo: needle-in-a-haystack 24/24 PASS hasta 855K tokens.
- Concurrencia aislada: 8/8 PASS en aislamiento de sesiones concurrentes a C=8, sin fugas.
- Multilingüe: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens y mantiene abstención cuando no dispone de información, lo que reduce respuestas inventadas en dominios regulados.
- Generación de código en producción: soporta tool calling y ha demostrado 451,1 tok/s en `realwork` coding a C=1, adecuado para integrarse en pipelines de CI/CD y asistentes de IDE.
- Análisis de documentos largos con visión: al ser image-text-to-text y soportar 855K tokens de contexto validado, puede procesar informes escaneados, contratos o expedientes completos en una sola pasada.
- Razonamiento matemático verificado: con 94% en GSM8K y 100% en MATH20/HARD10, es apto para tutores automáticos o validación de cálculos en flujos financieros.
- Despliegue en estación de trabajo con GPU de consumo: la rama `gb202-tp1` cabe en una RTX 5090 de 32 GiB con 18,6 GiB de pesos (21,02 GiB cargados) y 9,77 GiB para KV, lo que permite prototipado local sin clúster.
- Servicio de inferencia de alta concurrencia: con 1.528,8 tok/s a C=16 y contexto 0, es adecuado para backends de chat o generación masiva en una sola GPU.
- Procesamiento por lotes en DGX Spark: la rama `gb10-tp1` soporta 5.171.200 tokens KV y capacidad especulativa de 256, útil para cargas batch de documentos largos.

## Benchmarks y rendimiento

Throughput agregado de decodificación (tok/s, LIL Bench 0.8.0, RTX 5090 32 GiB):

| Contexto \ Concurrencia | C=1 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|
| 0 | 254,4 | 690,4 | 1.058,8 | 1.528,8 |
| 8k | 267,6 | 692,1 | 1.042,9 | 1.562,4 |
| 32k | 254,6 | 645,9 | 1.003,7 | 1.354,0 |

Coding peak (5 ejecuciones secuenciales C=1): mediana 484,3 tok/s, media 482,1, máximo 530,8, mínimo 421,1, 0 ejecuciones CJK.

Prefill (Scout Requests):

| Contexto | Tokens | TTFT (s) | Prefill cliente (tok/s) |
|---|---:|---:|---:|
| 8k | 8.191 | 0,50 | 16.328 (warm 23.513) |
| 32k | 32.291 | 1,51 | 21.417 (warm 22.978) |
| 64k | 64.433 | 3,16 | 20.389 |

Calidad: GSM8K emparejado 188/200 (94,0%) a t=0,0, C=16, seed 42, con 2.078,8 tok/s agregados y +0,5 pp frente al control FP8 KV (187/200, McNemar p=1,0); MATH20/HARD10 30/30 (100%); needle-in-a-haystack 24/24 PASS hasta 855K; aislamiento cross-talk 8/8 PASS; suite Flare Server y Vision 5/5 PASS.

## Requisitos de hardware

- VRAM estimada: 18,6 GiB de pesos (21,02 GiB cargados) más 9,77 GiB para 917.504 tokens KV en la rama `gb202-tp1`; en `gb10-tp1` se dispone de 121 GiB y 5.171.200 tokens KV.
- GPU recomendadas: NVIDIA RTX 5090 (GB202, SM120, 32 GiB) para `gb202-tp1`; NVIDIA DGX Spark (GB10, SM121, 121 GiB) para `gb10-tp1`.
- Cabe en GPU de consumo: sí, en una RTX 5090 con 32 GiB; arranque en frío de 5,09 s.
- Opciones de despliegue: runtime Flare (`flare run JMNI-Labs/Inkling-2-Mini-WARMIND-FLARE --revision gb202-tp1`), servidor en el puerto 8000 con `max_concurrency=16`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,50 s a 8k, 1,51 s a 32k y 3,16 s a 64k; decodificación de 254,4 a 1.528,8 tok/s según concurrencia y contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-WARMIND-FLARE (este) | no disponible (24→48 capas MoE) | 1M | GSM8K 94,0%; 1.528,8 tok/s C=16 | Apache 2.0 | Paquete Flare, 2 ramas de hardware |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| jcartu/Inkling-2-Mini-WARMIND (objetivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible (5 capas) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: mitigado parcialmente por la variante ORTH4C con preservación de abstención, pero no eliminado; el modelo puede generar contenido incorrecto en dominios fuera de su distribución.
- Limitaciones de contexto: el contexto declarado es de 1M tokens, pero la validación de passkey solo llega a 855K; el rendimiento más allá de ese umbral no está verificado.
- Idiomas: no se documentan los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no indicada en la información disponible.
- Dependencia de hardware específico: el paquete solo incluye ramas para SM120 (RTX 5090) y SM121 (DGX Spark); no es portable a otras GPU sin recompilación.
- Firma de producción: el primer arranque headless requiere aceptar explícitamente la clave del publicador `JMNI-Labs` con `--dangerously-accept-publisher` y `--dangerously-approve-key`.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-WARMIND-FLARE
- Modelo base objetivo: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
