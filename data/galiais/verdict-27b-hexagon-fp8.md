# GALIAIS/Verdict-27B-Hexagon-FP8

## Resumen

Verdict-27B-Hexagon-FP8 es un modelo de decisión multimodal de 27.356.728.560 parámetros publicado por GALIAIS, derivado de Qwen/Qwen3.8-27B (licencia Apache-2.0) y exportado a cuantización FP8 con escala fina `[128, 128]` en formato `e4m3` con activaciones dinámicas. Su peso en tensor ocupa 28,31 GiB y el pico de VRAM estimado es de 30,01 GB. No es un generador de texto: es un encoder de decisiones de tipo "System One" que acepta texto, estado estructurado e imágenes (una o varias) y devuelve, en un único forward pass, probabilidades calibradas sobre primitivas tipadas de decisión (`choice`, `noul`, `score`), con una latencia P50 de 98,8 ms.

El problema que resuelve es el de la calibración nativa en modelos de decisión: muchos encoders abiertos producen probabilidades sobreconfiadas que obligan a reajustar la temperatura por tarea antes de fijar umbrales. Verdict se entrena directamente con reglas de puntuación estrictamente propias (NLL, Brier, RPS/cBCE, varianza centrada de logits de opción, penalización de fuga e invariancia de punto medio con stop-gradient), de modo que opera a `T = 1.000` sin refit posterior, con ECE de 0,0148 en `frozen_val_4000` y calibración de 89,29 en el benchmark ciego OpenDecisions-2352.

Es relevante ahora porque cubre el hueco entre clasificadores ligeros de ~400M y LLM-as-a-judge generativos: mantiene la Vision Tower y las capas Gated DeltaNet de Qwen3.8-27B en BF16 (207 módulos protegidos), por lo que puede evaluar seguridad visual, grounding de agentes GUI, OCR y juicio sobre pares de imágenes junto con routing de herramientas, fidelidad de RAG y reranking multilingüe, sin generar texto ni parsear JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.8 con Vision Tower y capas Gated DeltaNet (modelo de decisión, no generativo) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 `e4m3` con escala fina `[128, 128]` y activaciones dinámicas; existe variante BF16 sin pérdida (Verdict-27B-Hexagon) |
| Idiomas soportados | en, zh, ru, multilingual |
| Licencia | other (modelo base Qwen/Qwen3.8-27B bajo Apache-2.0) |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

Verdict-27B-Hexagon-FP8 parte de Qwen/Qwen3.8-27B y conserva su pila completa: Vision Tower y capas Gated DeltaNet en BF16 (207 módulos protegidos), mientras el resto del modelo se exporta a FP8 `e4m3` con cuantización de escala fina `[128, 128]` y activaciones dinámicas. El resultado son 28,31 GiB de pesos en tensor y 30,01 GB de pico de VRAM. La arquitectura está orientada a decisión de un solo paso: no hay decodificación autoregresiva ni generación de etiquetas en texto, sino una cabeza que evalúa primitivas tipadas (`choice`, `noul`, `score`) y emite distribuciones de probabilidad sobre las opciones.

El entrenamiento se realiza con reglas de puntuación estrictamente propias: NLL, Brier, RPS/cBCE, una penalización de varianza centrada de logits de opción, una penalización de fuga y un término de invariancia de punto medio con stop-gradient. Este objetivo conjunto es lo que permite que el modelo quede calibrado a `T = 1.000` sin ajuste de temperatura posterior. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, pero sí indica que se reportan todas las ablaciones de `α-Souping` y todas las regresiones frente al checkpoint previo R3. Existe un hermano en BF16 sin pérdida, GALIAIS/Verdict-27B-Hexagon (12 shards), para quien necesite precisión completa.

## Capacidades

- Decisión multimodal de un solo paso sobre texto, estado estructurado e imágenes (una o varias), con salida de probabilidades calibradas.
- Evaluación de primitivas tipadas de decisión: `choice` (elección entre opciones), `noul` (rechazo/abstención) y `score` (puntuación).
- Calibración nativa a `T = 1.0` con ECE de 0,0148 en `frozen_val_4000` y error del 2,22% en decisiones declaradas con confianza ≥90% sobre OpenDecisions-2352.
- Routing de herramientas (tool routing) y selección de función sin generación de texto ni parseo de JSON.
- Reranking y juicio LLM-as-a-judge, incluido juicio sobre pares de imágenes.
- Guardrails multilingües y clasificación de seguridad, con desglose específico de la familia `multilingual` (422 ítems, capacidad 78,6) y `fairness` (236 ítems, capacidad 69,9).
- Grounding de agentes GUI y OCR mediante la Vision Tower conservada en BF16.
- Fidelidad de RAG y evaluación de respuestas frente a contexto.
- Idiomas: inglés, chino, ruso y cobertura multilingüe adicional.
- No dispone de modo de generación de texto ni de "thinking mode": la model card insiste en que no hay generación de texto ni parseo de JSON.

