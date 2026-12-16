# Athekunal/ultrabert-jev-150m-softmax-yesno

## Resumen

UltraBERT-JEV 150M Softmax Yes-No es un modelo de decisión basado en un encoder de 150 millones de parámetros, desarrollado por el usuario Athekunal a partir de UltraBERT-150M de dmis-lab. Su función no es generar texto, sino leer un estado (uno o varios pasajes), una pregunta y una lista de opciones, y seleccionar una opción en un único forward pass puntuando cada opción mediante un token de máscara colocado delante de ella.

El modelo se ha afinado completamente con la receta "softmax sobre yes menos no": se calcula la diferencia entre los logits de los tokens " yes" y " no" en la posición de cada máscara y se aplica un softmax sobre el conjunto de opciones. Se entrenó durante una época (batch 32, learning rate 1,5e-5) sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev, con Nimble añadido.

Es relevante porque propone una alternativa eficiente a los LLM generativos para tareas de selección múltiple y clasificación con contexto: al no decodificar texto, el coste de inferencia es mucho menor, y el checkpoint sirve como referencia pequeña (150M) frente a su hermano de 380M, con una precisión media del 64,0 % en dev y del 62,4 % en test sobre los 13 datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), fine-tuning completo con token de máscara por opción |
| Parametros totales | 189.960.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los inputs de entrenamiento fueron como máximo de 10.240 tokens) |
| Tipos de cuantizacion | No disponible (el autor recomienda cargar los pesos en fp32; bf16 degrada hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, pipeline fill-mask) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-150M, un encoder transformer, y se afina completamente para convertirlo en un modelo de decisión. El prompt de entrenamiento coloca un token de máscara delante de cada opción candidata; la puntuación de la opción k se obtiene de los logits del token de máscara en su posición, calculando la diferencia entre los logits de " yes" y " no". Sobre esas puntuaciones se aplica un softmax y se elige la opción con mayor valor.

El entrenamiento usó una época con batch 32 y learning rate 1,5e-5 sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev (arXiv:2610.02076), con Nimble añadido. La configuración completa está en el archivo training_config.yaml del repositorio. El modelo requiere transformers 5.20.2 y torch 2.9 (que incluyen la clase UltraBERT) y no debe cargarse con trust_remote_code=True, ya que el código remoto del repo base nombra los pesos de forma distinta y dejaría pesos sin cargar.

## Capacidades

- Selección de opciones en un único forward pass: dado un estado, una pregunta y una lista de opciones, devuelve el índice de la opción elegida y las puntuaciones de todas ellas.
- Clasificación binaria y de selección múltiple mediante el formato yes/no entrenado.
- Manejo de estados compuestos por varios pasajes (por ejemplo, un contrato o un contexto con hechos), cada uno seguido de una línea en blanco.
- Procesamiento de documentos largos: los inputs de entrenamiento llegaron hasta 10.240 tokens.
- No genera texto ni justifica su elección.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Clasificación de contratos y documentos legales: el modelo recibe el texto del contrato como estado y una pregunta booleana o de opciones (por ejemplo, "¿es exigible la cláusula de renovación?") y devuelve la opción seleccionada en un solo paso, con coste muy inferior al de un LLM generativo.
- Filtrado de preguntas frecuentes y enrutamiento de tickets: ante un mensaje del usuario y una lista de categorías, el modelo elige la categoría más probable sin generar texto, lo que simplifica la integración en pipelines de atención al cliente.
- Evaluación de afirmaciones (fact checking): dado un contexto y una afirmación, se formula como pregunta con opciones "Yes"/"No" y se obtiene la decisión directamente de las puntuaciones yes-no.
- Preguntas de comprensión lectora en benchmarks: el formato de estado, pregunta y opciones encaja con tareas tipo BoolQ, ARC-Challenge o SciQ, donde el modelo actúa como clasificador de opciones.
- Verificación de extracción de datos estructurados: tras un pipeline de extracción, se plantean preguntas de validación ("¿la fecha de firma es anterior a la de vencimiento?") con opciones yes/no para comprobar la coherencia del resultado.
- Selección de respuestas en sistemas de recuperación aumentada: dado un conjunto de pasajes recuperados como estado y una pregunta, el modelo puntúa opciones candidatas generadas por otro sistema, actuando como re-ranker o verificador ligero.
- Moderación o cumplimiento normativo: clasificación de contenido o de solicitudes frente a una lista de políticas definidas como opciones, aprovechando que la inferencia no requiere decodificación autoregresiva.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Precisión media en dev (13 datasets de entrenamiento) | 64,0 % |
| Precisión media en test (13 datasets de entrenamiento) | 62,4 % |
| Media en seis benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ) | 49,8 % |
| JevBench v1.4.2.2 (231 ítems públicos) | 58,4 % |

El autor indica que este checkpoint es aproximadamente 8 a 10 puntos menos preciso en test y en los benchmarks externos que los checkpoints UltraBERT-380M entrenados con los mismos datos y ajustes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,76 GB solo para pesos (189,96 M de parámetros), más activaciones; el tamaño del repositorio es de 0,8 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc. El cuello de botella será la longitud de los documentos, no el modelo.
- Cabe en GPU de consumo sin problemas, incluso en fp32 como recomienda el autor.
- Opciones de despliegue: transformers (versión 5.20.2 con torch 2.9), pipeline fill-mask; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-150m-softmax-yesno | 189,96 M | Hasta 10.240 tokens en entrenamiento | 64,0 % dev / 62,4 % test (13 datasets); 49,8 % en 6 externos | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible (familia 380M) | No disponible | Aproximadamente 8-10 puntos por encima en test y externos | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-150M | 150 M (base) | No disponible | No disponible | No disponible | Hugging Face |

El repositorio incluye además tres checkpoints hermanos de 150M con la misma receta de datos y prompt pero distinta función de puntuación y pérdida: softmax-yes, sigmoid-norm y sqrt-softplus.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; fuera de la mezcla de entrenamiento la precisión cae a alrededor del 50 % en benchmarks externos como MMLU y BoolQ.
- Los inputs de entrenamiento tuvieron como máximo 10.240 tokens; documentos más largos pueden degradar el rendimiento.
- El modelo no proporciona razones ni justificación de su elección, lo que limita su uso en escenarios que requieran trazabilidad.
- Es imprescindible cargar los pesos en fp32: los logits del token de máscara son grandes (alrededor de 200) y el uso de bf16 cambió la precisión hasta 8 puntos en documentos largos (MuSiQue).
- Debe usarse exactamente el prompt de entrenamiento con los tokens " yes" y " no"; un uso genérico de fill-mask no reproduce los resultados publicados.
- No pasar trust_remote_code=True: el código remoto del repo base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yesno
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint hermano 380M: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
