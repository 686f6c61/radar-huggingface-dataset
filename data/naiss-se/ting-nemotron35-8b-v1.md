# naiss-se/ting-nemotron35-8b-v1

## Resumen

`ting-nemotron35-8b-v1` es un modelo de decisión administrativa en sueco desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) mediante post-entrenamiento sobre `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Con 8.489.553.920 parámetros en BF16, no es un modelo generativo de chat: emplea la arquitectura bidireccional Ministral 3 de `NemotronForDecision` (contexto de 128K) para puntuar preguntas tipadas `noul` (booleana) y `choice` (multiopción) en un único forward pass, con temperaturas calibradas por tipo de pregunta embebidas en `decision.json` (`choice: 1.6`, `noul: 2.2`).

El problema que resuelve es la automatización fiable de decisiones en la administración pública sueca (CSN Studiemedel, Förvaltning Nästa Steg, ÖKS, ÖNH, Skolinspektionen), donde la salida debe ser una decisión estructurada y calibrada, no texto libre. Su relevancia radica en la combinación de precisión (96,96 % en held-out de 5.949 preguntas), calibración (ECE 0,0088) y soporte de conformal prediction, que permite enrutar casos inciertos a abstención humana.

Se entrenó en Berzelius Hopper (NVIDIA H200) sobre el dataset `naiss-se/swedish-decision-bench-v1`, y se publica bajo licencia OpenMDW 1.1 con idiomas sv y en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 bidireccional (`NemotronForDecision`), transformer con atención bidireccional |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (repo de 17,0 GB, `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y conserva la arquitectura bidireccional Ministral 3 de `NemotronForDecision`. A diferencia de un decoder autorregresivo, el modelo procesa conjuntamente el estado (`state`) y las preguntas tipadas (`noul`/`choice`) con sus criterios, y produce una puntuación por opción en un solo forward pass. Las temperaturas de calibración por tipo de pregunta (`choice: 1.6`, `noul: 2.2`) están escritas en `decision.json` y se aplican de forma nativa.

El post-entrenamiento se realizó en el clúster Berzelius (NVIDIA H200) de NAISS sobre `naiss-se/swedish-decision-bench-v1`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta una auditoría de reproducibilidad de diciembre de 2026 que reporta tanto la precisión completa (n = 5.949) como la deduplicada (n = 5.554, excluyendo 395 solapamientos normalizados con el split de entrenamiento). El modelo se integra en una cascada conformal de tres niveles (`ting-saga-0.4b-v1 → ting-nemotron35-8b-v1 → ting-gemma4-31b-v1 → abstención humana`).

## Capacidades

- Puntuación de preguntas booleanas (`noul`) y de opción múltiple (`choice`) en un único forward pass, con salida estructurada y calibrada.
- Calibración nativa por tipo de pregunta mediante temperaturas embebidas en `decision.json`.
- Soporte de conformal prediction para umbrales de abstención y cobertura controlada.
- Evaluación de contrafactuales `whatif` (ediciones mínimas del estado): 95,5 % de precisión.
- Procesamiento de contexto largo (hasta 128K tokens) para expedientes administrativos extensos.
- Capacidades multilingües limitadas a sueco e inglés.
- Integración con el pipeline `decision` de `transformers >= 5.23.0`, además de vLLM y SGLang.
- No es un modelo de chat generativo: no se documenta tool calling, uso de agentes ni modo thinking.

## Casos de uso

- Tramitación de solicitudes de estudiemedel (CSN): el modelo evalúa el estado del solicitante (edad, nacionalidad, carga lectiva, créditos previos) y devuelve una decisión booleana calibrada de concesión con 99,7 % de precisión en el conjunto de evaluación, apta para pre-filtrado antes de revisión humana.
- Resolución de recursos administrativos (ÖKS, ÖNH): puntúa preguntas de opción múltiple sobre el siguiente paso de tramitación, con 93,8 % y 69,6 % de precisión respectivamente, y permite derivar los casos de baja confianza a un nivel superior de la cascada.
- Supervisión educativa (Skolinspektionen): clasifica expedientes de inspección mediante preguntas tipadas con 88,9 % de precisión, reduciendo el tiempo de triaje manual.
- Enrutamiento en cascada conformal: al operar como Tier-1 de la cascada `ting-saga-0.4b-v1 → ting-nemotron35-8b-v1 → ting-gemma4-31b-v1 → humano`, procesa el 58,7 % del volumen con 97,28 % de precisión automatizada y 98,08 % de cobertura, con latencia media modelada de 96,1 ms.
- Análisis de sensibilidad de normativa: los contrafactuales `whatif` (95,5 %) permiten comprobar cómo cambia una decisión ante ediciones mínimas del estado, útil para validar reglas administrativas antes de publicarlas.
- Auditoría y control de calidad: la calibración (ECE 0,0088) y las métricas AURC (0,0022) y Sel@90% (99,23) permiten construir informes de fiabilidad por agencia y detectar derivas en producción.
- Extracción de características: el pipeline declarado es `feature-extraction`, por lo que puede emplearse para representaciones de expedientes administrativos suecos en tareas downstream.

## Benchmarks y rendimiento

Resultados en `SwedishDecisionBench v1` (5.949 preguntas held-out, 200 contrafactuales `whatif`, modo `state_sees_own_question`):

| Modelo | SDB Score | Acc (%) | Dedup Acc (n=5.554) | Macro-F1 (%) | ECE ↓ | AURC ↓ | Sel@90% | WhatIf (%) | q:noul | q:choice |
|---|---|---|---|---|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 96,31 | 96,96 | 96,80 | 90,57 | 0,0088 | 0,0022 | 99,23 | 95,5 | 97,6 | 94,4 |
| `ting-qwen35-4b-v1` | 94,30 | 95,16 | 94,81 | 85,66 | 0,0104 | 0,0042 | 98,60 | 93,0 | 96,1 | 91,5 |
| `ting-gemma4-31b-v1` | 93,21 | 93,55 | 93,32 | 85,88 | 0,0174 | 0,0077 | 97,29 | 91,0 | 95,1 | 87,5 |
| `Nemotron-3.5-Decision-8B` (0-shot) | 81,14 | 78,13 | 76,85 | 73,74 | 0,0338 | 0,0639 | 82,01 | 81,5 | 82,1 | 63,1 |

Precisión por agencia (n = 5.949):

| Modelo | CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 99,7 % | 98,1 % | 93,8 % | 69,6 % | 88,9 % |
| `ting-qwen35-4b-v1` | 98,0 % | 98,5 % | 88,2 % | 47,1 % | 87,9 % |
| `ting-gemma4-31b-v1` | 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |
| `Nemotron-3.5-Decision-8B` (0-shot) | 75,5 % | 83,8 % | 84,0 % | 68,6 % | 83,8 % |

Frente al modelo base zero-shot, el post-entrenamiento supone +15,17 puntos de SDB, +18,83 pp de precisión, +16,83 pp de Macro-F1 y una reducción de ECE de 3,8×. La cascada de tres niveles alcanza 97,28 % de precisión automatizada con 98,08 % de cobertura (35,2 % Tier-0, 58,7 % Tier-1, 4,2 % Tier-2, 1,9 % abstención humana). Todas las evaluaciones fueron internas de NAISS y no verificadas por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17 GB de pesos, más overhead de activaciones y KV cache; se recomienda GPU con 24 GB o más para contexto largo.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), H100, A100 80 GB. En consumer, una RTX 4090 (24 GB) es el mínimo razonable en BF16 para contextos moderados.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), por lo que el despliegue en GPUs de menos de 24 GB no está soportado oficialmente.
- Opciones de despliegue: pipeline `decision` de `transformers >= 5.23.0` con `trust_remote_code=True`, vLLM y SGLang.
- Latencia y throughput: la model card solo reporta una latencia media modelada de 96,1 ms en la cascada completa; no se publican cifras de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SDB Score | Acc (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 8,49B | 128K | 96,31 | 96,96 | OpenMDW 1.1 | Hugging Face (62 descargas) |
| `ting-qwen35-4b-v1` | no disponible | no disponible | 94,30 | 95,16 | no disponible | Hugging Face (cascada NAISS) |
| `ting-gemma4-31b-v1` | no disponible | no disponible | 93,21 | 93,55 | no disponible | Hugging Face (cascada NAISS) |
| `NVIDIA-Nemotron-3.5-Decision-8B` | 8B (base) | 128K | 81,14 | 78,13 | no disponible | Hugging Face (NVIDIA) |

Frente a `ting-qwen35-4b-v1`, el modelo gana +2,01 de SDB y +4,91 pp de Macro-F1, con una única agencia donde el 4B supera ligeramente (Förvaltning Nästa Steg, 98,5 % frente a 98,1 %). Frente a `ting-gemma4-31b-v1`, gana +3,10 de SDB y +4,69 pp de Macro-F1 con una cuarta parte de parámetros. No se dispone de comparativas con modelos de decisión de otros proveedores.

## Limitaciones y advertencias

- Evaluaciones internas de NAISS sin verificación externa independiente; la auditoría de reproducibilidad detectó 395 solapamientos normalizados con el entrenamiento, por lo que debe considerarse la precisión deduplicada (96,80 %).
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 69,6 %, muy por debajo del resto; no es adecuado como único mecanismo de decisión en ese dominio.
- Riesgo de alucinación bajo en la tarea de puntuación estructurada, pero el modelo no es generativo y no debe usarse para redactar resoluciones ni explicaciones en texto libre.
- Sesgos conocidos: no se documentan análisis de sesgo por género, edad u origen en la model card; el entrenamiento se limita a cinco agencias suecas, lo que puede introducir sesgo de dominio.
- Cobertura lingüística restringida a sueco e inglés; no se garantiza comportamiento en otras lenguas.
- Licencia OpenMDW 1.1: deben revisarse sus términos antes de uso comercial; la model card no detalla restricciones específicas.
- Requiere `trust_remote_code=True` y `transformers >= 5.23.0`, lo que implica ejecutar código personalizado del autor.
- No se publican cuantizaciones, por lo que el despliegue en hardware de consumo queda limitado a GPUs de 24 GB o más.
- El modelo está pensado para integrarse en una cascada con abstención humana; usarlo de forma aislada sin umbral de confianza incrementa el riesgo de decisiones erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de evaluación: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Hub de la cascada de tres niveles: https://huggingface.co/naiss-se/ting-cascade-v1
- Artículo técnico: `paper/paper.pdf` dentro del repositorio del modelo (*Ting: Calibrated Swedish Administrative Decision Models, Conformal Cascades, and Precedent-Augmented Retrieval*)
