# CMU-POPE/Qwen3-VL-2B-MinimalEdit-self-step540

## Resumen

Qwen3-VL-2B-MinimalEdit-self-step540 es un ajuste fino (fine-tuning) de Qwen3-VL-2B-Instruct, un modelo multimodal de vision-lenguaje de aproximadamente 2.130 millones de parametros desarrollado por el grupo CMU-POPE. El modelo resuelve un problema concreto: mejorar la precision en razonamiento geometrico multimodal sobre el conjunto de datos Geometry3K, donde el estudiante debe interpretar una figura y resolver un problema matematico a partir de ella.

La innovacion principal es el metodo de entrenamiento: destilacion on-policy con "minimal-edit". El estudiante (el propio Qwen3-VL-2B-Instruct) genera soluciones a problemas de Geometry3K; cuando la respuesta final es incorrecta, un profesor (el mismo modelo base) recibe una descripcion textual de la figura y una solucion de referencia verificada, y se le pide que edite la solucion del estudiante lo minimo posible para hacerla correcta. El estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un termino correctivo de KL inversa en los incorrectos, restringido a los tokens donde el profesor discrepa del estudiante.

Es relevante ahora porque demuestra que un modelo pequeno (2B) puede mejorar sustancialmente en una tarea de razonamiento multimodal especifica mediante destilacion on-policy auto-dirigida, sin necesidad de un profesor de mayor tamano en el bucle de entrenamiento (aunque las soluciones de referencia provienen de Qwen3-VL-4B). El checkpoint corresponde al paso 540 de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, tipo qwen3_vl) |
| Parametros totales | 2.127.532.032 (~2,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal de vision-lenguaje con pipeline image-text-to-text. El checkpoint es un fine-tuning del modelo base sobre el split de entrenamiento de Geometry3K (dataset hiyouga/geometry3k), un conjunto de problemas geometricos con figuras y soluciones verificadas.

El entrenamiento emplea destilacion on-policy con edicion minima. El estudiante muestrea soluciones a problemas de Geometry3K viendo solo la imagen y la pregunta. Para cada rollout con respuesta final incorrecta, el profesor (el propio Qwen3-VL-2B-Instruct, actuando como self-teacher) recibe una descripcion textual de la figura y una solucion de referencia verificada (procedente de Qwen3-VL-4B), y se le pide que edite la solucion del estudiante lo minimo posible para hacerla correcta. El estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un termino de KL inversa correctivo en los incorrectos, restringido a los tokens donde el profesor discrepa del estudiante (mascara de tokens correctivos), con un peso de edicion de 0,01 salvo que se indique lo contrario. En inferencia, el estudiante ve unicamente la imagen y la pregunta. El checkpoint corresponde al paso 540 de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagen y pregunta.
- Razonamiento geometrico y matematico sobre figuras (entrenado especificamente en Geometry3K).
- Respuesta en formato conversacional (chat template con mensajes de usuario que incluyen imagen y texto).
- Capacidad de devolver la respuesta final en formato `\boxed{}` cuando se solicita en el prompt.
- Interpretacion de diagramas e imagenes junto con texto (pipeline image-text-to-text).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni otras modalidades.

## Casos de uso

- Resolucion automatica de problemas de geometria a partir de figuras: el modelo recibe una imagen de un diagrama geometrico y una pregunta ("Find x") y genera la solucion paso a paso con la respuesta final en `\boxed{}`. Es adecuado porque fue entrenado especificamente sobre Geometry3K con este formato.
- Asistente educativo de matematicas visuales: integrado en una plataforma de aprendizaje, el modelo puede interpretar figuras de ejercicios y ofrecer soluciones guiadas a estudiantes, aprovechando su capacidad multimodal y su entrenamiento en razonamiento geometrico.
- Generacion de soluciones de referencia para conjuntos de datos de geometria: el modelo puede usarse para producir soluciones candidatas sobre problemas de Geometry3K o similares, que luego se validan con un verificador simbolico o humano.
- Evaluacion de modelos multimodales: el checkpoint sirve como linea base o punto de comparacion en experimentos de destilacion on-policy y edicion minima, al ser un fine-tuning reproducible sobre un dataset publico.
- Prototipado de pipelines de razonamiento multimodal en entornos con recursos limitados: al ser un modelo de ~2,13B, puede desplegarse en GPUs de consumo para experimentos de vision-lenguaje sin requerir infraestructura de gran escala.
- Investigacion en destilacion on-policy: el modelo y su metodo documentado permiten reproducir y extender tecnicas de correccion basada en tokens donde el profesor discrepa del estudiante, aplicables a otras tareas de razonamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el tamano del repo es de 4,3 GB en safetensors, lo que orienta sobre el espacio en disco necesario.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano (~2,13B parametros), es previsible que quepa en GPUs de consumo, pero no se confirma en la documentacion.
- Si cabe en consumer GPU: no disponible de forma explicita.
- Opciones de despliegue: transformers (libreria indicada en la model card, con `AutoModelForImageTextToText` y `AutoProcessor`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-MinimalEdit-self-step540 | ~2,13B | no disponible | no disponible | Apache 2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | ~2,13B | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-VL-4B (referencia de soluciones) | ~4B (segun referencia en la model card) | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

El modelo es un fine-tuning del primero; la comparativa con el modelo base y con Qwen3-VL-4B es la mas directa, aunque no se dispone de cifras de rendimiento para ninguno en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible de forma explicita; al ser un modelo de razonamiento multimodal, existe riesgo de generar pasos o respuestas incorrectas, especialmente fuera del dominio de Geometry3K.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el modelo fue entrenado especificamente sobre Geometry3K; su rendimiento fuera de ese dominio no esta documentado. El checkpoint corresponde al paso 540 de un metodo de destilacion experimental, y no se han publicado benchmarks que validen su rendimiento en produccion. El uso de `\boxed{}` para la respuesta final depende de que el prompt lo solicite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-MinimalEdit-self-step540
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hiyouga/geometry3k
