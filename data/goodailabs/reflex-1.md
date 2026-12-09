# Goodailabs/reflex-1

## Resumen

Reflex-1 es un modelo de decisión de 421 millones de parámetros desarrollado por Good AI Labs (publicado en Hugging Face bajo el identificador `Goodailabs/reflex-1`). Su función no es generar texto libre, sino seleccionar una respuesta entre un conjunto dinámico de candidatos: recibe un estado textual, una pregunta y una lista de opciones, y devuelve la opción elegida junto con una distribución de probabilidad sobre todas ellas en un único paso hacia delante. Esto lo sitúa en la categoría de modelos de clasificación y enrutamiento, no en la de LLM generativos.

La arquitectura es un doble codificador (dual-encoder): un codificador de contexto grande derivado de ModernBERT-Large-Instruct (394,8 M de parámetros, 28 capas, 1.024 dimensiones ocultas) y un codificador de candidatos pequeño derivado de all-MiniLM-L6-v2 (22,7 M de parámetros, 6 capas, 384 dimensiones). Una cabeza de puntuación combina ambas representaciones mediante similitud coseno escalada más una corrección aprendida con atención cruzada sobre el conjunto de candidatos.

Su relevancia actual radica en que ofrece una interfaz única para clasificación de texto, enrutamiento de herramientas y selección de acciones sin necesidad de reentrenar la cabeza por cada conjunto de etiquetas: las opciones pueden cambiar en cada petición. El modelo está publicado con licencia Apache 2.0, solo en inglés, y con pesos en safetensors FP32 (1,68 GB) más una exportación a ONNX para inferencia en CPU sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-encoder (transformer bidireccional) con cabeza de puntuación por similitud coseno y atención cruzada sobre candidatos |
| Parametros totales | 420.778.369 (421 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; exportación ONNX disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP32, 1,68 GB), ONNX |

## Arquitectura y entrenamiento

Reflex-1 se compone de cuatro bloques. El codificador de contexto (394.781.696 parámetros) tiene 28 capas transformer bidireccionales, 1.024 dimensiones ocultas y 16 cabezas de atención, con atención local y una capa de atención global cada tres capas; procesa conjuntamente el estado y la pregunta en una sola pasada. El codificador de candidatos (22.713.216 parámetros) tiene 6 capas, 384 dimensiones y 12 cabezas, y produce una representación por candidato mediante pooling medio enmascarado. Una proyección afín de 384 a 1.024 dimensiones (394.240 parámetros) alinea los vectores de candidato con el espacio de contexto. La cabeza de puntuación (2.889.218 parámetros) aplica una transformación al contexto, calcula puntuaciones coseno escaladas y añade una corrección aprendida mediante una ruta de evidencia de 256 dimensiones con atención cruzada de cuatro cabezas y una capa transformer de cuatro cabezas sobre el conjunto de candidatos de cada pregunta. Un softmax devuelve la distribución de probabilidad sobre las opciones suministradas.

El modelo parte de dos modelos base preentrenados (answerdotai/ModernBERT-Large-Instruct y sentence-transformers/all-MiniLM-L6-v2) y se afina sobre un conjunto de tareas de clasificación y elección múltiple: AG News, SST-5, Emotion, Banking77, BoolQ, Multi-NLI, RACE y SciQ. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles. La innovación principal es la naturaleza dinámica de las etiquetas: al no depender de una cabeza de clasificación fija, el mismo modelo sirve para múltiples conjuntos de candidatos sin reentrenamiento.

## Capacidades

- Selección de una respuesta entre un conjunto dinámico de candidatos, con probabilidades asociadas, en un único paso hacia delante.
- Clasificación de texto con etiquetas definidas en tiempo de inferencia (no fijas en el entrenamiento).
- Enrutamiento de herramientas y selección de acciones: los candidatos pueden ser nombres de herramientas o acciones.
- Manejo de múltiples preguntas sobre un mismo estado, con una distribución independiente por pregunta.
- Soporte de procesamiento por lotes (el `example.py` incluido cubre peticiones individuales y lotes).
- Inferencia en CPU en FP32 por defecto, con opción de CUDA FP32 mediante `model.to("cuda")`.
- Exportación ONNX para ejecución en CPU sin PyTorch.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- No es un modelo generativo: no produce texto libre, ni razonamiento multi-paso, ni tool calling en el sentido de los LLM.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia y un conjunto de categorías (por ejemplo, "duplicate charge", "lost card", "unknown fee"), el modelo devuelve la categoría más probable con su distribución de confianza, útil para triaje automático en atención al cliente.
- Clasificación de intenciones en asistentes conversacionales: con candidatos que cambian según el turno de la conversación, se puede seleccionar la intención del usuario sin reentrenar el modelo para cada nuevo conjunto de intenciones.
- Selección de herramientas en agentes: los candidatos pueden ser las herramientas disponibles en cada momento; el modelo elige la más adecuada a partir del estado y la pregunta, actuando como router de bajo coste delante de un LLM mayor.
- Moderación y etiquetado de contenido: clasificación de textos en categorías configurables (emociones, temas, niveles de riesgo) con un único modelo y etiquetas definidas por petición.
- Análisis de encuestas y reseñas: elección entre niveles de sentimiento (SST-5) o emociones (Emotion) con probabilidades por clase, aprovechando los resultados declarados en esos conjuntos.
- Preguntas de comprensión y verificación: selección entre opciones de respuesta en tareas tipo BoolQ, RACE o SciQ, útil en pipelines de evaluación de conocimiento o de control de calidad de respuestas.
- Despliegue en entornos con recursos limitados: al ser un modelo de 421 M de parámetros con exportación ONNX, puede ejecutarse en CPU para decisiones de baja latencia sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente; subconjuntos de evaluación reservados):

