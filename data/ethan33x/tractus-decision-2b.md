# Ethan33X/Tractus-decision-2B

## Resumen

Tractus-decision-2B es un modelo de decisión de 1.881.825.088 parámetros (aproximadamente 1,88B) desarrollado por Ethan33X, obtenido mediante post-entrenamiento del modelo base Qwen/Qwen3.5-2B-Base. Su propósito no es la generación de texto libre, sino resolver tareas de decisión tipada: dado un estado de entrada (texto, JSON estructurado, tablas o contexto multimodal) y un conjunto de opciones candidatas, devuelve probabilidades calibradas sobre cada opción en una única pasada hacia delante, sin generar tokens.

El modelo se enmarca en la familia Tractus, presentada en el paper arXiv:2611.40633 como modelos fundacionales de decisión de doble modo con deliberación guiada por temperatura. La variante de 2B se posiciona en el régimen de operación recomendado por debajo de 4B, donde el modo de decisión directa (system-one) es el comportamiento principal. Emplea la arquitectura qwen3_5_text heredada del modelo base y está orientado a tareas de clasificación, calibración y enrutamiento.

Su relevancia actual radica en que sustituye el coste de decodificación autoregresiva por una inferencia de una sola pasada, lo que reduce latencia y elimina fallos de parseo en pipelines de decisión. La licencia es modified-mit (variante de MIT modificada) y el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder, heredada de Qwen/Qwen3.5-2B-Base) |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el paper evalúa la variante de 9B a 262.144 tokens; para 2B no se especifica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | modified-mit (licencia "other", nombre modified-mit) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,8 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base, un transformer decoder de la familia Qwen3.5, y se post-entrena como modelo de decisión de una sola pasada. En lugar de producir una secuencia de tokens de razonamiento, la cabeza del modelo se orienta a emitir distribuciones de probabilidad sobre un conjunto finito de opciones candidatas, con el objetivo de que esas probabilidades estén calibradas. La model card lo describe como un modelo de decisiones tipadas (typed-decisions) con capacidades multimodales, de clasificación, calibración y routing.

El entrenamiento se apoya en el dataset Decision Index 0.3 (Ethan33X/tractus-decision-index-0.3) y en el marco Tractus descrito en arXiv:2611.40633, que introduce deliberación guiada por temperatura y un modo dual (decisión directa frente a escalado a razonamiento). La model card menciona componentes como Thermostasis para la calibración de probabilidades y un mecanismo de rescate denominado Ratchet en las variantes mayores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO para esta variante de 2B.

## Capacidades

- Decisión tipada en una sola pasada: devuelve probabilidades calibradas sobre opciones candidatas con 0 tokens generados en el régimen recomendado (por debajo de 4B).
- Clasificación y calibración: produce estimaciones de probabilidad con métricas de error de calibración (ECE) reportadas por el autor.
- Routing y enrutamiento: selección entre opciones o rutas alternativas en pipelines.
- Entrada multimodal: la model card declara contexto multimodal además de texto y JSON/tablas estructurados.
- Manejo de estados estructurados: acepta JSON y tablas como entrada de estado.
- Razonamiento causal: evaluado en el benchmark JevBench 231.
- Sin soporte declarado de tool calling ni function calling en la información disponible.
- Sin soporte declarado de agentes multi-paso ni modo thinking explícito en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo language.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el texto del usuario y un conjunto de categorías o colas de destino, y devuelve la probabilidad de cada una en una sola pasada, lo que permite decidir el enrutamiento con latencia mínima y sin generación de texto.
- Clasificación de tickets y correos: dado un mensaje y un conjunto de etiquetas predefinidas, el modelo emite probabilidades calibradas que pueden umbralizarse para asignar prioridad o departamento en un sistema de gestión.
- Selección de herramientas o APIs en pipelines: con un estado en JSON y una lista de endpoints candidatos, el modelo puntúa cada opción; es adecuado porque evita la decodificación y los fallos de parseo asociados a modelos generativos.
- Moderación y triaje de contenido: clasificación binaria o multiclase de entradas de texto con probabilidades calibradas, útil para fijar umbrales de revisión humana.
- Decisión sobre datos tabulares: con una tabla o registro estructurado como estado y opciones de acción (aceptar, rechazar, escalar), el modelo devuelve la distribución de decisión en una pasada.
- Evaluación de relevancia en búsqueda y recomendación: puntuar pares consulta-documento u opciones de ranking con probabilidades calibradas, aprovechando el modo de decisión directa.
- Componente de decisión en sistemas con restricciones de latencia: al resolver en una sola pasada y sin tokens generados, encaja en bucles de control o agentes donde cada milisegundo cuenta.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Tractus-decision-2B |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 29,27 |
| Decision Index 0.3 | Balanced Raw Accuracy | 46,83 |
| JevBench 231 | Overall Accuracy (Single-Pass Tractus-decision) | 69,26 |

