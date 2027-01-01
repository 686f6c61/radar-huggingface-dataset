# HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT

## Resumen
Qwen3.6-35B-A3B-Dakota1890-SFT es un ajuste fino supervisado completo (SFT) de Qwen/Qwen3.6-35B-A3B desarrollado por HarleyCooper, orientado a responder preguntas breves sobre entradas de diccionario histórico y gramática de la lengua dakota. El modelo parte de la arquitectura MoE de Qwen3.6 (35.107.181.936 parámetros totales en pesos, con el sufijo A3B del nombre indicando peso activo reducido por token) y se entrenó sobre un mix que incluye significados de palabras, divisiones silábicas, formas flexionadas, formación de palabras, inserciones de marcadores pronominales de la Gramática de Riggs (§§48/55) y trayectorias multiturno de llamadas a la herramienta `lookup_entry`.

El proyecto Dakota1890 es un experimento de pipeline completo sin fugas (leak-free) ejecutado en Prime Intellect, con partición por familias de palabras y validación sobre familias no vistas. Su relevancia reside en el uso de lenguas indígenas de bajos recursos con un entorno de verificación (verifiers.v1) y soporte MCP para tool calling, algo poco común en modelos de este tamaño. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors (repositorio de 70,2 GB en BF16).

El modelo está etiquetado como experimental y sin respaldo comunitario: el propio autor advierte de que puede producir grafías, significados, análisis gramaticales y citas plausibles pero incorrectas.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3.5/Qwen3.6 (`qwen3_5_moe`), tarea image-text-to-text / text-generation |
| Parametros totales | 35.107.181.936 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | 4.096 tokens (contexto empaquetado usado en el entrenamiento; la longitud máxima nativa del modelo base no se indica) |
| Tipos de cuantizacion | no disponible (solo se documenta BF16; el repo pesa 70,2 GB) |
| Idiomas soportados | dak (dakota), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.6-35B-A3B (revisión `345d467b117d1fd5eda9b879a5988de9ae5f47a7`) |
| Dataset de entrenamiento | HarleyCooper/riggs1890-lexicon-graph |
| Librería | transformers |
| Descargas / likes | 124 / 1 |

## Arquitectura y entrenamiento
Arquitectura Mixture-of-Experts (MoE) heredada de Qwen3.6-35B-A3B, cargada mediante `AutoModelForImageTextToText`, lo que implica una torre multimodal de entrada de texto e imagen en el modelo base y una cabeza de generación de texto. El ajuste fino no modifica la arquitectura: se entrenó con 240 pasos, 8 GPUs H100 de 80 GB con paralelismo de expertos EP=8, optimizador Muon y tasa de aprendizaje máxima de 0,00001. La plantilla de chat es la de Qwen3.6 con el modo de razonamiento desactivado (`enable_thinking=False`), es decir, sin etiquetas think activas en la generación.

El entrenamiento acumuló 15.220.424 tokens entrenados (0 NaNs) sobre 175.987 ejemplos de entrenamiento y 7.478 de validación, con un contexto empaquetado de 4.096 tokens y batch global de 16. El mix incluye 19.847 trazas multiturno de llamadas MCP a `lookup_entry` y 14.115 ejemplos de inserciones `wa/ya/ma/ni` de la Gramática §§48/55. La partición por familias de palabras (9.850 / 1.090 / 1.195 en train/val/test) no presenta solapamientos entre splits ni formas superficiales dakota exclusivas filtradas al conjunto de test, lo que constituye la propiedad "leak-free" del experimento. La pérdida de validación evolucionó de 1,3842 en el paso 1 a 0,7486 en el 50, 0,5252 en el 125 y 0,4975 en el 225. El checkpoint publicado proviene del paso 240.

## Capacidades
- Generación de texto breve y respuestas de una línea con formato `ANSWER:` para consultas de diccionario y gramática dakota.
- Significados de palabras, divisiones silábicas, formas flexionadas y análisis de formación de palabras según el léxico de Riggs.
- Inserciones de marcadores pronominales `wa/ya/ma/ni` conforme a la Gramática de Riggs §§48/55.
- Tool calling / function calling mediante la herramienta `lookup_entry` para consultar entradas de diccionario (hasta 3 búsquedas por turno).
- Razonamiento multiturno con soporte MCP, orientado a trazas de búsqueda encadenadas (por ejemplo, consultar la palabra derivada y luego su raíz).
- Ejemplos interlineales y preguntas breves e independientes.
- Multilingüismo limitado a dakota e inglés.
- Entrada multimodal de texto e imagen disponible por la clase `AutoModelForImageTextToText` del modelo base, aunque el ajuste y la evaluación se centraron únicamente en tareas de texto.

