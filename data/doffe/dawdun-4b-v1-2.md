# Doffe/DawDun-4B-v1.2

## Resumen

DawDun-4B-v1.2 es un modelo multimodal de decisión desarrollado por el usuario Doffe, construido sobre una arquitectura Qwen3.5 y publicado con licencia Apache-2.0. A diferencia de un modelo generativo convencional, no produce texto de razonamiento ni respuestas en lenguaje natural: incorpora un cabezal lineal independiente de 255 clases que devuelve una respuesta tipada y una probabilidad para cada candidato suministrado en una única pasada forward. Con 4.539.265.536 parámetros totales en BF16, el modelo está pensado para tareas de clasificación y elección estructurada sobre entradas de texto e imagen.

El modelo aborda un problema concreto: convertir la evaluación de opciones discretas en una operación determinista y barata en cómputo, evitando la generación autoregresiva. Soporta tres tipos de pregunta (`choice`, `noul` y `score` ordenado), lo que cubre desde elección múltiple hasta estimación de probabilidad de verdad o puntuaciones ordinales. Su ventana de contexto alcanza los 65.536 tokens en texto y 10.000 tokens expandidos cuando hay imágenes, con hasta 4 imágenes por petición.

Es relevante ahora porque propone un patrón distinto al de los LLM generativos para pipelines de decisión: una sola pasada, sin caché KV, sin truncación y sin filtrado de opciones, con temperatura fija de 1.0. La publicación incluye un kit de evaluación propio (Decision Index) con resultados del lado del autor, lo que facilita reproducir y auditar las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (capas de atención completa bidireccional + capas recurrentes con compuerta causal) con cabezal lineal de clasificación independiente de 255 clases |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en texto; 10.000 tokens expandidos con imágenes |
| Tipos de cuantizacion | no disponible (evaluado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16): `model.safetensors` (723 tensores) y `readout.safetensors` (forma `[255, 2560]`) |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone multimodal Qwen3.5 con 723 tensores en BF16. La arquitectura combina capas de atención completa, que operan de forma bidireccional, con capas recurrentes con compuerta que permanecen causales. Sobre el backbone se monta un cabezal lineal independiente de clasificación de forma `[255, 2560]`, también en BF16, que define un codebook de 255 clases. El clasificador lee un único token terminal de entrada, `<|fim_suffix|>`, tras un prefijo de asistente vacío con etiquetas think, de modo que no se genera texto de razonamiento.

Cada pregunta de una misma petición se renderiza de forma independiente y se agrupa en la dimensión de batch. El modelo no emplea caché KV, truncación ni filtrado de opciones, y fija la temperatura en 1.0 para todas las tareas. El preprocesado de imagen convierte a RGB y aplica una rejilla de parches bicúbica, con un máximo de 1.638.400 píxeles por imagen. El presupuesto de tokens por batch de texto es de 8.192, con un mecanismo de respaldo de memoria para entradas muy largas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión tipada multimodal: responde preguntas `choice` (2 a 255 candidatos), `noul` (probabilidad de verdad) y `score` ordenado (2 a 10 niveles) sobre texto e imagen.
- Salida probabilística por candidato en una sola pasada forward, sin generación autoregresiva.
- Procesamiento conjunto de texto e imágenes, con marcadores `<image>` intercalables en el estado de entrada en el mismo orden que la lista de imágenes.
- Razonamiento multi-paso implícito mediante el adaptador opcional Decision Index (`engine:D3Engine`) del kit de evaluación oficial.
- Soporte de lotes: varias preguntas por petición renderizadas de forma independiente y agrupadas en batch.
- Capacidades multilingües: no disponible en la información proporcionada.
- No soporta tool calling ni function calling según la documentación disponible.
- No genera texto de respuesta ni cadenas de razonamiento visibles.

## Casos de uso

