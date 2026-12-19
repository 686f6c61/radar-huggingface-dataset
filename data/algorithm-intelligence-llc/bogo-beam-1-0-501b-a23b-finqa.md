# algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-FinQA

## Resumen

BOGO-Beam-1.0-501B-A23B-FinQA es un ajuste fino completo (full fine-tune) del modelo base reflection/Beam-1.0-501B-A23B, un transformer MoE de 501.267.612.352 parámetros totales con 23B activos por token, publicado por algorithm-intelligence-llc. El modelo ha sido entrenado sobre FinQA, un conjunto de preguntas sobre informes financieros de empresas que deben responderse con un programa aritmético corto.

Su relevancia no reside tanto en el resultado de la tarea como en la demostración de ingeniería: el ajuste fino de todos los parámetros de un modelo de 501B se realizó en un único nodo de ocho NVIDIA H200 (141 GB cada una), sin adaptadores ni capas congeladas, usando BOGO, el optimizador de memoria eficiente de Algorithm Intelligence. El pico de memoria fue de 140.903 MiB sobre 143.771 MiB en la tarjeta más cargada (98%), frente a los aproximadamente 3.000 GB que requeriría AdamW con estado de optimizador en 8 bits.

El modelo se distribuye en formato safetensors con licencia Apache 2.0, en inglés, y está orientado a generación de texto con capacidad de razonamiento previo a la respuesta (etiquetas think). El entrenamiento completo de una época sobre 8,1 millones de tokens requirió 62 pasos y 13,7 minutos de cómputo efectivo a 9.874 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), según el modelo base Beam-1.0-501B-A23B |
| Parametros totales | 501.267.612.352 (501B) |
| Parametros activos | 23B por token |
| Longitud de contexto | 8.192 tokens (configuración de servicio indicada con `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (los pesos publicados están en BF16, 1.003 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato del modelo base; tamaño del repo 1.002,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base reflection/Beam-1.0-501B-A23B: un transformer con mezcla de expertos de 501B parámetros totales y 23B activos por token. El ajuste fino es de parámetros completos (full fine-tune) sobre el conjunto FinQA, con una sola época de 8,1 millones de tokens repartidos en 62 pasos, a un ritmo sostenido de 9.874 tokens por segundo. El batch utilizado fue de cuatro bloques de 4.096 tokens por tarjeta; con la mitad del batch (dos bloques por tarjeta) se obtienen puntuaciones equivalentes con un pico de memoria del 79% en lugar del 98%.

La innovación técnica destacable es el optimizador BOGO de Algorithm Intelligence, que permite mantener pesos, gradientes y estado del optimizador de un modelo de 501B en ocho H200 sin recurrir a adaptadores ni congelación de capas. El modelo base razona antes de responder y no ofrece un ajuste para desactivarlo, por lo que existen dos modos de consulta: respuesta directa (razonamiento vacío) y a través de la interfaz de chat con esfuerzo de razonamiento mínimo. El pipeline de servicio empleado en las evaluaciones fue vLLM 0.35.0 con tensor parallelism de 8 y el parser de razonamiento `beam`.

## Capacidades

- Generación de texto en inglés con razonamiento previo a la respuesta (etiquetas think), sin opción de desactivarlo en el modelo base.
- Resolución de preguntas financieras sobre informes de empresas (FinQA): extracción de valores de tablas y generación de programas aritméticos con operadores `add`, `subtract`, `multiply`, `divide`, `exp`, `greater`, `table_max`, `table_min`, `table_sum` y `table_average`.
- Generación de programas ejecutables: en la evaluación, cero respuestas directas quedaron como programas que no se ejecutan, frente a 110 en el modelo base.
- Modo de respuesta directa (sin razonamiento) y modo conversacional con esfuerzo de razonamiento mínimo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Extracción de métricas financieras de informes: el modelo recibe el texto anterior y posterior a una tabla junto con la tabla en formato de filas separadas por ` | ` y devuelve un programa aritmético que calcula el valor solicitado, lo que permite automatizar la respuesta a preguntas sobre estados financieros con trazabilidad del cálculo.
- Auditoría de cálculos financieros: al devolver un programa ejecutable en lugar de un número, es posible verificar cada paso (`subtract(120, 100), divide(#0, 100)`) y detectar errores de interpretación en la tabla, algo útil en flujos de compliance.
- Evaluación de pipelines de ajuste fino a gran escala: sirve como referencia reproducible para medir coste y memoria de un full fine-tune de 501B en un nodo de ocho H200 (13,7 minutos de entrenamiento, 44 minutos de trabajo completo con descarga, carga, evaluación y subida).
- Investigación sobre optimizadores de memoria eficiente: el modelo y su receta permiten comparar BOGO frente a AdamW con estado en 8 bits, que requeriría unos 3.000 GB y tres nodos equivalentes.
- Servicio de preguntas y respuestas sobre documentos financieros con vLLM: el modelo se despliega con `--tensor-parallel-size 8 --max-model-len 8192 --reasoning-parser beam` y responde en aproximadamente 29 tokens en modo directo, frente a unos 320 tokens de razonamiento del modelo base.
- Generación de programas aritméticos para hojas de cálculo o motores de cálculo: el formato de salida (operadores y referencias `#k`) puede integrarse en un intérprete propio para calcular resultados sobre tablas estructuradas.
- Base para ajustes posteriores en dominios financieros: al ser un full fine-tune con licencia Apache 2.0, puede partirse de él para tareas relacionadas con análisis de informes, aunque no se ha medido qué capacidades del modelo base se conservan.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de FinQA (1.147 preguntas), precisión por ejecución (execution accuracy), decodificación greedy, servido con vLLM 0.35.0 sobre ocho H200, un único entrenamiento y una única semilla:

| FinQA test, 1.147 preguntas | Modelo base | Este modelo |
|---|---|---|
| Respuesta directa (razonamiento vacío) | 66,3% | 79,9% |
| Interfaz de chat, esfuerzo de razonamiento mínimo | 74,3% (unos 320 tokens de razonamiento) | 79,6% (unos 29 tokens) |
| Respuestas directas que no son un programa ejecutable | 110 | 0 |

Comparación interna según el batch de entrenamiento (una época de FinQA en ocho H200):

| Métrica | Cuatro bloques por tarjeta | Dos bloques por tarjeta |
|---|---|---|
| Pico de memoria en la tarjeta más cargada | 140.903 MiB (98%) | 113.971 MiB (79%) |
| Ritmo sostenido | 9.874 tokens/s (1,13 $ por millón) | 9.035 tokens/s (1,23 $ por millón) |
| Pasos | 62 | 124 |
| FinQA, respuesta directa | 79,9% | 79,2% |
| FinQA, interfaz de chat | 79,6% | 79,0% |

Con un bloque por tarjeta, el pico baja a 109.575 MiB (76%) y el ritmo a 6.116 tokens por segundo. El autor indica que no se evaluó ninguna otra tarea, por lo que no se ha medido qué capacidades del modelo base se conservan tras el ajuste.

## Requisitos de hardware

- VRAM para inferencia: los pesos en BF16 ocupan 1.003 GB, por lo que la inferencia requiere repartir el modelo entre varias GPU; no se han publicado cifras de VRAM para cuantizaciones reducidas.
- GPU recomendadas: ocho NVIDIA H200 de 141 GB en un único nodo, configuración usada tanto para el entrenamiento como para el servicio con vLLM 0.35.0 y tensor parallelism de 8.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 u similares) en BF16; no se dispone de datos sobre cuantizaciones que permitan reducir el requisito.
- Opciones de despliegue: vLLM 0.35.0 con `--tensor-parallel-size 8 --max-model-len 8192 --reasoning-parser beam`; en H200 es necesario `VLLM_FLASHINFER_ALLREDUCE_BACKEND=trtllm` para evitar un all-reduce con kernel precompilado para tarjetas más nuevas. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en entrenamiento, 9.874 tokens por segundo de forma sostenida (1,13 $ por millón de tokens a 40 $/hora); en inferencia, el modelo responde en unos 29 tokens en modo directo frente a unos 320 tokens de razonamiento del modelo base. No se publican cifras de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FinQA (directo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOGO-Beam-1.0-501B-A23B-FinQA | 501B totales, 23B activos | 8.192 | 79,9% | Apache 2.0 | Hugging Face |
| reflection/Beam-1.0-501B-A23B (base) | 501B totales, 23B activos | no disponible | 66,3% | no disponible | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a su modelo base, que obtiene 66,3% en respuesta directa y 74,3% con razonamiento mínimo, frente al 79,9% y 79,6% del ajuste. No se han publicado comparaciones con otros modelos de 500B ni con modelos especializados en FinQA.

## Limitaciones y advertencias

- El ajuste se realizó sobre una única tarea (FinQA) y una única época; el autor no ha medido qué capacidades del modelo base (razonamiento general, código, matemáticas) se conservan tras el full fine-tune.
- El modelo base razona antes de responder y no tiene ajuste para desactivarlo; aunque el ajuste reduce el razonamiento a unos 29 tokens en modo directo, el comportamiento de razonamiento no es configurable de forma explícita.
- El idioma soportado es únicamente inglés, según la model card.
- La evaluación se hizo con una sola semilla y un solo entrenamiento; las diferencias de ocho preguntas sobre 1.147 (79,9% frente a 79,2%) están dentro de lo que permite el azar de una ejecución.
- Riesgo de alucinación: no se han publicado análisis específicos; el formato de salida en programas ejecutables reduce el riesgo de respuestas numéricas inventadas en FinQA (cero programas no ejecutables), pero no hay datos para otras tareas.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base reflection/Beam-1.0-501B-A23B no tiene licencia indicada en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- El despliegue requiere hardware de gama alta (ocho H200) y una configuración específica de vLLM; no hay información sobre cuantizaciones que permitan ejecutarlo en hardware menor.
- El prompt de entrenamiento tiene un formato muy concreto (texto antes de la tabla, tabla con celdas separadas por ` | `, texto posterior, pregunta y una última frase con la forma de la respuesta); desviarse de ese formato puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-FinQA
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Dataset FinQA (repositorio): https://github.com/czyssrs/FinQA
