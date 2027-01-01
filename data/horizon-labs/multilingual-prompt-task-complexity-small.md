# Horizon-Labs/multilingual-prompt-task-complexity-small

## Resumen

Multilingual Prompt Task & Complexity Classifier (small) es un modelo de clasificación de texto desarrollado por Horizon-Labs que analiza un prompt de usuario enviado a un LLM y devuelve dos tipos de información: la tarea que solicita (11 categorías, siguiendo la taxonomía del clasificador de prompts de NVIDIA) y seis puntuaciones de complejidad entre 0 y 1 (creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global). Está construido sobre mmBERT-small de jhu-clsp y cuenta con 140.648.081 parámetros de pesos completos.

El modelo resuelve un problema operativo concreto: decidir a qué modelo enrutar cada prompt (uno más barato o uno más capaz), analizar registros de conversaciones a gran escala y equilibrar conjuntos de datos de ajuste de instrucciones. Su relevancia radica en que cubre más de 100 idiomas, frente a clasificadores como el de NVIDIA entrenados y evaluados principalmente en inglés, y en que incluye pesos ONNX para ejecución en CPU y en el navegador mediante transformers.js.

La versión small (141M) es la variante ligera de la familia; existe una versión base de 308M con mayor precisión. El modelo se distribuye con licencia Apache-2.0 y su repo ocupa 1,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.648.081 (141M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 268 MB); pesos safetensors en fp32 |
| Idiomas soportados | Multilingüe: en, zh, ru, es, fr, de, pt, it, ar, tr, ja, ko, vi, id, pl, uk, hu, fa, hi, bn, sw y más de 100 en total |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Datos adicionales del Hub: pipeline `text-classification`, librería `transformers`, modelo base `jhu-clsp/mmBERT-small`, tags `modernbert`, `mmbert`, `onnx`, `transformers.js`, `llm-routing`, `model-routing`, `data-curation`. Descargas: 221. Creado el 2026-10-13, actualizado el 2026-12-31. Compatible con text-embeddings-inference y endpoints compatibles.

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT en su variante multilingüe mmBERT-small de jhu-clsp, con 141M de parámetros. La cabeza de clasificación produce 17 salidas sigmoideas: 11 etiquetas `task_*` (open QA, closed QA, summarization, text generation, code generation, chatbot, classification, rewrite, brainstorming, extraction, other) y seis dimensiones de complejidad continuas entre 0 y 1 (creativity, reasoning, contextual knowledge, domain knowledge, constraints, complexity). La tarea se determina tomando la etiqueta `task_*` con mayor puntuación.

El entrenamiento se realizó sobre datos derivados de allenai/WildChat-1M, OpenAssistant/oasst2 y CohereLabs/aya_dataset, con etiquetas generadas por un modelo profesor (un LLM de 27B, denominado Qwen3.8-27B en la model card). La evaluación se hizo sobre 4.200 prompts reales retenidos de WildChat-1M (200 por cada uno de 21 idiomas, nunca usados en entrenamiento), etiquetados por un juez independiente (google/gemma-4-31b-it). La model card documenta una auditoría de solapamiento train/test de noviembre de 2026: 584 de los 4.200 ítems (13,9%) solapan con datos de entrenamiento (274 casi literales), por lo que las métricas sobre el subconjunto sin casi-duplicados (3.616 ítems) son ligeramente inferiores.

## Capacidades

- Clasificación de tarea de prompt en 11 categorías (open QA, closed QA, summarization, text generation, code generation, chatbot, classification, rewrite, brainstorming, extraction, other).
- Estimación de complejidad en seis dimensiones continuas de 0 a 1: creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global.
- Clasificación multilingüe de prompts en inglés, chino, ruso, español, francés, alemán, portugués, italiano, árabe, turco, japonés, coreano, vietnamita, indonesio, polaco, ucraniano, húngaro, persa, hindi, bengalí, suajili y más de 100 idiomas.
- Salidas sigmoideas independientes por etiqueta, adecuadas para umbrales configurables y enrutamiento por puntuación.
- Ejecución ligera en CPU mediante ONNX cuantizado int8 y en navegador con transformers.js.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo clasifica prompts, no razona ni genera texto).
- Capacidades especiales: no dispone de modo de pensamiento, visión ni audio.

