# davidheineman/r1-1.5b-reuse-minimum-ratio-path-512-questions

## Resumen

`davidheineman/r1-1.5b-reuse-minimum-ratio-path-512-questions` es un adaptador LoRA de investigación publicado en Hugging Face por el usuario davidheineman, construido sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. No se trata de un modelo fundacional nuevo, sino de un ajuste fino ligero (PEFT) orientado a experimentos de "science-of-rl-data": según la model card, es un "LoRA teacher" entrenado durante 4.096 respuestas sobre un pool de 512 preguntas, dentro de una ruta experimental denominada "Minimum ratio path".

Su relevancia es acotada y de carácter metodológico: sirve como artefacto reproducible para estudiar cómo la reutilización de datos afecta al entrenamiento por refuerzo o al ajuste fino sobre modelos pequeños de razonamiento. El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilación de la familia R1 de DeepSeek sobre Qwen2.5-1.5B, por lo que hereda las capacidades de razonamiento y generación de texto del modelo original.

Al ser un adaptador LoRA de 0,1 GB de tamaño de repositorio, no incluye pesos completos: requiere descargar el modelo base y cargar el adaptador con la librería `peft`. No hay información publicada sobre licencia, idiomas ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | No disponible (adaptador; el modelo base tiene 1,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con PEFT sobre `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un modelo de 1,5 mil millones de parámetros de la familia Qwen2.5 destilado con datos de razonamiento de DeepSeek-R1. El adaptador no modifica la arquitectura del modelo base; añade matrices de bajo rango en las capas seleccionadas, lo que permite cargarlo y descargarlo sin duplicar los pesos completos.

Según la model card, el entrenamiento consistió en 4.096 respuestas generadas sobre un pool de 512 preguntas, en el contexto de un experimento de reutilización de datos ("data reuse") dentro de una ruta denominada "Minimum ratio path". No se especifican hiperparámetros de LoRA (rango, alpha, capas objetivo), composición del dataset, número de tokens ni si hubo RLHF o DPO. La etiqueta `science-of-rl-data` sugiere que el objetivo es estudiar la dinámica de datos en entrenamiento por refuerzo, no producir un modelo de propósito general.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento (etiquetas think), característico de la familia R1.
- Resolución de problemas matemáticos y de lógica, según las capacidades del modelo base.
- Generación de código, limitada por el tamaño del modelo base (1,5B).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del que ofrece el modelo base.
- Capacidades multilingües no documentadas para este adaptador.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "teacher" reproducible en experimentos que comparan rutas de entrenamiento con distinto ratio de reutilización sobre un pool fijo de 512 preguntas.
- Reproducción de experimentos de science-of-rl-data: permite replicar la ruta "Minimum ratio path" sin reentrenar desde cero, cargando el adaptador sobre el modelo base con `peft`.
- Estudio de destilación sobre modelos pequeños: útil para analizar cómo un LoRA de 0,1 GB modifica el comportamiento de razonamiento de un modelo de 1,5B.
- Prototipado educativo de razonamiento: el modelo base destilado de R1 permite experimentar con cadenas de pensamiento en entornos con recursos limitados.
- Evaluación comparativa de adaptadores: al ser un artefacto pequeño, se puede cargar y descargar rápidamente para comparar variantes de entrenamiento.
- Docencia y divulgación: ejemplo práctico de flujo `transformers` + `peft` para cargar adaptadores LoRA sobre modelos de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,1 GB; el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB, y en cuantización de 4 bits en torno a 1-1,5 GB (estimación general, no publicada para este artefacto).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16 o cuantizado.
- Cabe en GPU consumer: sí, el modelo base de 1,5B es apto para GPUs de gama media.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); el adaptador puede fusionarse con el modelo base para usarse con vLLM, llama.cpp u Ollama, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| r1-1.5b-reuse-minimum-ratio-path-512-questions (este) | Adaptador sobre 1,5B | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible en la información | No disponible en la información | Hugging Face |
| Adaptadores LoRA similares de davidheineman | Adaptador sobre 1,5B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo listo para producción: no hay benchmarks, evaluación de sesgos ni documentación de robustez.
- Licencia no disponible: no se puede confirmar el uso comercial; además, la licencia del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) condiciona cualquier uso derivado.
- Idiomas no documentados: se desconoce el comportamiento multilingüe del adaptador.
- Riesgo de alucinación inherente al modelo base de 1,5B, especialmente en tareas de razonamiento complejo.
- Entrenado sobre un pool reducido de 512 preguntas y 4.096 respuestas: posible sobreajuste a ese conjunto y baja generalización fuera del dominio experimental.
- Contexto máximo no especificado: no se debe asumir una ventana mayor que la del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://huggingface.co/docs/peft
