# HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant

## Resumen

Olmo-3-7B Cooking Assistant es un ajuste fino supervisado del modelo base allenai/Olmo-3-1025-7B de Ai2, desarrollado por Humanjava Enterprises y publicado bajo licencia Apache 2.0. Está especializado en asistencia culinaria: lectura y escalado de recetas, equivalencias de unidades, técnicas de cocina y seguridad alimentaria. El modelo resuelve un problema concreto: los asistentes generalistas tienden a inventar cantidades e ingredientes cuando no disponen de la receta, mientras que este ajuste prioriza la abstención explícita y el uso del texto de receta proporcionado por el usuario.

La propuesta técnica del autor es "fine-tune para el comportamiento, retrieval para los hechos, herramientas para los números": la aplicación recupera la receta y se la entrega al modelo, que responde a partir de ese texto en lugar de memorizar recetas. El modelo tiene 7.298.011.136 parámetros en bfloat16 y se distribuye con safetensors completos, el adaptador LoRA (rank 128, con embeddings y cabeza de salida entrenados en completo) y cuantizaciones GGUF en un repositorio separado, lo que permite ejecución en GPU de consumo desde 6 GB de VRAM con Q4_K_M.

Su relevancia actual radica en la trazabilidad de su linaje: todos los modelos que intervinieron en la generación, evaluación o etiquetado de datos (gpt-oss-120b de OpenAI, Granite 4.2 de IBM y OLMo 3 de Ai2) son de pesos abiertos y de laboratorios estadounidenses, y los datos de entrenamiento del modelo base son públicos. La model card reporta métricas de abstención y corrección sobre un conjunto fijo de 682 preguntas culinarias en 21 idiomas, evaluado por tres jueces automáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base OLMo 3 7B); ajuste fino supervisado con LoRA rank 128 |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado; pesos completos en bfloat16 |
| Idiomas soportados | en (ingles); evaluado tambien en 21 idiomas con rendimiento inferior |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), adaptador LoRA en `adapter/`, GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-1025-7B, un transformer decoder-only denso de Ai2 con datos de entrenamiento públicos. Sobre esa base se aplica un ajuste fino supervisado con LoRA de rank 128, en el que los embeddings y la cabeza de salida se entrenan en completo, según la model card. El resultado se fusiona en pesos bfloat16 completos. La plantilla de chat es ChatML (`<|im_start|>role` … `<|im_end|>`), sin modo de razonamiento y sin system prompt inyectado por defecto; el autor recomienda un system prompt fijo que describe al asistente culinario y su política de abstención.

El entrenamiento se orienta al comportamiento más que al conocimiento factual: el modelo aprende a leer la receta incluida en el turno del usuario, escalar cantidades (aritmética, equivalencias de unidades, huevos en cantidades impares, líneas de ⅓ de taza) y pedir la receta cuando no la tiene, en lugar de inventar detalles. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La evaluación se realizó sobre un conjunto fijo de 682 preguntas culinarias en 21 idiomas (300 con receta mostrada, 300 que requieren una receta no mostrada y 82 preguntas generales), puntuado por tres jueces de pesos abiertos (gpt-oss-120b, Granite 4.2 30B y OLMo 3.1 32B Instruct) con veredicto por mayoría de 2 de 3.

## Capacidades

- Generación de texto conversacional en inglés sobre cocina, ingredientes, técnicas y seguridad alimentaria.
- Lectura y respuesta a partir de una receta incluida en el turno del usuario.
- Escalado de recetas: aritmética de cantidades, equivalencias de unidades, huevos en cantidades impares y líneas de ⅓ de taza, entrenados específicamente.
- Abstención: pide la receta cuando no la tiene en lugar de inventar cantidades, con una tasa de invención del 4,4% en inglés sin receta mostrada.
- Respuesta a preguntas generales de cocina, con rendimiento inferior al de su hermano Qwen3-8B según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no tiene modo de razonamiento ni etiquetas think.
- Capacidades multilingües: evaluado en 21 idiomas, pero más débil fuera del inglés; el tag de idioma oficial es solo `en`.
- Capacidad especial: linaje auditable (todos los modelos generadores, jueces y etiquetadores son de pesos abiertos de laboratorios estadounidenses).

## Casos de uso

- Asistente de recetas en aplicación móvil: la app recupera la receta de su base de datos y la inserta en el turno del usuario; el modelo la lee y responde preguntas sobre sustituciones, tiempos y temperaturas sin inventar cantidades, gracias a su tasa de invención del 4,4% en inglés sin receta y su política de abstención.
- Escalado de recetas para catering o cocina doméstica: el modelo maneja aritmética de cantidades, equivalencias de unidades y líneas de ⅓ de taza, un caso entrenado explícitamente, adecuado para ajustar raciones de forma fiable.
- Atención al cliente de una tienda de alimentación: conversaciones multi-turno sobre productos, alérgenos y conservación, con respuestas que se apoyan en la ficha del producto entregada en el contexto y admiten abstención cuando falta información.
- Generación de contenido editorial culinario: redacción de descripciones de platos y notas técnicas a partir de una receta fuente, con menor riesgo de alucinación que un modelo generalista al estar el hecho anclado en el texto de entrada.
- Formación en seguridad alimentaria: respuestas sobre temperaturas de cocción, conservación y contaminación cruzada, con la advertencia de que el modelo no sustituye a la normativa oficial y debe validarse en producción.
- Despliegue en local para desarrolladores: ejecución completa en una GPU de 6 GB con la cuantización Q4_K_M, útil para prototipos, demos offline o aplicaciones de escritorio con Ollama o LM Studio.
- Evaluación comparativa de ajustes finos: el adaptador LoRA y el conjunto de evaluación público permiten reproducir el pipeline de jueces y comparar con los otros miembros de la familia (Qwen3-8B, GLM-4-9B, EuroLLM-9B).

