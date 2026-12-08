# momokokong/Qwen4-35B-A3B-Dflash2-TC-v1

## Resumen

Qwen4-35B-A3B-Dflash2-TC-v1 es un modelo borrador (draft model) para decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario momokokong como fine-tune del borrador RadixArk/Qwen4-35B-A3B-Dflash2, que a su vez acelera al modelo objetivo Qwen/Qwen4-35B-A3B. Su función es proponer tokens candidatos que el modelo objetivo verifica de forma sin pérdida (lossless verification), de modo que la calidad final de la salida la determina siempre el modelo grande y el borrador solo aporta velocidad.

El ajuste se centra en tres frentes: conversación en chino tradicional (Taiwán), llamadas a herramientas estructuradas y flujos de trabajo de agentes personales, manteniendo la tasa de aceptación original en inglés y generación de código. Se entrenó con SpecForge sobre una única NVIDIA DGX Spark (GB10, sm_121) mediante fine-tuning on-policy sobre 10.000 ejemplos regenerados por el propio modelo objetivo.

Técnicamente es un DFlash2DraftModel de 395.158.784 parámetros (81 tensores BF16, unos 754 MiB), con 5 capas causales GQA y convoluciones agrupadas causales. No incluye embeddings ni LM head: los comparte con el modelo objetivo en tiempo de inferencia, por lo que solo es utilizable dentro de un servidor SGLang configurado con decodificación especulativa DFLASH.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas causales GQA (is_causal: true) + convolución grouped_causal (kernel_size=2, group_size=16) |
| Parametros totales | 395.158.784 (81 tensores BF16, 754 MiB) |
| Parametros activos | no disponible (no es MoE; es un borrador de decodificación especulativa) |
| Longitud de contexto | sliding window de 2048; el contexto real lo fija el modelo objetivo (hasta 262144 en la configuración de referencia) |
| Tipos de cuantizacion | BF16 (único formato publicado); KV cache del borrador en bf16 |
| Idiomas soportados | zh (chino tradicional), en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) + config.json |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DFlash2. Consta de 5 capas causales con atención GQA (16 cabezas de consulta, 2 cabezas KV, head_dim=128), hidden_size=2048 e intermediate_size=6144, más convoluciones causales agrupadas con kernel_size=2 y group_size=16. Usa una ventana deslizante de 2048 tokens y un token máscara con ID 248077. En inferencia consume capas ocultas auxiliares del modelo objetivo en las posiciones [19, 23, 27, 31, 35] y emplea un selector de candidatos con rank=256 y top_k=16. El entrenamiento valida con block_size=8, aunque admite inferencia con block_size=4 u 8.

El ajuste se hizo con SpecForge sobre una sola DGX Spark GB10, partiendo del borrador RadixArk/Qwen4-35B-A3B-Dflash2 como warm-start. El dataset consta de 10.000 ejemplos de entrenamiento (9.998 tras filtrar por longitud 4096) y 400 de validación, todos regenerados on-policy por el modelo objetivo dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 con reasoning_effort="off", para alinear el vocabulario y el formato de herramientas con la distribución real de salida. El 96% de los datos proviene de ocho conjuntos abiertos de licencia laxa, entre ellos twinkle-ai/tw-reasoning-instruct-50k (28%), yentinglin/twllm-data (14%) y m-a-p/CodeFeedback-Filtered-Instruct. La curva de validación converge de eval/avg_loss 3,4177 en el paso 100 a 3,2842 en el paso 900 (pesos publicados), con avg_acc 0,4771 y simulated_acc_len 2,7832.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de tokens que el modelo objetivo Qwen4-35B-A3B verifica sin pérdida; no genera texto de forma autónoma.
- Mejora de aceptación en chino tradicional conversacional y de razonamiento (tc_chat).
- Mejora marcada en llamadas a herramientas estructuradas en chino tradicional (tc_tool), con longitud de aceptación de 4,585 con block_size=8.
- Soporte de flujos de agentes locales multi-paso (agent workflows).
- Mantiene la aceptación en generación de código y en conversación y tool calling en inglés.
- No soporta tool calling por sí mismo: hereda el parser y el chat template del modelo objetivo (qwen4).
- Sin capacidades de visión ni audio.
- Idiomas efectivos: chino tradicional e inglés; el resto depende del modelo objetivo.

## Casos de uso