## Casos de uso

- Enrutamiento de prompts a modelos LLM: el clasificador estima complejidad y razonamiento en una primera pasada y permite enviar prompts simples a modelos pequeños y baratos y prompts complejos a modelos de mayor capacidad, reduciendo coste por consulta.
- Análisis de registros de chat a gran escala: procesar miles de conversaciones en multitud de idiomas para obtener la distribución de tipos de tarea y niveles de complejidad, útil para informes de producto o auditorías de uso.
- Curación y equilibrado de datasets de ajuste de instrucciones: clasificar cada ejemplo de un corpus (por ejemplo, derivado de Aya o OASST) por tarea y complejidad y submuestrear o ponderar por categoría antes del entrenamiento.
- Filtrado de prompts de baja calidad o fuera de dominio: descartar o marcar prompts con puntuaciones atípicas en restricciones o conocimiento de dominio antes de alimentar una cola de inferencia.
- Enrutamiento en pasarelas de API multi-modelo: integrar el modelo (ONNX int8, 268 MB) como clasificador previo en una pasarela que decida el backend por petición, con decisiones binarias a umbral 0,5 equivalentes en el 97,5% de 400 prompts de prueba frente a fp32.
- Ejecución en el navegador para asistencia a la entrada: mediante transformers.js, aplicar el clasificador en cliente para sugerir al usuario si su consulta requiere un modelo más potente o una herramienta específica antes de enviarla.
- Etiquetado previo para anotación humana: preanotar lotes de prompts con tarea y complejidad estimadas para reducir el trabajo de revisión en proyectos de construcción de taxonomías internas.

## Benchmarks y rendimiento

Evaluación sobre 4.200 prompts reales retenidos de WildChat-1M (200 por idioma en 21 idiomas), etiquetados por un juez independiente. La precisión de tarea y el macro-F1 comparan la etiqueta principal; las dimensiones usan correlación de Spearman.

| Modelo | Task accuracy | Task macro-F1 | Task accuracy EN | Task accuracy media por idiomas | Creativity | Reasoning | Contextual | Domain | Constraints | Complexity | Media Spearman dimensiones | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (141M) | 0,793 | 0,735 | 0,830 | 0,793 | 0,769 | 0,713 | 0,591 | 0,661 | 0,878 | 0,681 | 0,716 | multilingüe |
| multilingual-prompt-task-complexity-base (308M) | 0,811 | 0,745 | 0,850 | 0,811 | 0,791 | 0,746 | 0,603 | 0,703 | 0,890 | 0,711 | 0,741 | versión superior de la familia |
| nvidia/prompt-task-and-complexity-classifier (184M) | 0,459 | 0,318 | 0,655 | 0,459 | 0,478 | 0,250 | 0,230 | 0,385 | 0,648 | 0,347 | 0,390 | inglés; anotación humana con definiciones propias |
| Profesor LLM (27B, con prompt) | 0,856 | 0,807 | 0,915 | 0,856 | 0,856 | 0,830 | 0,688 | 0,808 | 0,915 | 0,819 | 0,819 | referencia |

Notas de la model card: la tabla muestra el checkpoint publicado; las medias sobre dos semillas de entrenamiento son 0,793 / 0,790 de task accuracy y 0,716 / 0,716 de Spearman medio para small. La comparación con el clasificador de NVIDIA debe leerse con cautela porque su entrenamiento usó anotaciones humanas con sus propias guías; en inglés ambos coinciden en la tarea el 66% de las veces. El juez y el profesor son ambos LLM y coinciden entre sí en un 86% de las tareas, lo que favorece a este modelo en esta prueba.

