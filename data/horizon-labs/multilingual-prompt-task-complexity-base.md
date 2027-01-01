# Horizon-Labs/multilingual-prompt-task-complexity-base

## Resumen

Multilingual Prompt Task & Complexity Classifier (base) es un modelo de clasificación de texto desarrollado por Horizon-Labs que analiza un prompt de usuario dirigido a un LLM y devuelve dos tipos de salida: la tarea prevista (11 categorías, según la taxonomía del clasificador de NVIDIA: open QA, closed QA, summarization, text generation, code generation, chatbot, classification, rewrite, brainstorming, extraction y other) y seis puntuaciones de complejidad entre 0 y 1 (creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global). Está construido sobre jhu-clsp/mmBERT-base, un encoder multilingüe de 307.543.313 parámetros, y se distribuye con licencia Apache-2.0.

Su relevancia práctica está en el enrutamiento de prompts (llm-routing y model-routing): permite decidir si una consulta debe ir a un modelo pequeño y barato o a uno grande y costoso, además de analizar registros de chat y equilibrar conjuntos de datos de ajuste de instrucciones. Frente al clasificador de NVIDIA (184M, entrenado solo en inglés con anotaciones humanas), este modelo cubre 21 idiomas (entre ellos español, chino, ruso, árabe, hindi y suajili) y alcanza 0.811 de accuracy de tarea en un conjunto de evaluación multilingüe de 4.200 prompts reales, frente a 0.459 del modelo de NVIDIA en ese mismo conjunto.

Incluye exportaciones ONNX para CPU y navegador mediante transformers.js, y una variante cuantizada int8 (641 MB) que reproduce las mismas decisiones con umbral 0.5 en el 97,8% de 400 prompts de prueba. Existe también una versión pequeña de 141M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (mmBERT-base), clasificación multi-cabeza con 17 salidas sigmoideas |
| Parametros totales | 307.543.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 641 MB) y fp32 |
| Idiomas soportados | 21 declarados: en, zh, ru, es, fr, de, pt, it, ar, tr, ja, ko, vi, id, pl, uk, hu, fa, hi, bn, sw (la model card indica "100+ idiomas" para mmBERT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js compatible) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT de 307,5M de parámetros, y añade una cabeza de clasificación con 17 salidas sigmoideas: 11 etiquetas `task_*` (se toma la de mayor valor como tipo de tarea) y seis dimensiones continuas de complejidad. La model card no detalla hiperparámetros de entrenamiento, número de tokens vistos ni si hubo fases de RLHF o DPO; al tratarse de un clasificador supervisado, el entrenamiento se basa en destilación desde un modelo profesor (Qwen3.8-27B) que etiquetó los prompts mediante preguntas específicas.

Los datos de entrenamiento proceden de allenai/WildChat-1M, OpenAssistant/oasst2 y CohereLabs/aya_dataset. La evaluación se realizó sobre 4.200 prompts reales retenidos de WildChat-1M (200 por cada uno de 21 idiomas), etiquetados por un juez independiente (google/gemma-4-31b-it) con las mismas preguntas que el profesor. En noviembre de 2026 se publicó una auditoría de solapamiento entre entrenamiento y test que detectó 584 de 4.200 ítems (13,9%) con Jaccard ≥ 0,5 y 274 casi literales; sobre el subconjunto sin duplicados cercanos (3.616 ítems), la accuracy de tarea baja de 0.811 a 0.804 y la correlación de Spearman media de dimensiones de 0.741 a 0.727.

## Capacidades

- Clasificación de tipo de tarea en 11 categorías con salidas sigmoideas independientes (permite multitarea).
- Puntuación continua de seis dimensiones de complejidad: creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global.
- Clasificación multilingüe en 21 idiomas declarados, con cobertura efectiva de 100+ idiomas heredada de mmBERT.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js, sin GPU.
- Compatible con Text Embeddings Inference y endpoints compatibles con la API de transformers.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de prompts a modelos LLM: el clasificador puntúa cada prompt entrante y, según umbrales de complejidad y razonamiento definidos sobre el propio tráfico, lo dirige a un modelo pequeño (barato y rápido) o a un modelo grande. Es el caso de uso principal declarado por el autor.
- Análisis de registros de chat: procesar millones de conversaciones de WildChat o de producto para obtener la distribución de tipos de tarea y complejidad por idioma, útil para priorizar mejoras del asistente.
- Curación y equilibrado de datos de ajuste de instrucciones: filtrar y balancear datasets de instruction tuning según la mezcla deseada de tareas (código, resumen, brainstorming, etc.) y descartar prompts triviales o excesivamente complejos.
- Enrutamiento multilingüe en productos globales: al cubrir 21 idiomas, puede clasificar prompts en español, árabe, hindi o suajili sin depender de un modelo traductor previo.
- Monitorización de coste en producción: estimar la complejidad media de las peticiones por cliente o por franja horaria para presupuestar el gasto en modelos de terceros.
- Clasificación en el navegador con transformers.js: para aplicaciones que necesitan moderar o etiquetar prompts localmente sin enviar datos a un servidor, gracias a la exportación ONNX cuantizada de 641 MB.
- Filtrado previo en pipelines de evaluación de modelos: separar prompts de razonamiento de prompts de generación creativa para comparar modelos por subconjunto de tarea.

## Benchmarks y rendimiento

