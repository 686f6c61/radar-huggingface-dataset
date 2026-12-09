# antdigital-ai/LingDT-Decision-Fast-1.0

## Resumen

LingDT-Decision-Fast-1.0 es un modelo especializado en toma de decisiones estructuradas desarrollado por antdigital-ai (Ant Digital Technologies). No es un modelo generativo de propósito general: se trata de un modelo de decisión no autorregresivo construido sobre el backbone de inclusionAI/Ling-3.0-tiny, orientado a tareas de elección única (single-choice), puntuación, routing de agentes y extracción de información estructurada. Con 7.650 millones de parámetros totales y pesos en safetensors, se distribuye a través de Hugging Face con la librería transformers y arquitectura declarada `bailing_moe_v3`.

Su relevancia radica en que aborda un nicho concreto: sustituir la generación libre de texto por predicción estructurada (clasificación, selección entre opciones, extracción de campos) en pipelines de agentes e información. El modelo se presenta como un perfil de publicación por etapas ("Decision + Extract") y reporta un 85,56 % de precisión macro en 15 benchmarks de elección única y un 66,65 % de puntuación macro de extracción en 10 benchmarks, según evaluación interna del autor.

La ficha se basa en la información pública disponible en Hugging Face; varios datos técnicos (licencia, contexto, cuantizaciones) no están publicados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3` (mixture-of-experts, no autorregresiva, con código personalizado) |
| Parametros totales | 7.651.955.232 (7,65 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 15,8 GB) |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Pipeline declarado | feature-extraction |
| Tarea especializada | decision-model, structured-prediction, information-extraction, agent-routing |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Ling-3.0-tiny de inclusionAI y declara la arquitectura `bailing_moe_v3`, un transformer con mezcla de expertos (MoE). La característica diferencial es su naturaleza no autorregresiva: en lugar de generar tokens secuencialmente, produce predicciones estructuradas (selección entre opciones, puntuaciones, campos extraídos), lo que encaja con tareas de decisión y extracción. El repositorio requiere `custom_code`, por lo que la carga no es estándar y depende del código incluido por el autor.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un "staged release profile — Decision + Extract", lo que sugiere una publicación por fases de capacidades. Tampoco se detalla la innovación técnica concreta más allá de la combinación de MoE con predicción estructurada no autorregresiva.

## Capacidades

- Elección única (single-choice): selección de la opción correcta entre un conjunto de candidatas, evaluada en 15 benchmarks con 85,56 % de precisión macro.
- Puntuación (score): asignación de puntuaciones a opciones o candidatos, útil para ranking y reranking.
- Extracción de información estructurada: extracción de campos tipo slot-filling en 10 benchmarks, con 66,65 % de puntuación macro.
- Routing de agentes: clasificación y enrutado de peticiones hacia herramientas o subagentes.
- Predicción estructurada no autorregresiva: salida determinista y acotada, adecuada para pipelines donde no se desea texto libre.
- Multilingüe limitado: inglés y chino (en, zh).
- No se documentan capacidades de visión, audio, tool calling generativo ni modo de razonamiento explícito (thinking).

## Casos de uso

- Clasificación de intenciones en atención al cliente: dado un mensaje de usuario y un conjunto de intenciones predefinidas, el modelo selecciona la categoría correcta; el benchmark BANKING77-3080 (93,90) respalda este uso en dominios bancarios.
- Routing de agentes: en un sistema multiagente, el modelo decide qué herramienta o subagente debe atender cada petición, sustituyendo la generación libre por una elección estructurada y auditable.
- Extracción de campos en documentos: a partir de texto no estructurado, extrae entidades y slots (fechas, importes, nombres) para alimentar bases de datos o formularios, con una puntuación macro de 66,65 % en la suite de extracción.
- Moderación y filtrado por categorías: clasificación de contenido en categorías de política mediante elección única, con salida determinista y bajo coste de integración.
- Reranking en búsqueda: puntuación de candidatos recuperados por un motor de búsqueda para reordenar resultados según relevancia.
- Enrutado de consultas en asistentes internos: selección de la base de conocimiento o del flujo de trabajo adecuado según la consulta del empleado, aprovechando su soporte bilingüe en/zh.
- Evaluación automática de respuestas: uso de la capacidad de puntuación para comparar respuestas candidatas en pipelines de evaluación de LLM.

## Benchmarks y rendimiento

Resultados de evaluación interna del autor (mayores es mejor). Se muestran los benchmarks de elección única y la comparación con modelos de referencia.

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b | H2O-4B | OpenJev-27B |
|---|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 93,75 | 98,61 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 75,83 | 74,34 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 74,22 | 78,91 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 81,37 | 87,25 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 87,45 | 87,45 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 91,04 | 76,14 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 77,72 | 77,92 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 84,41 | 83,07 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 82,33 | 81,92 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 82,32 | 85,06 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 84,30 | 87,20 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 88,57 | 86,86 |
| Nimble-282 | 89,36 | 93,97 | 79,79 | 83,69 | 94,33 |
| JEVal | 98,67 | 79,58 | 76,46 | 72,20 | 63,09 |
| OpenDecision | 64,53 | 79,87 | 78,81 | 78,58 | 71,03 |
| **Macro promedio** | **85,56** | **84,58** | **83,76** | **82,52** | **82,21** |

En extracción de información, el modelo reporta 66,65 % de puntuación macro en 10 benchmarks, 1,58 puntos por encima del baseline generativo Qwen-27B (65,07 %) y 19,94 puntos por encima de scaledown-Extract (46,71 %). Todos los resultados son de evaluación interna, no de un ranking oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,65 mil millones de parámetros en safetensors, en precisión completa (fp16/bf16) requiere aproximadamente 15-16 GB de VRAM; en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) permite inferencia en fp16 de una sola instancia.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización, siempre que el código personalizado lo permita.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza no autorregresiva puede requerir adaptaciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro single-choice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | 7,65 B (MoE) | no disponible | 85,56 % | no disponible | Hugging Face |
| SII-Decision-27B | 27 B | no disponible | 84,58 % | no disponible | Referenciado en la model card |
| start-lux-4b | 4 B | no disponible | 83,76 % | no disponible | Referenciado en la model card |
| Qwen-27B (baseline generativo) | 27 B | no disponible | no disponible | no disponible | Baseline de extracción |

LingDT supera a SII-Decision-27B (27 B) en precisión macro con un modelo de 7,65 B, y supera en 1,80 puntos a start-lux-4b, el mejor baseline de la clase 4B. En extracción, supera al baseline Qwen-27B en 1,58 puntos.

## Limitaciones y advertencias

- Licencia no publicada: no se puede confirmar el uso comercial; es imprescindible verificar los términos antes de producción.
- Resultados de evaluación interna del autor, no verificados de forma independiente ni publicados en un ranking oficial.
- Naturaleza no autorregresiva: no es adecuado para generación de texto libre, chat abierto ni razonamiento generativo; su uso está acotado a predicción estructurada.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no publicada, lo que dificulta planificar casos con documentos largos.
- Requiere `custom_code` y `trust_remote_code=True`, con el riesgo de seguridad y mantenimiento asociado.
- Riesgo de degradación en dominios fuera de la distribución de entrenamiento (p. ej., OpenDecision, con 64,53 %, es su benchmark más bajo).
- No se documentan sesgos, pero al ser un modelo de clasificación puede heredar sesgos de los datasets de entrenamiento no publicados.
- Sin datos sobre cuantizaciones oficiales ni soporte verificado en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Documentación en OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