## Casos de uso

- Guardrails de contenido en producción: el modelo clasifica entradas de texto e imagen y devuelve probabilidades calibradas directamente utilizables como umbral, sin necesidad de reajustar temperatura por tarea, lo que simplifica el despliegue de filtros de seguridad con SLA estable.
- Routing de herramientas en agentes: dado un turno de usuario y un catálogo de funciones, selecciona la herramienta adecuada en un único forward pass de 98,8 ms P50, evitando el coste y la fragilidad de generar y parsear JSON.
- LLM-as-a-judge en pipelines de evaluación: puntúa respuestas de otros modelos (primitiva `score`) con calibración de 91,42 en la familia `score`, adecuado para comparativas automáticas y control de calidad de datasets.
- Reranking de resultados de búsqueda o RAG: reordena pasajes candidatos con la primitiva `choice`, aprovechando la calibración de 83,39 en esa familia para fijar umbrales de corte sin reentrenamiento.
- Detección de abstención y escalado: la primitiva `noul` (93,34% de precisión, calibración 93,06) permite decidir cuándo el sistema debe rechazar o escalar a un humano, con error del 2,22% en decisiones de confianza ≥90%.
- Triage en cascada: desplegar un encoder de ~400M delante para spam y casos triviales y escalar a Verdict-27B-Hexagon-FP8 las decisiones ambiguas, multimodales, multilingües o de alto riesgo, tal como propone la model card.
- Verificación visual en agentes GUI: con la Vision Tower en BF16, evalúa capturas de pantalla y pares de imágenes para grounding de acciones, OCR y comprobación de estado antes de ejecutar un paso.
- Moderación de contenido multimodal: clasificación conjunta de texto e imagen (por ejemplo, publicaciones con imagen y pie) usando la misma pasada, con la familia `fairness` en 90,3% de precisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre OpenDecisions-2352 (evaluación ciega, `T = 1.0` nativo, scorer oficial `score.py`, directamente sobre el checkpoint FP8, sin ajuste de temperatura):

| Modelo | Backbone / precisión | Capability | Intelligence | Calibration | Acc | NLL | Brier | Error ≥90% | Cal-129 TVD |
|---|---|---|---|---|---|---|---|---|---|
| Verdict-27B-Hexagon-FP8 (`T=1.0`) | Qwen3.8-27B · FP8 | 85,26 | 81,22 | 89,29 | 89,84% | 0,3021 | 0,1633 | 2,22% | 0,0415 |
| Jeff-1.0-Large (ref.) | Gemma 4 31B | 84,4 | 76,4 | 92,3 | — | — | — | — | — |
| system-one-r3 (raw `T=1.0`) | Qwen3.8-27B · BF16 | 84,31 | 81,65 | 86,96 | 89,46% | 0,3332 | 0,1748 | 3,71% | 0,0354 |
| system-one-r3 (calibrado) | Qwen3.8-27B · BF16 | 84,29 | 81,16 | 87,42 | 89,46% | 0,3236 | 0,1746 | 2,72% | 0,0472 |
| Eikos-27B (ref.) | Qwen3.8-27B | 83,1 | 75,7 | 90,5 | — | — | — | — | — |
| AutoJev-27B (ref.) | Qwen3.8-27B | 80,5 | 70,8 | 90,2 | — | — | — | — | — |
| Jev 1.13.0 (ref. API cerrada) | Propietario | 80,1 | 71,9 | 88,3 | — | — | — | — | — |

Desglose por primitiva (OpenDecisions-2352, `T = 1.0`):

| Primitiva | Ítems | Competence | Calibration | Accuracy | R3 cal. (Comp / Cal / Acc) |
|---|---|---|---|---|---|
| `choice` | 1.178 | 86,67 | 83,39 | 89,81% | 85,47 / 79,94 / 88,54% |
| `score` | 588 | 72,68 | 91,42 | 86,56% | 72,62 / 89,80 / 87,41% |
| `noul` | 586 | 84,31 | 93,06 | 93,34% | 85,39 / 92,52 / 93,69% |

Desglose por nivel de dificultad:

| Nivel | Hexagon-FP8 (`T=1.0`) | R3 cal. | Delta |
|---|---|---|---|
| `easy` | 99,32% | 98,19% | +1,13 pp |
| `standard` | 96,31% | 96,81% | -0,50 pp |
| `judge` | 92,08% | 92,77% | -0,69 pp |
| `hard` | 81,00% | 79,91% | +1,09 pp |