- Despliegue de agentes locales de baja latencia en chino tradicional: con block_size=8 el borrador eleva el decode a 71,42 tok/s (frente a 65,56 del original) y reduce el TPOT mediano a 10,35 ms, adecuado para asistentes personales interactivos.
- Automatización de tool calling en producción: en la categoría tc_tool el decode sube un 39,5% (74,01 a 103,24 tok/s) con block_size=8, lo que acelera pipelines que encadenan llamadas a funciones estructuradas.
- Servidores de chat multi-usuario: con block_size=4 y concurrencia 4 alcanza 115,92 tok/s agregados (+4,91% frente al borrador original), útil para endpoints con varias sesiones simultáneas.
- Generación de código asistida: mantiene e incluso mejora ligeramente la aceptación en código (AL 4,640 a 4,830 con block_size=8), por lo que sirve para IDE y revisión de código sobre el modelo objetivo.
- Asistentes conversacionales en inglés con herramientas: conserva la tasa de aceptación original (AL 2,628 a 2,690 con block_size=8), sin degradar el rendimiento previo.
- Investigación en decodificación especulativa: el repositorio de GitHub incluye la receta de fine-tuning en una sola GPU, parches de SpecForge, conversor de pesos y scripts de evaluación A/B por capas, útiles para reproducir o adaptar el método a otros idiomas.
- Evaluación comparativa de borradores: sirve como referencia para medir el impacto de un fine-tune lingüístico sobre la aceptación de un borrador DFlash2 en SGLang.

## Benchmarks y rendimiento

Datos A/B del autor frente al borrador original RadixArk/Qwen4-35B-A3B-Dflash2. Entorno: 1× NVIDIA DGX Spark GB10 (sm_121, 128 GB de memoria unificada), SGLang imagen lmsysorg/sglang:qwen4, target dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4, GPU_UTIL=0.62, context_length=262144, KV cache del borrador en bf16, verificación por bloques, reasoning_effort="off", temperature=0.0, max_tokens=384. Conjunto de 50 preguntas de una sola ruta más prueba de concurrencia 4.

| Configuración | Borrador | Block size | Decode tok/s (1 ruta) | E2E tok/s (1 ruta) | Accept Len | Accept Rate | TTFT mediana | TPOT mediana | tok/s con 4 concurrentes | AL con 4 concurrentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline_bs4 | original | 4 | 63,95 | 61,26 | 2,452 | 48,4% | 166,2 ms | 15,70 ms | 110,49 | 1,794 |
| tcv1_bs4 | tc-v1 | 4 | 65,26 (+2,05%) | 62,79 (+2,50%) | 2,513 (+0,062) | 50,4% | 167,0 ms | 14,02 ms | 115,92 (+4,91%) | 1,954 |
| baseline_bs8 | original | 8 | 65,56 | 63,01 | 2,815 | 25,9% | 171,9 ms | 15,35 ms | 94,52 | 1,939 |
| tcv1_bs8 | tc-v1 | 8 | 71,42 (+8,94% vs BS8; +11,68% vs BS4) | 68,49 (+8,69%) | 3,059 (+0,243) | 29,4% | 153,5 ms | 10,35 ms | 106,74 (+12,93% vs BS8) | 2,116 |

Desglose por dominio (decode tok/s y AL):

| Categoría | Preguntas | BS4 original → tc-v1 | BS8 original → tc-v1 |
|---|---:|---|---|
| tc_chat | 18 | 58,65 → 59,46 (+1,4%; AL 2,231 → 2,273) | 57,44 → 63,57 (+10,7%; AL 2,442 → 2,694) |
| tc_tool | 8 | 73,07 → 79,93 (+9,4%; AL 2,871 → 3,159) | 74,01 → 103,24 (+39,5%; AL 3,291 → 4,585) |
| agent | 8 | 56,84 → 60,77 (+6,9%; AL 2,165 → 2,327) | 57,01 → 62,16 (+9,0%; AL 2,431 → 2,646) |
| code | 8 | 85,65 → 84,63 (-1,2%; AL 3,314 → 3,286) | 106,36 → 111,10 (+4,5%; AL 4,640 → 4,830) |
| en_chat_tool | 8 | 59,92 → 60,76 (+1,4%; AL 2,327 → 2,370) | 60,22 → 61,75 (+2,5%; AL 2,628 → 2,690) |

Curva de validación (400 ejemplos):

