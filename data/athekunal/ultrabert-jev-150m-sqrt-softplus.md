# Athekunal/ultrabert-jev-150m-sqrt-softplus

## Resumen

UltraBERT-JEV 150M sqrt-softplus es un modelo de decisión basado en encoder, desarrollado por el usuario Athekunal como fine-tuning completo de dmis-lab/UltraBERT-150M. No genera texto: lee un estado (uno o varios pasajes), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass puntuando cada alternativa mediante el logit del token de máscara situado delante de cada opción. La receta de puntuación combina la diferencia entre los logits de los tokens " yes" y " no" (un softplus de raíz cuadrada normalizado sobre el conjunto de opciones).

El modelo se entrena sobre la mezcla de 13 conjuntos de datos Reason+Long del trabajo LLM-as-Jev, con Nimble añadido, durante una época con batch 32 y learning rate 1,5e-5. Con 189.960.960 parámetros de pesos completos y un repositorio de 0,8 GB, es el hermano pequeño de los checkpoints UltraBERT-380M, con una precisión entre 8 y 10 puntos inferior en test y benchmarks externos. Su relevancia radica en ofrecer una alternativa de bajo coste computacional para tareas de clasificación y elección múltiple sin generación autoregresiva, con licencia Apache 2.0 y compatible con el pipeline `fill-mask` de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (UltraBERT), fine-tuning completo de dmis-lab/UltraBERT-150M |
| Parametros totales | 189.960.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento (límite de las entradas vistas) |
| Tipos de cuantizacion | No disponible (el autor recomienda explícitamente cargar en fp32; bf16 degrada la precisión hasta 8 puntos en documentos largos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de UltraBERT-150M, un encoder de la familia BERT con 189,96 millones de parámetros, y se somete a un fine-tuning completo para convertir la tarea de masked language modeling en un clasificador de opciones. El prompt de entrenamiento coloca un token de máscara delante de cada opción precedida de su índice; la puntuación de cada opción se obtiene de los logits del token de máscara en las posiciones correspondientes a " yes" y " no". La receta concreta de este checkpoint es square-root softplus de la diferencia " yes" menos " no", dividida por la suma sobre todas las opciones.

El entrenamiento se realizó durante una época con batch 32 y learning rate 1,5e-5 sobre la mezcla de 13 datasets Reason+Long del trabajo LLM-as-Jev, con el conjunto Nimble añadido. La configuración completa está en `training_config.yaml` del repositorio. Existen cuatro recetas hermanas que comparten datos, ajustes y prompt, diferenciándose únicamente en la función de puntuación y la pérdida: softmax-yes, sqrt-softplus, sigmoid-norm y softmax-yesno.

## Capacidades

- Clasificación y elección múltiple en un único forward pass, sin generación de texto.
- Puntuación de opciones mediante logits de tokens de máscara (" yes" / " no"), con la opción de mayor puntuación como decisión.
- Manejo de estados compuestos por múltiples pasajes (por ejemplo, contratos o contextos con hechos), separados por líneas en blanco.
- Soporte de preguntas binarias (Yes/No) y de listas de opciones arbitrarias.
- Procesamiento de entradas de hasta 10.240 tokens.
- Integración con `transformers` 5.20.2 y `torch` 2.9 mediante la clase UltraBERT incluida en la librería (sin `trust_remote_code`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de documentos contractuales: el modelo recibe el texto del contrato como estado y una pregunta como "¿incluye cláusula de confidencialidad?", eligiendo entre opciones Yes/No o categorías predefinidas en un solo paso, sin coste de generación.
- Verificación de hechos en pipelines de extracción: con un contexto y una lista de hechos candidatos, el modelo puntúa cada opción y permite filtrar afirmaciones no respaldadas por el texto fuente.
- Enrutamiento de consultas en atención al cliente: dada la consulta del usuario y una lista cerrada de intenciones o departamentos, el modelo selecciona la categoría en milisegundos, adecuado para volúmenes altos donde la generación sería innecesaria.
- Evaluación automática de respuestas: comparar una respuesta candidata contra opciones de referencia (correcta/incorrecta/parcial) en pipelines de evaluación de modelos o de QA.
- Clasificación de tickets y correos: asignación de etiquetas entre un conjunto cerrado de categorías usando el estado como cuerpo del mensaje y la pregunta como criterio de clasificación.
- Detección de cumplimiento normativo: preguntas del tipo "¿el documento menciona datos personales?" con opciones Yes/No sobre pasajes largos de hasta 10.240 tokens.
- Selección de respuestas en sistemas de recuperación: dado un contexto recuperado y varias respuestas candidatas generadas por otro modelo, elegir la más consistente con el contexto.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión media en 13 datasets (dev) | 62,3% |
| Precisión media en 13 datasets (test) | 61,8% |
| Media en 6 benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ) | 50,6% |
| JevBench v1.4.2.2 (231 ítems públicos) | 57,6% |

El autor indica que este checkpoint es entre 8 y 10 puntos menos preciso que los checkpoints UltraBERT-380M en test y benchmarks externos, entrenados con los mismos datos y ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,76 GB en fp32 (189,96 M de parámetros × 4 bytes), más el overhead de activaciones y tokenizador; el repositorio ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100, H100 y T4.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (versión 5.20.2 o superior con la clase UltraBERT), `torch` 2.9; el pipeline es `fill-mask`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 190 M de parámetros con un único forward pass, la latencia esperada es baja, pero no hay cifras publicadas.
- Nota crítica: cargar siempre en fp32; el uso de bf16 degrada la precisión hasta 8 puntos en documentos largos (MuSiQue).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (test 13 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-150m-sqrt-softplus | 189,96 M | 10.240 tokens | 61,8% | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible | No disponible | ~8-10 puntos superior | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-150M (base) | 150 M (aprox.) | No disponible | No disponible | No disponible | Hugging Face |

Los cuatro checkpoints hermanos de 150 M (softmax-yes, sqrt-softplus, sigmoid-norm, softmax-yesno) comparten datos, ajustes y prompt, diferenciándose solo en la función de puntuación y la pérdida. No se dispone de datos comparativos con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento fuera de la mezcla de entrenamiento cae a aproximadamente 50% en benchmarks externos como MMLU y BoolQ.
- Entradas limitadas a 10.240 tokens en entrenamiento; documentos más largos requerirán truncado o segmentación.
- El modelo no proporciona justificación ni razones para su elección.
- Es obligatorio usar el prompt exacto de entrenamiento (con los tokens " yes" y " no" y una máscara delante de cada opción); un uso genérico de fill-mask no reproduce los resultados publicados.
- Cargar los pesos en fp32; bf16 altera los resultados hasta 8 puntos en documentos largos.
- No pasar `trust_remote_code=True`: el código remoto del repositorio base nombra los pesos de forma distinta y dejaría los pesos sin cargar.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí puede seleccionar opciones incorrectas cuando la pregunta queda fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial con atribución y sin restricciones adicionales relevantes.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint hermano 380M: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint hermano 150M softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes
- Checkpoint hermano 150M sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm
