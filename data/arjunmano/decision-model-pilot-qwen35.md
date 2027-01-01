# arjunmano/decision-model-pilot-qwen35

## Resumen

`decision-model-pilot-qwen35` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-0.8B`, desarrollado por el usuario `arjunmano` y publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de un modelo conversacional al uso, el modelo está entrenado para una tarea muy concreta: recibir una pregunta junto con una lista de opciones etiquetadas como A, B, C, etc., elegir una de ellas y devolver una distribución de probabilidad sobre cada opción.

El modelo se entrenó con el formato `together` sobre 19.986 preguntas, logrando una precisión media del 49,0 % sobre el conjunto de validación en el paso 625 de entrenamiento. El repositorio incluye un archivo `validation.parquet` con las probabilidades generadas para cada pregunta de validación, lo que facilita la auditoría del comportamiento del modelo.

Con 752 millones de parámetros en fp32/bf16 y un tamaño de repositorio de 3,0 GB, es un modelo pequeño pensado para despliegue ligero en tareas de selección de opciones, clasificación de alternativas o sistemas de decisión asistida, no como chatbot generalista. Su relevancia radica en que ejemplifica un patrón útil: especializar un modelo base pequeño en una tarea de decisión estructurada con salida probabilística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (arquitectura `qwen3_5_text` según metadatos del Hub) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors; cuantizaciones derivadas como GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen3_5_text` del modelo base `Qwen/Qwen3.5-0.8B`, un transformer denso de aproximadamente 752 millones de parámetros. El ajuste fino se realizó con el formato `together` (método de entrenamiento que agrupa opciones y pregunta en una única secuencia) sobre un conjunto de 19.986 preguntas con opciones etiquetadas como A, B, C, etc.

No se proporcionan en la información disponible detalles sobre el número de tokens totales de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la precisión en validación, promediada por habilidades, alcanzó el 49,0 % en el paso 625. El repositorio incluye el archivo `validation.parquet` con las probabilidades por opción para cada pregunta de validación, y un archivo de configuración `decision.json` para servir el modelo mediante `transformers serve --decision-config decision.json`.

## Capacidades

- Selección de una opción entre varias alternativas etiquetadas como A, B, C, etc.
- Salida de una probabilidad asociada a cada opción (distribución sobre las alternativas).
- Tarea de decisión estructurada con preguntas y opciones predefinidas.
- Formato de prompt específico: las opciones se listan como A, B, C, etc.
- No es un modelo conversacional: la model card indica explícitamente "It is not a chat model".
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Selección automática de respuestas en cuestionarios: el modelo recibe la pregunta y las opciones y devuelve la probabilidad de cada alternativa, útil para sistemas de evaluación automatizada o encuestas.
- Filtrado y enrutamiento en pipelines de decisión: dado un conjunto de categorías o acciones candidatas, el modelo puntúa cada opción para que un sistema posterior aplique un umbral.
- Evaluación de modelos y benchmarks: como modelo de 0,8 B entrenado sobre preguntas con opciones, sirve para comparar estrategias de ajuste fino en tareas de selección múltiple.
- Sistemas de recomendación con opciones cerradas: puntuar alternativas discretas (planes, productos, categorías) y ordenar por probabilidad.
- Clasificación multi-etiqueta disfrazada de selección: presentar las etiquetas como opciones A, B, C y usar las probabilidades como puntuación de cada clase.
- Anotación asistida y control de calidad: el archivo `validation.parquet` y la salida probabilística permiten auditar la confianza del modelo y detectar preguntas ambiguas antes de usarlo en producción.
- Prototipado de agentes con política de decisión: integrar sus probabilidades como política de selección de acciones en entornos con un conjunto finito de acciones.

## Benchmarks y rendimiento

La única métrica disponible en la información proporcionada es la precisión de validación:

| Metrica | Valor |
|---|---|
| Precisión en validación (media por habilidades, paso 625) | 49,0 % |
| Preguntas de entrenamiento | 19.986 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,5 GB para los pesos (752 M de parámetros × 2 bytes) más la memoria de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 3 GB solo en pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bf16; encaja en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A10, L4, A100 o H100 (ampliamente sobredimensionadas para este tamaño).
- Cabe en GPU de consumo: sí, en la práctica cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` con `transformers serve --decision-config decision.json` (método indicado en la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arjunmano/decision-model-pilot-qwen35` | 752 M | no disponible | 49,0 % en validación propia (selección de opciones) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (modelo base) | ~0,8 B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de la misma categoría (selección de opciones con salida probabilística) en la información proporcionada. La comparación directa más relevante es con su modelo base `Qwen/Qwen3.5-0.8B`, del que hereda arquitectura y tamaño; el ajuste fino convierte un modelo de texto general en un clasificador de opciones.

## Limitaciones y advertencias

- No es un modelo conversacional: la model card lo declara explícitamente. No debe usarse para chat, generación libre de texto ni preguntas abiertas.
- La precisión media en validación es del 49,0 %, lo que implica una tasa de acierto limitada; no es adecuado para decisiones de alto riesgo sin revisión humana.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: aunque la tarea está acotada a opciones predefinidas, la model card no documenta cómo se comporta ante preguntas mal formadas o fuera de distribución.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible, lo que limita el diseño de prompts largos con muchas opciones.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de la licencia del modelo base `Qwen/Qwen3.5-0.8B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de uso en producción.
- Los datos de validación (`validation.parquet`) proceden del propio autor, por lo que la métrica del 49,0 % no está verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arjunmano/decision-model-pilot-qwen35
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
