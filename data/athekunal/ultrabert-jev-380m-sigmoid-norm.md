# Athekunal/ultrabert-jev-380m-sigmoid-norm

## Resumen

Athekunal/ultrabert-jev-380m-sigmoid-norm es un modelo de decisión basado en un encoder UltraBERT-380M afinado por Athekunal a partir de dmis-lab/UltraBERT-380M. En lugar de generar texto, el modelo lee un estado (uno o varios pasajes), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass puntuando cada alternativa con un token de máscara colocado delante de ella.

La receta de puntuación es específica: se aplica una sigmoide a la diferencia de logits entre los tokens " yes" y " no" en la posición de máscara de cada opción, y el resultado se normaliza dividiendo por la suma de todas las opciones. Se entrenó durante una época (batch 32, learning rate 1.5e-5) sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev, con Nimble añadido.

Su relevancia práctica radica en que ofrece una alternativa de bajo coste computacional a los LLM generativos para tareas de selección múltiple y clasificación de decisiones: 429,9 millones de parámetros, una sola pasada, sin decodificación autoregresiva, y con un cabezal de evidencias adicional que señala qué tokens del estado sustentan la opción elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-380M), fine-tuning completo con fill-mask |
| Parametros totales | 429.966.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor recomienda cargar los pesos en fp32; advierte de que bf16 degrada la precisión hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder de 380 millones de parámetros, y se afina por completo para una tarea de decisión con formato fill-mask. Cada opción candidata se prefija con un token de máscara; el modelo puntúa cada opción a partir de los logits de los tokens " yes" y " no" en esa posición de máscara. La función de pérdida aplica una sigmoide a la puntuación de cada opción y normaliza dividiendo por la suma de todas ellas (receta "sigmoid-norm").

El entrenamiento consistió en una época con batch 32 y learning rate 1.5e-5 sobre la mezcla Reason+Long de 13 conjuntos de datos descrita en LLM-as-Jev (arXiv:2610.02076), con el conjunto Nimble añadido. El prompt de entrenamiento es fijo y debe reproducirse exactamente: un bloque "State:" con los pasajes separados por líneas en blanco, la pregunta, la instrucción "Mark the correct option with yes and every other option with no." y una lista numerada de opciones con una máscara delante de cada una. El autor advierte de que un uso genérico de fill-mask no reproduce estos resultados.

Además del encoder principal, el repositorio incluye un cabezal de evidencias (`evidence_head/`) entrenado sobre el encoder congelado. Es un MLP sobre la concatenación del estado oculto de cada token del estado y el del token de máscara de la opción elegida, que asigna a cada token una puntuación de evidencia entre 0 y 1. Se entrenó con evidencia anotada por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas seleccionadas con una recompensa adaptada de SelfCite (arXiv:2502.09604). El autor aclara que predice evidencia anotada y no constituye una explicación del razonamiento del modelo.

## Capacidades

- Selección de opciones en un único forward pass, sin generación de texto ni decodificación autoregresiva.
- Puntuación de opciones candidatas mediante logits de máscara con los tokens " yes" y " no".
- Soporte de estado multi-pasaje: la lista `state` admite varios fragmentos (por ejemplo, un contrato y un conjunto de hechos) separados por líneas en blanco.
- Tareas de razonamiento de opción múltiple sobre la mezcla Reason+Long de 13 conjuntos de datos.
- Cabezal de evidencias opcional que puntúa cada token del estado según su probabilidad de formar parte de la evidencia anotada para la opción elegida.
- No dispone de tool calling, ni de modo agente, ni de capacidades multimodales, ni de generación libre de texto.

## Casos de uso

- Clasificación documental en producción: dado un contrato o un fragmento normativo como estado y una pregunta con opciones cerradas (por ejemplo, "¿es exigible esta cláusula?"), el modelo devuelve la opción elegida en una sola pasada, con un coste muy inferior al de un LLM generativo.
- Verificación de hechos sobre contexto: con varios pasajes como estado y una pregunta binaria ("¿el paquete fue entregado?"), el modelo decide a partir de la evidencia textual sin necesidad de generar una respuesta.
- Enrutado y etiquetado en pipelines de datos: seleccionar entre categorías predefinidas en tareas de clasificación de tickets, correos o incidencias, aprovechando el formato de opciones múltiples.
- Razonamiento multi-paso sobre contratos: la combinación de estado multi-pasaje y cabezal de evidencias permite localizar los fragmentos que sustentan la decisión, útil en revisión legal asistida.
- Evaluación de modelos de razonamiento: la mezcla de 13 conjuntos de datos (Reason+Long) permite usar el checkpoint como evaluador o juez de decisiones en experimentos de investigación.
- Selección de respuestas en sistemas de preguntas y respuestas: puntuar respuestas candidatas generadas por otro sistema y elegir la de mayor puntuación sin un segundo modelo generativo.
- Análisis de evidencia en documentos largos: el cabezal de evidencias asigna puntuaciones por token, lo que permite resaltar pasajes relevantes para revisión humana.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Precisión media en 13 conjuntos de datos (split dev) | 72,8 % |
| Precisión media en 13 conjuntos de datos (split test) | 71,9 % |

No se han publicado en la información disponible resultados desglosados por conjunto de datos ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos más activaciones; el autor exige cargar en fp32 y advierte de que bf16 altera los resultados (hasta 8 puntos de precisión en MuSiQue).
- Cabe en GPUs de consumo: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en fp32.
- GPUs de centro de datos (A100, H100) no son necesarias para este tamaño, aunque permiten mayor throughput en lotes.
- Despliegue: compatible con `transformers` (probado con transformers 5.20.2 y torch 2.9, que incluyen la clase UltraBERT). El autor indica no pasar `trust_remote_code=True`, porque el código remoto del repositorio base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (13 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 429,9 M | No disponible | 72,8 % dev / 71,9 % test | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

Los tres checkpoints hermanos comparten datos, ajustes y prompt, y difieren únicamente en la función de puntuación y la pérdida. No se dispone en la información proporcionada de comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- El modelo solo admite inglés; no hay soporte multilingüe declarado.
- El prompt de entrenamiento es fijo: desviarse del formato exacto (incluidos los tokens " yes" y " no" con espacio inicial y la máscara delante de cada opción) degrada los resultados.
- Debe cargarse en fp32: el uso de bf16 puede reducir la precisión hasta 8 puntos en documentos largos (MuSiQue).
- No debe pasarse `trust_remote_code=True`: el código remoto del repositorio base no carga correctamente los pesos.
- El cabezal de evidencias no es una explicación del razonamiento del modelo ni una probabilidad calibrada; los tokens positivos se ponderaron al alza durante el entrenamiento.
- El modelo no genera texto, no tiene tool calling ni capacidades de agente; su uso está restringido a selección entre opciones.
- Riesgo de alucinación: no disponible en la información proporcionada; al tratarse de un modelo de clasificación, el riesgo se manifiesta como selección incorrecta de opción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint hermano softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint hermano softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint hermano sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
