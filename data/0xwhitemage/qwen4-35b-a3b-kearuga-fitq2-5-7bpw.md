# 0xWhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw

## Resumen

Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw es una cuantización de precisión mixta del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario 0xWhiteMage el 27 de diciembre de 2026. El objetivo es ejecutar un modelo de arquitectura mixture-of-experts de 29.520.938.807 parámetros de pesos en una única GPU consumer de gama alta con memoria unificada, en concreto una NVIDIA DGX Spark (GB10) con 128 GB, manteniendo una tasa de coincidencia top-1 del 93,8867 % frente al modelo base en el split `fast_core` de QuantMark.

La cuantización emplea el formato propietario FITQ 2.0 (`fitq2`), con un presupuesto nominal de 5,70 bits por peso y un tamaño efectivo de 6,08 bpw en modo por defecto (5,85 bpw si las embeddings residen en host). Según la model card, ocupa 24,8 GiB de pesos del decodificador en GPU, frente a los 36,91 GiB de la versión oficial en FP8, y alcanza 111,6 tok/s en decodificación de código con petición única usando decodificación especulativa DFlash2.

Es relevante porque demuestra que una compresión agresiva sensible a la sensibilidad por capa puede situarse en la frontera de Pareto de calidad frente a FP8 oficial con un tercio menos de bits, habilitando despliegue local de un MoE de 35B en hardware de escritorio/unificado. El pipeline declarado es `image-text-to-text` y el idioma documentado es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`), cuantización FITQ 2.0 sensible a la sensibilidad por capa |
| Parametros totales | 29.520.938.807 (metadatos del Hub; el nombre del modelo hace referencia a 35B) |
| Parametros activos | 3B (inferido de la nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq5`/`fq6` en expertos enrutados; `plain8` en proyecciones densas; BF16/FP32 exacto en embeddings, LM head, normas, routers y gates; tabla PLE n-gram de 38,15 GiB en precisión exacta |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `fitq`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de arquitectura mixture-of-experts con expertos enrutados que acumulan la mayor parte del cómputo. La cuantización Kearuga FITQ 2.0 aplica un presupuesto de 5,70 bpw nominal y preserva en BF16/FP32 los componentes considerados sensibles: embeddings, LM head, capas de normalización, routers y gates. Las proyecciones densas se mantienen en `plain8`, y solo los expertos enrutados en bloque se comprimen con `fq5` o `fq6` según su sensibilidad medida. Se mantiene además una tabla PLE (n-gram) de 38,15 GiB en precisión exacta.

No se documenta en la información disponible el detalle del entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La model card indica que la cuantización parte de los pesos sin modificar de Qwen/Qwen4-35B-A3B en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`. Como innovación técnica en inferencia, el autor proporciona decodificación especulativa DFlash2 con salida greedy idéntica a la decodificación sin draft, y rutas de servicio en TensorFold (FITQ 2.0 CUDA nativo), TandemEngine (MXFP8) y REXL3 (exportación EXL3 con pérdida).

## Capacidades

- Generación de texto y pipeline `image-text-to-text` según los metadatos del Hub.
- Razonamiento y generación de código, evaluados en el dominio `code` del conjunto QuantMark.
- Capacidades agénticas y de sesiones multi-turno (`agentic`, `realmark_sessions` en la evaluación).
- Procesamiento de documentos técnicos y científicos (`canary_syslogs`, `canary_scientific`, `canary_legal` en la evaluación).
- Decodificación especulativa DFlash2 integrada para acelerar peticiones individuales sin alterar la salida greedy.
- Servicio tanto con petición única como concurrente (hasta 216,4 tok/s reportados en modo concurrente).
- No se documentan capacidades de tool calling, function calling, audio ni modo pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de código local en estación de trabajo: con 111,6 tok/s en petición única y DFlash2, permite autocompletado y generación de funciones en edición interactiva sin depender de la nube, dentro de 24,8 GiB de pesos en GPU.
- Despliegue en DGX Spark o hardware GB10 de 128 GB: el tamaño reducido (24,8 GiB de decodificador) deja margen para el contexto KV y otras cargas, con arranque en frío documentado de 32,7 segundos (21,0 s en caliente), adecuado para servidores personales de desarrollo.
- Servicio concurrente de baja latencia: con 216,4 tok/s en modo concurrente, puede atender varios usuarios o agentes en paralelo en una única máquina, útil para entornos de equipo pequeños.
- Procesamiento de logs y trazas de sistema: el dominio `canary_syslogs` obtiene fidelidad del 98,93 %, lo que respalda su uso en resumen y clasificación de logs técnicos.
- Análisis de documentación legal y científica: los dominios `canary_legal` y `canary_scientific` mantienen fidelidades del 98,28 % y 98,28 %, adecuados para extracción de entidades y resúmenes sobre corpus técnicos.
- Evaluación de estrategias de cuantización: al publicarse con métricas QuantMark detalladas por dominio, sirve como referencia reproducible para comparar formatos (`fitq2`, `exl3`, `rad`, `fp8`) en proyectos de investigación sobre cuantización de MoE.
- Integración multi-motor: la disponibilidad de rutas TensorFold, TandemEngine y exportación REXL3 permite elegir motor según el hardware y comparar rendimiento entre backends.

## Benchmarks y rendimiento

Los datos proceden del leaderboard QuantMark Qwen4 (split `fast_core` de 70 filas, 10 dominios y 72.743 tokens, envío `#49` fusionado el 28 de diciembre de 2026) y de mediciones del autor en DGX Spark.

