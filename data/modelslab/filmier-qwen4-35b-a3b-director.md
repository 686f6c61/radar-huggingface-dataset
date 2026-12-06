# ModelsLab/Filmier-Qwen4-35B-A3B-Director

## Resumen

Filmier-Qwen4-35B-A3B-Director es un adaptador especializado del modelo base Qwen4-35B-A3B (arquitectura MoE de Qwen) desarrollado por ModelsLab dentro de su ecosistema abierto Filmier para IA de cine. El adaptador se implementa como un Looped Transformer de 20 capas (rango L12..31) con 5 mezcladores QSA (cross-pass) y 28,64 millones de parametros entrenables, pensado para escritura de guiones teatrales, ficcion creativa anti-robotica, direccion de fotografia y comprension multimodal de video. Se distribuye bajo licencia Apache-2.0 y se apoya en el checkpoint base Qwen/Qwen4-35B-A3B (y su variante FP8).

La propuesta tecnica central es el bucle de profundidad recurrente: el adaptador puede ejecutarse con T=2 (60 capas efectivas), T=3 (80L) o T=4 (100L), incrementando la capacidad de razonamiento sin anadir parametros nuevos. Incluye sidecars pre-exportados en formato Hibana, Sushi y MLX para esos mismos valores de T, lo que facilita el despliegue tanto en vLLM como en el stack de Apple.

Es relevante ahora porque demuestra que un adaptador de menos de 29M de parametros puede mejorar de forma medible tareas creativas y de direccion sobre un modelo MoE de 35B, con ganancias de hasta +15 puntos porcentuales en escritura de guiones y reduccion de la truncacion por razonamiento, manteniendo intactas capacidades generales como tool calling, recuperacion de video o continuidad narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (adaptador sobre Qwen4-35B-A3B MoE); 20 capas L12..31, 5 mezcladores QSA [15, 19, 23, 27, 31], delta_rms_match=True |
| Parametros totales | 28,64M (adaptador); modelo base Qwen4-35B-A3B no cuantificado en la informacion |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | 1M tokens (segun el ecosistema Filmier; el modelo base se evalua hasta 128K en LongBench-v2) |
| Tipos de cuantizacion | FP8 (variante base Qwen4-35B-A3B-FP8 usada en evaluacion); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador); sidecars Hibana, Sushi y MLX para T=2, T=3 y T=4 |

## Arquitectura y entrenamiento

El adaptador se construye sobre la arquitectura MoE del modelo base Qwen4-35B-A3B y aplica un esquema de transformer con recurrencia de profundidad: las capas L12..31 se reutilizan en multiples pasadas (T=2, 3 o 4), con 5 mezcladores QSA que combinan el estado entre pasadas. El entrenamiento parte del checkpoint Pure-Recurrence 20L del propio ecosistema Filmier (delta_rms_match=True) y realiza un continual training de 60 pasos con lam_kl=0,40, lora_lr=1,2e-5 y T en {2, 3, 4} sobre 981 trazas ancla Boundary-12 (2,65M tokens).

La composicion del dataset es estrictamente abierta y sin contaminacion: 491 trazas verificadas on-policy de cine y escritura (136 escenas de guion teatral de MovieSum train, 85 relatos de ficcion anti-robotica de LitBench-Train, 60 shotlists H3/FLUX derivados de guion, 138 criticas de gusto narrativo humano verificadas contra etiquetas de preferencia reales y 72 desgloses editoriales y de cinematografia de Shot2Story-20K) mas 550 trazas de replay KL general (matematicas, codigo, tool calling, correccion de bugs, comprension narrativa) para evitar olvido catastrofico. La validacion multi-pasada muestra una ganancia monotona de +25,3% en loop gain (de +0,00971 en el paso 0 a +0,01217 en el paso 60) y una NLL de validacion que baja de 0,46192 en T=1 a 0,44975 en T=4.

## Capacidades

