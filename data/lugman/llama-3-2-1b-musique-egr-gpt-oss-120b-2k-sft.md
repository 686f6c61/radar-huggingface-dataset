# lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT es un ajuste fino de meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Llama 3.2 de 1B parámetros y se entrena sobre 2.000 preguntas multi-salto (2 y 3 saltos) del conjunto MuSiQue, cuyas soluciones docentes fueron reescritas por gpt-oss-120b mediante una tecnica denominada Exemplar-Guided Rewriting (EGR). Esta tecnica reescribe cada solucion en el estilo de las respuestas propias del modelo estudiante, buscando alinear la distribucion del texto de entrenamiento con la del alumno.

El objetivo es mejorar el razonamiento multi-salto en un modelo pequeno de 1B parámetros, un escenario donde los modelos grandes suelen tener ventaja. El modelo tiene 1.235.814.400 parámetros reales segun los pesos en safetensors, un repositorio de 7,4 GB y licencia llama3.2. Esta pensado exclusivamente para ingles y para generacion de texto conversacional.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de destilacion con reescritura guiada por ejemplos aplicada a un modelo muy pequeno; por otro, permite evaluar con datos concretos hasta donde llega un 1B ajustado para multi-hop frente a modelos mayores. El autor publica puntuaciones medias de tres ejecuciones en MuSiQue, MATH, IFEval, ARC-Challenge y MBPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 1B Instruct soporta 128K, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan versiones GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1,23 mil millones de parámetros. El entrenamiento se realiza sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos, un dataset de razonamiento multi-hop que exige encadenar evidencia de varios pasajes. Las soluciones docentes originales fueron reescritas por gpt-oss-120b con Exemplar-Guided Rewriting (EGR): cada solucion se reformula imitando el estilo de las respuestas que el propio modelo estudiante genera para la misma tarea. El dataset asociado es lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuracion `egr`.

El entrenamiento consta de tres epocas con semilla 3407. El repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda epoca, ademas de los pesos finales. No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO; la informacion indica unicamente SFT sobre las reescrituras EGR. La innovacion tecnica destacable es precisamente el EGR: alinear el estilo de las soluciones docentes con el del alumno para reducir la discrepancia distribucional entre el texto de entrenamiento y las respuestas que el modelo produce en inferencia.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Instruct.
- Razonamiento multi-hop: entrenado especificamente para responder preguntas que requieren combinar evidencia de 2 o 3 pasajes.
- Respuesta a preguntas extractivas y de tipo F1/exact match sobre contextos de MuSiQue.
- Razonamiento matematico basico (evaluado en MATH, con rendimiento bajo).
- Generacion de codigo a nivel basico (evaluado en MBPP, con rendimiento bajo).
- Seguimiento de instrucciones (evaluado en IFEval).
- Conocimiento general y razonamiento cientifico (evaluado en ARC-Challenge).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado como capacidad de agente; el multi-hop se limita al formato de entrenamiento.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre destilacion y reescritura guiada por ejemplos: el modelo sirve como caso de estudio reproducible (semilla 3407, dataset publico) para medir el efecto de EGR en un modelo de 1B frente a SFT convencional.
- Responder preguntas multi-hop en ingles sobre un corpus cerrado: dado un conjunto de pasajes, el modelo encadena evidencia de 2 o 3 documentos para producir una respuesta corta, adecuado por su entrenamiento especifico en MuSiQue.
- Evaluacion comparativa de modelos pequenos: util como linea base de 1B en benchmarks de razonamiento (MuSiQue, ARC-Challenge, IFEval) para contrastar con modelos mayores o con otras tecnicas de destilacion.
- Prototipado de sistemas de QA con restricciones de hardware: al ser un 1B, se puede desplegar en GPU de consumo para experimentos de recuperacion aumentada (RAG) con contexto corto, aunque con calidad limitada.
- Generacion de respuestas de estilo controlado: el EGR produce respuestas con un estilo alineado al del alumno, util en estudios de personalidad o formato de respuesta en modelos pequenos.
- Filtrado y clasificacion de pares pregunta-respuesta: el modelo puede puntuar la plausibilidad de respuestas cortas en pipelines de anotacion, siempre con supervision humana.
- Docencia y demostraciones: ejemplo didactico de ajuste fino de Llama 3.2 1B con transformers y publicacion de ramas por epoca.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluacion, en porcentaje, segun la model card:

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 44,7 |
| MuSiQue | exact match | 36,1 |
| MATH | accuracy | 5,5 |
| IFEval | accuracy | 36,0 |
| ARC-Challenge | accuracy | 35,8 |
| MBPP | pass rate | 33,3 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,3-1,5 GB de pesos; en 4 bits, unos 0,7-1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 y H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, en RTX 3060/4060/4090 y en GPUs integradas con suficiente memoria compartida mediante llama.cpp.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp, Ollama y vLLM no se confirman en la informacion, aunque al ser safetensors de Llama son convertibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT | 1,23B | no disponible | llama3.2 | Hugging Face | Ajuste fino especifico en MuSiQue; 175 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128K (segun model card del base) | llama3.2 | Hugging Face | Modelo base; sin ajuste multi-hop especifico |
| Otros ajustes de Llama-3.2-1B en MuSiQue | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de rendimiento de los modelos alternativos en los mismos benchmarks dentro de la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- El ajuste se limita a 2.000 preguntas de MuSiQue con 2 y 3 saltos; puede sobreajustar al formato y estilo de ese dataset y degradar el rendimiento en tareas generales.
- Riesgo de alucinacion: como todo modelo de 1B, tiende a inventar hechos cuando la evidencia no esta en el contexto; no debe usarse sin verificacion en produccion.
- Rendimiento bajo en matematicas (5,5 en MATH) y codigo (33,3 en MBPP): no es adecuado para tareas cuantitativas o de programacion exigentes.
- IFEval de 36,0 y ARC-Challenge de 35,8 indican un seguimiento de instrucciones y razonamiento cientifico limitados.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia comunitaria de Llama 3.2, que incluyen restricciones y obligaciones de atribucion; revisar antes de desplegar.
- No se documentan sesgos especificos, pero hereda los del modelo base y los del dataset MuSiQue.
- El repositorio incluye ramas por epoca (`epoch-1`, `epoch-2`) ademas de los pesos finales; conviene fijar la revision concreta en produccion para reproducibilidad.
- No hay informacion sobre cuantizaciones oficiales ni sobre soporte de tool calling; verificar antes de integrar en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Dataset MuSiQue (referencia): https://huggingface.co/datasets/dgslibisey/MuSiQue
