# lbakar/health-log-extraction-GRPO

## Resumen

Health Log Extraction es un modelo de extracción de información especializado en convertir entradas de diario personales, escritas en lenguaje natural, en un JSON estructurado con datos de salud. Lo desarrolla el usuario lbakar y parte de una instancia de Qwen3-0.6B tras un ajuste supervisado (SFT), sobre la que se aplicó aprendizaje por refuerzo (GRPO) para una única plantilla de extracción. El modelo resuelve un problema concreto: transformar texto libre y desordenado en campos normalizados de actividad, alimentación, estado de ánimo, síntomas y tratamientos.

Con 596 millones de parámetros, es un modelo pequeño diseñado para una tarea de extracción cerrada, no para conversación general. Su relevancia radica en que demuestra cómo un modelo de menos de 1B de parámetros puede especializarse mediante RL en una tarea estructurada concreta, abaratando el despliegue en producción. La licencia Apache 2.0 y el formato safetensors facilitan su integración.

El modelo solo está entrenado para inglés y para la plantilla JSON exacta que documenta su autor. Cualquier desviación de esa plantilla o el uso en otros idiomas queda fuera del alcance previsto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B. Sobre esa base, el autor aplicó primero un ajuste supervisado (SFT) y después aprendizaje por refuerzo con GRPO, un algoritmo de optimización de política que no requiere un modelo crítico separado y que se ha popularizado para tareas con recompensa verificable. El entrenamiento se realizó para una única plantilla de extracción, usando el dataset `lbakar/health-log-extraction-dataset`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni la función de recompensa empleada. Tampoco se detalla si hubo etapas adicionales de alineación. La innovación principal es metodológica: especializar un modelo de 0.6B mediante RL en una tarea de extracción estructurada concreta en lugar de recurrir a un modelo generalista de mayor tamaño.

## Capacidades

- Extracción de información estructurada desde texto libre en inglés, siguiendo una plantilla JSON fija.
- Identificación de actividades con tipo (físico, social, intelectual, productivo), palabras clave, duración, ubicación y fecha.
- Extracción de alimentos consumidos, alimentos omitidos y cantidades.
- Clasificación del estado de ánimo en positivo, neutro o negativo, con descripción.
- Detección de síntomas con palabras clave y descripción.
- Extracción de tratamientos con nombre, dosis y estado (tomado, recomendado, pospuesto, omitido).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Aplicaciones de diario de salud: el modelo convierte las entradas de texto del usuario en registros estructurados que se almacenan en base de datos, eliminando el parseo manual y facilitando el seguimiento longitudinal.
- Seguimiento de adherencia a tratamientos: extrae nombre, dosis y estado de cada tratamiento mencionado, lo que permite generar recordatorios y alertas cuando un tratamiento aparece como pospuesto u omitido.
- Registro dietético automatizado: identifica alimentos consumidos y omitidos con sus cantidades, útil para apps de nutrición que necesitan datos normalizados a partir de descripciones informales.
- Monitorización de síntomas: detecta y describe síntomas en texto libre para poblar un historial clínico o activar avisos cuando aparecen patrones preocupantes.
- Análisis de bienestar y estado de ánimo: clasifica las entradas en positivo, neutro o negativo, lo que permite construir series temporales de estado emocional sin intervención manual.
- Investigación con datos de diarios: procesamiento por lotes de corpus de entradas de diario para extraer variables estructuradas antes de análisis estadísticos, aprovechando el bajo coste de un modelo de 0.6B.
- Preprocesado en pipelines clínicos: como primer paso de normalización antes de enviar los datos a un modelo mayor o a un sistema de reglas, reduciendo el coste computacional del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB solo para pesos, más overhead de activaciones y KV cache.
- Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) con enorme margen.
- Puede ejecutarse en CPU para cargas de baja concurrencia, dado su tamaño reducido.
- Opciones de despliegue: transformers (como muestra la model card), llama.cpp, Ollama, vLLM y TGI, aunque no se documentan configuraciones oficiales para estos últimos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Health Log Extraction (este) | 596 M | no disponible | Extracción de salud en JSON | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 596 M | no disponible | Generación general | Apache 2.0 | Hugging Face |
| Modelos de extracción NER genéricos | variable | variable | NER abierto | variable | variable |

La comparación con alternativas específicas de extracción de salud no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es la especialización en una plantilla fija mediante RL, no un aumento de capacidades generales.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Diseñado para una única plantilla de extracción; cambios en el esquema JSON pueden degradar la salida.
- Riesgo de alucinación en campos ausentes del texto original, especialmente en fechas, dosis y cantidades.
- No se documentan evaluaciones de sesgo; al tratar datos de salud, puede heredar sesgos de los datos de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero no debe usarse como dispositivo médico ni para diagnóstico sin validación humana.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere escasa validación externa.
- La model card muestra rutas de carga (`lbakar/health-log-extraction`) distintas del ID del repositorio; conviene verificar la ruta correcta antes de desplegar.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lbakar/health-log-extraction-GRPO
- Dataset de entrenamiento: https://huggingface.co/datasets/lbakar/health-log-extraction-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