- Generacion de guiones teatrales con sluglines de Hollywood, bloqueo fisico de personajes y economia de dialogo.
- Ficcion creativa anti-robotica: evita cliches de IA, varia la longitud de frase y usa textura sensorial concreta.
- Direccion de fotografia y cinematografia: conversion de guion a shotlists H3/FLUX con rubrica de 14 puntos.
- Critica de gusto narrativo humano alineada con preferencias reales (LitBench).
- Comprension multimodal de video (Video-MME, Video-NIAH) y critica de video IA (VideoFeedback).
- Razonamiento multi-paso con modo de esfuerzo "xhigh" y decodificacion especulativa nativa MTP k=3.
- Tool calling y function calling (BFCL) heredado del modelo base.
- Continuidad narrativa en historias largas y recuperacion en contexto largo (hasta 128K evaluado, 1M declarado en el ecosistema).
- Capacidades generales de matematicas, codigo y correccion de bugs preservadas via replay KL.
- Soporte de despliegue en vLLM y en el stack MLX/Hibana/Sushi con sidecars pre-exportados.

## Casos de uso

- Escritura de guiones teatrales en produccion: el adaptador genera escenas con sluglines validas, bloqueo fisico y economia de dialogo, con un 95% de aprobacion en la rubrica de screenplay_writing_test, adecuado para borradores de largometraje que luego revisa un guionista humano.
- Ficcion creativa anti-robotica: para editoriales o plataformas de relatos que necesitan prosa con ritmo variado y sin cliches de IA, el adaptador mejora la tasa de detalle del 30% al 60% en la suite LitBench.
- Previsualizacion de planos y shotlists: a partir de un guion, el modelo genera shotlists JSON con rubrica de 14 puntos (restated_floor_plan sube del 40% al 70% frente al modelo general), util para equipos de preproduccion y pipelines de generacion de imagen (FLUX/H3).
- Critica y control de calidad de guiones: el adaptador evalua escenas contra etiquetas de preferencia humana (57,5% en LitBench Human Story Taste), sirviendo como filtro automatizado en un pipeline editorial.
- Analisis de video para montaje: con Video-MME Real al 56,67% y Video-NIAH al 100%, puede resumir y localizar eventos en clips de 24 frames para asistir en la sala de montaje.
- Continuidad narrativa en series largas: con 100% en Story Continuity Bench y buen rendimiento en LongBench-v2 Story 128K (45,95% en T=2), es adecuado para mantener coherencia en biblias de serie y arcos multi-temporada.
- Asistente de direccion con tool calling: el BFCL del 89,17% permite integrarlo en agentes que consultan bases de datos de localizaciones, presupuestos o calendarios de rodaje mediante function calling.

## Benchmarks y rendimiento

Evaluacion con reasoning_effort="xhigh" y MTP nativo k=3 sobre 1x NVIDIA RTX PRO 6000 Blackwell con Qwen4-35B-A3B-FP8.

| Benchmark | stock_t1 (40L) | f20L_t4 (100L general) | dir_t2 (60L) | dir_t4 (100L, recomendado) | Delta dir_t4 vs stock |
|---|---:|---:|---:|---:|---:|
| Theatrical Screenplay Writing (MovieSum test, n=20) | 80,0% | 65,0% | 85,0% | 95,0% | +15,0 pp |
| Anti-Robotic Creative Fiction (LitBench [:4000], n=20) | 45,0% | 45,0% | 50,0% | 60,0% | +15,0 pp |
| Screenplay to H3 Shotlists (rubrica 14 pt, n=20) | 85,0% | 55,0% | 60,0% | 75,0% | -10,0 pp |
| LitBench Human Story Taste (n=40) | 50,0% | 60,0% | 55,0% | 57,5% | +7,5 pp |
| Video-MME Real (n=90, 24 frames) | 53,33% | no disponible | 52,22% | 56,67% | +3,34 pp |
| Video-NIAH Retrieval (n=30) | 96,67% | no disponible | 100,00% | 100,00% | +3,33 pp |
| VideoFeedback AI-Video Critique (30 mp4, pairwise) | 93,70% (r=0,651) | no disponible | 77,17% (r=0,417) | 89,37% (r=0,583) | -4,33 pp |
| Story Continuity Bench (n=40) | 100,00% | no disponible | 100,00% | 100,00% | 0,00 pp |
| LongBench-v2 Story 128K (n=37) | 43,24% | no disponible | 45,95% | 37,84% | +2,71 pp (en T=2) |
| NarrativeQA Test F1 (n=24) | 15,39% | no disponible | 14,26% | 18,49% | +3,10 pp F1 |
| BFCL Tool Calling (n=120) | 89,17% | no disponible | no disponible | no disponible | no disponible |

