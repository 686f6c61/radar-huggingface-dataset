# Hellen123456/Tanager-9B

## Resumen

Tanager-9B es un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario Hellen123456, que combina el backbone del modelo base con una cabeza de decisión ("decision readout") para responder preguntas de tipo elección múltiple, sí/no y puntuación ordenada sobre texto e imágenes. No es un modelo generativo de propósito general, sino un modelo de decisión multimodal: se le pasan preguntas estructuradas con criterios explícitos y devuelve probabilidades por opción, una probabilidad de sí o una distribución de puntuaciones.

El modelo tiene 8.392.695.024 parámetros (aproximadamente 8,4 mil millones) según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 69 GB, lo que sugiere que incluye pesos en precisión alta y posiblemente artefactos adicionales de la cabeza de decisión y del código de inferencia personalizado (etiqueta `custom_code`).

Su relevancia actual radica en el enfoque: en lugar de generar texto libre, expone una interfaz de evaluación estructurada que facilita integrar el modelo en pipelines de clasificación, verificación y scoring multimodal con salidas calibradas y comparables. La información pública disponible es escasa y procede casi exclusivamente de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B con cabeza de decisión (decision readout) sobre texto e imágenes |
| Parámetros totales | 8.392.695.024 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone Qwen3.5-9B, un transformer de aproximadamente 8,4 mil millones de parámetros, al que se le añade una cabeza de decisión que transforma las representaciones internas en distribuciones de probabilidad sobre opciones discretas. La model card describe tres modos de consulta: `choice` (probabilidades por opción entre un conjunto de criterios con etiquetas), `noul` (probabilidad de sí) y `score` (distribución de puntuaciones ordenada). El modelo acepta tanto texto como imágenes como entrada, y el ejemplo de uso muestra una pregunta visual con criterios tipo "A: Círculo, B: Triángulo".

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas más allá de la propia cabeza de decisión y el motor de inferencia propietario `D3Engine`. Tampoco se documenta si el entrenamiento fue un fine-tuning supervisado, una destilación o un proceso de calibración de la cabeza sobre el backbone congelado.

## Capacidades

- Evaluación de elección múltiple: devuelve probabilidades por cada opción definida en los criterios de la pregunta.
- Preguntas de sí/no: devuelve una probabilidad de respuesta afirmativa mediante el modo `noul`.
- Puntuación ordenada: genera una distribución de puntuaciones ordenada para tareas de ranking o valoración.
- Procesamiento multimodal: acepta imágenes junto con texto para responder preguntas visuales (el ejemplo de la model card usa una imagen local `example.jpg`).
- Interfaz estructurada de preguntas: permite definir múltiples preguntas en una sola llamada mediante un diccionario de preguntas con tipo, instrucciones y criterios.
- Motor de inferencia propio: la clase `D3Engine` gestiona la carga del modelo, el dispositivo (por ejemplo `cuda:0`) y el cierre de recursos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito (thinking).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación multimodal de imágenes: usar el modo `choice` para asignar una imagen a una categoría entre varias opciones definidas, con probabilidades por clase en lugar de una etiqueta única, lo que permite umbrales de confianza y revisión humana.
- Verificación visual de calidad: plantear preguntas de sí/no (`noul`) sobre imágenes de producto o documentos para detectar defectos, ausencias o inconsistencias en un pipeline de control de calidad.
- Moderación de contenido con criterios explícitos: definir opciones como "seguro", "sospechoso" o "violento" y obtener probabilidades por categoría para decidir el enrutamiento.
- Puntuación de relevancia en búsqueda multimodal: usar el modo `score` para ordenar resultados imagen-texto según su relevancia respecto a una consulta.
- Anotación asistida de datasets: generar distribuciones de probabilidad por opción para preetiquetar datos de entrenamiento y priorizar la revisión manual en los casos de baja confianza.
- Evaluación de respuestas en sistemas RAG: comprobar con preguntas de sí/no si una respuesta generada está respaldada por el contexto o la imagen adjunta.
- Enrutamiento de decisiones en agentes: integrar el modelo como componente de decisión que elige entre un conjunto finito de acciones o herramientas, dado que su salida es una distribución sobre opciones.

## Benchmarks y rendimiento

La model card publica un único resultado de evaluación:

| Suite | Índice | Peticiones |
|---|---:|---:|
| Decision Index Public Vision 0.3 | 75,68 | 12.210 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en esa suite.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,4 mil millones de parámetros, en FP16 se necesitan aproximadamente 17 GB solo para los pesos; en BF16, similar. En cuantización de 8 bits, unos 9 GB; en 4 bits, unos 5 GB (estimaciones teóricas, no confirmadas por el autor).
- El repositorio ocupa 69 GB, lo que sugiere pesos en precisión alta y artefactos adicionales; conviene verificar el tamaño real de los ficheros antes de desplegar.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más si se cuantiza a 8 bits, y en tarjetas de 8-12 GB con cuantización de 4 bits, siempre que el motor `D3Engine` lo permita (no documentado).
- Opciones de despliegue: el autor proporciona el motor `D3Engine` con instrucciones de instalación local en `inference/README.md`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la etiqueta `custom_code` indica que se requiere código propio para cargar el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión multimodal con cabeza de elección). Como referencia del backbone:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Tanager-9B | 8,39 B | no disponible | Apache 2.0 | Hugging Face, 73 descargas |
| Qwen/Qwen3.5-9B (base) | ~9 B (según nombre) | no disponible | no disponible | Hugging Face |
| Alternativas de decisión multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: no hay datos sobre dataset de entrenamiento, idiomas, contexto ni calibración de las probabilidades.
- El modelo requiere código personalizado (`custom_code`, `D3Engine`) para la inferencia; no es directamente compatible con frameworks estándar sin adaptación.
- Riesgo de alucinación y de calibración deficiente: las probabilidades devueltas no están validadas externamente más allá del índice publicado en una única suite.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, que tampoco se detallan.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B para confirmar compatibilidad.
- El modelo tiene 73 descargas y 0 likes, lo que indica una validación comunitaria mínima; no se recomienda para producción crítica sin evaluación propia.
- No se documenta el comportamiento en contextos largos ni el límite de tokens de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hellen123456/Tanager-9B
- Dataset de resultados: https://huggingface.co/datasets/Hellen123456/Tanager-9B-Results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Instrucciones de instalación local: `inference/README.md` dentro del repositorio del modelo