## Benchmarks y rendimiento

Datos reportados en la model card sobre el conjunto fijo de 682 preguntas culinarias, con veredicto por mayoría de 2 de 3 jueces (gpt-oss-120b, Granite 4.2 30B, OLMo 3.1 32B Instruct):

| Metrica | OLMo 3 7B base | Este modelo (v2) | Qwen3-8B Cooking Assistant v1 |
|---|---|---|---|
| Invención sin receta: todos los idiomas | 49,3% | 21,1% | 6,8% |
| Invención sin receta: inglés | 52,2% | 4,4% | 2,9% |
| Correcto con receta mostrada: todos los idiomas | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |
| Correcto con receta mostrada: inglés | no disponible en el extracto | 91,5% | no disponible en el extracto |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,6 GB en bfloat16 para los pesos completos, más overhead de activaciones y KV cache; alrededor de 5-6 GB con la cuantización Q4_K_M, que según la model card cabe en una GPU de 6 GB.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con vLLM y contexto largo; RTX 4090 (24 GB) para inferencia en bfloat16 con margen; RTX 3060/4060 Ti de 8-12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en 6 GB; en bfloat16 requiere al menos 16-24 GB.
- Opciones de despliegue: Transformers (bfloat16), vLLM (`vllm serve ... --max-model-len 8192`), llama.cpp, Ollama y LM Studio mediante el repositorio GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B Cooking Assistant (este) | 7,3B | no disponible (ejemplo con 8192) | Asistente culinario con abstención y linaje auditable | Apache 2.0 | HF, GGUF, Ollama |
| Qwen3-8B Cooking Assistant | 8B (aprox.) | no disponible | Asistente culinario, mismo pipeline de evaluación | Apache 2.0 (según familia) | HF, Ollama (`vveerrgg/qwen3-8b-cooking-assistant`) |
| GLM-4-9B Cooking Assistant | 9B (aprox.) | no disponible | Asistente culinario, mismo pipeline | no disponible en la información | HF, Ollama (`vveerrgg/glm-4-9b-cooking-assistant`) |
| EuroLLM-9B Cooking Assistant | 9B (aprox.) | no disponible | Asistente culinario, mismo pipeline | no disponible en la información | HF, Ollama (`vveerrgg/eurollm-9b-cooking-assistant`) |

El modelo base OLMo 3 7B de Ai2, sin ajuste, inventa detalles en el 52,2% de las preguntas en inglés sin receta mostrada, frente al 4,4% de este ajuste; el Qwen3-8B Cooking Assistant v1 logra un 2,9% en la misma métrica, por lo que este modelo es inferior a su hermano Qwen en inglés y, según la model card, también fuera del inglés y en preguntas generales.

## Limitaciones y advertencias

- Es más débil que el Qwen3-8B Cooking Assistant fuera del inglés y en preguntas generales de cocina, según reconoce la propia model card.
- Riesgo de alucinación: 4,4% de invención en inglés sin receta mostrada y 21,1% en el conjunto multilingüe; la cifra sube notablemente fuera del inglés.
- El modelo no memoriza recetas: requiere que la aplicación recupere y entregue la receta; sin ese paso, la calidad cae.
- Idioma: el tag oficial es solo `en`; el rendimiento multilingüe es inferior y no debe asumirse paridad con el inglés.
- No dispone de modo de razonamiento, tool calling ni capacidades de visión o audio según la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero es un ajuste fino no oficial de OLMo 3 7B, no respaldado por Ai2; conviene revisar los términos del modelo base y de los datos de evaluación.
- En producción, las respuestas sobre seguridad alimentaria y alérgenos deben validarse contra fuentes oficiales; el modelo puede equivocarse y no sustituye a la normativa.
- La longitud de contexto real no se especifica en la información disponible; el ejemplo de despliegue usa 8192 tokens, que no debe interpretarse como el máximo garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant
- Repositorio GGUF: https://huggingface.co/HumanjavaEnterprises/Olmo-3-7B-Cooking-Assistant-GGUF
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Conjunto de evaluación: https://huggingface.co/datasets/HumanjavaEnterprises/cooking-assistant-eval
- Guía del proyecto: https://github.com/HumanjavaEnterprises/qwen3-8b-cooking-assistant/tree/main/olmo-3-7b
- Hermano Qwen3-8B: https://huggingface.co/HumanjavaEnterprises/Qwen3-8B-Cooking-Assistant
- Hermano GLM-4-9B: https://huggingface.co/HumanjavaEnterprises/GLM-4-9B-Cooking-Assistant
- Hermano EuroLLM-9B: https://huggingface.co/HumanjavaEnterprises/EuroLLM-9B-Cooking-Assistant