| Step | eval/avg_loss | eval/avg_acc | eval/simulated_acc_len |
|---:|---:|---:|---:|
| 100 | 3,4177 | 0,4672 | 2,6880 |
| 300 | 3,3304 | 0,4733 | 2,7495 |
| 500 | 3,3002 | 0,4756 | 2,7694 |
| 700 | 3,2898 | 0,4769 | 2,7756 |
| 900 (-best, pesos publicados) | 3,2842 | 0,4771 | 2,7832 |

## Requisitos de hardware

- VRAM del borrador: unos 754 MiB en BF16 (81 tensores). Se suma a la memoria del modelo objetivo Qwen4-35B-A3B, que es el verdadero consumidor de VRAM.
- GPU probada por el autor: 1× NVIDIA DGX Spark GB10 (sm_121, 128 GB de memoria unificada), con GPU_UTIL=0.62 y contexto de 262144.
- GPU recomendadas: cualquier GPU compatible con SGLang y DFLASH que pueda alojar el modelo objetivo de 35B; el borrador añade una sobrecarga mínima. No hay datos publicados para A100, H100 o RTX 4090 con este borrador concreto.
- Cabe en GPU de consumo solo si el modelo objetivo también cabe; el borrador en sí ocupa menos de 1 GB.
- Despliegue: exclusivamente SGLang con --speculative-algorithm DFLASH, --speculative-draft-model-path apuntando a este repositorio, --speculative-draft-kv-cache-dtype bf16 y --speculative-use-block-verification. No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT mediana de 153,5 ms y TPOT mediana de 10,35 ms con block_size=8 en DGX Spark GB10; decode de 71,42 tok/s en una ruta y 106,74 tok/s con 4 concurrentes.
- Advertencia de despliegue: es obligatorio mantener la KV cache del borrador en bf16; con FP4 la captura de CUDA Graph del borrador falla.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---:|---|---|---|---|
| momokokong/Qwen4-35B-A3B-Dflash2-TC-v1 | Borrador DFlash2 (fine-tune) | 395.158.784 | Ventana 2048 (contexto del target hasta 262144) | apache-2.0 | Hugging Face, 0 descargas, 0 likes | Base de la comparación: +8,94% decode con BS8 frente al borrador original |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 (original) | 395M BF16 | Ventana 2048 | no disponible en la información proporcionada | Hugging Face | Referencia A/B: 65,56 tok/s decode con BS8, AL 2,815 |
| Qwen/Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales, A3B activos | hasta 262144 en la configuración de referencia | no disponible en la información proporcionada | Hugging Face | Modelo verificado; determina la calidad de salida |

No se dispone de comparación con otros borradores de decodificación especulativa de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo objetivo Qwen4-35B-A3B no puede producir texto, ya que no incluye embed_tokens ni lm_head.
- Solo funciona con SGLang y el algoritmo DFLASH; no hay soporte para otros runtimes de inferencia.
- El fine-tune está orientado a chino tradicional e inglés; el rendimiento en otros idiomas no se ha evaluado y depende del modelo objetivo.
- El repositorio tiene 0 descargas y 0 likes, y los pesos se publicaron el 2026-12-08: no hay validación independiente de los resultados A/B, que proceden únicamente del autor.
- Las métricas se obtuvieron con un target no oficial (dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4) y reasoning_effort="off"; el comportamiento puede variar con otros targets o con el modo de razonamiento activado.
- Con block_size=4 la mejora es marginal (+2,05% en decode de una ruta) y en la categoría de código se observa una ligera regresión (-1,2%).
- La tasa de aceptación con block_size=8 es baja en términos absolutos (29,4%), lo que implica que la mayor parte de los tokens propuestos se descartan en la verificación.
- Riesgo de alucinación y sesgos: no aplica al borrador en sí, puesto que la verificación es sin pérdida; la calidad y los sesgos de la salida final son responsabilidad del modelo objetivo.
- Uso comercial permitido por la licencia apache-2.0, pero conviene verificar las licencias del modelo objetivo y de los datasets de entrenamiento (el 4% restante de los datos no se detalla en la información disponible).
- El modelo objetivo empleado en el entrenamiento está etiquetado como "UNCENSORED", lo que puede influir en la distribución de datos y en el comportamiento del borrador en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momokokong/Qwen4-35B-A3B-Dflash2-TC-v1
- Repositorio GitHub con receta de entrenamiento y scripts: https://github.com/momokokong/Qwen4-35B-A3B-Dflash2-TC-v1
- Borrador base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SpecForge: https://github.com/sgl-project/SpecForge
- SGLang: https://github.com/sgl-project/sglang
