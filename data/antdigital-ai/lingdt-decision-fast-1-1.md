# antdigital-ai/LingDT-Decision-Fast-1.1

## Resumen

LingDT-Decision-Fast-1.1 es un modelo de decisión no autorregresivo desarrollado por Ant Digital a partir del backbone Ling-3.0-Tiny (inclusionAI). No genera texto token a token: en su lugar, unas cabezas especializadas predicen directamente salidas estructuradas, como conjuntos de opciones correctas en tareas de selección múltiple o campos extraídos en tareas de extracción de información. Con 7,9B parámetros totales y aproximadamente 1,3B activos, es un modelo de mezcla de expertos (MoE) con una ventana de contexto de 64K.

Su relevancia radica en la eficiencia y en el rendimiento en tareas de decisión. En la suite ZeroToN, el modo nativo Multi-choice quedó primero en Micro SetEM y Micro F1 entre 14 configuraciones evaluadas, con una mejora de 9,47 puntos porcentuales sobre juicios Noul por opción usando los mismos pesos, y 6,60× de rendimiento (throughput). Además, en 13 benchmarks establecidos de selección múltiple (lectura comprensiva, detección de intención, reconocimiento de emociones, clasificación legal) alcanzó 71,39 % de macro SetEM, primero entre 24 modelos.

Es relevante ahora porque propone un patrón alternativo al enrutado de agentes basado en generación de texto: decisiones estructuradas directas con baja latencia (1,99 s de mediana en System One single-choice) y licencia Apache-2.0, con soporte de OpenRouter Decisions API (tipo de pregunta `multi_choice`, documentado exclusivamente para endpoints de Ant Digital).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (atención híbrida: 3 capas KDA de atención lineal alternadas con 1 capa Gated MLA), MoE con expertos dispersos, salida no autorregresiva mediante cabezas especializadas |
| Parametros totales | 7,9B (según la model card) |
| Parametros activos | aproximadamente 1,3B |
| Longitud de contexto | 64K |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh), según los metadatos de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

Otros datos de la ficha de Hugging Face: ID `antdigital-ai/LingDT-Decision-Fast-1.1`, tamaño del repo 15,8 GB, 15 descargas y 1 like en el momento de la consulta, creado el 2026-12-24 y actualizado el 2026-12-28. El campo «Idiomas» de los metadatos de la API figura como «no disponibles», aunque la model card declara `en` y `zh`.

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny y se ajusta como modelo de decisión. La arquitectura combina tres capas de atención lineal KDA (Kimi Delta Attention) alternadas con una capa Gated MLA (Multi-Head Latent Attention), lo que reduce el coste de procesar contextos largos según la model card. El bloque de MoE enruta cada token a un subconjunto de expertos, reduciendo el cómputo por token; los parámetros activos se sitúan en torno a 1,3B frente a 7,9B totales.

La innovación principal es la naturaleza no autorregresiva: en lugar de decodificar token a token, cabezas especializadas predicen de forma directa salidas estructuradas. El modelo soporta de forma nativa los modos Multi-choice (selección multi-etiqueta de un conjunto de opciones) y Extract, además de Choice, Noul y Score. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esa información figura como no disponible.

## Capacidades

- Predicción estructurada no autorregresiva: selección multi-etiqueta de conjuntos de opciones (modo Multi-choice) sin conocer a priori cuántas opciones son correctas.
- Extracción de información (modo Extract): recuperación de campos estructurados de texto.
- Selección única (modo Choice) con 85,37 % de macro accuracy en 15 benchmarks.
- Modos Noul y Score para puntuación y juicio de opciones.
- Clasificación multi-etiqueta y multi-choice (tags declarados: multi-label-classification, multi-choice, structured-prediction, information-extraction).
- Enrutado de agentes (agent-routing) mediante decisiones directas de bajo coste.
- Multilingüe: inglés y chino declarados en la model card.
- Integración con OpenRouter Decisions API (tipo `multi_choice`) y con la plataforma DTMaaS de Ant Digital.
- No es un modelo generativo conversacional: la model card no describe capacidades de generación de texto libre, tool calling ni razonamiento multi-paso en formato chat.

## Casos de uso

- Enrutado de agentes en producción: decidir qué agente o herramienta atiende una consulta eligiendo entre N candidatos con una sola inferencia no autorregresiva; en ZeroToN, Multi-choice procesó 125,92 consultas/s en una H20 con batch 256, frente a 19,07 en modo Noul.
- Clasificación multi-etiqueta de tickets y solicitudes: seleccionar el conjunto exacto de etiquetas aplicables (por ejemplo, intención y emociones) sin fijar de antemano el número de etiquetas, gracias al modo Multi-choice nativo.
- Extracción de campos en documentos (facturas, contratos, formularios): el modo Extract obtuvo 65,95 % de media en 10 benchmarks, liderando 7 de ellos.
- Selección única en moderación o cumplimiento normativo: clasificación de contenido o de cláusulas legales en una categoría entre varias con 85,37 % de macro accuracy en 15 benchmarks, incluyendo clasificación legal.
- Atención al cliente automatizada: clasificación de intención y emoción en conversaciones de hasta 64K tokens de contexto con atención híbrida de bajo coste para entradas largas.
- Sistemas de recuperación con re-ranking y decisión: puntuar o seleccionar conjuntos de pasajes candidatos (hasta M=147 candidatos y N hasta 28 correctos en ZeroToN) con requisitos de latencia estrictos (P99 = mediana + 90,45 ms en System One single-choice).
- Pipelines de baja latencia en la nube: despliegue vía OpenRouter Decisions API o DTMaaS para tomar decisiones estructuradas sin infraestructura propia.

## Benchmarks y rendimiento

