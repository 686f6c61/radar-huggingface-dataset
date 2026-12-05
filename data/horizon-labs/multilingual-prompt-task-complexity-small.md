# Horizon-Labs/multilingual-prompt-task-complexity-small

## Resumen

Multilingual Prompt Task & Complexity Classifier (small) es un modelo de clasificación de texto desarrollado por Horizon-Labs que analiza los prompts enviados a un LLM y devuelve dos tipos de información: el tipo de tarea (11 categorías según la taxonomía del clasificador de NVIDIA) y seis puntuaciones de complejidad entre 0 y 1 (creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global). Está construido sobre jhu-clsp/mmBERT-small, un encoder multilingüe de tipo ModernBERT, y cuenta con 140.648.081 parámetros.

El modelo resuelve un problema práctico de infraestructura LLM: enrutar cada consulta al modelo adecuado (más barato o más potente) según su dificultad, analizar registros de conversación a gran escala y equilibrar conjuntos de datos de ajuste de instrucciones. Su principal valor diferencial es la cobertura multilingüe real, con soporte declarado para más de 100 idiomas, frente a alternativas centradas en inglés.

Se distribuye con licencia Apache-2.0, incluye pesos en safetensors y ONNX (con una versión int8 de 268 MB para CPU y navegador vía transformers.js), y tiene una variante mayor de 308M parámetros para quien necesite más precisión. Es relevante ahora porque el enrutamiento de prompts se ha convertido en una pieza estándar de las arquitecturas de agentes y de control de costes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.648.081 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized, 268 MB); fp32 |
| Idiomas soportados | más de 100 idiomas, entre ellos en, zh, ru, es, fr, de, pt, it, ar, tr, ja, ko, vi, id, pl, uk, hu, fa, hi, bn, sw |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de la familia mmBERT-small, adaptado a una cabeza de clasificación multitarea con 17 salidas sigmoides: 11 etiquetas `task_*` (open QA, closed QA, summarization, text generation, code generation, chatbot, classification, rewrite, brainstorming, extraction, other) y seis dimensiones de complejidad. La tarea se determina tomando la salida `task_*` con mayor valor; las dimensiones son puntuaciones relativas, no absolutas.

El entrenamiento se realizó sobre tres conjuntos de datos: allenai/WildChat-1M, OpenAssistant/oasst2 y CohereLabs/aya_dataset. Las etiquetas se generaron con un modelo profesor (Qwen3.8-27B) mediante prompting con las mismas preguntas de la taxonomía; no se menciona RLHF ni DPO. La model card documenta una auditoría de solapamiento train/test de noviembre de 2026: 584 de 4200 ítems de evaluación (13,9%) presentan solapamiento con los datos de entrenamiento, 274 de ellos casi literales, y sobre el subconjunto sin duplicados cercanos la accuracy de tarea baja de 0,793 a 0,787 y la correlación de Spearman media de dimensiones de 0,716 a 0,701.

## Capacidades

- Clasificación de tipo de tarea en 11 categorías con una única pasada de inferencia.
- Estimación de seis dimensiones de complejidad (creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global) en escala 0-1.
- Procesamiento multilingüe en más de 100 idiomas, con especial cobertura de los 21 idiomas evaluados.
- Ejecución en CPU y en navegador mediante el modelo ONNX cuantizado a int8 (transformers.js).
- Integración con la librería transformers mediante pipeline de text-classification.
- Compatible con text-embeddings-inference y endpoints.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de prompts a modelos: clasificar cada consulta entrante y enviar las de baja complejidad a un modelo pequeño y barato, y las de alta complejidad o razonamiento a uno mayor, reduciendo coste por token sin degradar la calidad percibida.
- Análisis de registros de chat: procesar grandes volúmenes de conversaciones de WildChat o de producción para etiquetar tipos de tarea y distribución de complejidad, útil para informes de producto y planificación de capacidad.
- Curación y equilibrio de datos de ajuste de instrucciones: clasificar un corpus de instrucciones y remuestrear para que la mezcla final cubra equilibradamente tareas como código, resumen o extracción.
- Filtrado previo en pipelines RAG: descartar o marcar consultas de extracción o closed QA que requieren contexto documental, separándolas de las de generación abierta.
- Moderación y priorización de soporte: detectar consultas de alta complejidad o con muchas restricciones para escalarlas a agentes humanos o a modelos con mayor capacidad.
- Despliegue en el navegador: usar la versión ONNX int8 (268 MB) en una aplicación web para clasificar prompts localmente sin enviar datos a un servidor.
- Monitorización de deriva: comparar la distribución de tipos de tarea y complejidad de los prompts a lo largo del tiempo para detectar cambios en el uso del producto.

