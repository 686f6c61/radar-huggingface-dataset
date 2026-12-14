# DreamBlooms/LingDT-Decision-Fast-1.0-GGUF

## Resumen

LingDT-Decision-Fast-1.0 es un modelo especializado en toma de decisiones estructuradas y extracción de información, desarrollado por antdigital-ai y empaquetado en formato GGUF por el usuario DreamBlooms. No es un modelo conversacional de propósito general, sino un clasificador generativo afinado para tareas de elección única (single-choice), puntuación y extracción de campos tipados a partir de texto. Se construye sobre el backbone Ling-3.0-Tiny de inclusionAI, un transformer denso de aproximadamente 7.890 millones de parámetros según los metadatos del Hub.

La relevancia del modelo radica en su enfoque: en lugar de competir en razonamiento abierto, se posiciona como un motor de decisión determinista y calibrado que devuelve salidas estructuradas (etiquetas, puntuaciones, campos extraídos) en lugar de texto libre. Esto lo hace adecuado para pipelines de clasificación, enrutamiento y extracción donde se necesita una respuesta tipada y verificable, no una generación abierta.

El repositorio GGUF (13,2 GB) permite ejecutar el modelo con llama.cpp en hardware de consumo, lo que democratiza su uso para tareas de clasificación y extracción sin depender de infraestructura de GPU de datacenter. La licencia es "other", lo que obliga a revisar los términos del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Ling-3.0-Tiny de inclusionAI) |
| Parametros totales | 7.893.392.800 (aproximadamente 7,89 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones estándar de llama.cpp; niveles concretos no especificados) |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | GGUF (librería llama.cpp); pesos originales del modelo base no incluidos en este repo |

## Arquitectura y entrenamiento

El modelo se basa en Ling-3.0-Tiny, un transformer denso de la familia Ling de inclusionAI. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados para el ajuste fino. El modelo está especializado mediante un proceso de afinado orientado a tareas de decisión tipada: elección única entre opciones, puntuación de candidatos y extracción de campos estructurados.

La innovación principal no está en la arquitectura, sino en el paradigma de salida: el modelo produce decisiones estructuradas y calibradas en lugar de texto libre, con un énfasis explícito en la calibración (etiqueta "calibration" en el Hub). No se dispone de información sobre si se aplicó RLHF, DPO u otras técnicas de alineamiento durante el ajuste. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Clasificación de elección única (single-choice) sobre conjuntos de opciones predefinidas, con una precisión macro reportada del 85,56% en 15 benchmarks internos.
- Extracción de información estructurada (extracción de campos tipados) con una puntuación macro de 66,65% en 10 benchmarks internos.
- Puntuación (score) de candidatos y decisiones, orientada a tareas de ranking y selección.
- Salida estructurada y tipada (typed-decision, structured-output), apta para integración en pipelines que consumen JSON o esquemas definidos.
- Calibración de confianza en las decisiones, según la etiqueta "calibration" del Hub.
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Capacidad conversacional básica (etiqueta "conversational"), aunque el pipeline declarado es text-classification.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar categorías predefinidas a incidencias entrantes (por ejemplo, en el benchmark BANKING77 alcanza 93,90% de precisión), integrándose en un sistema de enrutamiento que consume la etiqueta de elección única como salida.
- Enrutamiento de consultas en atención al cliente: dado un conjunto de intenciones posibles, el modelo selecciona la más probable y devuelve una decisión tipada que un orquestador puede usar para derivar la conversación al departamento adecuado.
- Extracción de entidades en documentos: a partir de texto no estructurado (facturas, correos, formularios), el modelo extrae campos tipados (fechas, importes, nombres) con una puntuación macro de 66,65%, útil en pipelines de digitalización documental.
- Moderación y etiquetado de contenido: clasificación de textos en categorías de política (spam, abuso, temáticas) mediante elección única, con salida calibrada que permite umbralizar decisiones automáticas.
- Análisis de sentimiento y temática en encuestas: clasificación de respuestas abiertas en categorías predefinidas, aprovechando la calibración para priorizar casos ambiguos para revisión humana.
- Selección de respuestas en sistemas RAG: dado un conjunto de pasajes candidatos, el modelo puntúa y elige el más relevante para una consulta, actuando como reranker de decisión tipada.
- Extracción de metadatos en catálogos de producto: normalización de descripciones libres en campos estructurados (categoría, atributos, marca) para bases de datos de comercio electrónico.