La model card incluye además resultados de las variantes de 9B y 4B frente a APIs comerciales y a Qwen3.5, pero no se aportan cifras equivalentes para la variante de 2B en esos conjuntos. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB solo para los pesos, más memoria para el estado de activaciones y el contexto; en la práctica, entre 5 y 8 GB según longitud de entrada y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB, más overhead de activaciones (los formatos de cuantización no están especificados por el autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090; en entornos de servidor, A100, H100 y L40S son sobredimensionadas para este tamaño pero válidas para alto throughput.
- Despliegue: al ser un modelo de transformers con pesos safetensors, puede servirse con vLLM, TGI o Hugging Face transformers; llama.cpp y Ollama requerirían conversión a GGUF, no confirmada en la información disponible.
- Latencia y throughput: no se han publicado cifras específicas para la variante de 2B; la model card reporta para la variante de 9B una latencia mediana de 47,4 ms por elemento en el modo de decisión directa, referencia que no debe extrapolarse directamente al modelo de 2B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-decision-2B | ~1,88B | no disponible | Decisión de una pasada, calibrada | modified-mit | Hugging Face |
| Qwen/Qwen3.5-2B-Base | ~2B | no disponible | Generación de texto base | según Qwen3.5 | Hugging Face |
| Tractus-decision-4B | ~4B (según model card) | no disponible | Decisión de una pasada | modified-mit | Hugging Face (familia Tractus) |
| Tractus-decision-9B | ~9B (según model card) | 262.144 tokens (evaluación) | Decisión de una pasada y modo dual | modified-mit | Hugging Face (familia Tractus) |

La comparación directa con APIs comerciales (Gemini Decision 1, GPT-6 Luna, Gemini 3.5 Flash-Lite, TypeSafe Jev 1.14) solo está documentada en la model card para las variantes de 9B y 4B, no para la de 2B. No se dispone de comparativas con otros modelos de decisión de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado.
- Al ser un modelo de decisión y no generativo, no es adecuado para tareas de generación de texto libre, resumen o diálogo abierto.
- Riesgo de calibración deficiente fuera de la distribución del dataset Decision Index 0.3; las probabilidades deben validarse en el dominio de producción antes de fijar umbrales.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de mitigación de sesgo.
- La licencia modified-mit es una variante de MIT; deben revisarse sus términos concretos antes de uso comercial, ya que no es una licencia MIT estándar.
- No se especifica la longitud de contexto soportada para esta variante, lo que limita la planificación de entradas largas.
- No hay información sobre tool calling ni soporte de agentes; no debe asumirse su disponibilidad.
- El modelo tiene 0 likes y 463 descargas en el momento de la ficha, lo que indica una adopción todavía muy limitada y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-decision-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Referencia de puntuaciones de APIs comerciales citada en la model card: https://www.datacamp.com/blog/gemini-decision-1
