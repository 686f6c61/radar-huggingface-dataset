# Hansda/karpo-decision-2B-GGUF

## Resumen

karpo-decision-2B-GGUF es la versión cuantizada en formato GGUF del modelo MachinePulseAI/karpo-decision-2B, publicada por el usuario Hansda. Se trata de un modelo de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) especializado en clasificación de texto y toma de decisiones tipadas ("typed decisions") sobre texto, JSON e imágenes. El pipeline declarado es text-classification y la arquitectura subyacente se etiqueta como qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada por MachinePulse AI.

El modelo resuelve el problema de seleccionar una opción entre varias (decisiones de opción múltiple) en contextos multimodales, incluyendo razonamiento sobre gráficos, navegación web visual y preguntas de conocimiento experto. Su relevancia actual radica en que ofrece una alternativa compacta (1,27 GB en la cuantización recomendada Q4_K_M) capaz de mantener una precisión cercana a la versión de 8 bits en benchmarks exigentes como MMLU-Pro, GPQA Diamond, CV-Bench, Mind2Web y CharXiv.

La model card documenta exhaustivamente el impacto de la cuantización en el rendimiento, con resultados por variante (Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q2_K) sobre 15.771 casos de evaluación. La licencia Apache 2.0 facilita su uso comercial y su despliegue en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5), multimodal texto/JSON/imagen |
| Parámetros totales | 1.881.825.088 (~1,88 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (recomendada), Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 7,3 GB) |
| Pipeline | text-classification |
| Modelo base | MachinePulseAI/karpo-decision-2B |
| Tamaño del backbone Q4_K_M | 1,27 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3_5 y la naturaleza multimodal del modelo base. Se sabe que el modelo original (MachinePulseAI/karpo-decision-2B) fue diseñado para emitir decisiones tipadas sobre entradas de texto, JSON e imágenes, y que esta publicación es una conversión a GGUF con relación "quantized" respecto al base. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta ficha es el trabajo de evaluación de cuantización: el autor documenta con precisión el degradado de precisión por variante sobre cinco benchmarks, con conjuntos de casos fijados, hashes SHA-256 de los ficheros de evaluación y un kit de evaluación anclado a un commit concreto. Esto permite reproducir los resultados y elegir la cuantización según el compromiso precisión/tamaño deseado. No se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto y selección de opciones en tareas de opción múltiple (formato de decisión tipada).
- Razonamiento sobre conocimiento experto (ciencias, derecho, matemáticas, humanidades) según los resultados en MMLU-Pro.
- Razonamiento visual: interpretación de imágenes para tareas de conteo, distancia y relaciones espaciales (CV-Bench).
- Razonamiento sobre gráficos y figuras con respuestas textuales y numéricas (CharXiv).
- Comprensión de interfaces web y selección del siguiente elemento en tareas de navegación visual (Mind2Web).
- Procesamiento de entradas en texto, JSON e imágenes (multimodal).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación automática de exámenes de opción múltiple: el modelo puede recibir una pregunta con sus opciones y devolver la selección, útil para sistemas de corrección o generación de bancos de preguntas validados contra MMLU-Pro.
- Asistencia en tareas de razonamiento científico: selección de respuestas en preguntas de nivel experto de física, química y biología (GPQA Diamond), apropiado para herramientas de apoyo a investigadores que necesitan filtrar opciones plausibles.
- Análisis de gráficos y figuras en documentos: interpretación de charts con respuestas numéricas y textuales (CharXiv), aplicable a pipelines de extracción de información de informes financieros o científicos.
- Automatización de pruebas de interfaz web: selección del siguiente elemento a interactuar sobre capturas anotadas (Mind2Web), útil en agentes de QA visual o asistentes de navegación.
- Razonamiento espacial sobre imágenes: tareas de conteo, distancia y relaciones entre objetos (CV-Bench), aplicable a sistemas de inspección visual o robótica de bajo nivel.
- Clasificación de documentos y triaje: al ser un modelo de decisión compacto, puede integrarse en pipelines de clasificación por categorías con entradas JSON, desplegado en CPU o GPU de gama baja gracias a su tamaño de 1,27 GB en Q4_K_M.
- Filtrado de candidatos en sistemas de recomendación o moderación: selección entre opciones predefinidas con contexto multimodal, aprovechando la ventana de contexto (no documentada) para incluir ejemplos.