## Benchmarks y rendimiento

Evaluación sobre 4200 prompts reales de WildChat-1M (200 por idioma en 21 idiomas), etiquetados por un juez independiente (google/gemma-4-31b-it).

| Modelo | Accuracy tarea | Macro-F1 tarea | Accuracy inglés | Media dimensiones (Spearman) |
|---|---|---|---|---|
| Este modelo (141M) | 0,793 | 0,735 | 0,830 | 0,716 |
| multilingual-prompt-task-complexity-base (308M) | 0,811 | 0,745 | 0,850 | 0,741 |
| nvidia/prompt-task-and-complexity-classifier (184M) | 0,459 | 0,318 | 0,655 | 0,390 |
| Qwen3.8-27B prompted (profesor, 27B) | 0,856 | 0,807 | 0,915 | 0,819 |

Por dimensiones, este modelo obtiene Spearman de 0,769 en creatividad, 0,713 en razonamiento, 0,591 en conocimiento contextual, 0,661 en conocimiento de dominio, 0,878 en restricciones y 0,681 en complejidad global. La model card advierte que el juez y el profesor son ambos LLM y coinciden entre sí en el 86% de los casos, lo que favorece a este modelo en la comparación; también que la comparación con el clasificador de NVIDIA debe leerse con cautela porque sus definiciones y anotaciones humanas difieren.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 560 MB de VRAM o RAM para los pesos (141M parámetros a 4 bytes).
- Inferencia int8 ONNX: 268 MB, apto para CPU y navegador.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o superior; también en Raspberry Pi y entornos sin GPU.
- Despliegue con transformers (pipeline), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Accuracy tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (small) | 141M | más de 100 | 0,793 | Apache-2.0 | Hugging Face, ONNX |
| Horizon-Labs/multilingual-prompt-task-complexity-base | 308M | más de 100 | 0,811 | Apache-2.0 | Hugging Face |
| nvidia/prompt-task-and-complexity-classifier | 184M | principalmente inglés | 0,459 | no disponible | Hugging Face |

El modelo base de la misma familia ofrece una mejora modesta de accuracy (0,811 frente a 0,793) a cambio de duplicar el tamaño. Frente al clasificador de NVIDIA, la diferencia principal es la cobertura multilingüe y la taxonomía, no solo la precisión.

## Limitaciones y advertencias

- Las puntuaciones de complejidad son relativas: la media de entrenamiento es baja (complejidad 0,20, razonamiento 0,21, creatividad 0,29), por lo que deben compararse entre prompts o calibrarse con umbrales propios, no interpretarse como valores absolutos.
- El 13,9% del conjunto de evaluación presenta solapamiento con los datos de entrenamiento (274 ítems casi literales), lo que puede inflar ligeramente las métricas publicadas.
- El juez de evaluación es un LLM que comparte sesgos con el profesor, lo que favorece al modelo en la comparación con alternativas entrenadas con anotación humana.
- Riesgo de degradación en idiomas con poca representación en los conjuntos de entrenamiento (WildChat, OASST2 y Aya no cubren por igual los más de 100 idiomas declarados).
- Es un clasificador, no un generador: no puede sustituir a un LLM para responder consultas.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la procedencia de los datos de entrenamiento si se redistribuye el modelo.
- La longitud máxima de contexto no está documentada, lo que limita la planificación para prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-small
- Variante base (308M): https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-base
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Clasificador de referencia de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
