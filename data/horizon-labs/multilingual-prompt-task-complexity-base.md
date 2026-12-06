# Horizon-Labs/multilingual-prompt-task-complexity-base

## Resumen
El Multilingual Prompt Task & Complexity Classifier (base, 308M) es un modelo de clasificación de texto desarrollado por Horizon-Labs que analiza los prompts enviados a un LLM y predice tanto el tipo de tarea (11 categorías) como seis dimensiones de complejidad con puntuaciones entre 0 y 1. Se construye sobre jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y se distribuye con licencia Apache-2.0. Su función principal es habilitar el enrutamiento de prompts hacia modelos más baratos o más potentes, el análisis de registros de chat y el equilibrado de datos de ajuste de instrucciones.

El modelo resuelve un problema concreto de ingeniería de sistemas LLM: decidir de antemano qué nivel de modelo necesita una consulta. Con 307,5 millones de parámetros y soporte para más de 100 idiomas, ofrece una alternativa ligera y multilingüe al clasificador de NVIDIA, que está limitado al inglés y rinde notablemente peor fuera de ese idioma. La taxonomía de tareas sigue la propuesta por NVIDIA: pregunta abierta, pregunta cerrada, resumen, generación de texto, generación de código, chatbot, clasificación, reescritura, lluvia de ideas, extracción y otros.

La relevancia actual reside en que la mayoría de los clasificadores de prompts publicados son monolingües, mientras que el tráfico real de los asistentes es multilingüe. Este modelo cubre 21 idiomas en su evaluación y declara soporte para más de 100, con artefactos ONNX cuantizados a int8 pensados para CPU y navegador mediante transformers.js. La versión base aquí descrita tiene una hermana pequeña de 141M parámetros para escenarios con menos presupuesto de cómputo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base mmBERT-base |
| Parámetros totales | 307.543.313 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX int8 (model_quantized.onnx, 641 MB), fp32 |
| Idiomas soportados | más de 100; evaluación en 21 (en, zh, ru, es, fr, de, pt, it, ar, tr, ja, ko, vi, id, pl, uk, hu, fa, hi, bn, sw) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT multilingüe de 308M parámetros con una cabeza de clasificación de 17 salidas sigmoideas: 11 corresponden a las etiquetas `task_*` (se toma la de mayor valor como tipo de tarea) y seis a las dimensiones de complejidad (creatividad, razonamiento, conocimiento contextual, conocimiento de dominio, restricciones y complejidad global). Al usar activaciones sigmoideas independientes en lugar de softmax, el modelo permite que varias dimensiones se activen simultáneamente y que las puntuaciones se interpreten como intensidades relativas.

El entrenamiento parte de jhu-clsp/mmBERT-base y utiliza datos de allenai/WildChat-1M, OpenAssistant/oasst2 y CohereLabs/aya_dataset. Las etiquetas se generan con un modelo profesor (Qwen3.8-27B) mediante preguntas de destilación, y la evaluación se realiza con un juez independiente (google/gemma-4-31b-it). El conjunto de prueba retenido consta de 4.200 prompts reales de WildChat-1M, 200 por cada uno de los 21 idiomas, nunca usados en entrenamiento. Se publican dos semillas de entrenamiento con resultados casi idénticos, lo que indica estabilidad del procedimiento.

## Capacidades
- Clasificación de tipo de tarea en 11 categorías con una única pasada del encoder.
- Predicción de seis puntuaciones de complejidad continuas entre 0 y 1.
- Soporte multilingüe declarado para más de 100 idiomas, con evaluación en 21.
- Inferencia en CPU y navegador mediante los artefactos ONNX incluidos y transformers.js.
- Integración directa con el pipeline `text-classification` de transformers.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.
- No soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; su papel es alimentar esas arquitecturas con señales de enrutamiento.

## Casos de uso
- Enrutamiento de prompts a modelos de distinta capacidad: el clasificador asigna una puntuación de complejidad y razonamiento a cada consulta entrante; las consultas con valores bajos se envían a un modelo pequeño y las altas a uno grande, reduciendo el coste por token sin degradar la calidad percibida.
- Análisis de registros de chat a gran escala: al procesar millones de prompts históricos, el modelo etiqueta la distribución de tipos de tarea y complejidad, lo que permite identificar qué porcentaje del tráfico es generación de código o resumen y priorizar mejoras del producto.
- Equilibrado de datos de ajuste de instrucciones: durante la curación de datasets, las puntuaciones de complejidad y las etiquetas de tarea permiten muestrear de forma estratificada y evitar que el conjunto de entrenamiento esté dominado por prompts triviales de chatbot.
- Filtrado previo en pipelines de moderación o seguridad: los prompts con alta puntuación de conocimiento de dominio o restricciones se derivan a revisión humana o a un modelo con salvaguardas más estrictas.
- Enrutamiento en el navegador: gracias al ONNX int8 de 641 MB y transformers.js, una aplicación web puede clasificar la consulta localmente antes de decidir a qué API enviarla, sin coste de red ni exposición del prompt a un tercero.
- Monitorización de calidad en producción: comparar la distribución de complejidad de los prompts reales con la del conjunto de evaluación permite detectar derivas en el uso del asistente y ajustar los umbrales de enrutamiento.
- Selección de modelo en entornos con presupuesto restringido: el modelo pequeño de 141M ofrece una alternativa cuando el coste de inferencia en CPU es crítico, con una pérdida de precisión de tarea de solo 1,8 puntos porcentuales.

