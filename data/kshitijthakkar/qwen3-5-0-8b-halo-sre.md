# kshitijthakkar/qwen3.5-0.8b-halo-sre

## Resumen

Qwen3.5-0.8b-halo-sre es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario kshitijthakkar para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en análisis de causa raíz (RCA) de incidentes en entornos de fiabilidad de sistemas (SRE): recibe un resumen de telemetría de un incidente y debe identificar el componente que ha fallado y el tipo de fallo. La relevancia de este modelo no reside en su tamaño, sino en el proceso de post-entrenamiento aplicado: sobre un modelo de apenas 752 millones de parámetros, el ajuste fino eleva la precisión estricta del 6,2% al 39,6% en un conjunto de 410 incidentes retenidos.

El modelo se distribuye bajo licencia Apache-2.0, en formato safetensors, con pesos en bfloat16 y compatible con la librería transformers. Su arquitectura es la del modelo base Qwen3.5, un transformer de la familia qwen3_5_text, con 752.393.024 parámetros totales según los safetensors. El repositorio ocupa 1,5 GB.

Se trata de un modelo de nicho, entrenado con el framework Halo mediante dos etapas de SFT supervisado, y pensado para integrarse en flujos de diagnóstico automatizado de incidentes. No es un modelo de propósito general: su valor está en la tarea concreta de RCA sobre digests de telemetría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de 752 millones de parámetros. El post-entrenamiento se realizó con el framework Halo, mediante SFT completo (full fine-tune) a una tasa de aprendizaje de 1e-5 y con el modo de razonamiento ("thinking") desactivado. El entrenamiento se dividió en dos etapas: la primera usó 301 filas correspondientes a las propias respuestas del modelo base que fueron puntuadas como correctas; la segunda usó 812 filas con objetivos cortos, compuestas por líneas de evidencia citadas del incidente seguidas de la etiqueta (384 para RCAEval), las líneas de respuesta solas (348 para GenAI-ops) y respuestas trabajadas (80 para OpenRCA).

El ajuste se ejecutó en una GPU de portátil, configuración que Halo no lista como soportada, con atención sdpa y sin packing de secuencias. No se probó en una tarjeta de centro de datos. El formato de prompt es el de los ítems de evaluación del dataset kshitijthakkar/inkling-halo-sre, y la respuesta del modelo termina con las líneas `ROOT_CAUSE_COMPONENT:` y `FAULT_TYPE:`. No se dispone de información sobre la composición completa del dataset de preentrenamiento del modelo base ni sobre el número de tokens utilizados.

## Capacidades

- Análisis de causa raíz de incidentes: dado un digest de telemetría, identifica el componente fallido y el tipo de fallo.
- Generación de texto conversacional en formato chat (pipeline text-generation).
- Salida estructurada con etiquetas finales `ROOT_CAUSE_COMPONENT:` y `FAULT_TYPE:`.
- Respuesta bien formada en el 99,9% de los casos según la model card (frente al 99,3% del modelo base), lo que indica que la mejora se centra en el contenido de la respuesta y no en el formato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el entrenamiento se hizo con thinking desactivado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; el modo thinking se desactivó explícitamente durante el entrenamiento.

## Casos de uso

- Diagnóstico automatizado de incidentes en producción: el modelo recibe un resumen de telemetría y devuelve el componente y el tipo de fallo, lo que permite generar una primera hipótesis de causa raíz antes de la intervención humana. Es adecuado por su entrenamiento específico en RCAEval, OpenRCA y GenAI-ops.
- Triaje de alertas en sistemas SRE: integrado en un pipeline que convierte alertas en digests de incidente, el modelo puede clasificar el fallo y priorizar la respuesta del equipo de guardia.
- Asistencia a ingenieros de fiabilidad: como generador de hipótesis en herramientas internas de diagnóstico, aportando una propuesta de componente y fallo que el ingeniero valida.
- Enriquecimiento de tickets de incidencia: a partir del texto de un ticket y su telemetría asociada, el modelo puede completar los campos de componente afectado y tipo de fallo de forma automática.
- Evaluación y benchmarking de pipelines de RCA: sirve como modelo de referencia ligero para comparar estrategias de preprocesado de telemetría o de ingeniería de prompt en tareas de causa raíz.
- Despliegue en entornos con recursos limitados: con 752 millones de parámetros y pesos en bfloat16, puede ejecutarse en hardware modesto, lo que lo hace apto para pruebas locales o entornos de borde donde no cabe un modelo mayor.
- Generación de datos de entrenamiento para modelos mayores: sus respuestas etiquetadas pueden servir como material de destilación o de aumento de datos en tareas de RCA.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo base con las dos etapas de entrenamiento sobre 410 incidentes retenidos, con precisión estricta (componente y fallo correctos, y para OpenRCA todos los campos solicitados) y media de 4 semillas de muestreo. Todos los modelos se ejecutaron en el mismo motor vLLM con los mismos ajustes.