ZeroToN y benchmarks establecidos (datos de la model card; no se publican en la información proporcionada comparativas fila a fila frente a todos los modelos):

| Evaluacion | Metrica | Resultado | Posicion |
|---|---|---|---|
| ZeroToN (14 configuraciones, 12.128 preguntas, 19 fuentes) | Micro SetEM | 79,66 % | 1.º |
| ZeroToN | Micro F1 | 92,39 % | 1.º |
| ZeroToN | MN Macro SetEM | 61,94 % | 4.º de 14 |
| ZeroToN, Multi-choice vs. Noul | Mejora Micro SetEM | +9,47 puntos porcentuales | — |
| ZeroToN, Multi-choice vs. Noul | Rendimiento | 6,60× | — |
| 13 benchmarks multi-choice | Macro SetEM | 71,39 % | 1.º de 24 (+25,77 pp sobre Fastino/GLiDE) |
| 10 benchmarks Extract | Media | 65,95 % | lidera 7 de 10 (+0,88 pp sobre baseline generativo Qwen-27B) |
| 15 benchmarks single-choice | Macro accuracy | 85,37 % | 6.º de 16 (+1,61 pp sobre start-lux-4b, supera a los cinco modelos 4B mostrados) |

Eficiencia medida (ZeroToN, una NVIDIA H20, batch 256): Multi-choice 125,92 preguntas/s frente a 19,07 con Noul; P95 de latencia de 2,24 s frente a 12,97 s (−82,75 %). En System One single-choice, mediana de 1,99 s, la más baja entre 17 configuraciones mostradas, con P99 90,45 ms por encima de la mediana; la model card advierte de que la comparación usa baselines históricos de ejecuciones separadas con hardware y ajustes de servicio potencialmente distintos.

## Requisitos de hardware

- Los datos de la model card corresponden a una única NVIDIA H20 para las mediciones de rendimiento de ZeroToN (batch 256) y a infraestructura de servicio no detallada para System One; no se publican requisitos mínimos de VRAM.
- Estimación de VRAM: no disponible en la información proporcionada. El tamaño del repo es de 15,8 GB en safetensors; cualquier cifra de VRAM para inferencia o cuantización no está verificada y no debe inferirse de ese dato.
- GPU recomendadas: no disponible (la única GPU citada en las mediciones es NVIDIA H20).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se detallan en la model card; se mencionan OpenRouter Decisions API, DTMaaS y el repositorio ZeroToN como vías de evaluación/uso. No consta soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento estimados: 125,92 preguntas/s (ZeroToN Multi-choice, H20, batch 256); mediana de 1,99 s en System One single-choice; P95 de 2,24 s en ZeroToN Multi-choice.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1 | Decisión no autorregresiva, MoE híbrido | 7,9B totales / ~1,3B activos | 64K | Multi-choice 71,39 % macro SetEM (1.º/24); Extract 65,95 %; Single-choice 85,37 % | Apache-2.0 | Hugging Face, ModelScope, OpenRouter, DTMaaS |
| Fastino/GLiDE | Decisión | no disponible | no disponible | 25,77 pp por debajo en multi-choice | no disponible | no disponible |
| start-lux-4b | Decisión / clasificación (punto de comparación de 4B) | ~4B (según nombre) | no disponible | 1,61 pp por debajo en single-choice | no disponible | no disponible |
| Qwen-27B (baseline generativo) | Generativo | ~27B | no disponible | 0,88 pp por debajo en Extract | no disponible | no disponible |
| inclusionAI/Ling-3.0-tiny | Backbone generativo base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card no ofrece fichas completas de los comparadores (Fastino/GLiDE, start-lux-4b, Qwen-27B); sus datos aparte de las diferencias citadas figuran como no disponibles.

## Limitaciones y advertencias

- No es un modelo conversacional: está diseñado para salidas estructuradas (Multi-choice, Extract, Choice, Noul, Score) y no para generación de texto libre; la model card no documenta tool calling ni razonamiento multi-paso en chat.
- Idiomas: solo inglés y chino declarados; el uso en español no está respaldado por la documentación.
- ZeroToN es una suite del propio autor (repositorio antdigital-ai/ZeroToN); las comparaciones de latencia de System One usan baselines históricos de ejecuciones separadas con hardware y ajustes de servicio posiblemente distintos, según advierte la propia model card.
- En tareas de conjunto exacto (SetEM), la puntuación puede verse penalizada por falsos positivos; el rendimiento depende de la distribución de número de candidatos (M de 2 a 147) y de opciones correctas (N de 0 a 28).
- Riesgo de alucinación en extracción estructurada: no se publican tasas de campos alucinados ni métricas de calibración.
- Licencia Apache-2.0: permite uso comercial con las obligaciones estándar de atribución; no constan restricciones adicionales en la información disponible.
- Requiere `custom_code` (arquitectura `bailing_hybrid`); el soporte en runtimes de inferencia estándar no está documentado.
- El alcance del recuento de parámetros está sin verificar; no debe deducirse el tamaño de pesos ni la VRAM a partir de él.
- Datos de entrenamiento no disponibles (tokens, composición, RLHF/DPO), lo que limita auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Model card en chino: ./README.zh-CN.md (relativo al repositorio de Hugging Face)
- Backbone Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Colección ModelScope: https://www.modelscope.cn/collections/antdigital/LingDT-Decision-Fast-11
- OpenRouter (proveedor): https://openrouter.ai/antdigital
- OpenRouter Decisions API: https://openrouter.ai/docs/guides/features/decisions#5-multi_choice-multi-label-selection
- DTMaaS: https://maas.antdigital.com/models/modelservice-1795057387430001240
- Repositorio ZeroToN: https://github.com/antdigital-ai/ZeroToN
- Informe técnico (arXiv): https://arxiv.org/abs/2612.26357