## Casos de uso
- Consulta léxica asistida para investigadores: ejecutar el modelo localmente con el esquema de la herramienta `lookup_entry` para obtener significados y derivaciones de una entrada dakota, verificando después la respuesta contra la página fuente de Riggs.
- Asistente de estudio de gramática histórica: formular preguntas sobre inserciones de marcadores pronominales y formas flexionadas, aprovechando los 14.115 ejemplos específicos de la Gramática §§48/55.
- Enseñanza de la lengua dakota en comunidad: desplegar el modelo detrás de una interfaz sencilla para resolver dudas léxicas de alumnos, con la advertencia de que la decisión sobre el uso contemporáneo corresponde a los hablantes.
- Investigación en lingüística computacional de bajos recursos: servir como línea base reproducible de un pipeline SFT con partición por familias de palabras y métricas de pérdida de validación por paso.
- Desarrollo de agentes con MCP: integrar el modelo en un cliente MCP que exponga `lookup_entry` contra un diccionario digitalizado, usando el modelo como planificador de búsquedas y redacción de respuestas.
- Experimentación con entornos de verificación (verifiers.v1): reproducir el experimento de Prime Intellect para comparar GRPO posterior (checkpoint `-RL`, paso 40) con el SFT en las mismas tareas.
- Evaluación de técnicas de tool use en modelos MoE: analizar trazas multiturno de llamadas a herramienta con límite de 3 invocaciones para estudiar estrategias de encadenamiento de raíces y derivados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos de evaluación son las pérdidas de validación sobre familias de palabras no vistas: 1,3842 (paso 1), 0,7486 (paso 50), 0,5252 (paso 125) y 0,4975 (paso 225).

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 70,2 GB de pesos más el sobrecoste de inferencia, por lo que el ejemplo del autor asume una GPU con espacio para unos 70,2 GB en BF16.
- GPU recomendadas: el autor entrenó con 8× H100 de 80 GB (EP=8). Para inferencia en una sola GPU, se requiere hardware con al menos ~80 GB (H100/H200/A100 80GB) o reparto entre varias GPU mediante `device_map="auto"`.
- No se proporciona información sobre cuantizaciones GGUF o int8/int4, por lo que no se puede confirmar su viabilidad en GPU de consumo (RTX 4090, 24 GB, etc.) con los datos disponibles.
- Opciones de despliegue: transformers reciente con soporte Qwen3.5 MoE; para múltiples GPU, Accelerate con `device_map="auto"`. El modelo está marcado como `endpoints_compatible` en el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Existe un Space ZeroGPU (HarleyCooper/Dakota1890-Qwen) que sirve consultas breves e independientes, sujeto a colas y cuotas de ZeroGPU.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idioma objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT | 35.107.181.936 totales (activos no disponibles) | 4.096 tokens de entrenamiento | dak, en | Apache 2.0 | Hugging Face, 124 descargas |
| HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-RL | no disponible | no disponible | dak, en | no disponible (se rige por el proyecto) | Hugging Face (pesos del paso 40 de GRPO) |
| Qwen/Qwen3.6-35B-A3B | 35B totales (activos no disponibles) | no disponible | multilingüe amplio | no disponible (heredada, se asume la del proyecto Qwen) | Hugging Face (modelo base) |

No se dispone de resultados de benchmarks comparativos entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias
- El autor advierte explícitamente de que el modelo puede generar grafías, significados, análisis gramaticales y citas plausibles pero incorrectas; las respuestas deben verificarse contra la página fuente.
- El nombre del proyecto y algunas instrucciones mencionan 1890, pero los materiales también recurren a la gramática y al diccionario de Riggs de 1852; la salida por sí sola no permite establecer la edición ni la ubicación de la fuente.
- Las etiquetas de edición del prompt del sistema son texto de prompt, no información bibliográfica verificada.
- Modelo experimental sin respaldo comunitario: no hay diccionario en vivo, mecanismo de autocorrección ni pipeline de retroalimentación de hablantes integrado en los pesos.
- El uso contemporáneo del dakota corresponde decidirlo a los hablantes y sus comunidades.
- La evaluación se restringió a tareas de texto; las capacidades multimodales del modelo base no fueron evaluadas tras el ajuste.
- Debe usarse una instalación reciente de transformers con soporte Qwen3.5 MoE; las versiones antiguas no cargarán la arquitectura.
- Los pesos en BF16 requieren hardware de gama alta (entorno de 70,2 GB más overhead) al no existir cuantizaciones oficiales documentadas.
- Riesgo de sesgo y alucinación: no disponible información adicional más allá de las advertencias del autor sobre respuestas plausibles pero incorrectas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint RL (GRPO, paso 40): https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-RL
- Space demo ZeroGPU: https://huggingface.co/spaces/HarleyCooper/Dakota1890-Qwen
- Ejemplo de API en Python del Space: https://huggingface.co/spaces/HarleyCooper/Dakota1890-Qwen/blob/main/README.md
- Repositorio del proyecto Dakota1890: https://github.com/HarleyCoops/Dakota1890
- Configuraciones de pipeline y registro de ejecuciones: https://github.com/HarleyCoops/Dakota1890/tree/main/experiments/prime_full_pipeline
- Entorno Prime Intellect `verifiers.v1`: https://app.primeintellect.ai/dashboard/environments/harleycooper/dakota1890-full-pipeline
- Dataset léxico: https://huggingface.co/datasets/HarleyCooper/riggs1890-lexicon-graph
