# lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo parte de la arquitectura Qwen2 de Alibaba y se especializa en responder preguntas de razonamiento multi-salto (multi-hop), concretamente sobre el conjunto de datos MuSiQue. El autor ha entrenado el modelo sobre 2.000 preguntas de 2 y 3 saltos cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash mediante una tecnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solucion en el estilo de las respuestas propias del estudiante.

El modelo es relevante como ejemplo de destilacion de conocimiento (knowledge distillation) desde un modelo docente grande hacia un modelo pequeno de 1.500 millones de parametros, aplicada a una tarea concreta de razonamiento multi-paso. No es un modelo de proposito general ni compite con los grandes modelos frontera: es un artefacto de investigacion orientado a medir cuanto razonamiento multi-hop puede absorber un modelo de 1,5B mediante datos sinteticos reescritos.

La ficha tecnica se limita a los datos publicados por el autor; el modelo no incluye documentacion sobre arquitectura interna, composicion del dataset de preentrenamiento ni detalles del proceso de alineacion mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; se asume compatibilidad con cuantizaciones estandar de la familia Qwen2, no confirmado por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con 1.543.714.304 parametros, sin mezcla de expertos. El autor no detalla en la model card la configuracion de capas, cabezas de atencion ni dimension del estado oculto, por lo que esos datos se consideran no disponibles en la informacion proporcionada.

El entrenamiento consiste en un ajuste fino supervisado sobre 2.000 preguntas de MuSiQue (2 y 3 saltos). Las soluciones docentes originales fueron reescritas por DeepSeek v4.1 Flash con Exemplar-Guided Rewriting (EGR): cada solucion se reformula imitando el estilo de las respuestas que el propio estudiante produce para la misma tarea, de modo que el formato de los datos de entrenamiento sea coherente con la distribucion del alumno. Se entrenaron tres epocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda epoca. No se documenta el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles.
- Razonamiento multi-hop sobre preguntas de 2 y 3 saltos (dominio MuSiQue).
- Resolucion de problemas matematicos basicos (evaluado en MATH).
- Generacion de codigo Python sencillo (evaluado en MBPP).
- Seguimiento de instrucciones en formato acotado (evaluado en IFEval).
- Razonamiento de sentido comun y cientifico a nivel de primaria/secundaria (evaluado en ARC-Challenge).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible como capacidad declarada; el modelo solo se ha evaluado en tareas de QA multi-hop.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en destilacion de razonamiento: sirve como caso de estudio de como un modelo de 1,5B puede absorber trazas de razonamiento de un docente grande reescritas en su propio estilo; util para experimentos academicos sobre EGR y calidad de datos sinteticos.
- Benchmarking de razonamiento multi-hop: al estar evaluado especificamente en MuSiQue, es adecuado como linea base en experimentos que midan F1 y exact match en QA multi-salto con modelos pequenos.
- Prototipado de asistentes de QA documental: puede integrarse en pipelines de retrieval-augmented generation (RAG) para responder preguntas que requieran combinar informacion de varias fuentes, aunque su contexto maximo no esta documentado y debe validarse antes de produccion.
- Evaluacion comparativa de tecnicas de reescritura de datos: permite contrastar EGR frente a otras estrategias de generacion de datos docentes manteniendo fijo el modelo base y el tamano.
- Educacion y divulgacion: util para demostrar de forma reproducible (semilla 3407, ramas por epoca) el efecto del numero de epocas en el rendimiento de un ajuste fino pequeno.
- Generacion de codigo en entornos controlados: con una tasa de acierto en MBPP del 37,9 %, puede usarse en tareas de autocompletado o generacion de fragmentos simples en herramientas internas, no en produccion critica.
- Experimentos de alineacion de formato: el ajuste con IFEval al 33,3 % lo hace apropiado para estudiar como el formato de los datos docentes afecta al seguimiento de instrucciones en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones, en porcentaje):

| Benchmark | Metrica | Puntuacion |
|---|---|---|
| MuSiQue | F1 | 43,5 |
| MuSiQue | Exact match | 35,1 |
| MATH | Accuracy | 36,3 |
| IFEval | Accuracy | 33,3 |
| ARC-Challenge | Accuracy | 65,4 |
| MBPP | Pass rate | 37,9 |

No se han publicado resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otros modelos en la informacion disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB. Estas cifras son estimaciones tecnicas y no estan confirmadas por el autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16 o cuantizado. Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama y vLLM mediante conversion a GGUF o carga directa de safetensors; estas ultimas no estan confirmadas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek | 1,54B | no disponible | QA multi-hop (MuSiQue) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens (segun documentacion publica de Qwen, no confirmado en esta ficha) | Proposito general, instrucciones | Apache 2.0 | Hugging Face |
| Otros ajustes de Qwen2.5-1.5B sobre MuSiQue | no disponible | no disponible | QA multi-hop | variable | Hugging Face |

La comparacion con el modelo base es la mas relevante, pero la model card no incluye las puntuaciones del base en los mismos benchmarks, por lo que no se puede afirmar la magnitud de la mejora. No se dispone de datos de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado y probablemente degrade el rendimiento.
- La longitud de contexto no esta documentada; no debe asumirse la ventana de 32.768 tokens de la familia Qwen2 sin verificacion empirica.
- Riesgo de alucinacion inherente a los modelos de 1,5B, especialmente en preguntas multi-hop que requieren combinar hechos no vistos durante el ajuste.
- El ajuste se ha realizado sobre solo 2.000 ejemplos de un unico dataset (MuSiQue); el modelo puede sobreajustar al estilo y formato de ese corpus y generalizar mal a otras tareas de razonamiento.
- Las puntuaciones en MATH (36,3 %), IFEval (33,3 %) y MBPP (37,9 %) son bajas en terminos absolutos y desaconsejan su uso en produccion para matematicas, seguimiento estricto de instrucciones o generacion de codigo.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y los del corpus MuSiQue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye como artefacto de investigacion.
- El repositorio ocupa 9,3 GB, lo que sugiere la presencia de multiples ramas de pesos (epoch-1, epoch-2, pesos finales); conviene revisar que rama se descarga para evitar duplicar espacio.
- No hay informacion sobre el proceso de alineacion (RLHF/DPO) ni sobre filtrado de datos, lo que limita la evaluacion de riesgos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Dataset MuSiQue (referencia de la tarea): no disponible en la informacion proporcionada
- Paper de MuSiQue: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