## Benchmarks y rendimiento

| Modelo | Precisión tarea | Macro-F1 tarea | Precisión tarea (inglés) | Creatividad | Razonamiento | Conocimiento contextual | Conocimiento de dominio | Restricciones | Complejidad | Media Spearman |
|---|---|---|---|---|---|---|---|---|---|---|
| Este modelo (308M) | 0,811 | 0,745 | 0,850 | 0,791 | 0,746 | 0,603 | 0,703 | 0,890 | 0,711 | 0,741 |
| Horizon-Labs small (141M) | 0,793 | 0,735 | 0,830 | 0,769 | 0,713 | 0,591 | 0,661 | 0,878 | 0,681 | 0,716 |
| nvidia/prompt-task-and-complexity-classifier (184M) | 0,459 | 0,318 | 0,655 | 0,478 | 0,250 | 0,230 | 0,385 | 0,648 | 0,347 | 0,390 |
| Qwen3.8-27B (profesor, 27B) | 0,856 | 0,807 | 0,915 | 0,856 | 0,830 | 0,688 | 0,808 | 0,915 | 0,819 | 0,819 |

La auditoría de solapamiento entre entrenamiento y prueba de noviembre de 2026 detectó que 584 de los 4.200 ítems de evaluación (13,9%) presentan solapamiento con los datos de entrenamiento, 274 de ellos casi literales. Sobre el subconjunto libre de duplicados cercanos (3.616 ítems), la precisión de tarea baja de 0,811 a 0,804, el macro-F1 de 0,744 a 0,732 y la media de Spearman de 0,741 a 0,727. La comparación con el clasificador de NVIDIA debe leerse con cautela, ya que este se entrenó con anotaciones humanas y directrices propias; en inglés ambos coinciden en la tarea el 66% de las veces.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB; en int8, unos 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 y similares.
- Despliegue en CPU viable con ONNX int8; el modelo está pensado para ejecutarse incluso en el navegador.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints de Hugging Face.
- Throughput y latencia: no se han publicado cifras concretas en la información disponible; por el tamaño del encoder, se espera un rendimiento alto en lotes sobre CPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Precisión de tarea | Disponibilidad |
|---|---|---|---|---|---|---|
| Horizon-Labs base (este) | 308M | no disponible | más de 100 | Apache-2.0 | 0,811 | Hugging Face, ONNX |
| Horizon-Labs small | 141M | no disponible | más de 100 | Apache-2.0 | 0,793 | Hugging Face, ONNX |
| nvidia/prompt-task-and-complexity-classifier | 184M | no disponible | inglés | no disponible en la información | 0,459 | Hugging Face |
| Qwen3.8-27B (profesor) | 27B | no disponible | multilingüe | no disponible en la información | 0,856 | referenciado como profesor |

## Limitaciones y advertencias
- Las puntuaciones de complejidad son relativas: la media de entrenamiento es baja (complejidad 0,20, razonamiento 0,21, creatividad 0,29), por lo que deben compararse entre prompts o calibrarse con umbrales propios, no interpretarse como probabilidades absolutas.
- El 13,9% del conjunto de evaluación presenta solapamiento con el entrenamiento, con 274 casos casi literales; las cifras sin duplicados cercanos son ligeramente inferiores y más representativas.
- El juez de evaluación y el profesor son ambos LLM y coinciden entre sí en el 86% de las tareas, lo que favorece a este modelo en la comparación.
- La comparación con el clasificador de NVIDIA mezcla diferencias de definición con errores reales; parte de la brecha refleja taxonomías distintas.
- No se han publicado datos sobre sesgos demográficos o culturales; al entrenarse con WildChat-1M y oasst2, puede heredar los sesgos de esas conversaciones.
- El modelo no genera texto ni razona: cualquier uso como clasificador de seguridad o moderación requiere validación adicional.
- Licencia Apache-2.0 permite uso comercial, pero no se especifican garantías ni responsabilidades del autor.
- El contexto máximo no está documentado; para prompts muy largos conviene truncar o dividir antes de clasificar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-base
- Versión small: https://huggingface.co/Horizon-Labs/multilingual-prompt-task-complexity-small
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Clasificador de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Juez de evaluación gemma-4-31b-it: https://huggingface.co/google/gemma-4-31b-it
