# AntonDergunov/task-icon-encoder-e5-large-v2

## Resumen

Task icon encoder, e5-large (v2) es un modelo de embeddings de frases (encoder bi-codificador) desarrollado por AntonDergunov que asigna un icono de Material Symbols a una tarea de una lista de pendientes a partir de su significado. Se construye sobre `intfloat/multilingual-e5-large` (arquitectura transformer tipo XLM-R, 560 millones de parámetros, 1024 dimensiones de embedding) y se ha afinado como dual encoder para hacer recuperación sobre un catálogo cerrado de 2.862 iconos. El modelo se distribuye en formato ONNX con pesos fp16.

El problema que resuelve es la selección automática de iconos en interfaces de gestión de tareas y agendas: en lugar de reglas heurísticas o mapeos manuales de categorías, el modelo codifica el título de la tarea (y opcionalmente su encabezado padre) y lo compara por similitud coseno contra vectores de iconos precalculados. Es la primera etapa de un pipeline de dos fases: este encoder recupera los 20 iconos más probables y un cross-encoder (`task-icon-reranker-mminilm`) los reordena.

Es relevante porque demuestra un caso de uso muy concreto de recuperación semántica multilingüe (10 idiomas) con un catálogo cerrado y desplegable en CPU mediante ONNX Runtime. Se trata de un checkpoint de investigación, no un modelo de producción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-R (base: `intfloat/multilingual-e5-large`), dual encoder para recuperación |
| Parametros totales | ~560 millones (heredados de multilingual-e5-large; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (truncación configurada en el ejemplo de uso); el modelo base soporta hasta 512 |
| Tipos de cuantizacion | fp16 en los pesos ONNX; entradas y salidas en fp32. No se documentan otras cuantizaciones |
| Idiomas soportados | en, es, ru, de, fr, pt, it, zh, ja, pl |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_fp16.onnx`), más `tokenizer.json` (SentencePiece XLM-R), `bundle/dense.npy` (matriz de iconos fp16 `[2862, 1024]`, L2-normalizada), `bundle/names.txt`, `bundle/docs.jsonl` y `bundle/manifest.json` |

## Arquitectura y entrenamiento

El modelo es un dual encoder construido sobre `intfloat/multilingual-e5-large`, un transformer XLM-R de ~560 millones de parámetros con embeddings de 1024 dimensiones. El encoder procesa el texto de la consulta con el prefijo `query: ` y produce un vector mediante mean pooling sobre tokens seguido de normalización L2. Los iconos se representan con vectores precalculados a partir de descripciones textuales de cada glifo, generadas por un LLM a partir de la imagen renderizada del icono, sin usar su nombre. La recuperación se hace por similitud coseno contra los 2.862 vectores del catálogo. El pipeline usa dos vistas de consulta (título solo y `padre: título`) y fusiona por máximo.

El entrenamiento parte de un pool de aproximadamente 13.000 tareas de lista de pendientes con etiquetas generadas por un LLM juez (Gemini) que puntúa qué iconos encajan con cada tarea en una escala 3/2/1. El pool combina tareas sintéticas escritas por un LLM, tareas del dataset MS-LaTTE (MIT) y traducciones al español y al ruso con reescrituras de registro. Se usó aprendizaje activo para seleccionar más tareas a etiquetar. La pérdida es un InfoNCE multi-positivo ponderado por las notas, complementada con destilación a partir de un LLM que reordenaba el top 20 del modelo examinando las imágenes de los glifos.

## Capacidades

- Codificación de texto multilingüe en 10 idiomas (en, es, ru, de, fr, pt, it, zh, ja, pl) con embeddings de 1024 dimensiones.
- Recuperación semántica sobre un catálogo cerrado de 2.862 iconos de Material Symbols, con puntuación por similitud coseno.
- Fusión de dos vistas de consulta (título de tarea y `padre: título`) mediante máximo de puntuaciones.
- Puntuación de confianza basada en el estadístico z (`(max − mean) / std`) de las puntuaciones fusionadas, con umbral configurable en el manifiesto para ocultar un icono cuando casi nada encaja.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integración con un cross-encoder de reordenación (`task-icon-reranker-mminilm`) sobre el top 20 recuperado.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión: es exclusivamente un encoder de similitud de frases.

## Casos de uso

- Asignación automática de iconos en aplicaciones de listas de tareas: el modelo recibe el título de la tarea y devuelve el icono más probable por similitud coseno. Es adecuado porque el catálogo es cerrado (2.862 iconos) y la inferencia en CPU es rápida con ONNX Runtime.
- Planificación de agendas y calendarios: integrado como primera etapa de un pipeline de dos fases (encoder + reranker), permite que una agenda muestre iconos coherentes con el contenido de cada evento sin reglas manuales.
- Búsqueda de iconos por descripción en editores de interfaz: un desarrollador escribe "dentista" o "factura" y el modelo recupera los iconos de Material Symbols semánticamente más cercanos, útil para selectores de iconos en herramientas de diseño.
- Clasificación de tareas multilingüe: al soportar 10 idiomas, permite que una misma aplicación asigne iconos a tareas escritas en español, ruso, chino o japonés sin modelos separados por idioma.
- Enrutamiento de tareas por categoría en asistentes personales: la puntuación de confianza (estadístico z con umbral) permite decidir cuándo mostrar un icono y cuándo dejarlo en blanco, evitando asignaciones forzadas.
- Investigación en recuperación semántica de catálogos cerrados: sirve como referencia para estudiar dual encoders con etiquetas generadas por LLM juez, aprendizaje activo y destilación con reranker multimodal.
- Demo o prototipo en entornos sin GPU: el formato ONNX fp16 con `CPUExecutionProvider` permite desplegar el modelo en servidores modestos o en el navegador mediante ONNX Runtime Web.

## Benchmarks y rendimiento

Evaluación sobre 3.230 tareas de desarrollo reservadas, con etiquetas generadas por LLM juez (etiquetas "silver", no humanas):

| Modelo / configuración | nDCG@5 | hit@1 |
|---|---|---|
| Este encoder, dos vistas fusionadas por máximo | 0,661 | 0,782 |
| Este encoder + reranker sobre el top 20 | 0,679 | 0,812 |
| Encoder intermedio anterior (título y padre como un solo texto) | 0,612 | 0,714 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,1 GB; los pesos ONNX en fp16 son del orden de 1,1 GB, por lo que la inferencia cabe holgadamente en CPU con unos pocos GB de RAM.
- GPU recomendadas: no requiere GPU. Cualquier GPU con al menos 2 GB de VRAM puede ejecutarlo, pero el caso de uso previsto es CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (probado con `CPUExecutionProvider` y `ORT_ENABLE_BASIC`; se advierte que la fusión de layer-norm de onnxruntime 1.27 no puede cargar este grafo fp16), junto con la librería `tokenizers` de Hugging Face para la tokenización. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al procesar una consulta por llamada sin padding y con truncación a 64 tokens, la latencia esperada en CPU es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Task icon encoder, e5-large (v2) | ~560 M | 64 tokens (truncado en uso) | Recuperación de iconos Material Symbols (2.862 clases) | MIT | Hugging Face, ONNX |
| `intfloat/multilingual-e5-large` (base) | ~560 M | 512 tokens | Embeddings multilingües generales | MIT | Hugging Face |
| `task-icon-reranker-mminilm` (reranker del mismo autor) | no disponible | no disponible | Reordenación del top 20 de iconos | no disponible | Hugging Face |
| `task-icon-encoder-e5-large-interim` (versión anterior) | ~560 M | no disponible | Recuperación de iconos (versión previa) | no disponible | Hugging Face |

El modelo base multilingual-e5-large es la alternativa genérica para embeddings multilingües, pero no está especializado en el catálogo de iconos ni incluye los vectores precalculados. El reranker es complementario, no sustituto. No se dispone de comparativas con otros encoders especializados en selección de iconos.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento y evaluación provienen de jueces LLM ("silver labels"); las etiquetas humanas aún se están recogiendo, por lo que las métricas pueden no reflejar el rendimiento real con anotación humana.
- Es un checkpoint de investigación (2026-12-19): el autor advierte de que la investigación sigue en curso y de que un modelo mejor puede reemplazarlo; recomienda fijar una revisión si se depende de él.
- El catálogo de iconos está limitado a los nombres de Material Symbols en `bundle/names.txt`, menos los glifos rechazados en una revisión manual; no cubre otros conjuntos de iconos.
- La truncación a 64 tokens en el ejemplo de uso puede perder información en títulos de tarea largos.
- La fusión por máximo de dos vistas y el umbral de confianza están calibrados para el caso de uso de agendas; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: al ser un modelo de recuperación sobre un catálogo cerrado, siempre devuelve un icono del catálogo; la puntuación de confianza (estadístico z) es el único mecanismo para detectar que ninguno encaja, y el umbral del manifiesto es deliberadamente bajo.
- Licencia MIT para el modelo, pero los iconos son Material Symbols de Google (Apache 2.0) y el modelo base es multilingual-e5-large de intfloat (MIT); hay que respetar ambas licencias en uso comercial.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos sintéticos y traducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonDergunov/task-icon-encoder-e5-large-v2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Versión intermedia anterior: https://huggingface.co/AntonDergunov/task-icon-encoder-e5-large-interim
- Reranker: https://huggingface.co/AntonDergunov/task-icon-reranker-mminilm
- Proyecto agentic-org-planner: https://github.com/anton-dergunov/agentic-org-planner
- Material Symbols (Google Fonts): https://fonts.google.com/icons
- Dataset MS-LaTTE: https://github.com/microsoft/MS-LaTTE