| Dataset | Subconjunto evaluado | Métrica | Valor |
|---|---|---|---|
| AG News | 500 casos (test) | Accuracy (%) | 93,0 |
| SST-5 | 500 casos (test) | Accuracy (%) | 59,8 |
| Emotion | 500 casos (validation) | Accuracy (%) | 91,6 |
| Banking77 | 495 casos (test) | Accuracy (%) | 92,93 |
| BoolQ | 202 casos (validation) | Accuracy (%) | 84,65 |
| Multi-NLI | 500 casos (validation_matched) | Accuracy (%) | 87,2 |
| RACE | 500 casos (validation) | Accuracy (%) | 57,4 |
| SciQ | 128 casos (validation) | Accuracy (%) | 96,09 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas de latencia o throughput.

## Requisitos de hardware

- Pesos FP32 de 1,68 GB; el repositorio completo ocupa 5,1 GB (incluye dos tokenizadores, implementación de Transformers y exportación ONNX).
- VRAM estimada para inferencia en FP32: en torno a 2 GB, suficiente para prácticamente cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) y también para CPU.
- Inferencia por defecto en CPU FP32; `model.to("cuda")` habilita CUDA FP32. No se documentan variantes cuantizadas (INT8, FP16, GGUF).
- Despliegue: Transformers con `trust_remote_code=True` (probado con torch 2.8.0, transformers 5.17.0 y safetensors 0.8.0) y ONNX Runtime para CPU sin PyTorch.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el modelo requiere código personalizado (`custom_code`) y no es un modelo generativo, por lo que esos motores no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Reflex-1 | 421 M | No disponible | Decisión sobre candidatos dinámicos (dual-encoder) | Apache 2.0 |
| ModernBERT-Large-Instruct (base) | ~395 M | No disponible | Encoder bidireccional para clasificación y recuperación | No disponible |
| all-MiniLM-L6-v2 (base) | ~22,7 M | 256 tokens | Sentence embeddings para similitud | Apache 2.0 |
| Encoders de clasificación tipo BERT-base | ~110 M | 512 tokens | Clasificación con cabeza fija | Apache 2.0 |

No se dispone de comparativas de rendimiento frente a alternativas en la información proporcionada; los modelos base se incluyen por su relación directa con la arquitectura, no como benchmark.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; su uso está acotado a selección entre candidatos.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se calculan sobre subconjuntos reservados pequeños (entre 128 y 500 casos), lo que aumenta la incertidumbre de las cifras.
- Rendimiento notablemente inferior en tareas de razonamiento complejo (RACE 57,4 %, SST-5 59,8 %) frente a tareas de clasificación temática o de intención.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente de las probabilidades en candidatos fuera de distribución.
- La longitud máxima de contexto no está documentada; conviene validar el comportamiento con estados largos antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de código personalizado (`trust_remote_code=True`), lo que implica revisar el código remoto antes de desplegarlo.
- Requiere versiones específicas de librerías (torch 2.8.0, transformers 5.17.0); la compatibilidad con otras versiones no está garantizada.
- No se documentan sesgos conocidos ni procesos de mitigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goodailabs/reflex-1
- Página de investigación de Good AI Labs: https://www.goodailabs.com/research/reflex-1/
- Ejemplo de uso: https://huggingface.co/gai-labs/reflex-1/blob/main/example.py
- Exportación ONNX: https://huggingface.co/gai-labs/reflex-1/blob/main/onnx/README.md
- Demo Chromium Dino: https://www.goodailabs.com/media/reflex-1/preview/chromium-dino-002-clean.mp4
- Modelo base del codificador de contexto: https://huggingface.co/answerdotai/ModernBERT-Large-Instruct
- Modelo base del codificador de candidatos: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
