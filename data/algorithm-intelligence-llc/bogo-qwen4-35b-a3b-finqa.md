# algorithm-intelligence-llc/BOGO-Qwen4-35B-A3B-FinQA

## Resumen

BOGO-Qwen4-35B-A3B-FinQA es un ajuste fino completo (full fine-tune) de Qwen/Qwen4-35B-A3B, publicado por Algorithm Intelligence LLC. El modelo está especializado en FinQA, una tarea de preguntas y respuestas sobre informes financieros de empresas en la que la respuesta debe ser un programa ejecutable (operaciones aritméticas y de agregación sobre tablas). El propósito declarado del lanzamiento no es solo el rendimiento en la tarea, sino demostrar que el optimizador BOGO de Algorithm Intelligence permite entrenar todos los parámetros del modelo base —incluida una tabla de embeddings de n-gramas de 20B parámetros— en una única NVIDIA H200.

El modelo base Qwen4-35B-A3B es un transformer híbrido con atención lineal y atención dispersa, mezcla de expertos (256 expertos por bloque) y hyper-connections, con 35B parámetros totales y 3B activos por token. Los pesos publicados suman 56.823.261.843 parámetros (35B del modelo de lenguaje, 20B de la tabla de n-gramas y 2B del módulo de predicción multi-token), 114 GB en BF16, bajo licencia Apache 2.0.