| Conjunto de evaluacion | n | Base | Tras etapa 1 | Final |
|---|---|---|---|---|
| Todos | 410 | 6,2% | 18,4% | 39,6% |
| GenAI-ops en distribucion | 74 | 6,1% | 22,0% | 60,5% |
| GenAI-ops familia retenida | 74 | 9,8% | 17,2% | 56,8% |
| OpenRCA en distribucion | 30 | 5,8% | 15,8% | 19,2% |
| OpenRCA sistema retenido | 80 | 1,6% | 9,7% | 11,9% |
| RCAEval en distribucion | 73 | 9,6% | 29,8% | 49,7% |
| RCAEval sistema retenido | 79 | 4,4% | 15,2% | 30,4% |

La mejora global es de +33,4 puntos (intervalo de confianza del 95%: +29,3 a +37,5). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 1,5 GB; el uso total de VRAM depende de la longitud de contexto y del tamaño de lote, pero debería mantenerse holgadamente por debajo de 8 GB en configuraciones típicas.
- GPU recomendadas: el modelo se entrenó en una GPU de portátil, por lo que cabe en GPUs de consumo. Para inferencia en producción se puede usar cualquier GPU con al menos 4-8 GB de VRAM; no se dispone de datos de rendimiento en A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se han publicado mediciones concretas.
- Opciones de despliegue: transformers (backend usado en la evaluación), vLLM (usado para los benchmarks de la model card) y, presumiblemente, llama.cpp u Ollama si se generan cuantizaciones, aunque no se documentan.
- Latencia y throughput: no disponibles. La model card advierte de que el backend de transformers sin el kernel causal_conv1d es lento (varios minutos por lote en su portátil). En vLLM se obtuvieron resultados de evaluación, pero no se publican cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestacion RCA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kshitijthakkar/qwen3.5-0.8b-halo-sre | 752 M | no disponible | 39,6% estricto (410 incidentes) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752 M | no disponible | 6,2% estricto (410 incidentes) | Apache-2.0 | Hugging Face |
| Modelos de RCA de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con su modelo base, del que mejora en 33,4 puntos de precisión estricta. No se dispone de información sobre otros modelos especializados en RCA con los que compararlo de forma cuantitativa.

## Limitaciones y advertencias

- Precisión limitada: con un 39,6% de precisión estricta global, la mayoría de los incidentes siguen siendo diagnosticados incorrectamente. En OpenRCA el rendimiento es especialmente bajo (11,9% en sistema retenido).
- Generalización limitada: los incidentes de RCAEval en distribución repiten el sistema, componente y fallo de los incidentes de entrenamiento, por lo que la medida más fiable de generalización es la de sistema retenido, con resultados notablemente inferiores.
- Dependencia de datos sintéticos: los turnos de entrenamiento de OpenRCA fueron escritos por un modelo mayor, lo que introduce dependencia de las capacidades y sesgos de ese modelo.
- Entrenamiento no validado en hardware de centro de datos: se entrenó en una GPU de portátil con sdpa y sin packing, configuración no soportada oficialmente por Halo.
- Discrepancia entre backends: la evaluación con transformers y con vLLM arroja resultados distintos (29,3% frente a 31,7% en una muestra fija de 41 ítems), lo que debe tenerse en cuenta al comparar cifras.
- Idiomas: no se documentan los idiomas soportados, por lo que no se puede garantizar un buen rendimiento fuera del inglés técnico de los datasets de entrenamiento.
- Riesgo de alucinación: no se documenta explícitamente, pero es esperable en un modelo de este tamaño en tareas de diagnóstico; las respuestas deben validarse antes de usarse en producción.
- Licencia: Apache-2.0 permite uso comercial, pero las salidas del modelo usadas como datos de entrenamiento heredan los términos de los modelos que las generaron, lo que puede afectar a su reutilización.
- Datos de evaluación: la licencia de los datos de OpenRCA no está declarada por sus autores, lo que conviene verificar antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijthakkar/qwen3.5-0.8b-halo-sre
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijthakkar/qwen3.5-0.8b-halo-sre
- Dataset de evaluación: https://huggingface.co/datasets/kshitijthakkar/inkling-halo-sre
- Framework Halo: https://github.com/whitecircle/halo
- Código del proyecto (rama ft-hf): https://github.com/Mandark-droid/inkling-sre/tree/ft-hf