## Benchmarks y rendimiento

Los resultados son de evaluación interna del autor y no constituyen un ranking oficial. Se presentan a continuación los datos de elección única (15 benchmarks) y extracción (10 benchmarks).

| Benchmark (single-choice) | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b | OpenJev-27B |
|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 98,61 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 74,34 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 78,91 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 87,25 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 87,45 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 76,14 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 77,92 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 83,07 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 81,92 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 85,06 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 87,20 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 86,86 |
| Nimble-282 | 89,36 | 93,97 | 79,79 | 94,33 |
| JEVal | 98,67 | 79,58 | 76,46 | 63,09 |
| OpenDecision | 64,53 | 79,87 | 78,81 | 71,03 |
| **Macro average** | **85,56** | **84,58** | **83,76** | **82,21** |

| Tarea | Métrica | LingDT | Mejor baseline comparable |
|---|---|---|---|
| Single-choice (15 benchmarks) | Macro accuracy | 85,56% | SII-Decision-27B: 84,58% |
| Extracción (10 benchmarks) | Macro extraction score | 66,65% | Qwen-27B generativo: 65,07% |

El modelo supera en 1,80 puntos porcentuales al mejor baseline de la clase 4B (start-lux-4b, 83,76%) en elección única, y en 1,58 puntos al baseline generativo Qwen-27B en extracción.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, aproximadamente 4,5-5 GB; con Q8_0, alrededor de 8,5 GB; en FP16, unos 16 GB. El repo completo ocupa 13,2 GB, lo que sugiere que incluye varias cuantizaciones.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o Q8_0 con holgura; RTX 3060/4060 (8-12 GB) para Q4_K_M; A100/H100 no necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, y servidores compatibles con endpoints (etiqueta "endpoints_compatible"). vLLM y TGI no están confirmados para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro accuracy (single-choice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | ~7,89B | no disponible | 85,56% | other | GGUF en HF; OpenRouter (free) |
| SII-Decision-27B | 27B (aprox.) | no disponible | 84,58% | no disponible | no disponible en esta ficha |
| start-lux-4b | 4B (aprox.) | no disponible | 83,76% | no disponible | no disponible en esta ficha |
| OpenJev-27B | 27B (aprox.) | no disponible | 82,21% | no disponible | no disponible en esta ficha |

LingDT logra la mayor precisión macro con un tamaño intermedio (7,89B) frente a modelos de 27B y de 4B, lo que lo sitúa en un punto de equilibrio entre coste computacional y rendimiento en tareas de decisión. La comparativa se limita a los datos de la evaluación interna del autor; no se dispone de información independiente sobre los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos en inglés y chino, puede presentar sesgos culturales y lingüísticos de esos idiomas.
- Riesgo de alucinación: aunque el modelo está orientado a salidas estructuradas, sigue siendo un modelo generativo y puede producir etiquetas o campos no válidos fuera del esquema esperado; se recomienda validación posterior.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar el rendimiento en documentos largos.
- Limitaciones de idioma: solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- Restricciones de licencia: la licencia es "other"; es imprescindible revisar los términos del modelo base (antdigital-ai/LingDT-Decision-Fast-1.0 y, en última instancia, inclusionAI/Ling-3.0-tiny) antes de un uso comercial.
- Caveat para producción: los benchmarks son de evaluación interna del autor, no verificados de forma independiente; la puntuación de extracción (66,65%) es moderada y puede no ser suficiente para dominios de alta precisión.
- El pipeline declarado es text-classification, no generación conversacional; usarlo como chatbot de propósito general no es su diseño previsto.
- El repo GGUF no incluye los pesos originales en safetensors; para ajuste fino adicional habría que acudir al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DreamBlooms/LingDT-Decision-Fast-1.0-GGUF
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Backbone: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Página en OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
