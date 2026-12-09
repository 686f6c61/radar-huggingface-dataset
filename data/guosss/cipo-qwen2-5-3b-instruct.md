# guosss/CIPO-Qwen2.5-3B-Instruct

## Resumen

CIPO-Qwen2.5-3B-Instruct es un ajuste fino del modelo Qwen2.5-3B-Instruct desarrollado por el usuario guosss, orientado a tareas de recuperación de información y respuesta a preguntas con soporte de herramientas de búsqueda. El modelo aplica Contextual Information Policy Optimization (CIPO), una variante de aprendizaje por refuerzo que combina una recompensa de coincidencia exacta con crédito por turno basado en cómo la evidencia recuperada afecta a la siguiente acción del agente. Se trata de un checkpoint intermedio del entrenamiento, concretamente el paso 160 de una programación de 200 pasos.

El modelo parte de la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales y pesos en formato safetensors. Su propósito es funcionar como política dentro de un bucle de búsqueda multi-turno (estilo agente ReAct con herramienta `web_search`), donde el modelo decide cuándo buscar, qué consulta formular y cómo sintetizar la respuesta final a partir de los pasajes recuperados.

Es relevante ahora porque ejemplifica la tendencia a especializar modelos pequeños (3B) mediante RL para tareas agénticas de recuperación, un área donde los modelos grandes suelen desplegarse con costes elevados. No obstante, se distribuye bajo licencia de investigación de Qwen, lo que restringe su uso comercial, y no cuenta con descargas ni validación comunitaria en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino con RL (CIPO) sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License, solo investigación y evaluación no comercial) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros. El entrenamiento aplica CIPO (Contextual Information Policy Optimization), un esquema de aprendizaje por refuerzo que combina una recompensa de resultado por coincidencia exacta con un crédito a nivel de turno que mide cómo la evidencia recuperada influye en la siguiente acción del agente. La variante utilizada es la "bounded local", según indica la model card.

El conjunto de entrenamiento contiene 80.000 preguntas procedentes de Natural Questions, TriviaQA y 2WikiMultiHopQA. El checkpoint publicado corresponde al paso 160 de 200, seleccionado por tener el mejor macro F1 entre los checkpoints evaluados sobre el split de desarrollo dev875 (125 ejemplos por benchmark). La evaluación se realizó envolviendo el modelo en un bucle de búsqueda multi-turno con GrepSeek, el retriever `intfloat/e5-base-v2` y un índice de Wikipedia congelado, ejecutando llamadas a la herramienta `web_search` y puntuando la respuesta corta final en etiquetas answer. La validación usó decodificación greedy y un límite de 512 tokens de respuesta.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en formato instruct.
- Razonamiento multi-turno orientado a agentes con uso de herramientas de búsqueda (`web_search`).
- Formulación de consultas de búsqueda y síntesis de evidencia recuperada.
- Respuesta a preguntas de un solo salto (NQ, TriviaQA) y multi-salto (HotpotQA, 2Wiki, MuSiQue, Bamboogle).
- Respuesta a preguntas sobre entidades de popularidad variable (PopQA).
- Emisión de respuestas cortas delimitadas en etiquetas answer.
- Soporte de chat template de Qwen (`apply_chat_template`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Respuesta a preguntas sobre corpus documental: el modelo puede integrarse en un pipeline RAG donde recibe pasajes recuperados por un retriever (por ejemplo, e5-base-v2) y genera respuestas cortas y verificables, adecuado por su entrenamiento específico en NQ y TriviaQA.
- Agentes de búsqueda web multi-turno: sirve como política que decide cuándo invocar `web_search`, qué consulta emitir y cómo refinar la búsqueda a partir de resultados previos, gracias al crédito por turno de CIPO.
- Asistentes de investigación sobre Wikipedia: con un índice congelado de Wikipedia y el runner GrepSeek, el modelo responde preguntas enciclopédicas de uno y varios saltos.
- Preguntas multi-salto en dominios enciclopédicos: útil en escenarios que requieren encadenar evidencia de varias fuentes (HotpotQA, 2Wiki, MuSiQue), donde el modelo fue entrenado explícitamente.
- Evaluación de pipelines RAG: sirve como componente de referencia para medir la calidad de recuperadores y runners en entornos de investigación, dado que la model card documenta el protocolo de evaluación completo.
- Prototipado de agentes ligeros en investigación: al ser un modelo de 3B, permite iterar rápidamente en experimentos académicos de RL para agentes de recuperación sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre dev875 (125 ejemplos por benchmark, F1):

| Benchmark | F1 |
|---|---:|
| NQ | 0.427985 |
| TQ (TriviaQA) | 0.664267 |
| HotpotQA | 0.441444 |
| 2Wiki | 0.379443 |
| MuSiQue | 0.252112 |
| Bamboogle | 0.459467 |
| PopQA | 0.465467 |
| Macro F1 | 0.441455 |

Macro exact match: 0.360000. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa; no confirmada en la model card).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,1 GB de pesos (estimación orientativa).
- VRAM estimada en cuantización de 4 bits: alrededor de 1,6 GB de pesos (estimación orientativa).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con al menos 8 GB para BF16.
- Opciones de despliegue: transformers (soporte confirmado), text-generation-inference (tag presente), endpoints compatibles; vLLM, llama.cpp u Ollama no confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIPO-Qwen2.5-3B-Instruct | 3,09B | no disponible | RL para recuperación agéntica | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09B | no disponible en esta ficha | Instruct generalista | qwen-research / Apache 2.0 según variante | Hugging Face |
| Modelos RAG de 3B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso a investigación y evaluación no comercial; no apta para producción comercial sin licencia adicional.
- Checkpoint intermedio (paso 160 de 200), no el modelo final del entrenamiento; puede no representar el mejor rendimiento alcanzable.
- El rendimiento reportado depende del runner GrepSeek, el retriever e5-base-v2 y un índice de Wikipedia congelado; fuera de ese entorno los resultados pueden degradarse.
- El modelo está especializado en respuesta corta con etiquetas answer; usos generativos abiertos pueden verse afectados por este sesgo de formato.
- Riesgo de alucinación en respuestas cuando la evidencia recuperada es insuficiente o irrelevante.
- Idiomas soportados no documentados; el entrenamiento se centró en benchmarks en inglés.
- Sin descargas ni likes en el momento de la ficha: ausencia de validación comunitaria.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto efectiva no confirmada para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/guosss/CIPO-Qwen2.5-3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Retriever utilizado: https://huggingface.co/intfloat/e5-base-v2
- Licencia Qwen Research: incluida en el repositorio (LICENSE)
- Repositorio GrepSeek: no disponible en la información proporcionada
- Paper de CIPO: no disponible en la información proporcionada
