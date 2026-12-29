# dreamtensor/zils-lite-1229a

## Resumen

zils-lite-1229a es un modelo de decisión (decision model) desarrollado por dreamtensor para el pool Zils d3-lite. Se construye como un fine-tune derivado de d3-lite y de Qwen/Qwen3.5-0.8B, y emplea el tokenizador, el prompt y el mecanismo de lectura (readout) de vllm-sr/d3-lite para responder preguntas de sí/no, de elección entre opciones y de puntuación. Su propósito no es la generación abierta de texto, sino producir decisiones etiquetadas y calibradas sobre entradas estructuradas.

El modelo parte de joamCriff123/zils-lite-l1226a y se ha afinado durante 625 pasos con objetivos suaves (soft targets) y AdamW, procesando approximately 60 millones de tokens. Los pesos de visión permanecen sin cambios respecto al modelo de partida. Con 852.985.920 parámetros y un repositorio de 1,7 GB, se posiciona como un modelo ligero de ~0,85B, apto para despliegue en hardware modesto.

Su relevancia actual radica en que explora el efecto de entrenar mayoritariamente con ejemplos públicos, evaluando si un modelo pequeño especializado en decisiones puede aportar valor a un pool compartido. La ficha se publica bajo licencia Apache 2.0 y está pensada para investigadores que necesiten evaluar modelos de decisión frente a alternativas de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen/Qwen3.5-0.8B con readout de vllm-sr/d3-lite; pesos de visión sin cambios) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Qwen/Qwen3.5-0.8B, con la particularidad de incorporar el tokenizador, el prompt y el readout de vllm-sr/d3-lite para tareas de decisión. No se dispone de información detallada sobre el número de capas, la dimensión del modelo ni el mecanismo de atención empleado, más allá de la filiación al modelo base y a la familia d3-lite. Los pesos de visión no han sido modificados durante el proceso de fine-tuning.

El entrenamiento consistió en 625 pasos de fine-tuning con objetivos suaves (soft targets) y el optimizador AdamW, sobre aproximadamente 60 millones de tokens. Antes del redondeo a BF16 se duplicó la actualización de los pesos del modelo de lenguaje, de modo que una media ponderada por igual con el modelo de partida aproxima el checkpoint entrenado. Las fuentes de datos son tres: filas de entrenamiento de tasksource/tasksource-jev-typed-decisions marcadas para uso comercial y filtradas por fuente; preguntas generadas a partir de la receta de escritura de Zils con modelos abiertos, incluyendo Qwen, con algunos objetivos suaves procedentes de z3-weekly; y ejemplos de function calling adaptados de Glaive function calling v2, ToolACE y Hermes function calling (Apache 2.0), además de When2Call de NVIDIA (CC BY 4.0), convertidos todos ellos en preguntas de decisión.

## Capacidades

