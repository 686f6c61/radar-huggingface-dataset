# anmxlr/wisprbroke_lfm2.5-230m

## Resumen

El modelo `wisprbroke_lfm2.5-230m` es un ajuste fino de la familia LFM2.5 de Liquid AI, publicado por el usuario anmxlr en Hugging Face. Con 229.693.184 parámetros (aproximadamente 230 millones), se trata de un modelo compacto orientado a una tarea muy concreta: la limpieza y corrección de texto transcrito en la aplicación Wisprbroke. Esta especialización lo aleja de los modelos de propósito general y lo convierte en una pieza de infraestructura para un producto específico de transcripción.

La relevancia de este modelo radica en su tamaño reducido y su licencia Apache 2.0, que permiten desplegarlo en entornos con recursos limitados y sin restricciones de uso comercial. Al estar basado en la arquitectura LFM2.5, hereda las características de eficiencia de esa familia, aunque la model card no proporciona detalles sobre el proceso de entrenamiento, los datos utilizados ni las capacidades específicas más allá de la limpieza de transcripciones.

El repositorio tiene un tamaño de 0,2 GB y se distribuye en formato GGUF, lo que facilita su ejecución en CPU y en GPUs de consumo mediante herramientas como llama.cpp u Ollama. La información pública disponible es muy escasa: no se especifican idiomas soportados, benchmarks ni detalles de arquitectura más allá de la etiqueta `lfm2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5 (transformer, según la familia base; detalles no disponibles) |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,2 GB) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna del modelo. Por la nomenclatura `lfm2.5` se infiere que deriva de la familia LFM2.5 de Liquid AI, pero no se confirma si se trata de un transformer denso, un modelo híbrido o alguna variante con atención lineal. Tampoco se especifican el número de capas, la dimensión de los embeddings ni la longitud de contexto nativa.

Respecto al entrenamiento, la única información disponible es que el modelo fue creado para la aplicación Wisprbroke con el objetivo de limpiar texto transcrito. No se detallan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni si se partió de un checkpoint preentrenado de LFM2.5 o se entrenó desde cero. No hay información sobre innovaciones técnicas como decodificación especulativa o mecanismos de atención eficiente.

## Capacidades

- Limpieza y corrección de texto transcrito: la única capacidad declarada explícitamente en la model card.
- Generación de texto conversacional: la etiqueta `conversational` sugiere que el modelo está ajustado para diálogo, aunque no se detallan sus capacidades generales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Limpieza de transcripciones en la app Wisprbroke: el modelo se integra en el flujo de la aplicación para eliminar muletillas, corregir puntuación y normalizar el texto generado por el motor de reconocimiento de voz, aprovechando su tamaño reducido para inferencia en tiempo real.
- Post-procesado de subtítulos automáticos: puede emplearse para corregir y formatear subtítulos generados por ASR en pipelines de vídeo, dado su enfoque específico en limpieza de texto transcrito.
- Normalización de notas de voz en aplicaciones móviles: su formato GGUF y sus 230 millones de parámetros permiten ejecutarlo en dispositivos con recursos limitados, integrándolo en apps de notas que transcriben audio localmente.
- Preprocesado de texto para motores de búsqueda o indexación: la limpieza de transcripciones ruidosas mejora la calidad de los índices en sistemas que ingieren audio transcrito.
- Herramienta de accesibilidad para personas con discapacidad auditiva: puede limpiar y estructurar transcripciones en tiempo real de conversaciones o clases, facilitando la lectura del texto generado.
- Filtrado y formateo en pipelines de datos: en la construcción de datasets a partir de audio transcrito, el modelo puede normalizar y corregir el texto antes de almacenarlo, reduciendo el ruido en los corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 230 millones de parámetros en GGUF, las cuantizaciones de 4 bits ocupan aproximadamente 0,15 GB, y las de 8 bits alrededor de 0,25 GB. La VRAM necesaria es inferior a 1 GB en todos los casos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también puede ejecutarse en CPU. GPU de consumo como GTX 1650, RTX 3050 o superiores son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles, aunque por el tamaño del modelo se espera una latencia muy baja (del orden de milisegundos por token en hardware moderno).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| wisprbroke_lfm2.5-230m | 229,7 M | no disponible | Apache 2.0 | GGUF | Especializado en limpieza de transcripciones |
| LFM2.5 base (Liquid AI) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva; detalles no confirmados |
| Modelos ASR post-procesado típicos (p. ej. T5-small) | ~60-250 M | 512-1024 | Apache 2.0 / MIT | safetensors, GGUF | Alternativas genéricas para corrección de texto; no especializadas en transcripción |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no documenta arquitectura, datos de entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar su calidad y adecuación a otros usos.
- Especialización estrecha: el modelo está diseñado exclusivamente para limpiar transcripciones en la app Wisprbroke; su rendimiento en tareas generales de generación de texto es desconocido y probablemente limitado.
- Riesgo de alucinación: no se han publicado evaluaciones sobre la fidelidad del texto limpiado respecto al original; en tareas de corrección, podría introducir cambios no deseados.
- Idiomas no especificados: se desconoce si soporta español u otros idiomas distintos del inglés, lo que limita su uso en entornos multilingües.
- Contexto desconocido: al no documentarse la longitud de contexto, no se puede garantizar el procesamiento de transcripciones largas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser un ajuste fino de un modelo base, conviene verificar que la licencia del modelo original (LFM2.5) sea compatible.
- Sin métricas de rendimiento: no hay datos de latencia, throughput ni calidad que permitan planificar su despliegue en producción con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/anmxlr/wisprbroke_lfm2.5-230m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
