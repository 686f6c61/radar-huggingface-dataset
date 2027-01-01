# Lucasjwanderson/rock-judge

## Resumen

Rock Judge es un modelo de clasificación de texto derivado de google/gemma-3-1b-it, desarrollado por Lucasjwanderson, que responde a una pregunta muy concreta: "¿qué le gana a una piedra?". Dadas dos cosas, devuelve un único número: positivo si la primera vence a la segunda y negativo si pierde. No es un modelo conversacional ni un asistente general, sino un juez especializado en comparaciones dentro de un juego de tipo piedra-papel-tijera extendido.

El modelo parte de Gemma 3 1B instruct y se afina con LoRA sobre 1.025 enfrentamientos etiquetados a mano. Posteriormente se cuantiza a 4 bits, se reduce el vocabulario de 262.144 a 96.933 tokens (solo entrada en minúsculas), se recorta el contexto a 512 tokens y se sustituye la salida de texto libre por una puntuación escalar. El resultado se distribuye en formato ONNX segmentado en piezas de 32 MB listadas en `parts.json`, con un total de repositorio de 0,5 GB.

Su relevancia es acotada: sirve como ejemplo de destilación de un LLM en un clasificador binario de dominio muy restringido, y como referencia para evaluar cuánto se puede recortar un modelo base sin perder la utilidad de la tarea. En los enfrentamientos reservados para prueba acierta 73 de 80, frente a los 47 de 80 del modelo original cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-3-1b-it, adaptada mediante LoRA y condensada a clasificador escalar |
| Parametros totales | No disponible (modelo base de 1B de parametros; no se detalla el recuento tras ajuste y recorte) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 4 bits |
| Idiomas soportados | No disponible (el model card indica solo entrada en minúsculas; no explicita lista de idiomas) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | ONNX, dividido en piezas de 32 MB listadas en `parts.json` |

## Arquitectura y entrenamiento

El modelo es una versión modificada y recortada de Gemma 3 1B instruct. Se afinó con LoRA sobre 1.025 enfrentamientos etiquetados manualmente por el autor. Tras el ajuste se aplicó cuantización a 4 bits, se redujo el vocabulario de 262.144 a 96.933 tokens aceptando únicamente entrada en minúsculas, se limitó la ventana de contexto a 512 tokens y se reemplazó la salida textual por una única puntuación numérica.

No se detalla el número de tokens de entrenamiento, la composición del dataset más allá de los 1.025 ejemplos etiquetados, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica principal es el propio proceso de condensación: convertir un modelo de chat de 1B en un clasificador de salida escalar para una tarea muy acotada, consiguiendo una mejora de rendimiento notable (73/80 frente a 47/80 del original cuantizado a 4 bits) con un footprint reducido a 0,5 GB.

## Capacidades

- Clasificación de pares: recibe dos elementos y devuelve un único número con signo (positivo si el primero vence al segundo, negativo si pierde).
- Especialización en reglas de un juego tipo "qué le gana a una piedra".
- Inferencia en formato ONNX segmentado en bloques de 32 MB.
- No soporta chat ni generación de texto libre.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (solo se menciona entrada en minúsculas).
- No se reportan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Motor de arbitraje de un juego "qué le gana a una piedra": el modelo devuelve directamente el ganador de cada enfrentamiento, encajando en la lógica de un juego de tipo piedra-papel-tijera extendido sin necesidad de reglas manuales.
- Prototipado de juegos y demos: al ocupar 0,5 GB en formato ONNX, puede embeberse en aplicaciones locales o en el navegador para validar mecánicas de comparación.
- Evaluación de destilación de LLM: sirve como estudio de caso para medir cuánto se puede recortar un Gemma 3 1B (vocabulario, contexto, salida) manteniendo precisión en una tarea binaria concreta.
- Benchmark de clasificadores ligeros: la comparación 73/80 frente a 47/80 permite analizar el impacto del ajuste LoRA frente a la cuantización sin ajuste.
- Juguetes educativos y bots de trivia con temática de juego: útil como componente de un bot que da una respuesta determinista y rápida a comparaciones recurrentes.
- Filtrado rápido en pipelines de datos de juego: como clasificador de puntuación simple, puede etiquetar pares de elementos en datasets o en la generación de partidas sintéticas.
- Ejemplo didáctico de despliegue ONNX: por el troceado en partes de 32 MB, resulta adecuado para practicar cargas parciales y despliegue en entornos con memoria limitada.

## Benchmarks y rendimiento

| Metrica | Rock Judge | Gemma 3 1B 4-bit original |
|---|---|---|
| Aciertos en enfrentamientos reservados | 73 / 80 | 47 / 80 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en formato ONNX con cuantización a 4 bits; la memoria necesaria en inferencia será del orden de unos cientos de MB, aunque no se especifica cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente en teoría; no se indican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por el tamaño reducido (0,5 GB) debería caber incluso en iGPU y en GPU de gama baja; no se da lista explícita.
- Opciones de despliegue: ONNX Runtime; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tarea) | Licencia | Formato |
|---|---|---|---|---|---|
| Rock Judge | No disponible (base 1B) | 512 tokens | 73/80 en enfrentamientos reservados | Gemma Terms of Use | ONNX 4-bit |
| google/gemma-3-1b-it (4-bit) | 1B | No disponible en esta ficha | 47/80 en los mismos enfrentamientos | Gemma Terms of Use | No disponible |
| Modelos comparables adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas del entrenamiento son la opinión de un único autor: no existe validación independiente de las reglas del juego.
- El modelo siempre elige un ganador, incluso cuando la pregunta no tiene sentido, lo que favorece salidas erróneas en entradas absurdas.
- Ventana de contexto muy corta (512 tokens), insuficiente para descripciones largas.
- Solo acepta entrada en minúsculas; el texto en mayúsculas o con normalización distinta puede degradar la precisión.
- No permite chat ni generación de texto: la salida es un número, lo que limita su uso fuera de la tarea de comparación.
- Licencia Gemma Terms of Use: hay que revisar las condiciones de uso comercial y de redistribución en ai.google.dev/gemma/terms.
- No se documenta mitigación de sesgos; el modelo hereda los sesgos del corpus de Gemma 3 1B y de las etiquetas del autor.
- Riesgo de alucinación en el sentido de que la puntuación no refleja una certeza calibrada: el modelo emite valor igualmente para entradas no válidas.
- Dataset de entrenamiento pequeño (1.025 ejemplos): riesgo de sobreajuste a los enfrentamientos vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasjwanderson/rock-judge
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