- Respuestas de decisión binaria (sí/no) sobre preguntas formuladas con el prompt de d3-lite.
- Selección entre múltiples opciones (choice) mediante el readout del pool d3-lite.
- Puntuación (score) de entradas según el protocolo del pool.
- Conversión de ejemplos de function calling en preguntas de decisión, lo que permite evaluar si una herramienta debe invocarse en un contexto dado.
- Peso del modelo de lenguaje afinado; los pesos de visión se conservan del modelo base, aunque no se documentan capacidades vision específicas más allá de su presencia.
- No es un modelo de generación abierta de texto: la salida se limita al formato de decisión definido por el readout.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de llamadas a herramientas (tool routing): el modelo puede responder preguntas del tipo "¿debe invocarse esta función con esta entrada?" usando los ejemplos de function calling convertidos a decisiones durante el entrenamiento, lo que resulta adecuado para pipelines de agentes que necesitan una etapa rápida de filtrado.
- Evaluación calibrada de decisiones en pipelines de revisión humana: sirve como primera pasada de puntuación sobre propuestas que luego se escalan a un revisor, dado su diseño orientado a la calibración de probabilidades de decisión.
- Clasificación binaria de contenido moderado: con preguntas de sí/no generadas por la receta de escritura de Zils, puede marcar candidatos que requieran intervención, siempre con revisión humana posterior.
- Selección entre alternativas en motores de recomendación: el modo choice permite elegir una opción entre varias candidatas presentadas en el prompt, útil para desambiguar intenciones en un asistente.
- Puntuación de calidad o relevancia: el modo score puede asignar una puntuación a pares entrada/contexto, por ejemplo para ordenar borradores o candidatos antes de un filtro más costoso.
- Evaluación comparativa en investigación: al haberse entrenado principalmente con ejemplos públicos, es un punto de comparación controlado para medir el impacto de esa estrategia dentro del pool Zils d3-lite.
- Orquestación de agentes multi-paso asistida: al integrar preguntas de decisión sobre si un paso debe ejecutarse, puede actuar como módulo de control intermedio entre el planificador y las herramientas, aunque requiere validación por ser un modelo de ~0,85B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Un modelo de ~0,85B en BF16 ocupa aproximadamente 1,7 GB de pesos (coincide con el tamaño del repositorio); con cuantizaciones de 8 o 4 bits el requisito sería sensiblemente menor, aunque el autor no documenta cuantizaciones compatibles.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, es apto para GPU consumidoras de gama media y alta (por ejemplo RTX 3060 en adelante), aunque no hay datos publicados que lo confirmen para este checkpoint.
- Capacidad en GPU consumidora: sí por tamaño de pesos, pero no hay validación publicada.
- Opciones de despliegue: el modelo usa el tokenizador y el prompt/readout de vllm-sr/d3-lite, por lo que el despliegue debe integrarse con ese protocolo; el autor no documenta frameworks concretos (vLLM, llama.cpp, Ollama, TGI) para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-1229a | 852.985.920 | no disponible | Decision model (sí/no, choice, score) | Apache 2.0 | Hugging Face |
| joamCriff123/zils-lite-l1226a | no disponible | no disponible | Modelo base del que deriva; decisión | no disponible | Hugging Face |
| vllm-sr/d3-lite | no disponible | no disponible | Origen del tokenizador, prompt y readout | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B (según el identificador) | no disponible | Modelo de lenguaje general base | no disponible | Hugging Face |

Los datos de contexto, rendimiento y licencia de los modelos comparables no están disponibles en la información proporcionada, por lo que la comparativa se limita a la relación genealógica entre el modelo y sus bases.

## Limitaciones y advertencias

- El propio autor indica que esta entrega prueba el efecto de entrenar mayoritariamente con ejemplos públicos y que su contribución al pool aún no se ha medido.
- Las etiquetas de decisión pueden sufrir mala calibración según la distribución de evaluación: las probabilidades deben recalibrarse en el dominio de destino.
- Las instrucciones largas, la aritmética y los temas poco frecuentes pueden provocar respuestas incorrectas.
- El entrenamiento incorpora datasets de terceros con condiciones variadas (Apache 2.0, CC BY 4.0 y filas marcadas para uso comercial y filtradas por fuente); aunque la licencia del checkpoint es Apache 2.0, deben revisarse las obligaciones de atribución de los datos de entrenamiento antes de un uso comercial amplio.
- La revisión humana es esencial para decisiones con consecuencias, según señala el autor.
- No hay información sobre sesgos, cobertura idiomática ni longitud de contexto efectiva.
- No debe emplearse como modelo generativo generalista: su salida y su prompt están pensados para el protocolo de decisión del pool d3-lite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dreamtensor/zils-lite-1229a
- Modelo base de partida: https://huggingface.co/joamCriff123/zils-lite-l1226a
- Origen de tokenizador, prompt y readout: https://huggingface.co/vllm-sr/d3-lite
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Receta de escritura de Zils: https://github.com/ooo-hq/zils
- z3-weekly: https://huggingface.co/zils-ai/z3-weekly
- Dataset tasksource/jev typed decisions: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset When2Call de NVIDIA: https://huggingface.co/datasets/nvidia/When2Call
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