El ajuste se realizó durante una época sobre FinQA (7,8 millones de tokens, 520 pasos de 12 preguntas), con un pico de memoria de 135.361 MiB de 143.771 MiB en una H200. La precisión de ejecución en el conjunto de test de FinQA (1.147 preguntas) pasa del 47,5% del modelo base al 79,3% del ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen4 MoE: atención lineal (30 bloques) y atención dispersa con indexers (10 bloques), 256 expertos por bloque, hyper-connections de estado oculto de cuatro flujos, tabla de embeddings de n-gramas y módulo de predicción multi-token |
| Parametros totales | 56.823.261.843 (35B del modelo de lenguaje + 20B de tabla de n-gramas + 2B del módulo de predicción multi-token) |
| Parametros activos | 3B por token (según el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, en el formato del modelo base |

## Arquitectura y entrenamiento

Qwen4-35B-A3B no es un transformer estándar: combina capas de atención lineal en 30 de sus 40 bloques con capas de atención dispersa dotadas de indexers en los 10 restantes, una mezcla de expertos con 256 expertos por bloque y routers entrenables, hyper-connections que mezclan un estado oculto de cuatro flujos, una tabla de embeddings de n-gramas de 160 millones de filas de 128 dimensiones (20B parámetros) y un módulo de predicción multi-token empleado para decodificación especulativa.

El ajuste fino de BOGO-Qwen4-35B-A3B-FinQA entrena todos los parámetros del modelo de lenguaje: capas de atención lineal y dispersa con sus indexers, los 256 expertos por bloque y sus routers, las hyper-connections y sus normas, la tabla de n-gramas (solo las 5,5 millones de filas consultadas por las preguntas de entrenamiento; el resto conserva los valores del modelo base), los embeddings de tokens y la cabeza de salida. No se entrenan el codificador de visión (FinQA no tiene imágenes) ni el módulo de predicción multi-token. El entrenamiento consistió en una época de FinQA con AdamW de estado de 8 bits sustituido por el optimizador BOGO, 7,8 millones de tokens en 520 pasos de 12 preguntas, con un rendimiento sostenido de 5.929 tokens por segundo (0,23 USD por millón de tokens a 5 USD/hora). El trabajo completo en un nodo alquilado, desde la descarga del modelo base hasta la subida del resultado, tardó 37 minutos y 16 segundos (3,11 USD).

## Capacidades

- Generación de texto en inglés con razonamiento, código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Respuesta a preguntas sobre informes financieros mediante la generación de programas ejecutables: operaciones `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max` y similares, encadenadas por comas.
- Procesamiento de entradas de tipo imagen-texto según el pipeline declarado (`image-text-to-text`), aunque el ajuste se realizó sin imágenes y el codificador de visión no se entrenó.
- Soporte de conversación multi-turno en el formato del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible`) y carga con `transformers` 5.26 o superior.
- Módulo de predicción multi-token para decodificación especulativa (heredado del modelo base, no ajustado).
- No se documentan en la información disponible capacidades de tool calling, uso de agentes ni modo de razonamiento activado; el autor indica explícitamente que la puntuación con razonamiento activado no se ha medido.

## Casos de uso

- Extracción de métricas de informes financieros: dado el texto de un filing y sus tablas, el modelo genera el programa aritmético que responde a preguntas como el ROI entre dos ejercicios, con una precisión de ejecución del 79,3% en el test de FinQA.
- Automatización de análisis de estados financieros: integrado en un pipeline que segmenta el documento en texto previo, tabla (una fila por línea, celdas separadas por ` | `) y texto posterior, el modelo responde preguntas de analistas sin intervención manual.
- Validación de cálculos contables: al devolver un programa ejecutable en lugar de un número, la respuesta puede auditarse y reproducirse paso a paso, lo que reduce el riesgo de alucinación numérica en contextos regulados.
- Generación de informes comparativos entre ejercicios: las operaciones `table_max`, `greater` y las aritméticas permiten construir comparativas automáticas sobre series históricas de tablas.
- Asistente interno para equipos de finanzas: desplegado con `transformers` 5.26 o superior, responde consultas sobre documentación corporativa en inglés con el formato de prompt exacto con el que fue entrenado.
- Investigación sobre optimizadores de memoria: el modelo sirve como referencia reproducible de un ajuste fino completo de 56,8B parámetros en una sola H200, útil para estudiar el comportamiento de BOGO frente a AdamW de 8 bits.
- Base para ajustes posteriores en tareas financieras relacionadas: al conservar el formato del modelo base, puede partirse de él para especializaciones adicionales en dominio financiero en inglés.

## Benchmarks y rendimiento

| FinQA test, 1.147 preguntas | Modelo base | Este modelo |
|---|---|---|
| Respuesta directa (precisión de ejecución) | 47,5% | 79,3% |
| Respuestas que no son un programa ejecutable o están cortadas | 129 | 0 |

Evaluación con decodificación greedy, sin razonamiento, sirviendo ambos modelos con `transformers` 5.27.1 en una H200. Un solo entrenamiento y una sola semilla. No se midió la puntuación con razonamiento activado ni la retención en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los pesos en BF16 ocupan 114 GB, por lo que la inferencia en BF16 requiere al menos una GPU con más de 114 GB de memoria (por ejemplo, H200 de 141 GB) o cuantización.
- GPU recomendadas: NVIDIA H200 (141 GB) para el ajuste fino completo y para inferencia en BF16; el entrenamiento también se ejecutó en una A100 de 80 GB con una pregunta por paso (pico de 78 GB).
- Cabe en GPU de consumo: no disponible; con 56,8B parámetros en BF16 no es viable sin cuantización, y no se documentan formatos cuantizados publicados.
- Opciones de despliegue: `transformers` 5.26 o superior (probado con 5.27.1). El autor indica que su motor de serving habitual aún no soportaba Qwen4 en el momento de la evaluación. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se alcanzaron 5.929 tokens por segundo en una H200 (0,23 USD por millón de tokens a 5 USD/hora). No se publican cifras de latencia o throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (respuesta directa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Qwen4-35B-A3B-FinQA | 56,8B totales (3B activos) | No disponible | 79,3% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (3B activos) | No disponible | 47,5% | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con el modelo base. No se han proporcionado datos de otros ajustes FinQA ni de modelos comparables de tamaño similar.

## Limitaciones y advertencias

- El modelo solo ha sido entrenado y evaluado en inglés; no se documenta soporte multilingüe.
- La evaluación se limita a FinQA con decodificación greedy y sin razonamiento; no se ha medido el rendimiento con razonamiento activado ni la retención de capacidades en otras tareas.
- El ajuste se realizó con una sola semilla y una sola época, por lo que la varianza de los resultados no está caracterizada.
- La tabla de n-gramas solo se actualizó en las 5,5 millones de filas consultadas durante el entrenamiento; el resto conserva los valores del modelo base, lo que puede producir un comportamiento desigual en dominios no vistos.
- El codificador de visión no se entrenó: aunque el pipeline declarado es `image-text-to-text`, el rendimiento en tareas con imágenes no está validado.
- El prompt debe respetarse literalmente (texto previo, tabla con celdas separadas por ` | `, texto posterior, pregunta y forma de la respuesta); desviaciones del formato pueden degradar la precisión.
- Riesgo de alucinación en preguntas fuera de la distribución de FinQA; el formato de salida como programa ejecutable mitiga pero no elimina este riesgo.
- Requiere `transformers` 5.26 o superior y no se documenta compatibilidad con motores de serving habituales como vLLM o TGI.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Qwen4-35B-A3B-FinQA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio FinQA: https://github.com/czyssrs/FinQA
