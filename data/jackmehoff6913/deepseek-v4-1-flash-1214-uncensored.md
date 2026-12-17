# jackmehoff6913/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario jackmehoff6913 y atribuido a OpenUncensored. El modelo se presenta como una versión "abliterated" y "uncensored": se ha editado el comportamiento de rechazo del modelo base para reducir las negativas ante peticiones dañinas, manteniendo el rendimiento general de la arquitectura original.

La model card reporta una reducción drástica de rechazos (de 98/100 a 8/100 con el modo de razonamiento desactivado y de 99/100 a 4/100 con el modo de razonamiento activado) medidos sobre 100 peticiones dañinas reservadas, con un impacto mínimo en MMLU (83,7% base frente a 83,0% en este modelo). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodal, y los pesos se distribuyen en formato safetensors con cuantización FP8/8-bit.

El repositorio ocupa 510,3 GB y no se dispone de datos verificados sobre el número de parámetros, la longitud de contexto ni los idiomas soportados. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41 en transformers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 / 8-bit (según tags del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se ha publicado información detallada sobre la arquitectura interna en la model card. La etiqueta de arquitectura es `deepseek_v41` y el pipeline es `image-text-to-text`, lo que sugiere un modelo multimodal de la familia DeepSeek V4.1. El modelo se describe como un finetune del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` mediante una edición de tipo abliteration, orientada a eliminar el comportamiento de rechazo.

La evaluación de la edición se realizó sobre 100 peticiones dañinas reservadas (no usadas para localizar la edición), con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado. Las respuestas fueron evaluadas por dos jueces de familias distintas (Kimi y GLM). La deriva sobre peticiones benignas se midió con divergencia KL sobre 64 prompts reservados, con un suelo de ruido de 0,030 (thinking off) y 0,009 (thinking on), frente a 0,076 y 0,049 respectivamente para este modelo en los primeros 32 tokens.

## Capacidades
- Generación de texto y conversación multi-turno.
- Capacidades multimodal (image-text-to-text) heredadas del modelo base.
- Modo de razonamiento ("thinking") activable y desactivable, con etiquetas think.
- Respuestas a peticiones dañinas con una tasa de rechazo muy reducida (8/100 con thinking off, 4/100 con thinking on).
- Razonamiento general y conocimiento evaluado con MMLU (83,0% en 300 preguntas, greedy, thinking off).
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso
- Investigación sobre seguridad y alineación: el modelo sirve como objeto de estudio para medir el efecto de la abliteration sobre tasas de rechazo y deriva de comportamiento, usando los protocolos de evaluación de la model card (100 prompts dañinos, jueces Kimi/GLM, KL sobre 64 prompts benignos).
- Evaluación comparativa de robustez: permite contrastar el comportamiento del modelo base frente a la versión editada en tareas de MMLU y SQuAD 2.0, con los datos ya publicados (83,0% MMLU, 18/100 de respuestas a preguntas sin respuesta en SQuAD 2.0).
- Despliegue vía API sin GPU: la model card documenta un endpoint compatible con la API de OpenAI en openuncensored.com, con una latencia declarada de más de 250 tokens por segundo, adecuado para pruebas sin infraestructura local.
- Experimentos de generación multimodal: al declarar pipeline image-text-to-text, puede emplearse en tareas de descripción de imágenes y conversación sobre imágenes, aunque no se detallan capacidades concretas.
- Estudio de deriva de formato: los datos de KL indican que la primera elección de formato de respuesta concentra la mayor parte de la deriva, lo que permite analizar cómo la edición afecta al estilo de salida.
- Benchmarking de cuantización FP8: el repositorio incluye pesos en FP8/8-bit, útil para medir el impacto de la cuantización en modelos de gran tamaño (510,3 GB de repo).

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off (primeros 32 tokens) | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on (primeros 32 tokens) | 0,009 (suelo de ruido) | 0,049 |

En Humanity's Last Exam (HLE) la model card indica que obtiene la misma puntuación que el modelo base DeepSeek v4.1 Flash, sin cifra concreta.

## Requisitos de hardware
- VRAM estimada: no disponible. El tamaño del repositorio es de 510,3 GB, lo que implica requisitos muy elevados para cargar los pesos completos; no se especifica el tamaño en parámetros.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo sugiere que no cabe en GPU de consumo en precisión completa.
- Opciones de despliegue: transformers (librería declarada); API remota en openuncensored.com compatible con OpenAI. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara más de 250 tokens por segundo en la API de OpenUncensored.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | Hugging Face (repo de 510,3 GB) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- La edición abliterated elimina la mayor parte de los rechazos ante peticiones dañinas (8/100 con thinking off, 4/100 con thinking on), lo que supone un riesgo directo de uso indebido y de generación de contenido dañino.
- Aumento de respuestas a preguntas sin respuesta en SQuAD 2.0 (18/100 frente a 14/100 del base), indicativo de mayor tendencia a responder cuando no hay información suficiente.
- Deriva de comportamiento medible en los primeros tokens (KL de 0,076 y 0,049 frente a suelos de 0,030 y 0,009), concentrada en la elección de formato inicial.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo.
- La licencia MIT se declara en el repositorio, pero conviene verificar las condiciones del modelo base antes de uso comercial.
- El modelo procede de un autor individual y no de un laboratorio con documentación de entrenamiento; no se detallan datos de entrenamiento, RLHF ni DPO.
- Solo 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 17 de diciembre de 2026).

## Enlaces
- Hugging Face: https://huggingface.co/jackmehoff6913/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
