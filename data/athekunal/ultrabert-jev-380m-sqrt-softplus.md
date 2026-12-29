# Athekunal/ultrabert-jev-380m-sqrt-softplus

## Resumen

UltraBERT-JEV 380M (variante sqrt-softplus) es un modelo de decisión de tipo encoder desarrollado por Athekunal a partir de dmis-lab/UltraBERT-380M. No genera texto: recibe un estado (uno o varios pasajes), una pregunta y una lista de opciones, y elige una opción en un único forward pass puntuando cada alternativa mediante un token de máscara colocado delante de ella. La puntuación de cada opción se obtiene de los logits de `" yes"` y `" no"` en la posición de la máscara, combinados con una receta de softplus de raíz cuadrada normalizada sobre el conjunto de opciones.

El checkpoint cuenta con unos 430 millones de parámetros y está afinado por completo sobre el modelo base UltraBERT-380M. Se entrenó durante una época sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev, con Nimble añadido. La relevancia actual radica en que propone una alternativa de bajo coste a los LLM generativos para tareas de selección y enrutamiento: al no decodificar texto, la latencia y el coste por decisión son sustancialmente menores, y el modelo expone directamente una distribución de puntuaciones sobre las opciones.

La model card reporta una precisión media del 74,2 % en dev y del 71,5 % en test sobre los 13 conjuntos de datos, y del 58,8 % en seis benchmarks externos. El autor advierte explícitamente de que debe reportarse la media de cinco semillas (71,5 ± 0,2 % en test), no el resultado de este checkpoint concreto, que fue seleccionado por su precisión en dev.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (UltraBERT, clase `AutoModelForMaskedLM`, `custom_code`) |
| Parámetros totales | 429.966.336 (~430 M, según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entradas de hasta 10.240 tokens durante el entrenamiento |
| Tipos de cuantización | No se documentan cuantizaciones oficiales; el autor recomienda cargar en fp32 (fp16 equivalente; bf16 altera algunas decisiones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 3,4 GB; requiere `transformers` 5.20.2 y `torch` 2.9) |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT-380M completamente afinado, con un pipeline declarado de `fill-mask` y una tarea efectiva de selección múltiple. El prompt de entrenamiento inserta un token de máscara delante de cada opción y el modelo puntúa cada opción a partir de los logits de los tokens `" yes"` y `" no"` en esa posición. La receta de este checkpoint concreto es la softplus de raíz cuadrada de la diferencia `" yes"` menos `" no"`, normalizada por la suma sobre todas las opciones.

El entrenamiento se realizó durante una época, con tamaño de batch 32 y tasa de aprendizaje 2e-5, sobre la mezcla Reason+Long de 13 conjuntos de datos procedente del trabajo LLM-as-Jev, con Nimble añadido. La tasa de aprendizaje se eligió en el split de dev a partir del conjunto {0,5, 1, 1,5, 2, 3}×1e-5 (media de dos semillas); posteriormente se entrenaron cinco semillas nuevas y se seleccionó este checkpoint como el de mayor precisión en dev, sin usar el split de test para la selección. La model card no documenta RLHF, DPO ni otras técnicas de alineación; la innovación es la formulación de la tarea como decisión en un único forward pass con puntuación por token de máscara.

## Capacidades

- Selección de una opción entre varias dado un estado (uno o varios pasajes), una pregunta y una lista de opciones, en un único forward pass sin generación de texto.
- Puntuación de cada opción mediante logits de `" yes"` y `" no"` en la máscara, combinados con la receta sqrt-softplus normalizada.
- Procesamiento de contextos largos: entradas de hasta 10.240 tokens durante el entrenamiento.
- Razonamiento de tipo «System One»: decisiones rápidas sobre hechos y contexto (por ejemplo, verificación de afirmaciones, respuesta sobre un contrato o un conjunto de hechos).
- Soporte de prompts estructurados con etiquetas de opción `[k]` y tokens de máscara.
- No genera explicaciones ni justificación de la decisión.
- Sin soporte documentado de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de consultas en sistemas RAG: el modelo recibe el contexto recuperado y la pregunta del usuario, junto con opciones predefinidas (por ejemplo, responder, pedir aclaración, escalar a humano), y elige la acción con una puntuación; adecuado porque decide en un único forward pass con coste mínimo.
- Verificación de afirmaciones y respuesta a preguntas sobre documentos: dado un pasaje (contrato, acta, política interna) y una pregunta con opciones como «Sí» o «No», el modelo devuelve la opción puntuada más alta; encaja en la receta de la model card.
- Evaluación de opciones múltiples en pipelines de evaluación: sustituir un juez generativo por un encoder de 430 M parámetros para clasificar respuestas en conjuntos tipo MMLU o BoolQ, con la advertencia de que el rendimiento externo cae hasta ~58,8 %.
- Clasificación de acciones en interfaces conversacionales de bajo coste: enrutar intenciones hacia una lista cerrada de respuestas o flujos; el modelo puntúa cada opción y permite aplicar umbrales sobre la distribución de puntuaciones.
- Filtrado de candidatos en revisión de textos largos: dado un extracto de hasta 10.240 tokens y varias etiquetas (por ejemplo, «relevante», «irrelevante», «ambiguo»), seleccionar la categoría con menor sobrecarga que un LLM.
- Selección de respuesta en concursos de preguntas con contexto extenso: combinar varios pasajes en el campo `state` y dejar que el modelo puntúe las alternativas candidatas generadas por otro sistema.

## Benchmarks y rendimiento

La model card reporta las siguientes precisiones medias sobre los 13 conjuntos de datos de la mezcla de entrenamiento y sobre benchmarks externos:

| Conjunto / split | Este checkpoint | Media ± desviación estándar (5 semillas) |
|---|---|---|
| Dev (13 datasets) | 74,2 % | 73,0 ± 0,9 % |
| Test (13 datasets) | 71,5 % | 71,5 ± 0,2 % |
| Externo (6 benchmarks) | 58,8 % | 58,8 ± 0,5 % |

El autor indica explícitamente que se debe reportar la media de cinco semillas, no la precisión de este checkpoint concreto, ya que fue seleccionado por su rendimiento en dev. Además, señala que con pesos en fp16 los resultados coinciden con fp32, mientras que en bf16 cambian algunas decisiones límite (variación total de precisión dentro de 0,4 puntos, hasta 2 puntos en MuSiQue). No se publican resultados desglosados por benchmark (MMLU, BoolQ u otros concretos) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~430 M parámetros, los pesos en fp32 ocupan aproximadamente 1,7 GB y en fp16 unos 0,86 GB; el repositorio ocupa 3,4 GB porque incluye más que los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para fp16, lo que incluye RTX 3060, RTX 4070, RTX 4090, A100 y H100. El cuello de botella real es la longitud de secuencia (hasta 10.240 tokens), que aumenta el uso de memoria de activaciones y KV cache según el batch.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 o superiores, y probablemente en GPUs de 4 GB con fp16 y batches pequeños; conviene validar la memoria efectiva con la longitud real de los prompts.
- Opciones de despliegue: `transformers` 5.20.2 con PyTorch 2.9 y la clase UltraBERT incluida; el autor advierte de no pasar `trust_remote_code=True` porque el código remoto del repo base nombra los pesos de forma distinta y dejaría peso sin cargar. No se documentan soportes específicos de vLLM, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no se han publicado mediciones concretas; al ser un encoder de 430 M en un único forward pass, la latencia será del orden de milisegundos en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión | Licencia | Notas |
|---|---|---|---|---|---|
| UltraBERT-JEV 380M sqrt-softplus (este) | ~430 M | 10.240 tokens | 71,5 % test interno; 58,8 % externo | Apache 2.0 | Comparte datos y prompts con las otras tres recetas JEV |
| ultrabert-jev-380m-softmax-yes | ~430 M | 10.240 tokens | No disponible en la información | Apache 2.0 | Puntuación = logit `" yes"`; softmax sobre opciones |
| ultrabert-jev-380m-softmax-yesno | ~430 M | 10.240 tokens | No disponible en la información | Apache 2.0 | Puntuación = `" yes"` − `" no"`; softmax sobre opciones |
| ultrabert-jev-380m-sigmoid-norm | ~430 M | 10.240 tokens | No disponible en la información | Apache 2.0 | Diferencia `" yes"` − `" no"` con sigmoide normalizado |
| dmis-lab/UltraBERT-380M (base) | ~380 M | No disponible | No disponible | No disponible | Modelo base sin afinado para decisión |

Las cuatro recetas JEV comparten datos, hiperparámetros y formato de prompt, diferenciándose únicamente en la función de puntuación y la pérdida. No se dispone de comparación con LLMs generativos ni con otros encoders en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el rendimiento fuera de la mezcla de entrenamiento es considerablemente inferior (58,8 % en seis benchmarks externos como MMLU y BoolQ).
- No justifica sus decisiones: no hay explicación, cadena de razonamiento ni texto generado.
- El modelo fue entrenado con entradas de hasta 10.240 tokens; secuencias más largas quedan fuera de su rango de entrenamiento.
- El uso incorrecto del prompt degrada los resultados: la model card advierte de que hay que usar exactamente el formato con tokens `" yes"` y `" no"`, y que el uso genérico de fill-mask no reproduce las cifras publicadas.
- Cargar los pesos en bf16 modifica algunas decisiones límite; se recomienda fp32 (o fp16).
- No pasar `trust_remote_code=True`: el código remoto del repositorio base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- El checkpoint fue seleccionado por precisión en dev; conviene reportar la media de cinco semillas (71,5 ± 0,2 % en test) en lugar de su resultado individual.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los conjuntos de datos de entrenamiento (no detalladas en la información disponible).
- Riesgo de alucinación sustituido por riesgo de calibración deficiente: al no generar texto, el riesgo se traslada a decisiones erróneas en opciones ambiguas; no hay probabilidades calibradas más allá de la receta sqrt-softplus normalizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
- Modelo base UltraBERT-380M: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