| Modelo | Formato | bpw efectivo | GiB en GPU | `fast_core` top-1 | Macro KL |
|---|---:|---:|---:|---:|---:|
| IQ6R long-MTP (Radiance) | `rad` | 7,20 | 29,38 | 94,25 % | 0,01875 |
| Qwen4 SAGE REXL3 (5.64 bpw) | `exl3` | 6,29 | 25,65 | 94,05 % | 0,02505 |
| Qwen4 EXLR8 v2 (5.55 bpw) | `exlr8-v2` | 6,01 | 24,51 | 93,97 % | 0,02551 |
| IQ5R V4 DF2 1215 | `rad` | 5,59 | 22,80 | 93,92 % | 0,02123 |
| Qwen4 Kearuga FITQ 2.0 (5.70 bpw) | `fitq2` | 6,08 | 24,82 | 93,89 % | 0,01744 |
| Qwen4 EXLR8 v3 (32GB) | `exlr8-v2` | 5,83 | 23,77 | 93,85 % | 0,02562 |
| Qwen4 Official (FP8) | `fp8` | 9,05 | 36,91 | 93,81 % | 0,02682 |
| Qwen4 Launch80 FITQ (previa número 1) | `fitq` | 5,06 | no disponible | 92,46 % | 0,03746 |

Métricas adicionales del modelo:

| Métrica | Valor |
|---|---:|
| Tasa de coincidencia top-1 | 93,8867 % |
| KL macro (media de 10 dominios, cota inferior) | 0,017444 |
| KL media ponderada por tokens (cota inferior) | 0,019704 |
| Fidelidad (`100·exp(-KL)`) | 98,27 % |
| Cobertura top-K / cobertura de masa | 0,9092 / 0,9940 |
| Tokens evaluados | 72.743 |

Por dominio (KL media, fidelidad y tokens): `reasoning` 4.248 / 0,009632 / 99,04 %; `canary_syslogs` 7.234 / 0,010721 / 98,93 %; `realmark_sessions` 5.562 / 0,012758 / 98,73 %; `prose` 5.706 / 0,015121 / 98,50 %; `code` 2.359 / 0,015582 / 98,45 %; `canary_literary` 13.222 / 0,016892 / 98,33 %; `canary_scientific` 13.370 / 0,017305 / 98,28 %; `agentic` 3.235 / 0,018393 / 98,18 %; `multilingual` 4.449 / 0,018924 / 98,13 %; `canary_legal` 13.358 / sin fidelidad desglosada en el extracto.

Rendimiento medido en una DGX Spark: 111,6 tok/s en petición única de código con DFlash2 (frente a 32,1 tok/s sin draft), 216,4 tok/s en modo concurrente, arranque en frío de 32,7 s (frente a 40,5 minutos) y arranque en caliente de 21,0 s.

