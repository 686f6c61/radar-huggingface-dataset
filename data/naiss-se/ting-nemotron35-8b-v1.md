# naiss-se/ting-nemotron35-8b-v1

## Resumen

`ting-nemotron35-8b-v1` es un modelo de decisión específicamente diseñado para administración pública sueca, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) mediante post-entrenamiento sobre `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Con 8.489.553.920 parámetros en precisión BF16, no es un modelo generativo de chat al uso: emplea la arquitectura bidireccional Ministral 3 nativa de `NemotronForDecision` para puntuar preguntas tipadas (`noul`, booleana, y `choice`, de opción múltiple) en un único forward pass, con temperaturas calibradas por tipo de pregunta embebidas en `decision.json`.

El modelo resuelve un problema concreto: la evaluación determinista y calibrada de expedientes administrativos (becas de estudios, revisiones, inspecciones escolares) sin recurrir a JSON de formato libre generado por un LLM. Su relevancia radica en que combina una precisión del 96,96 % en `SwedishDecisionBench v1` (5.949 preguntas held-out) con una calibración muy ajustada (ECE de 0,0088), lo que permite construir cascadas conformales con abstención humana controlada. Soporta contexto de 128K y está orientado a sueco e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional Ministral 3 (`NemotronForDecision`) |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | Sueco (sv) e inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (repo de 17,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y conserva la arquitectura bidireccional Ministral 3 de `NemotronForDecision`, pensada para scoring de preguntas estructuradas en lugar de generación autoregresiva libre. El post-entrenamiento consistió en un LoRA de 1 época en BF16 (r = 16, alpha = 32, dropout = 0,05) aplicado a todas las proyecciones lineales de atención y MLP (`q/k/v/o/gate/up/down_proj`), fusionado posteriormente en los pesos base mediante `merge_and_unload`. El entrenamiento se realizó en Berzelius Hopper (NVIDIA H200) sobre el dataset `naiss-se/swedish-decision-bench-v1`.

La innovación principal es la calibración nativa por tipo de pregunta: las temperaturas `choice: 1.6` y `noul: 2.2` están escritas directamente en `decision.json`, de modo que el modelo produce puntuaciones calibradas sin post-procesado externo. Esto habilita predicción conformal y cascadas de abstención. No se documentan datos sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Scoring de preguntas booleanas (`noul`) y de opción múltiple (`choice`) en un único forward pass, con salida tipada y calibrada.
- Evaluación de expedientes administrativos con estado (`state`) y preguntas estructuradas (`questions`) con criterios explícitos.
- Calibración por tipo de pregunta integrada en el checkpoint (ECE de 0,0088 en el benchmark).
- Razonamiento contrafactual: 95,5 % de acierto en 200 contrafactuales `whatif` con edición mínima.
- Capacidad de abstención controlada dentro de cascadas conformales (tasa de abstención humana del 1,9 % en la cascada de 3 niveles).
- Soporte multilingüe limitado a sueco e inglés.
- Integración con el pipeline `decision` de `transformers >= 5.23.0`, además de vLLM y SGLang.
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Tramitación de becas de estudios (CSN Studiemedel): el modelo evalúa solicitudes con estado estructurado y responde preguntas booleanas de elegibilidad y preguntas de elección sobre el siguiente paso administrativo, con un 99,7 % de acierto held-out en esta agencia.
- Revisión de apelaciones (ÖKS y ÖNH Överklagande): puntuación calibrada de recursos administrativos, donde la calibración permite derivar a revisión humana los casos con baja confianza en lugar de emitir una decisión automática.
- Inspección escolar (Skolinspektionen Tillsyn): clasificación de expedientes de supervisión con 88,9 % de acierto, usando el modo `choice` para determinar la acción de seguimiento.
- Cascada conformal de atención al ciudadano: el modelo actúa como Tier-1 entre un modelo pequeño (`ting-saga-0.4b-v1`) y uno grande (`ting-gemma4-31b-v1`), logrando un 97,28 % de precisión automatizada con un 98,08 % de cobertura y solo un 1,9 % de abstención humana.
- Análisis de sensibilidad normativa: los contrafactuales `whatif` (95,5 % de acierto) permiten comprobar cómo cambia una decisión ante ediciones mínimas del estado, útil para auditoría de criterios.
- Integración en pipelines de back-office: al ser un checkpoint BF16 autónomo con temperaturas calibradas en `decision.json`, puede desplegarse tras vLLM o SGLang sin capa de post-procesado, con una latencia media modelada de 96,1 ms en la cascada.
- Evaluación de políticas públicas: el benchmark `SwedishDecisionBench v1` y el modelo permiten comparar criterios de decisión entre agencias con métricas estandarizadas (SDB Score, Macro-F1, ECE, AURC).

## Benchmarks y rendimiento

Resultados en `SwedishDecisionBench v1` (5.949 preguntas held-out, modo `state_sees_own_question`):

| Modelo | SDB Score | Acc (%) | Dedup Acc (n=5.554) | Macro-F1 (%) | ECE ↓ | AURC ↓ | Sel@90% | WhatIf (%) | q:noul | q:choice |
|---|---|---|---|---|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 96,31 | 96,96 | 96,80 | 90,57 | 0,0088 | 0,0022 | 99,23 | 95,5 | 97,6 | 94,4 |
| `ting-qwen35-4b-v1` | 94,30 | 95,16 | 94,81 | 85,66 | 0,0104 | 0,0042 | 98,60 | 93,0 | 96,1 | 91,5 |
| `ting-gemma4-31b-v1` | 93,21 | 93,55 | 93,32 | 85,88 | 0,0174 | 0,0077 | 97,29 | 91,0 | 95,1 | 87,5 |
| `NVIDIA-Nemotron-3.5-Decision-8B` (0-shot) | 81,14 | 78,13 | 76,85 | 73,74 | 0,0338 | 0,0639 | 82,01 | 81,5 | 82,1 | 63,1 |

Precisión held-out por agencia (n = 5.949):

| Modelo | CSN Studiemedel | Förvaltning Nästa Steg | ÖKS Överklagande | ÖNH Överklagande | Skolinspektionen Tillsyn |
|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 99,7 % | 98,1 % | 93,8 % | 69,6 % | 88,9 % |
| `ting-qwen35-4b-v1` | 98,0 % | 98,5 % | 88,2 % | 47,1 % | 87,9 % |
| `ting-gemma4-31b-v1` | 95,2 % | 96,7 % | 89,6 % | 61,8 % | 88,8 % |
| `Nemotron-3.5-Decision-8B` (0-shot) | 75,5 % | 83,8 % | 84,0 % | 68,6 % | 83,8 % |

Frente al base zero-shot, el post-entrenamiento mejora el SDB en +15,17 puntos, la precisión held-out en +18,83 pp, el Macro-F1 en +16,83 pp y reduce el ECE 3,8×. La cascada conformal de tres niveles (`ting-saga-0.4b-v1 → ting-nemotron35-8b-v1 → ting-gemma4-31b-v1 → abstención humana`) alcanza un 97,28 % de precisión automatizada con un 98,08 % de cobertura. Todas las evaluaciones fueron internas de NAISS y no han sido verificadas por un tercero independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado es BF16 de 8,49B parámetros (repo de 17,0 GB), por lo que requiere aproximadamente 17-18 GB de VRAM solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas: H200 (usada para el entrenamiento en Berzelius), A100 40/80 GB, H100.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en BF16; no se documentan versiones cuantizadas que permitan reducir el requisito.
- Opciones de despliegue: pipeline `decision` de `transformers >= 5.23.0` con `trust_remote_code=True`, vLLM y SGLang.
- Latencia y throughput: latencia media modelada de 96,1 ms en la cascada de tres niveles; no se publican cifras de throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SDB Score | Acc (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ting-nemotron35-8b-v1` | 8,49B | 128K | 96,31 | 96,96 | openmdw-1.1 | Hugging Face |
| `ting-qwen35-4b-v1` | no disponible | no disponible | 94,30 | 95,16 | no disponible | Hugging Face |
| `ting-gemma4-31b-v1` | 31B (según nombre) | no disponible | 93,21 | 93,55 | no disponible | Hugging Face |
| `NVIDIA-Nemotron-3.5-Decision-8B` (0-shot) | 8B (según nombre) | no disponible | 81,14 | 78,13 | no disponible | Hugging Face |

El modelo supera a `ting-qwen35-4b-v1` en +2,01 SDB y +4,91 pp de Macro-F1, y a `ting-gemma4-31b-v1` en +3,10 SDB y +4,69 pp de Macro-F1, con la única excepción de Förvaltning Nästa Steg, donde `ting-qwen35-4b-v1` obtiene 98,5 % frente al 98,1 % de este modelo.

## Limitaciones y advertencias

- Las evaluaciones de `SwedishDecisionBench v1` son internas de NAISS y no han sido verificadas por un tercero independiente; la propia model card lo advierte.
- El benchmark tiene 395 solapamientos normalizados con el split de entrenamiento; la precisión deduplicada (96,80 %) es ligeramente inferior a la completa.
- Rendimiento desigual por agencia: ÖNH Överklagande cae al 69,6 %, muy por debajo del resto (CSN 99,7 %), lo que limita su uso autónomo en ese dominio.
- El modelo es de scoring de preguntas tipadas (`noul`, `choice`), no un generador de texto libre; no sirve para diálogo abierto ni para tareas fuera de ese esquema.
- Cobertura lingüística restringida a sueco e inglés; no se documenta soporte para otras lenguas.
- Requiere `transformers >= 5.23.0` y `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- Licencia openmdw-1.1: deben revisarse sus términos antes de uso comercial en producción.
- No se documentan riesgos de sesgo, tasas de alucinación ni comportamiento fuera del dominio administrativo sueco.
- El checkpoint publicado es BF16 sin cuantizaciones oficiales, lo que eleva el requisito de VRAM a ~17-18 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset del benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- NAISS: https://www.naiss.se/