Desglose parcial de las 11 familias (la model card solo muestra parte en el extracto disponible): `fairness` (n=236) capacidad 69,9 (+4,4 frente a R3), inteligencia 65,4, calibración 74,4, precisión 90,3%; `calibration` (n=35) capacidad 67,5 (+2,9), inteligencia 82,8, calibración 52,2, precisión 100,0%, TVD 0,044; `multilingual` (n=422) capacidad 78,6. El resto de familias no está disponible en la información proporcionada.

Métricas adicionales declaradas: ECE de 0,0148 y NLL de 0,3064 en `frozen_val_4000` (raw `T = 1.0`), y error del 1,69% en decisiones de confianza ≥90% sobre ese conjunto de validación. Latencia P50 de 98,8 ms por pasada.

## Requisitos de hardware

- VRAM estimada: 30,01 GB de pico en la versión FP8 (28,31 GiB de pesos en tensor), según la model card.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el pico de 30 GB, encajan A100 40 GB, A100 80 GB, H100 80 GB y L40S 48 GB.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) con la cuantización FP8 y el pico declarado de 30,01 GB; se necesitaría una GPU de consumo con más de 30 GB, no disponible en la información proporcionada.
- Opciones de despliegue: la model card indica `transformers` y compatibilidad con endpoints (`endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: latencia P50 de 98,8 ms por forward pass; throughput no disponible.
- Variante alternativa: Verdict-27B-Hexagon en BF16 sin pérdida (12 shards), con mayor huella de memoria.

## Comparativa con modelos similares

| Modelo | Backbone / precisión | Capability | Intelligence | Calibration | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Verdict-27B-Hexagon-FP8 | Qwen3.8-27B · FP8 | 85,26 | 81,22 | 89,29 | other | Hugging Face (GALIAIS) |
| Jeff-1.0-Large | Gemma 4 31B | 84,4 | 76,4 | 92,3 | no disponible | referencia de leaderboard |
| Eikos-27B | Qwen3.8-27B | 83,1 | 75,7 | 90,5 | no disponible | referencia de leaderboard |
| AutoJev-27B | Qwen3.8-27B | 80,5 | 70,8 | 90,2 | no disponible | referencia de leaderboard |
| Jev 1.13.0 | Propietario | 80,1 | 71,9 | 88,3 | propietaria | API cerrada |

Frente a los modelos de referencia, Verdict-27B-Hexagon-FP8 lidera en capacidad (85,26) e inteligencia (81,22), mientras que Jeff-1.0-Large mantiene la mejor calibración (92,3 frente a 89,29). Las puntuaciones de referencia proceden de una instantánea pública del leaderboard de OpenDecisions registrada previamente, según la model card.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni JSON, por lo que no sirve para tareas de generación, resumen o diálogo abierto.
- Licencia `other`: hay que revisar los términos del autor antes de uso comercial; el modelo base Qwen/Qwen3.8-27B es Apache-2.0, pero la licencia del derivado no es Apache-2.0.
- El pico de VRAM de 30,01 GB impide desplegarlo en GPU de consumo de 24 GB; requiere hardware de centro de datos o GPUs de 40-80 GB.
- La model card reporta regresiones frente al checkpoint previo R3 en los niveles `standard` (-0,50 pp) y `judge` (-0,69 pp), en la primitiva `noul` (competencia 84,31 frente a 85,39) y en la primitiva `score` en precisión (86,56% frente a 87,41%).
- La calibración en la familia `calibration` es baja (52,2) pese a la precisión del 100,0%, y la familia `fairness` tiene la capacidad más baja del desglose (69,9), lo que sugiere sesgos o dificultad en ese dominio.
- El rendimiento en el nivel `hard` cae al 81,00%, con error del 2,22% en decisiones de confianza ≥90%: conviene usar umbrales de escalado en decisiones de alto riesgo.
- No se dispone de datos sobre longitud de contexto, sesgos específicos, tasas de alucinación (no aplica al no generar texto) ni composición del dataset de entrenamiento.
- Los idiomas declarados son inglés, chino, ruso y multilingüe; no se garantiza cobertura de español ni de otras lenguas no listadas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-23: es un checkpoint reciente sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GALIAIS/Verdict-27B-Hexagon-FP8
- Variante BF16 sin pérdida: https://huggingface.co/GALIAIS/Verdict-27B-Hexagon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Benchmark OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Informe de evaluación incluido en el repo: `opendecisions_2352_hexagon_fp8_report.json` (dentro del repositorio de Hugging Face)