## Requisitos de hardware

- VRAM estimada: 24,82 GiB de pesos del decodificador en GPU en el modo por defecto (6,08 bpw efectivo); 5,85 bpw efectivos con `--embedding-residency host`.
- Memoria total: la tabla PLE n-gram de 38,15 GiB permanece en precisión exacta, por lo que el requisito real de memoria total supera los 24,82 GiB de GPU; el montaje documentado es una DGX Spark con 128 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo oficial; no se publican requisitos para A100, H100 ni RTX 4090.
- GPU consumer: no cabe en GPUs de consumo con 24 GB o menos dado el tamaño de pesos y la tabla PLE; podría encajar en configuraciones con memoria unificada de 128 GB como GB10.
- Opciones de despliegue: TensorFold (FITQ 2.0 CUDA nativo), TandemEngine (MXFP8), exportación EXL3 para REXL3. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111,6 tok/s en petición única (exacto), 216,4 tok/s concurrente; arranque en frío 32,7 s, en caliente 21,0 s.

## Comparativa con modelos similares

| Modelo | Formato | bpw efectivo | GiB en GPU | top-1 `fast_core` | Macro KL | Licencia |
|---|---|---:|---:|---:|---:|---|
| Kearuga FITQ 2.0 (5.70 bpw) | `fitq2` | 6,08 | 24,82 | 93,89 % | 0,01744 | Apache 2.0 |
| Qwen4 Official (FP8) | `fp8` | 9,05 | 36,91 | 93,81 % | 0,02682 | no disponible |
| Qwen4 EXLR8 v2 (5.55 bpw) | `exlr8-v2` | 6,01 | 24,51 | 93,97 % | 0,02551 | no disponible |
| Qwen4 SAGE REXL3 (5.64 bpw) | `exl3` | 6,29 | 25,65 | 94,05 % | 0,02505 | no disponible |

Frente a FP8 oficial, reduce el tamaño en GPU en unos 12,1 GiB con una tasa top-1 ligeramente superior. Frente a EXLR8 v2 y SAGE REXL3, cede dos centésimas y dieciséis centésimas de punto en top-1 respectivamente, pero mejora el KL macro y ocupa menos memoria que REXL3. La comparación de KL entre `topk_api_k20` y KL exacta no es directa a nivel de escala, según advierte el propio autor.

## Limitaciones y advertencias

- Idiomas: solo inglés documentado; no hay declaración de soporte multilingüe en la model card, aunque el leaderboard incluye un dominio `multilingual` con fidelidad del 98,13 %.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide validar aplicaciones de contexto largo.
- Riesgo de alucinación: inherente a cualquier modelo generativo; la cuantización produce una pérdida medible (fidelidad 98,27 % en `fast_core`), mayor en dominios como `agentic` y `multilingual`.
- Métricas: el KL macro es una cota inferior top-20 (`topk_api_k20`), no comparable en nivel con KL exacta ni con las métricas de otros formatos.
- Licencia: Apache 2.0 para la cuantización, pero las condiciones de los pesos base deben verificarse en el repositorio atendido de Qwen/Qwen4-35B-A3B.
- Soporte de motores: solo TensorFold, TandemEngine y REXL3; `inference: false` en los metadatos sugiere que no es directamente servible con herramientas estándar sin el stack FITQ.
- Memoria: la tabla PLE de 38,15 GiB en precisión exacta es un requisito de memoria considerable que puede quedar fuera del presupuesto de GPU y residir en host.
- Reproducibilidad: la evaluación proviene de un envío de terceros a QuantMark y de mediciones del autor en DGX Spark; no se han replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xWhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`)
- Leaderboard QuantMark Qwen4: https://kindlingai.github.io/quantmark/models/qwen4/
- Envío QuantMark: https://github.com/kindlingai/quantmark/pull/49
- Repositorio de servicio (GitHub): https://github.com/0xWhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-DGX-Spark-DFlash2
- Espejo en ModelScope: https://www.modelscope.cn/models/WhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw
