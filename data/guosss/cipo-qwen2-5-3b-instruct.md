# guosss/CIPO-Qwen2.5-3B-Instruct

## Resumen

CIPO-Qwen2.5-3B-Instruct es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct publicado por el usuario guosss en Hugging Face. El modelo aplica CIPO (Contextual Information Policy Optimization), una técnica de aprendizaje por refuerzo orientada a tareas de recuperación y respuesta a preguntas (QA) con búsqueda multi-turno. El checkpoint publicado corresponde al paso 160 de un entrenamiento planificado de 200 pasos, seleccionado por obtener el mayor macro F1 en el conjunto de desarrollo dev875.

El modelo está pensado para integrarse en bucles de búsqueda donde el modelo emite llamadas a la herramienta `web_search`, recibe pasajes recuperados y produce una respuesta corta final dentro de etiquetas answer. Con 3.085.938.688 parámetros y un tamaño de repositorio de 6,2 GB en safetensors, es un modelo compacto que puede ejecutarse en GPU de consumo. Su relevancia radica en que demuestra cómo un ajuste por refuerzo con crédito a nivel de turno puede mejorar el comportamiento de un LLM pequeño en tareas de QA con recuperación, aunque su licencia Qwen Research limita su uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | qwen-research (Qwen Research License, solo investigacion y evaluacion no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen2.5-3B-Instruct y se ajusta mediante CIPO (Contextual Information Policy Optimization), una variante de aprendizaje por refuerzo que combina una recompensa de resultado por coincidencia exacta (exact-match) con crédito a nivel de turno basado en cómo la evidencia recuperada influye en la siguiente acción del modelo. El checkpoint publicado usa la variante local acotada (bounded local variant) de CIPO.

El entrenamiento se inicializó desde Qwen2.5-3B-Instruct y se programó para 200 pasos; el paso 160 fue seleccionado por tener el mayor macro F1 en dev875. El conjunto de entrenamiento contiene 80.000 preguntas procedentes de Natural Questions, TriviaQA y 2WikiMultiHopQA. La evaluación se realizó envolviendo el modelo en un bucle de búsqueda multi-turno con GrepSeek, el retriever `intfloat/e5-base-v2` y un índice congelado de Wikipedia, ejecutando llamadas a `web_search` y puntuando la respuesta final en etiquetas answer. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO más allá de la propia técnica CIPO.

## Capacidades

- Generación de texto en formato conversacional (chat template de Qwen).
- Respuesta a preguntas con recuperación (retrieval-augmented QA) en un bucle de búsqueda multi-turno.
- Emisión de llamadas a herramienta `web_search` para recuperar pasajes.
- Razonamiento multi-paso orientado a tareas de QA multi-salto (HotpotQA, 2WikiMultiHopQA, MuSiQue).
- Producción de respuestas cortas finales delimitadas en etiquetas answer.
- Capacidad de ejecutarse de forma autónoma (standalone) para generación de texto sin herramientas, según el ejemplo de la model card.
- Capacidades multilingües: no disponible en la información proporcionada (heredadas potencialmente de Qwen2.5, pero no confirmadas para este checkpoint).
- Modo de pensamiento (thinking), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Respuesta a preguntas con búsqueda web en producción de bajo coste: el modelo puede gestionar bucles de búsqueda multi-turno (hasta cinco búsquedas por pregunta y tres pasajes por búsqueda en la evaluación) para responder preguntas de conocimiento general, integrándose con un retriever como `intfloat/e5-base-v2` y un índice de Wikipedia.
- Sistemas de QA sobre bases de conocimiento internas: sustituyendo el índice de Wikipedia por un corpus propio y manteniendo el bucle `web_search`, el modelo puede responder preguntas sobre documentación técnica o bases de datos corporativas.
- Evaluación de técnicas de RL para agentes de búsqueda: el checkpoint sirve como referencia reproducible para investigadores que comparan variantes de CIPO u otros métodos de optimización de políticas en tareas de QA con recuperación.
- Asistente de búsqueda multi-salto para preguntas complejas: adecuado para HotpotQA, 2WikiMultiHopQA y MuSiQue, donde la respuesta requiere encadenar varias recuperaciones y razonar sobre la evidencia acumulada.
- Generación de respuestas cortas y verificables: la salida delimitada en etiquetas answer facilita la extracción automática y la comparación con respuestas de referencia en pipelines de evaluación.
- Prototipado de agentes con tool calling en entornos de investigación: al ser un modelo de 3B parámetros, permite iterar rápidamente en GPU de consumo antes de escalar a modelos mayores.
- Benchmarking de retrievers y runners: el modelo puede usarse como componente fijo en experimentos que varían el retriever o el índice para medir su impacto en el F1 final.

## Benchmarks y rendimiento

Resultados de desarrollo (dev875, 125 ejemplos por benchmark, F1; macro exact match = 0,360000):

| NQ | TQ | HotpotQA | 2Wiki | MuSiQue | Bamboogle | PopQA | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.427985 | 0.664267 | 0.441444 | 0.379443 | 0.252112 | 0.459467 | 0.465467 | 0.441455 |

Resultados de test (test3197, 3.197 preguntas, greedy decoding, hasta cinco búsquedas por pregunta y tres pasajes por búsqueda):

| Benchmark | Questions | F1 | EM |
|---|---:|---:|---:|
| Natural Questions | 512 | 0.347555 | 0.240234 |
| TriviaQA | 512 | 0.607253 | 0.521484 |
| HotpotQA | 512 | 0.450098 | 0.359375 |
| 2WikiMultiHopQA | 512 | 0.392219 | 0.332031 |
| MuSiQue | 512 | 0.193137 | 0.128906 |
| Bamboogle | 125 | 0.457562 | 0.352000 |
| PopQA | 512 | 0.432610 | 0.382812 |
| **Macro average** | **3.197** | **0.411491** | **0.330978** |

Nota: el conjunto de test comparte 190 preguntas con dev875, incluidas las 125 de Bamboogle, que se mantuvieron para reportar el split completo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 8 GB de VRAM en BF16.
- En cuantización de 8 bits o 4 bits (si se aplica con herramientas estándar como bitsandbytes o llama.cpp, no documentadas por el autor) el modelo podría caber en GPUs de 4-6 GB, aunque no hay datos oficiales de cuantización.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 8 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Cabe en GPU de consumo.
- Opciones de despliegue: transformers (según la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documentan vLLM, llama.cpp ni Ollama, aunque al ser un modelo Qwen2 estándar en safetensors deberían ser compatibles con conversión previa.
- Latencia y throughput: no disponible en la información proporcionada. La evaluación usó greedy decoding con un límite de 512 tokens de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CIPO-Qwen2.5-3B-Instruct | 3,09 B | No disponible | QA con recuperación (CIPO, RL) | qwen-research (no comercial) | Hugging Face (21 descargas) |
| Qwen2.5-3B-Instruct (base) | 3,09 B | No disponible en esta ficha | Instrucción general | Qwen Research / Apache 2.0 según variante | Hugging Face |
| Otros fine-tunes de Qwen2.5-3B para QA | No disponible | No disponible | Variable | Variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia qwen-research: limita el uso a investigación o evaluación no comercial; no apto para producción comercial sin autorización.
- El modelo está especializado en QA con recuperación; su rendimiento en tareas generales de generación o conversación puede degradarse respecto al Qwen2.5-3B-Instruct original.
- Riesgo de alucinación: como todo LLM, puede generar respuestas incorrectas; el bucle de búsqueda mitiga pero no elimina este riesgo.
- Dependencia de componentes externos: el rendimiento reportado requiere el retriever `intfloat/e5-base-v2`, un índice de Wikipedia congelado y el runner de herramientas GrepSeek; sin ellos, el modelo no reproduce los resultados.
- Solapamiento de splits: el test comparte 190 preguntas con dev875 (incluidas las 125 de Bamboogle), lo que puede inflar ligeramente las métricas reportadas.
- Rendimiento bajo en MuSiQue (F1 0,193 en test), lo que indica dificultades en preguntas multi-salto complejas.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del heredado de Qwen2.5.
- Longitud de contexto no documentada en la información proporcionada.
- Solo 21 descargas y 0 likes: modelo con validación comunitaria muy limitada.
- El checkpoint corresponde al paso 160 de 200; no se documenta el rendimiento de los pasos restantes.

## Enlaces

- Hugging Face: https://huggingface.co/guosss/CIPO-Qwen2.5-3B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Retriever utilizado en la evaluación: https://huggingface.co/intfloat/e5-base-v2
- Licencia: archivo LICENSE y NOTICE en el repositorio del modelo
- Paper, blog, repositorio de código o demo de CIPO o GrepSeek: no disponibles en la información proporcionada
