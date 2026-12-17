# Athekunal/ultrabert-jev-380m-softmax-yesno

## Resumen

UltraBERT-JEV 380M (softmax-yesno) es un modelo de decisión basado en encoder desarrollado por el usuario Athekunal a partir del modelo base dmis-lab/UltraBERT-380M. Su función es leer un estado (uno o varios pasajes de contexto), una pregunta y una lista de opciones, y seleccionar una de ellas en un único forward pass, sin generar texto. El mecanismo consiste en insertar un token de máscara delante de cada opción y puntuar cada una a partir de los logits del token enmascarado, calculando la diferencia entre los logits de los tokens " yes" y " no".

El modelo está afinado con un único epoch sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev, con el dataset Nimble añadido. Con 429.966.336 parámetros (aproximadamente 430M) y un repositorio de 1,7 GB, se posiciona como una alternativa compacta y de bajo coste computacional para tareas de clasificación y selección múltiple, frente a enfoques basados en modelos generativos de mayor tamaño. Su relevancia actual radica en que demuestra que un encoder de ~380M puede alcanzar un 72,8% de precisión media en dev y un 72,6% en test sobre 13 datasets de razonamiento y contexto largo, sin necesidad de decodificación autoregresiva.

La ficha se basa en la información pública disponible en Hugging Face y en los papers referenciados; los datos no publicados se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), con cabeza de masked language modeling |
| Parametros totales | 429.966.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento |
| Tipos de cuantizacion | No disponible (el autor recomienda explícitamente usar pesos en fp32; bf16 degrada la precisión hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer UltraBERT de 380M de parámetros (429.966.336 pesos completos según los metadatos del Hub) afinado completamente para una tarea de decisión de opción múltiple. La innovación principal del enfoque JEV (Joint Evaluation / Encoder-based Verification, según el paper UltraBERT-JEV) consiste en reformular la selección de opciones como un problema de fill-mask: se inserta un token de máscara delante de cada opción y se puntúa cada opción a partir de los logits del token enmascarado en esa posición. En esta variante concreta, la puntuación de cada opción es la diferencia entre el logit del token " yes" y el logit del token " no", y la opción elegida es la de mayor puntuación.

El entrenamiento se realizó durante un único epoch, con batch size 32 y learning rate 1,5e-5, sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev (arXiv:2610.02076), con el dataset Nimble añadido. La pérdida utilizada es una softmax sobre las puntuaciones de las opciones. El prompt de entrenamiento es fijo y muy específico: incluye el estado como lista de pasajes seguidos de línea en blanco, la pregunta, la instrucción "Mark the correct option with yes and every other option with no." y las opciones con el formato "[k] <mask> <opción>". El autor advierte que un uso genérico de fill-mask no reproduce estos resultados.

## Capacidades

- Selección de opción múltiple en un único forward pass, sin generación de texto ni decodificación autoregresiva.
- Evaluación de preguntas de sí/no mediante la comparación de logits " yes" frente a " no".
- Manejo de contexto largo: entradas de hasta 10.240 tokens, útil para documentos extensos como contratos o conjuntos de hechos.
- Procesamiento de estados compuestos por múltiples pasajes (lista de fragmentos de contexto).
- Razonamiento implícito sobre el estado y la pregunta para elegir entre opciones, aunque sin producir explicaciones.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de documentos legales y contractuales: el modelo puede recibir un contrato como lista de pasajes y una pregunta con opciones (por ejemplo, "¿Es este contrato rescindible unilateralmente?") para decidir en un solo forward pass, aprovechando su contexto de hasta 10.240 tokens.
- Verificación de hechos en pipelines de QA: dado un contexto y una afirmación con opciones sí/no, el modelo puntúa la respuesta sin generar texto, lo que reduce latencia y coste frente a modelos generativos.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar una consulta entrante entre un conjunto cerrado de categorías o intenciones, usando el estado como historial de conversación y las opciones como etiquetas.
- Filtrado de contenido y moderación: evaluar si un texto cumple una política mediante preguntas de sí/no, con la ventaja de que la decisión es determinista y de bajo coste.
- Selección de respuestas en sistemas de recuperación aumentada (RAG): dado un conjunto de pasajes recuperados y una pregunta, elegir la opción o pasaje más relevante entre candidatos.
- Evaluación automática de calidad en pipelines de datos: decidir si una muestra cumple criterios predefinidos (por ejemplo, "¿Es esta respuesta coherente con el contexto?") para filtrar datasets de entrenamiento.
- Clasificación de tickets o incidencias: asignar una categoría entre opciones predefinidas a partir del texto del ticket y metadatos, con latencia baja al no requerir generación.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son la precisión media sobre 13 datasets de la mezcla Reason+Long:

| Split | Precisión media (13 datasets) |
|---|---|
| Dev | 72,8% |
| Test | 72,6% |

El autor indica además que, fuera de la mezcla de entrenamiento, la precisión baja a aproximadamente 58-60% en seis benchmarks externos como MMLU y BoolQ. No se han publicado resultados desglosados por dataset ni comparativas numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp32 (recomendado por el autor), aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y contexto; se estima un consumo total de 2-3 GB para entradas cortas y algo más para contextos de 10.240 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; funcionan A100, H100, RTX 4090, RTX 3090, RTX 4080 y GPUs consumer de gama media como RTX 3060 (12 GB).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (versión 5.20.2 probada, con torch 2.9), con la clase UltraBERT incluida en transformers; no se debe usar trust_remote_code=True según el autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 430M en un único forward pass, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (13 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yesno | 430M | 10.240 tokens | 72,6% test / 72,8% dev | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | 430M (mismo base) | 10.240 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430M (mismo base) | 10.240 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | 430M (mismo base) | 10.240 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M (base) | 380M | No disponible | No aplica (modelo base) | No disponible | Hugging Face |

Los cuatro checkpoints JEV comparten datos, ajustes y prompt, y difieren únicamente en la función de puntuación y la pérdida. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está caracterizado.
- Precisión fuera de la mezcla de entrenamiento notablemente inferior: aproximadamente 58-60% en seis benchmarks externos como MMLU y BoolQ.
- Longitud máxima de entrada de 10.240 tokens en entrenamiento; entradas más largas no están soportadas.
- El modelo no proporciona explicaciones ni justificaciones de su elección.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí existe riesgo de decisiones incorrectas o sesgadas heredadas de los datos de entrenamiento.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un modelo base entrenado en inglés, es previsible que herede sesgos de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base dmis-lab/UltraBERT-380M, no disponible en la información.
- Advertencia técnica crítica: usar pesos en fp32; bf16 degrada la precisión hasta 8 puntos en MuSiQue.
- El prompt debe seguirse exactamente como se describe; un uso genérico de fill-mask no reproduce los resultados.
- No usar trust_remote_code=True: el código remoto del repositorio base nombra los pesos de forma diferente y dejaría los pesos sin cargar.
- Probado con transformers 5.20.2 y torch 2.9; versiones anteriores pueden no incluir la clase UltraBERT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
