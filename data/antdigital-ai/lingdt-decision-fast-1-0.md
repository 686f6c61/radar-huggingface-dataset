# antdigital-ai/LingDT-Decision-Fast-1.0

## Resumen

LingDT-Decision-Fast-1.0 es un modelo de decisión no autorregresivo desarrollado por antdigital-ai (Ant Digital Technologies), construido como fine-tuning de inclusionAI/Ling-3.0-tiny. A diferencia de los LLM generativos convencionales, no produce texto token a token, sino que resuelve tareas de predicción estructurada: elección entre opciones (single-choice), puntuación (score), extracción de campos (extract) y enrutamiento de agentes. Su pipeline declarado en Hugging Face es feature-extraction.

El modelo está orientado a decision-making y routing dentro de sistemas de agentes e information extraction, donde la salida es discreta y verificable en lugar de texto libre. Se distribuye con pesos en safetensors y arquitectura bailing_moe_v3 (mixture-of-experts), con 574 descargas y 35 likes en el momento de la consulta. El repositorio ocupa 15,8 GB.

Es relevante porque propone una alternativa eficiente a los LLM generativos para tareas de clasificación y extracción estructurada: al ser no autorregresivo, evita la decodificación secuencial y, según la model card, alcanza un 85,56 % de precisión macro en 15 benchmarks de single-choice, superando a baselines de hasta 27B parámetros como SII-Decision-27B (84,58 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3 (mixture-of-experts, no autorregresiva, custom_code) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en); la model card declara también chino (zh) en el frontmatter, aunque la etiqueta de Hugging Face solo lista en |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura bailing_moe_v3, un diseño de mezcla de expertos (MoE) con código personalizado (custom_code) y comportamiento no autorregresivo. En lugar de generar secuencias token a token, resuelve predicciones estructuradas directamente sobre un conjunto de opciones o esquemas de extracción, lo que lo sitúa en la categoría de decision models y structured prediction.

El modelo base es inclusionAI/Ling-3.0-tiny, sobre el que se ha realizado un fine-tuning específico para tareas de decisión, extracción de información y enrutamiento de agentes. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá de la propia naturaleza no autorregresiva y MoE del backbone. No hay información disponible sobre decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Predicción de elección única (single-choice): selecciona la opción correcta entre un conjunto de candidatos, evaluada en 15 benchmarks con un 85,56 % de precisión macro.
- Extracción de información estructurada (extract): recupera campos o slots de texto, con un 66,65 % de macro extraction score en 10 benchmarks.
- Puntuación (score): asigna valores o puntuaciones a candidatos, según la nomenclatura "Noul · Choice · Score · Extract" de la model card.
- Enrutamiento de agentes (agent-routing): etiqueta indica que el modelo está orientado a decidir rutas o herramientas dentro de flujos de agentes.
- Predicción estructurada no autorregresiva: salidas discretas y verificables, sin generación de texto libre.
- Capacidades multilingües: limitadas a inglés (y chino declarado en el frontmatter); no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling generativo, agentes multi-paso con razonamiento libre, visión, audio ni modo thinking.

## Casos de uso

- Clasificación de intenciones en atención al cliente: el modelo puede asignar una consulta entrante a una de las categorías predefinidas (por ejemplo, las 77 clases de BANKING77, donde obtiene 93,90 de precisión), sustituyendo a un LLM generativo por una inferencia no autorregresiva más barata.
- Enrutamiento de agentes en pipelines multi-herramienta: dado un mensaje y un conjunto de herramientas o subagentes disponibles, el modelo decide a cuál derivar, aprovechando su etiqueta de agent-routing y su rendimiento en benchmarks como Decision-v7 (85,5).
- Extracción de campos en documentos estructurados: recuperación de entidades y slots (fechas, importes, nombres) de textos para alimentar bases de datos o formularios, con un 66,65 % de macro extraction score.
- Filtrado y moderación de contenido: clasificación binaria o multiclase de mensajes según políticas, usando la capacidad single-choice sobre candidatos definidos por el equipo.
- Evaluación automática de respuestas: puntuación (score) de salidas de otros modelos frente a criterios predefinidos, como paso de verificación en pipelines de generación.
- Deduplicación y resolución de entidades: elección entre candidatos de un mismo concepto para decidir si dos registros corresponden a la misma entidad, aprovechando la ventana de evaluación en benchmarks de transferencia (Transfer-v4, Transfer-v9).
- Selección de opciones en cuestionarios y tests: respuesta a preguntas de opción múltiple con precisión macro del 85,56 % en 15 benchmarks, útil para evaluación automática de conocimiento.

## Benchmarks y rendimiento

La model card publica resultados de single-choice en 15 benchmarks frente a 10 baselines, con un macro average reportado de 85,56 % para LingDT-Decision-Fast-1.0:

| Benchmark | LingDT-Decision-Fast-1.0 | SII-Decision-27B | start-lux-4b | d3-mini-4B | H2O-4B | OpenJev-27B | Kev-9B | SII-Decision-4B | NeoHorse-4B | OpenJev-9B |
|---|---|---|---|---|---|---|---|---|---|---|
| SemIf-144 | 93,75 | 97,92 | 93,75 | 94,44 | 93,75 | 98,61 | 91,67 | 90,28 | 88,19 | 95,83 |
| Scienthoon-pooled | 79,61 | 76,75 | 74,91 | 78,92 | 75,83 | 74,34 | 76,40 | 74,57 | 72,05 | 79,84 |
| WANLI-256 | 71,48 | 76,17 | 74,22 | 74,22 | 74,22 | 78,91 | 69,53 | 69,53 | 73,44 | 70,70 |
| TypeSafe-102 | 84,31 | 88,24 | 87,25 | 83,33 | 81,37 | 87,25 | 70,59 | 87,25 | 62,75 | 85,29 |
| JevBench-231 | 94,81 | 87,45 | 87,88 | 81,82 | 87,45 | 87,45 | 76,19 | 80,09 | 75,32 | 76,19 |
| BANKING77-3080 | 93,90 | 80,45 | 89,03 | 92,40 | 91,04 | 76,14 | 86,14 | 74,06 | 84,87 | 70,06 |
| Transfer-v9-dev | 83,56 | 80,59 | 79,92 | 80,21 | 77,72 | 77,92 | 77,06 | 72,47 | 75,53 | 72,18 |
| Decision-v7-dev | 85,52 | 84,97 | 86,47 | 84,26 | 84,41 | 83,07 | 87,58 | 80,85 | 86,23 | 78,64 |
| Decision-v7-test | 85,50 | 84,00 | 87,00 | 83,08 | 82,33 | 81,92 | 87,25 | 80,83 | 86,42 | 77,00 |
| Transfer-v4-dev | 83,84 | 83,38 | 84,60 | 85,98 | 82,32 | 85,06 | 81,25 | 78,05 | 81,40 | 77,90 |
| Transfer-v4-test | 87,35 | 87,96 | 87,96 | 86,28 | 84,30 | 87,20 | 83,69 | 81,10 | 84,60 | 81,10 |
| MASSIVE-en | 87,14 | 87,43 | 88,29 | 88,57 | 88,57 | 86,86 | 84,86 | 86,57 | 85,71 | 86,86 |
| Nimble-282 | 89,36 | 93,97 | 79,79 | 88,65 | 83,69 | 94,33 | 78,01 | 76,24 | 87,94 | 80,50 |
| JEVal | 98,67 | 79,58 | 76,46 | 76,67 | 72,20 | 63,09 | 70,47 | 72,48 | 55,25 | 59,22 |
| OpenDecision | 64,53 | 79,87 | 78,81 | 76,71 | 78,58 | 71,03 | 56,59 | 65,37 | 66,87 | 62,65 |
| Macro average | 85,56 | 84,58 | 83,76 | 83,70 | 82,52 | 82,21 | 78,49 | 77,98 | 77,77 | 76,93 |

La model card también reporta que LingDT supera en 1,80 puntos porcentuales a start-lux-4b, el mejor baseline de la clase 4B. En tareas de extracción, LingDT ocupa el primer puesto entre nueve modelos evaluados con un 66,65 % de macro extraction score en 10 benchmarks; el desglose por benchmark no está incluido en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 15,8 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles; no se publica información sobre GPU validadas.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es transformers, con arquitectura custom_code (bailing_moe_v3), lo que implica cargar código personalizado del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La naturaleza no autorregresiva sugiere una inferencia en un único paso sin decodificación secuencial, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (macro avg single-choice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.0 | no disponible | no disponible | 85,56 | no disponible | Hugging Face, ModelScope, OpenRouter (free) |
| SII-Decision-27B | 27B | no disponible | 84,58 | no disponible | no disponible |
| start-lux-4b | 4B | no disponible | 83,76 | no disponible | no disponible |
| d3-mini-4B | 4B | no disponible | 83,70 | no disponible | no disponible |
| H2O-4B | 4B | no disponible | 82,52 | no disponible | no disponible |
| OpenJev-27B | 27B | no disponible | 82,21 | no disponible | no disponible |
| Kev-9B | 9B | no disponible | 78,49 | no disponible | no disponible |

Los baselines de la comparativa corresponden a la evaluación publicada por el autor en la model card; no se dispone de información independiente sobre su arquitectura, contexto o licencia. En extracción de información, LingDT ocupa el primer puesto entre nueve modelos con 66,65 % de macro extraction score, pero no se detallan los modelos comparados ni sus puntuaciones individuales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un bloqueo para producción hasta que el autor la publique.
- Recuento de parámetros no verificado: no se debe inferir el tamaño de pesos ni los requisitos de VRAM a partir del tamaño del repo (15,8 GB).
- Modelo base con licencia propia: el uso está sujeto también a las condiciones de inclusionAI/Ling-3.0-tiny, que no se detallan en la información disponible.
- Idiomas: la etiqueta de Hugging Face solo lista inglés, aunque el frontmatter declara chino; el soporte real de otros idiomas no está documentado. Los benchmarks son mayoritariamente en inglés (MASSIVE-en, BANKING77).
- Riesgo de alucinación: al ser un modelo de predicción estructurada no genera texto libre, pero puede asignar etiquetas o slots incorrectos con alta confianza; en extracción el macro score es de 66,65 %, inferior al de clasificación, lo que indica mayor margen de error.
- Rendimiento desigual por benchmark: en OpenDecision obtiene 64,53 frente a 79,87 de SII-Decision-27B, y en WANLI-256 71,48 frente a 76,17 del mismo modelo; conviene validar en el dominio concreto antes de desplegar.
- Código personalizado: la arquitectura bailing_moe_v3 requiere custom_code, lo que puede complicar el despliegue en entornos restringidos y en runtimes de inferencia que no ejecuten código remoto.
- Contexto y cuantizaciones no documentados: impide planificar despliegues con presupuestos de memoria concretos.
- Sin datos de sesgos: no se publica información sobre sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.0
- OpenRouter: https://openrouter.ai/antdigital/lingdt-decision-fast-1.0:free
- Informe técnico (arXiv): https://arxiv.org/abs/2612.26357
