# abdullah7795/jev-open

## Resumen

jev-open (v0.1 baseline) es un adaptador LoRA de clasificación y decisión construido sobre google/gemma-3-1b-it. Lo publica Mohammed Abdullah (abdullah7795) y su objetivo es convertir un modelo generativo de 1B parámetros en un clasificador de decisiones que devuelve, en una sola pasada hacia delante, una probabilidad calibrada por cada opción de una lista, sin generar texto. Soporta tres tipos de pregunta: elección entre opciones (`choice`), sí/no (`noul`) y puntuación ordinal (`score`), con un máximo de 16 opciones.

El modelo sigue la receta del artículo *Releasing the Inner Jev* (Geuter et al., arXiv 2610.17205): se representa la decisión como un prompt de opción múltiple con letras y se leen las puntuaciones de esas letras en la primera posición de salida. Sobre Gemma 3 1B IT se añaden adaptadores LoRA de rango 32 en todas las proyecciones de atención y MLP, más una cabeza de decisión que combina la proyección base con una componente normalizada. El autor lo presenta explícitamente como una línea base de 1B parámetros, no como competidor de los modelos de 4B a 31B del artículo original.

Su relevancia es metodológica: demuestra que un modelo de 1B parámetros puede ofrecer probabilidades razonablemente calibradas en tareas de decisión estructurada con un coste de entrenamiento muy bajo (unas 77 minutos en una T4 de Colab) y con un pipeline de inferencia trivial. La mejora medida frente a Gemma 3 1B en cero disparos es de 37,4% a 45,6% de precisión en el split de test de OpenDecisions, con el ECE bajando de 0,131 a 0,056.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B IT) con adaptadores LoRA de rango 32 y cabeza de decisión lineal |
| Parametros totales | 1B (modelo base); el adaptador LoRA y la cabeza de decisión añaden una fracción no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompts de hasta 1.024 tokens (según limitaciones declaradas); textos largos truncados a 1.200 caracteres en entrenamiento |
| Tipos de cuantizacion | no disponible (el repo contiene el adaptador en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use (derivado de Gemma 3 1B IT) |
| Formato de pesos | safetensors (adaptador LoRA en `adapter/`), `decision_head.pt` (PyTorch), `decision_config.json`, `inference.py` |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only de 1B parámetros. Sobre él se aplican adaptadores LoRA de rango 32 en todas las proyecciones de atención y MLP, y se añade una cabeza de decisión con la forma `z = W0·h + A·std(h) + b`. La matriz `W0` se inicializa con las filas del language-model-head correspondientes a las letras de las opciones, de modo que antes del entrenamiento el modelo equivale al readout de letras en cero disparos. La salida son probabilidades por opción obtenidas en una única pasada, sin decodificación autoregresiva.

El conjunto de entrenamiento comprende unas 4.500 preguntas construidas a partir de datasets públicos: AG News, Banking77, Emotion, SST-2, IMDB, BoolQ, Yelp Review Full, SNLI y MNLI. Cada ejemplo se reescribe como pregunta tipada con el orden de opciones barajado y objetivos one-hot. El entrenamiento usa entropía cruzada suave, AdamW y un schedule coseno, durante 2 épocas (564 pasos) en fp32 sobre una única T4 de Colab, con una duración aproximada de 77 minutos. La calibración se realiza ajustando una temperatura por tipo de pregunta (choice 3.0, sí/no 2.45, score 3.4) sobre un 15% reservado de OpenDecisions; la evaluación se hace sobre el 85% restante con split agrupado sin solapamiento con entrenamiento.

## Capacidades

- Clasificación de texto y decisión estructurada: devuelve una distribución de probabilidad sobre un conjunto de opciones en una sola pasada.
- Tres tipos de pregunta: `choice` (elección entre opciones), `noul` (sí/no con criterios `true`/`false`) y `score` (puntuación ordinal sobre una lista de niveles).
- Clasificación en cero disparos y con ejemplos: la cabeza de decisión se inicializa desde el readout de letras del modelo base, por lo que funciona sin entrenamiento adicional como clasificador cero disparos.
- Probabilidades calibradas por tipo de pregunta mediante temperatura ajustada.
- Hasta 16 opciones por pregunta.
- Procesamiento de prompts de hasta 1.024 tokens en inglés.
- No genera texto: la salida es exclusivamente un vector de probabilidades y la opción seleccionada.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card muestra la clasificación de un ticket entre billing, technical y refund con probabilidades por clase. Es adecuado porque devuelve la distribución completa en una pasada, lo que permite establecer umbrales de confianza y derivar a revisión humana los casos ambiguos.
- Moderación y triaje de contenido: con el tipo `noul` se pueden evaluar criterios binarios definidos por el usuario (por ejemplo, si un texto cumple una política) y usar la probabilidad como puntuación de riesgo.
- Análisis de sentimiento y valoración ordinal: el tipo `score` permite mapear reseñas a niveles ordenados (por ejemplo, de muy negativo a muy positivo) con una única inferencia, útil en pipelines de análisis de opiniones sobre Yelp o reseñas de producto.
- Clasificación de temas en noticias y documentos: el tipo `choice` con etiquetas de categoría permite etiquetar titulares o párrafos (categorías tipo AG News) sin necesidad de un clasificador dedicado por dominio.
- Detección de implicación y consistencia entre frases: el tipo `noul` con criterios true/false se ajusta a tareas de inferencia textual (SNLI, MNLI) y a comprobaciones de coherencia en pipelines de datos.
- Filtrado previo en sistemas RAG: antes de invocar un modelo generativo grande, jev-open puede decidir si una consulta pertenece a un dominio o si un documento es relevante, reduciendo el coste de las llamadas al modelo grande.
- Evaluación de opciones en formularios y encuestas: dado un texto libre y un conjunto de categorías predefinidas, devuelve la probabilidad de cada categoría, lo que facilita la normalización de respuestas abiertas.

## Benchmarks y rendimiento

Resultados en el split de test de OpenDecisions (unos 2.000 elementos, ninguno usado en entrenamiento), con temperaturas ajustadas por tipo en ambas columnas:

| Metrica | Gemma 3 1B cero disparos | jev-open |
|---|---|---|
| Accuracy | 37,4% | 45,6% |
| NLL (menor es mejor) | 1,276 | 1,178 |
| Brier (menor es mejor) | 0,715 | 0,652 |
| ECE (menor es mejor) | 0,131 | 0,056 |
| Capability (aproximado) | 38,7 | 50,8 |

El autor advierte de que la puntuación Capability es una reimplementación propia a partir de la descripción del artículo y solo sirve para comparar ejecuciones de esta configuración, no con las cifras publicadas en el paper. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 1B parámetros; en fp16 rondaría unos 2 GB de pesos más el adaptador LoRA y la cabeza de decisión, con overhead adicional de activaciones y KV cache para prompts de hasta 1.024 tokens. No se proporcionan cifras medidas.
- GPU recomendadas: el autor entrenó en una T4 de Colab (16 GB), por lo que la inferencia cabe holgadamente en GPUs consumer de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño de 1B parámetros.
- Opciones de despliegue: el repo incluye `inference.py` con la clase `DecisionModel`, que carga el adaptador PEFT sobre Gemma 3 1B IT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA con cabeza de decisión personalizada, el despliegue estándar de servidores de inferencia requeriría trabajo adicional.
- Latencia y throughput estimados: no disponibles. Al no haber generación autoregresiva, la inferencia se limita a una pasada hacia delante por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jev-open (v0.1 baseline) | 1B (base) + LoRA | 1.024 tokens | Clasificación/decisión con probabilidades calibradas | Gemma Terms of Use | Hugging Face (abdullah7795/jev-open) |
| google/gemma-3-1b-it | 1B | 32K tokens (modelo base) | Generación de texto instructiva | Gemma Terms of Use | Hugging Face (google) |
| Modelos del artículo *Releasing the Inner Jev* | 4B a 31B | no disponible | Decisión con probabilidades calibradas | no disponible | no disponible en la información proporcionada |
| LLM-as-Jev (Li y Wagle) | no disponible | no disponible | Decisión con probabilidades | no disponible | no disponible en la información proporcionada |

La comparación directa más relevante es con el modelo base: jev-open mejora la precisión de 37,4% a 45,6% y reduce el ECE de 0,131 a 0,056 en OpenDecisions, a costa de perder la capacidad generativa y de restringir la salida a un conjunto cerrado de opciones. Frente a los modelos del artículo original, el propio autor indica que estos usan 261.000 elementos de entrenamiento y puntúan mucho más alto.

## Limitaciones y advertencias

- Modelo pequeño y conjunto de entrenamiento reducido (unas 4.500 preguntas, una sola semilla); los modelos del artículo de referencia son de 4B a 31B con 261.000 elementos.
- Los ítems de nivel difícil en `choice` y `score` apenas mejoran, y los de nivel juez en sí/no empeoran ligeramente.
- La pérdida de validación sobre datos de estilo OpenDecisions subió en la época 2 mientras bajaba la de entrenamiento, lo que sugiere sobreajuste al estilo de los datos públicos. Existe un checkpoint de la época 1 en `epoch1/`, sin comparar con el final.
- Solo inglés y entradas cortas (prompts de hasta 1.024 tokens, máximo 16 opciones).
- La calibración se ajustó sobre una porción pequeña, por lo que las probabilidades deben tratarse como indicativas.
- Licencia Gemma Terms of Use: el adaptador es derivado y se distribuye bajo los mismos términos; conviene revisar las restricciones de uso comercial de Gemma antes de producción.
- Los datasets de entrenamiento tienen licencias propias, algunas con términos de investigación o no comerciales; hay que verificar cada página antes de cualquier uso comercial.
- Riesgo de sesgo y alucinación: no se documentan análisis de sesgo; al no generar texto, el riesgo de alucinación se limita a asignar probabilidad alta a una opción incorrecta, especialmente en entradas fuera de la distribución de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la versión es una línea base v0.1 sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/abdullah7795/jev-open
- Repositorio GitHub del autor: https://github.com/abdullah7795/jev-open
- LinkedIn del autor: https://www.linkedin.com/in/mabdullah02/
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Artículo *Releasing the Inner Jev* (Geuter, Cheng y Alvarez-Melis): arXiv 2610.17205
- Trabajo relacionado *LLM-as-Jev* (Li y Wagle): arXiv 2610.02076
- Conjunto de evaluación OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions (CC BY-SA 4.0)