## Benchmarks y rendimiento

Resultados de precisión por cuantización sobre el Jev Decision Index 0.3 (15.771 casos de opción múltiple):

| Benchmark | Casos | Q8_0 | Q6_K | Q4_K_M | Q3_K_M | Q2_K |
|---|---|---|---|---|---|---|
| MMLU-Pro | 12.032 | 46,19% | 46,11% | 45,40% | 44,32% | 33,88% |
| GPQA Diamond | 196 | 38,27% | 38,78% | 36,73% | 40,31% | 30,10% |
| CV-Bench | 2.038 | 77,72% | 77,82% | 77,63% | 75,96% | 71,74% |
| Mind2Web | 973 | 62,49% | 62,18% | 60,53% | 60,33% | 43,88% |
| CharXiv | 532 | 70,68% | 70,49% | 70,49% | 68,80% | 61,28% |

Desglose por materia en MMLU-Pro (Q8_0 / Q4_K_M): Biología 73,64% / 73,22%; Psicología 61,78% / 61,03%; Ingeniería 57,17% / 56,24%; Economía 56,75% / 54,15%; Física 45,19% / 43,42%; Química 45,23% / 44,79%; Informática 45,61% / 47,07%; Derecho 31,52% / 31,34%; Historia 34,38% / 35,70%; Matemáticas 36,05% / 35,60%.

La variante Q4_K_M se sitúa a menos de 1 punto de Q8_0 en MMLU-Pro, menos de 3 puntos en GPQA Diamond y menos de 2 puntos en cada benchmark de visión, lo que la convierte en la recomendada por el autor.

## Requisitos de hardware

- VRAM estimada: el backbone Q4_K_M ocupa 1,27 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4 GB o más de VRAM; Q8_0 requeriría aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero pueden usarse para lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; también es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF. No se documenta soporte para vLLM o TGI (el pipeline es text-classification e inference: false en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia de categoría, modelos de tamaño similar (1-3 B parámetros) incluyen la familia Qwen 2.5/3 de 1,5-3 B, pero no se han aportado resultados que permitan una comparación directa con karpo-decision-2B en MMLU-Pro, GPQA Diamond, CV-Bench, Mind2Web o CharXiv. La comparativa cuantitativa queda por tanto no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un derivado de un modelo base no identificado en detalle, los sesgos del base se heredan sin cuantificar.
- Riesgo de alucinación: en tareas de opción múltiple el modelo selecciona una opción, pero no se documenta su calibración ni su comportamiento ante preguntas ambiguas o fuera de distribución.
- La cuantización Q2_K degrada notablemente el rendimiento (MMLU-Pro cae a 33,88% frente a 46,19% en Q8_0; Mind2Web a 43,88% frente a 62,49%), por lo que no se recomienda para producción.
- No se especifican los idiomas soportados; el rendimiento en castellano u otras lenguas distintas del inglés es desconocido.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas.
- El pipeline declarado es text-classification con inference: false en la model card, lo que sugiere que la integración estándar de Hugging Face no está habilitada; el uso previsto es mediante runners GGUF.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base MachinePulseAI/karpo-decision-2B antes de un uso comercial, ya que la información disponible no detalla restricciones adicionales del autor original.
- El modelo está orientado a decisiones tipadas, no a generación libre de texto; su uso como chatbot conversacional general no está respaldado por la documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/karpo-decision-2B-GGUF
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-2B/tree/f697855eaf540bc662b71508620d41efc27891f8
- Kit de evaluación (Decision Index 0.3): https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Repositorio GPQA: https://github.com/idavidrein/gpqa
- Dataset CV-Bench: https://huggingface.co/datasets/nyu-visionx/CV-Bench/tree/bc284db50d036958861cb60cdd7b77612052ce0d
- Dataset Multimodal-Mind2Web: https://huggingface.co/datasets/osunlp/Multimodal-Mind2Web/tree/1b4c6a8cf9f77b7a5e0d641959935c80c4a05889
- Dataset CharXiv: https://huggingface.co/datasets/princeton-nlp/CharXiv/tree/f441eb632fc62f6f777830a0f47619e6e86459b0