Auditoría de solapamiento train/test (noviembre de 2026): de 4.200 ítems de evaluación, 584 (13,9%) solapan con los datos de entrenamiento (274 casi literales; Jaccard ≥ 0,5 para solapamiento y ≥ 0,8 para casi literal). Sobre el subconjunto sin casi-duplicados (3.616 ítems), task accuracy pasa de 0,793 a 0,787, macro-F1 de 0,736 a 0,725 y Spearman medio de 0,716 a 0,701.

Cuantización: `onnx/model_quantized.onnx` (embeddings int8, 268 MB) produce las mismas decisiones binarias a umbral 0,5 en todas las salidas para el 97,5% de 400 prompts de prueba frente a fp32.

## Requisitos de hardware

- VRAM estimada: con 141M de parámetros en fp32, aproximadamente 0,6 GB de pesos; en fp16, unos 0,3 GB. El ONNX int8 de embeddings ocupa 268 MB en disco. Con activaciones y overhead de runtime, cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) ejecuta la inferencia con latencia mínima.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, y también en CPU sin GPU.
- Opciones de despliegue: `transformers` (pipeline text-classification), ONNX Runtime en CPU, transformers.js en navegador, text-embeddings-inference (según tags del Hub). Otros runtimes como vLLM o llama.cpp no aplican a un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El uso típico en CPU con ONNX int8 en un clasificador de 141M es de decenas de milisegundos por prompt, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Task accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-prompt-task-complexity-small (este) | 141M | 100+ (21 en evaluación) | 0,793 | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| multilingual-prompt-task-complexity-base | 308M | 100+ | 0,811 | Apache-2.0 | Hugging Face |
| nvidia/prompt-task-and-complexity-classifier | 184M | inglés (principalmente) | 0,459 sobre el juez de este modelo; 0,655 en inglés | No disponible | Hugging Face |
| LLM profesor (27B, con prompt) | 27B | multilingüe | 0,856 | No disponible | Referencia en la model card |

La ventaja de esta versión small frente a base es el tamaño (141M frente a 308M) a costa de 0,018 puntos de task accuracy y 0,025 de Spearman medio. Frente al clasificador de NVIDIA, el modelo de Horizon-Labs está entrenado y evaluado en más de 20 idiomas y su licencia Apache-2.0 es explícita en el Hub; la comparación directa de rendimiento está sesgada por usar definiciones y anotadores distintos.

## Limitaciones y advertencias

- Las puntuaciones de dimensión son relativas: la mayoría de prompts obtienen valores bajos (medias de entrenamiento: complexity 0,20, reasoning 0,21, creativity 0,29). Deben compararse prompts entre sí o calibrar umbrales con tráfico propio, no interpretarse como valores absolutos.
- Sesgos conocidos: no disponibles de forma explícita; la evaluación sobre WildChat-1M hereda la distribución de ese dataset (prompts reales, mayoritariamente de usuarios de servicios de chat), por lo que otros dominios (código empresarial, prompts internos) pueden estar infrarepresentados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar etiquetas de tarea erróneas en prompts ambiguos o híbridos; la precisión de evaluación es 0,793, por lo que aproximadamente uno de cada cinco prompts se clasifica de forma distinta al juez.
- Solapamiento train/test documentado: 13,9% de los ítems de evaluación tienen casi-duplicados en entrenamiento; las métricas del subconjunto limpio son ligeramente inferiores.
- Sesgo de evaluación: el profesor y el juez son LLM que coinciden entre sí en un 86% de las tareas, lo que puede favorecer al modelo en la prueba.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats de producción: el modelo solo clasifica, no genera texto ni razona; la etiqueta de tarea se obtiene con argmax sobre 11 salidas sigmoideas y las seis dimensiones requieren umbrales calibrados por el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-small
- Versión base de la misma familia: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Clasificador de referencia de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Juez de evaluación citado en la model card: https://huggingface.co/google/gemma-4-31b-it