Validacion multi-pasada (NLL de validacion y loop gain):

| Profundidad | Capas efectivas | Val NLL | Loop gain vs T=1 | State gain vs anchor-only |
|---|---:|---:|---:|---:|
| T=1 (base) | 40L | 0,46192 | - | - |
| T=2 | 60L | 0,45028 | +0,01164 | +0,00945 |
| T=3 | 80L | 0,45019 | +0,01174 | no disponible |
| T=4 | 100L | 0,44975 | +0,01217 | no disponible |

## Requisitos de hardware

- El adaptador en si ocupa unos 28,64M de parametros (decenas de MB en FP16), pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- VRAM estimada para inferencia: no disponible de forma explicita; con un MoE de 35B en FP8 el peso del modelo base ronda decenas de GB, por lo que se recomienda GPU de datacenter.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en la evaluacion oficial), A100 80GB, H100 80GB. Para consumer GPU no hay datos confirmados; un MoE de 35B en FP8 probablemente no cabe en RTX 4090 de 24GB sin offload o cuantizacion adicional.
- Opciones de despliegue: vLLM (libreria declarada), MLX con sidecars Hibana/Sushi para Apple Silicon, y variante FP8 del modelo base.
- Latencia y throughput: no disponibles; la model card solo indica que en shotlists densos dir_t4 consume ~1,35K tokens de razonamiento mas que stock_t1 y recomienda max_tokens >= 20480 para evitar truncacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Filmier-Qwen4-35B-A3B-Director | 28,64M adaptador sobre MoE 35B | 1M (declarado) | Guion, ficcion, direccion, video | Apache-2.0 | Hugging Face |
| Filmier-Qwen4-35B-A3B-Looped | 20L looped core sobre el mismo base | 1M | Recurrencia pura, matematicas, codigo, video | Apache-2.0 | Hugging Face |
| Filmier-Qwen4-35B-A3B-Audio | backbone de audio nativo L0..L11 | no disponible | Audio composable | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | MoE 35B | no disponible en la informacion | Proposito general | no disponible en la informacion | Hugging Face |

No se dispone de comparaciones con modelos de guion o cine de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es especializado: en Screenplay to H3 Shotlists pierde 10 pp frente al stock_t1 (75% vs 85%), aunque gana 20 pp frente al modelo general f20L_t4.
- En VideoFeedback AI-Video Critique baja 4,33 pp frente al stock (89,37% vs 93,70%), con correlacion de Pearson menor (0,583 vs 0,651).
- En LongBench-v2 Story 128K el mejor resultado se obtiene en T=2 (45,95%), y T=4 cae a 37,84%, por lo que no conviene forzar la profundidad maxima en tareas de contexto largo.
- Riesgo de truncacion por razonamiento: en shotlists densos dir_t4 usa ~1,35K tokens mas que stock_t1 y trunca al 25% con el limite de 16K; se recomienda max_tokens >= 20480 en produccion.
- El estado de entrenamiento es de solo 60 pasos de continual training, lo que limita la magnitud de la especializacion y deja margen de mejora.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad o alucinacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado, ya que su licencia no se detalla en la informacion.
- El adaptador no es autonomo: requiere el modelo base Qwen4-35B-A3B o su variante FP8, con el coste de VRAM asociado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Director
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Filmier Looped: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Looped
- Filmier Audio: https://huggingface.co/ModelsLab/Filmier-Qwen4-35B-A3B-Audio
- Dataset MovieSum: https://huggingface.co/datasets/rohitsaxena/MovieSum
- Dataset LitBench-Train: https://huggingface.co/datasets/SAA-Lab/LitBench-Train
- Dataset Shot2Story-20K: https://huggingface.co/datasets/mhan/Shot2Story-20K
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