- Clasificación de imágenes en producción: dado un catálogo de etiquetas, el modelo devuelve la probabilidad de cada una en una sola pasada, lo que permite umbrales de confianza y abstención sin coste de generación.
- Verificación de hechos estructurada: con el tipo `noul`, se puede consultar la probabilidad de que una afirmación sea verdadera, útil en pipelines de filtrado de contenido o control de calidad de datasets.
- Puntuación ordinal automatizada: el tipo `score` con 2 a 10 niveles sirve para evaluar calidad de respuestas, relevancia de documentos o severidad de incidencias con una escala controlada.
- Enrutamiento de tickets de soporte: clasificar cada incidencia en una de hasta 255 categorías a partir de texto e imágenes adjuntas, con probabilidad por clase para derivar casos ambiguos a revisión humana.
- Moderación multimodal: combinar descripción textual y captura de imagen para decidir si un contenido cumple políticas, aprovechando la ventana de 10.000 tokens expandidos con hasta 4 imágenes.
- Anotación asistida de datasets: generar etiquetas con probabilidad asociada para preetiquetar grandes corpus de texto e imagen antes de la revisión humana, reduciendo el coste de anotación manual.
- Evaluación comparativa de candidatos: seleccionar la mejor opción entre hasta 255 alternativas en tareas de ranking, como elección de respuesta en sistemas de preguntas y respuestas.

## Benchmarks y rendimiento

| Panel | Cobertura | Índice |
|---|---|---:|
| Texto público | 37 benchmarks contabilizados | 71,71 |
| Visión pública completa | 12.210 peticiones / 11 benchmarks | 78,379681 |

Estas cifras son puntuaciones públicas del lado del autor para Decision Index 0.4.1, con la edición 0.3 del suite público. El índice de texto incluye los 37 benchmarks contabilizados. Los resultados privados (Full) y las mediciones de latencia del lado del mantenedor los determina el equipo del leaderboard. No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 9,1 GB con pesos en BF16, por lo que la inferencia en BF16 requiere en torno a 9-10 GB de VRAM más el espacio de activaciones.
- GPU de referencia: NVIDIA H800 con Python 3.12, PyTorch 2.6.0+cu124, Transformers 5.13.1, flash-linear-attention 0.3.2 y causal-conv1d 1.5.0.post8.
- El entorno de referencia es Linux con GPU NVIDIA; la extensión CUDA necesita una wheel precompilada compatible o un toolkit CUDA con `nvcc` para compilar desde fuente.
- Otras GPU no han sido medidas para esta release; se debe instalar el par PyTorch/torchvision correspondiente y omitir las restricciones de referencia.
- Despliegue: el modelo requiere el loader incluido (`inference.py`), ya que los loaders genéricos de generación de texto no reconstruyen este layout de pesos. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; las mediciones de latencia del lado del mantenedor las determina el equipo del leaderboard.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DawDun-4B-v1.2 | 4.539.265.536 | 65.536 tokens (texto) | Decisión tipada con probabilidad por candidato | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de decisión tipada multimodal en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no sirve para tareas de generación libre, resumen o diálogo; solo devuelve decisiones tipadas y probabilidades.
- Los loaders genéricos de transformers no reconstruyen el layout de pesos; es obligatorio usar el loader incluido.
- La temperatura está fijada en 1.0 y no hay caché KV, truncación ni filtrado de opciones, lo que limita el ajuste fino del comportamiento en inferencia.
- El presupuesto de tokens por batch de texto es de 8.192, por lo que entradas muy largas pueden ser más lentas.
- La paridad bit a bit entre contextos de ejecución no está garantizada; el informe de equivalencia de runtime solo cubre 40 peticiones en GPU con kernels compartidos en un mismo proceso.
- Los resultados publicados son puntuaciones del lado del autor y los subconjuntos públicos se usaron para monitorización y selección del modelo, lo que puede introducir sesgo de selección.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas específicas.
- La licencia Apache-2.0 permite uso comercial, pero los materiales de terceros incluidos conservan sus propios términos en `licenses/`.
- El entorno de referencia es Linux con GPU NVIDIA; otros entornos no han sido medidos para esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Doffe/DawDun-4B-v1.2
- Resultados de Decision Index: https://huggingface.co/datasets/Doffe/DawDun-4B-v1.2-Decision-Index