Evaluación sobre 4.200 prompts reales de WildChat-1M (200 por idioma en 21 idiomas), etiquetados con google/gemma-4-31b-it como juez independiente. La accuracy de tarea y el macro-F1 comparan la tarea de mayor probabilidad; las dimensiones usan correlación de Spearman.

| Modelo | Accuracy tarea | Macro-F1 tarea | Accuracy inglés | Accuracy media por idioma | Creatividad | Razonamiento | Conocimiento contextual | Conocimiento de dominio | Restricciones | Complejidad | Spearman medio dimensiones | Nota |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (308M) | 0.811 | 0.745 | 0.850 | 0.811 | 0.791 | 0.746 | 0.603 | 0.703 | 0.890 | 0.711 | 0.741 | Multilingüe |
| multilingual-prompt-task-complexity-small (141M) | 0.793 | 0.735 | 0.830 | 0.793 | 0.769 | 0.713 | 0.591 | 0.661 | 0.878 | 0.681 | 0.716 | Multilingüe |
| nvidia/prompt-task-and-complexity-classifier (184M) | 0.459 | 0.318 | 0.655 | 0.459 | 0.478 | 0.250 | 0.230 | 0.385 | 0.648 | 0.347 | 0.390 | Inglés; datos anotados por humanos, definiciones propias |
| Qwen3.8-27B con prompting (profesor, 27B) | 0.856 | 0.807 | 0.915 | 0.856 | 0.856 | 0.830 | 0.688 | 0.808 | 0.915 | 0.819 | 0.819 | Referencia |

Notas de la propia evaluación: las medias sobre dos semillas de entrenamiento son 0.811 / 0.813 en accuracy de tarea y 0.741 / 0.740 en Spearman medio. La comparación con el clasificador de NVIDIA debe leerse con cautela, porque este se entrenó con anotaciones humanas y guías propias; en inglés ambos coinciden en la tarea el 66% de las veces. El juez y el profesor son ambos LLM y coinciden entre sí en el 86% de las tareas, lo que favorece a este modelo en este conjunto de prueba. Sobre el subconjunto de 3.616 prompts sin duplicados cercanos en entrenamiento: accuracy 0.804, macro-F1 0.732 y Spearman medio 0.727. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,23 GB solo de pesos (307,5M parámetros × 4 bytes), más activaciones; en int8, unos 308 MB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4070 o RTX 4090 lo ejecutan holgadamente, y también puede correr en CPU. El archivo ONNX cuantizado ocupa 641 MB.
- GPUs de datacenter (A100, H100) no son necesarias; su uso solo tendría sentido para procesar lotes muy grandes en paralelo.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js en navegador, Text Embeddings Inference y endpoints compatibles con la API de transformers.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la versión int8 reproduce las decisiones con umbral 0.5 de fp32 en el 97,8% de 400 prompts de prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cobertura idiomática | Accuracy de tarea (evaluación propia) | Licencia |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-prompt-task-complexity-base | 307,5M | no disponible | 21 idiomas declarados, 100+ vía mmBERT | 0.811 | Apache-2.0 |
| Horizon-Labs/multilingual-prompt-task-complexity-small | 141M | no disponible | Igual que el base | 0.793 | Apache-2.0 |
| nvidia/prompt-task-and-complexity-classifier | 184M | no disponible | Inglés | 0.459 (en el conjunto multilingüe del autor); 0.655 en inglés | No disponible en la información proporcionada |

La diferencia principal frente al modelo de NVIDIA es la cobertura multilingüe: fuera del inglés, la accuracy de tarea del modelo de NVIDIA cae al 0.459, mientras que el base de Horizon-Labs mantiene 0.811 de media en los 21 idiomas. La versión small (141M) ofrece un 2% menos de accuracy a cambio de menos de la mitad de parámetros.

## Limitaciones y advertencias

- Riesgo de sesgo de evaluación: el juez (gemma-4-31b-it) y el profesor (Qwen3.8-27B) son ambos LLM y coinciden en el 86% de las tareas, lo que infla las métricas frente a anotaciones humanas.
- Solapamiento de datos: la auditoría de noviembre de 2026 detectó un 13,9% de ítems de test con duplicados cercanos en entrenamiento, con caída de accuracy de 0.811 a 0.804 y de Spearman de 0.741 a 0.727 en el subconjunto limpio.
- Las puntuaciones de dimensión son relativas, no absolutas: la media de entrenamiento es complejidad 0.20, razonamiento 0.21 y creatividad 0.29. Deben usarse comparando prompts entre sí o calibrando umbrales con tráfico propio.
- Definición de la taxonomía: sigue las categorías del clasificador de NVIDIA, por lo que los resultados pueden diferir de anotaciones humanas con otras guías (solo coinciden en el 66% de las tareas en inglés).
- No es un modelo generativo: no puede usarse para resumir, responder ni generar código; solo para clasificar.
- Longitud de contexto: no disponible en la información proporcionada, dato relevante para prompts muy largos.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y sin garantías. No se han documentado sesgos específicos por idioma o dominio en la información disponible.
- El modelo tiene 64 descargas y 0 likes en Hugging Face, lo que indica validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-base
- Versión small (141M): https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-small
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Clasificador de NVIDIA comparable: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Juez de evaluación: https://huggingface.co/google/gemma-4-31b-it
