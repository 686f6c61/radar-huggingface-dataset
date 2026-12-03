# Jack123236/Cairn-9B

## Resumen

Cairn-9B es un modelo de decisión multimodal construido a partir de Qwen/Qwen3.5-9B por el autor Jack123236. A diferencia de un modelo generativo convencional, Cairn-9B no produce texto libre: devuelve probabilidades sobre opciones predefinidas (`choice`), una probabilidad de respuesta afirmativa (`noul`) y una distribución sobre niveles ordenados (`score`). Esta formulación lo orienta a tareas de clasificación, ranking y evaluación estructurada sobre entradas de texto e imagen.

El modelo conserva la arquitectura subyacente de Qwen3.5-9B, con 8.392.695.024 parámetros totales según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 69,0 GB y requiere código personalizado (`custom_code`) para su carga, ya que incluye un motor de inferencia propio (`D3Engine`) en lugar de un pipeline estándar de Transformers.

Su relevancia actual reside en la propuesta de un "modelo de decisión" como categoría separada de los LLM generativos: en lugar de pedir al modelo que redacte una respuesta, se le presentan estados y preguntas con criterios discretos, y el modelo emite una distribución de probabilidad calibrada. La evaluación pública reportada por el autor es un único índice compuesto (Decision Index Public Vision 0.3 = 80,53 sobre 12.210 peticiones), sin desglose por tarea ni comparación con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch, requiere custom_code) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que Cairn-9B se basa en Qwen/Qwen3.5-9B mediante fine-tuning y que es multimodal (texto e imagen). No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o supervisión específica para calibrar las salidas probabilísticas. Tampoco se detalla si la arquitectura interna introduce cabezas adicionales para `choice`, `noul` y `score`, aunque la naturaleza de las salidas (distribución sobre opciones, probabilidad binaria y distribución sobre niveles ordenados) sugiere cabezas de clasificación específicas sobre el backbone de Qwen3.5-9B.

La innovación técnica destacable es la interfaz de decisión: el motor `D3Engine` recibe un `state` (texto o imagen), un diccionario de `questions` con tipo (`choice`, `noul`, `score`), instrucciones y criterios, y devuelve respuestas estructuradas con probabilidades. El repositorio incluye código de inferencia propio, por lo que no es compatible con pipelines estándar sin cargar dicho código.

## Capacidades

- Clasificación por elección múltiple: devuelve probabilidades sobre las opciones definidas en `criteria`.
- Decisión binaria: emite una probabilidad afirmativa (`noul`) para preguntas de sí/no.
- Puntuación ordinal: genera una distribución sobre niveles ordenados (`score`), útil para escalas tipo Likert o grading.
- Procesamiento multimodal: acepta entradas de texto e imagen según los tags del repositorio.
- Salidas calibradas: al devolver distribuciones en lugar de texto, facilita umbrales y agregación downstream.
- Integración mediante motor propio: API `D3Engine` con métodos de inferencia y cierre de recursos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Moderación de contenido con criterios discretos: definir categorías (aceptable, límite, inaceptable) y usar la distribución de `choice` para priorizar revisiones humanas según la confianza del modelo.
- Triaje de tickets de soporte: presentar cada ticket como `state` y preguntar por categoría, urgencia (`score`) y necesidad de escalado (`noul`), aprovechando las salidas probabilísticas para enrutar automáticamente.
- Evaluación automática de respuestas generadas: usar `score` para puntuar calidad, relevancia o corrección de un texto respecto a una rúbrica ordinal, con distribución que refleja incertidumbre.
- Verificación de hechos binaria: formular afirmaciones como preguntas `noul` para obtener una probabilidad de veracidad que alimente un pipeline de filtrado.
- Análisis de imágenes en control de calidad: clasificar imágenes industriales o documentos escaneados en categorías predefinidas y devolver niveles de severidad mediante `score`.
- Encuestas y anotación asistida: convertir ítems de cuestionario en preguntas `choice` o `score` para obtener distribuciones agregables estadísticamente.
- Enrutamiento en sistemas RAG: decidir si un documento recuperado es suficiente (`noul`) o seleccionar entre varias fuentes (`choice`) antes de invocar un generador.

## Benchmarks y rendimiento

| Suite | Índice | Peticiones |
|---|---:|---:|
| Decision Index Public Vision 0.3 | 80,53 | 12.210 |

No se han publicado resultados desglosados por tarea (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y del motor `D3Engine`; se recomienda al menos 24 GB para margen operativo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con batch pequeño.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB) en fp16 con batch reducido; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: el repositorio proporciona su propio motor (`D3Engine`) con dependencias en `inference/README.md`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Cairn-9B | 8,39 B | no disponible | Probabilidades sobre opciones, binaria y ordinal | Apache 2.0 | Hugging Face (custom_code) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Texto generativo | según modelo base | Hugging Face |
| Modelos de clasificación tipo BERT/RoBERTa | 0,1–0,4 B | 512 tokens típicamente | Logits de clasificación | variable | Hugging Face |

No se dispone de comparaciones publicadas con modelos de decisión equivalentes; la categoría es poco común y no se han identificado alternativas directas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset ni procesos de mitigación; el riesgo de sesgo heredado de Qwen3.5-9B y del corpus de fine-tuning es indeterminado.
- El riesgo de alucinación se traslada a las probabilidades: una distribución de `choice` puede ser incorrecta pero confiada; no debe interpretarse como verdad objetiva sin validación.
- Idiomas soportados no declarados: no se garantiza un rendimiento uniforme fuera del inglés.
- Longitud de contexto no disponible: no se puede planificar el uso con entradas largas sin pruebas empíricas.
- Requiere `custom_code` y el motor `D3Engine`: no es un modelo estándar de Transformers, lo que complica el despliegue en infraestructuras existentes.
- El único benchmark publicado es un índice compuesto propio (80,53) sin desglose ni comparación externa, por lo que no permite evaluar capacidades específicas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene revisar.
- Repositorio de 69,0 GB y solo 75 descargas: ecosistema pequeño, poca validación comunitaria y riesgo de mantenimiento del código de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jack123236/Cairn-9B
- Dataset de resultados: https://huggingface.co/datasets/Jack123236/Cairn-9B-Results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
