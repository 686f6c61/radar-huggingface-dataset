# Athekunal/ultrabert-jev-380m-sigmoid-norm

## Resumen

UltraBERT-JEV 380M (checkpoint `sigmoid-norm`) es un modelo de decisión basado en un encoder: recibe un estado (uno o varios pasajes de contexto), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass, sin generar texto libre. Lo desarrolla el usuario Athekunal como un fine-tuning completo de dmis-lab/UltraBERT-380M, un encoder de 380 millones de parámetros, al que se le añade un token de máscara delante de cada opción y se puntúa la opción *k* a partir de los logits de ese token de máscara.

La receta concreta de este checkpoint es la sigmoide de la diferencia de logits entre los tokens " yes" y " no", normalizada por la suma sobre todas las opciones. Se entrenó durante una época (batch 32, learning rate 1e-5) sobre la mezcla de 13 datasets Reason+Long del trabajo LLM-as-Jev, con Nimble añadido. Es relevante ahora porque propone una alternativa de bajo coste a los LLM generativos para tareas de clasificación y selección de opciones (*decision-making*): un encoder de 380M que responde en un solo paso, con 73,8 % de accuracy media en desarrollo y 72,7 % en test sobre 13 datasets, y que sirve como pieza de "System One" dentro de pipelines donde la latencia y el coste importan.

El repositorio es de acceso abierto (Apache 2.0), está orientado a inglés y se distribuye en safetensors, con un tamaño de repo de 3,5 GB que incluye además una pequeña cabeza de evidencia entrenada sobre el encoder congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-380M, clase `UltraBERT` de transformers) con fine-tuning completo para selección de opciones mediante tokens de máscara |
| Parametros totales | 429.966.336 (metadatos del Hub); 380M en la denominación comercial del modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en safetensors; la model card recomienda cargar en fp32 (fp16 equivalente; bf16 altera decisiones límite, con hasta 2 puntos de diferencia en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder de tipo transformer de 380M de parámetros. Sobre ese encoder se realiza un fine-tuning completo con una formulación de *fill-mask* adaptada a decisión: el prompt incluye un token de máscara delante de cada opción, y la opción *k* se puntúa a partir de los logits del token de máscara correspondiente. La puntuación usada en este checkpoint es la diferencia entre los logits de los tokens " yes" y " no", transformada mediante sigmoide y normalizada por la suma de las sigmoides de todas las opciones. La decisión final es la opción con mayor puntuación.

El entrenamiento se hizo durante una época con batch 32 y learning rate 1e-5 sobre la mezcla de 13 datasets del trabajo Reason+Long de LLM-as-Jev, con el conjunto Nimble añadido. El learning rate se seleccionó en el split de desarrollo a partir del conjunto {0,5, 1, 1,5, 2, 3}×1e-5 (media de dos semillas), y después se entrenaron cinco semillas nuevas; el checkpoint publicado es el de mayor accuracy en desarrollo, sin usar el test para elegirlo. La model card advierte de un problema de estabilidad: con learning rates de 2e-5 o superiores algunas semillas saturan la sigmoide de todas las opciones, el gradiente cae a cero en alrededor de 15 pasos y la accuracy queda en nivel de azar. También recomienda usar el prompt exacto de entrenamiento (con los tokens " yes" y " no") y no pasar `trust_remote_code=True`, ya que el código remoto del repo base nombra los pesos de forma distinta y estos quedarían sin cargar.

## Capacidades

- Selección de una opción entre varias (`multiple-choice`) a partir de un estado y una pregunta, en un único forward pass, sin generación de texto.
- Puntuación de cada opción individual mediante la diferencia de logits " yes" − " no" transformada con sigmoide y normalizada, lo que permite ordenar las alternativas además de elegir una.
- Manejo de estados compuestos por varios pasajes (`state` es una lista de fragmentos, cada uno seguido de una línea en blanco), útil para contratos o contextos con hechos separados.
- Clasificación binaria y preguntas de sí/no (por ejemplo, "Was the parcel delivered?" con opciones "Yes" y "No").
- Interpretación acompañada opcional: el directorio `evidence_head/` contiene una pequeña cabeza entrenada sobre el encoder congelado que asigna a cada token del estado una puntuación de evidencia entre 0 y 1 para la opción elegida.
- Capacidad multilingüe: no disponible; solo inglés.
- Tool calling, function calling, agentes y razonamiento multi-paso generativo: no disponibles; el modelo no genera texto ni cadenas de pensamiento.

## Casos de uso

- Clasificación de documentos largos por opciones predefinidas: pasar el texto del documento como estado y una lista de categorías como opciones; el modelo devuelve el índice de la opción más probable en un solo paso, con un coste inferior al de un LLM generativo del mismo rango de precisión.
- Revisión de cumplimiento contractual (ContractNLI y similares): el estado contiene el contrato y los hechos candidatos, y el modelo decide si cada hipótesis está implicada, contradicha o no determinada; la cabeza de evidencia añade un ranking por token para señalar el fragmento relevante.
- Validación de hechos en pipelines RAG: dado un contexto recuperado y una afirmación convertida en pregunta con opciones ("Yes"/"No"), el modelo decide si el contexto respalda la afirmación, lo que sirve como filtro previo a la respuesta final de un LLM.
- Enrutado y selección en agentes: elegir entre herramientas, intenciones o rutas de proceso escribiendo las alternativas como opciones; al no generar texto, la decisión es determinista y barata en tokens.
- Preguntas de razonamiento multi-salto con verificación de evidencia: para conjuntos como MuSiQue, el modelo selecciona la respuesta entre opciones y la cabeza de evidencia marca los tokens que probablemente corresponden a la evidencia anotada (con la salvedad de que no es una explicación del razonamiento).
- Etiquetado a bajo coste y destilación: usar el modelo como anotador sobre nuevos datos (por ejemplo, para entrenar o evaluar otros clasificadores) aprovechando que una inferencia produce puntuaciones para todas las opciones en una sola pasada.
- Evaluación comparativa de recetas de decisión: el mismo dataset y prompt se publican con cuatro formulaciones de pérdida y puntuación, lo que facilita experimentos controlados sobre funciones de pérdida para modelos de decisión.

## Benchmarks y rendimiento

| Metrica | Este checkpoint | Media ± SD en 5 semillas |
|---|---|---|
| Accuracy en desarrollo (media de 13 datasets) | 73,8 % | 72,2 ± 1,1 % |
| Accuracy en test (media de 13 datasets) | 72,7 % | 70,9 ± 1,4 % |
| Evaluación externa (6 benchmarks) | 59,2 % | 59,5 ± 0,8 % |

No se han publicado resultados desglosados por dataset (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card advierte explícitamente de que debe reportarse la media de las cinco semillas y no la puntuación de test de este checkpoint concreto, ya que fue seleccionado por su accuracy en desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo de 430M de parámetros ocupa aproximadamente 1,7 GB, más overhead de activaciones y del tokenizador; en fp16 alrededor de 0,9 GB. La model card recomienda fp32 o fp16 y desaconseja bf16 porque cambia decisiones límite.
- GPU recomendadas: cabe holgadamente en cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100, donde el modelo ocuparía una fracción mínima de memoria.
- También puede ejecutarse en CPU para cargas de baja concurrencia, dado el tamaño reducido.
- Opciones de despliegue: la model card muestra un uso directo con `transformers` (probado con `transformers` 5.20.2 y `torch` 2.9, que ya incluyen la clase `UltraBERT`) y `AutoModelForMaskedLM`; el repo está marcado como compatible con endpoints. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que la decisión se produce en un único forward pass sin generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430M | no disponible | Encoder de decisión por opción, sigmoide normalizada | Apache 2.0 | Hugging Face (148 descargas) |
| Athekunal/ultrabert-jev-380m-softmax-yes | 430M (misma base) | no disponible | Encoder de decisión, puntuación con logit " yes" y softmax | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | 430M (misma base) | no disponible | Encoder de decisión, " yes" − " no" con softmax | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | 430M (misma base) | no disponible | Encoder de decisión, raíz cuadrada de softplus normalizada | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M | 380M | no disponible | Encoder base sin fine-tuning para decisión | no disponible | Hugging Face |

Las cuatro recetas comparadas comparten datos, ajustes y prompt, y difieren solo en la función de puntuación y la pérdida; no se han publicado resultados comparativos entre ellas en la información disponible. No disponible la comparación con modelos de otras familias.

## Limitaciones y advertencias

- Uso fuera de formato: la model card indica que debe usarse el prompt exacto de entrenamiento, con los tokens " yes" y " no"; un uso genérico de `fill-mask` no reproduce los resultados reportados.
- Estabilidad del entrenamiento: la receta puede dejar de aprender pronto; con learning rates de 2e-5 o superiores varias semillas saturan la sigmoide de todas las opciones y la accuracy se queda en nivel de azar. Hay que mantener el learning rate en 1e-5 o menos para reentrenar.
- Precisión numérica: la model card recomienda fp32 o fp16; bf16 altera algunas decisiones límite (hasta 2 puntos en MuSiQue).
- Selección del checkpoint: este punto de control se eligió por su accuracy en desarrollo, por lo que su resultado en test está sesgado al alza; debe reportarse la media de las cinco semillas.
- Limitación de idioma: solo inglés, lo que descarta su uso directo en castellano u otros idiomas.
- Riesgo de alucinación: el modelo no genera texto, pero sí puede elegir una opción incorrecta cuando la evidencia es ambigua; la accuracy externa media (59,2 %) es sensiblemente inferior a la interna (72,7 %), lo que indica menor fiabilidad fuera de la distribución de entrenamiento.
- Cabeza de evidencia: sus puntuaciones no son probabilidades calibradas (los tokens positivos se sobrerrepresentaron en el entrenamiento) y predicen la evidencia anotada, no cómo llegó el modelo a su decisión.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Restricción técnica de carga: no pasar `trust_remote_code=True`, porque el código remoto del repo base nombra los pesos de otra forma y quedarían sin cargar.
- Tamaño del repo: 3,5 GB, muy superior al peso del modelo (~1,7 GB en fp32), lo que hay que considerar en descargas y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint alternativo (softmax-yes): https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint alternativo (softmax-yesno): https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint alternativo (sqrt-softplus): https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
