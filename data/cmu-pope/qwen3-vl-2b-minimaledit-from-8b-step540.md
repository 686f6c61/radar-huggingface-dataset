# CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-step540

## Resumen

Qwen3-VL-2B-MinimalEdit-from-8B-step540 es un modelo multimodal de tipo image-text-to-text publicado por el grupo CMU-POPE. Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-2B-Instruct, orientado a razonamiento geometrico multimodal sobre el conjunto de datos Geometry3K. El modelo recibe una imagen (por ejemplo, un diagrama geometrico) y una pregunta en lenguaje natural, y genera una solucion razonada con la respuesta final.

La relevancia tecnica del modelo no esta en la arquitectura (heredada integramente de Qwen3-VL-2B-Instruct) sino en el metodo de entrenamiento: destilacion on-policy con edicion minima (minimal-edit on-policy distillation). Un modelo profesor de 8B parametros (Qwen3-VL-8B-Instruct) corrige las soluciones erroneas del estudiante de 2B con ediciones minimas, y un modelo de 4B aporta soluciones de referencia verificadas. El resultado es un estudiante de 2B que mejora su capacidad de razonamiento geometrico sin cambiar su arquitectura ni su tamano.

Con 2.127.532.032 parametros y un repositorio de 4,3 GB en formato safetensors, el modelo esta pensado para investigacion en destilacion multimodal y en evaluacion de razonamiento visual, no como un asistente generalista de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_vl), basada en Qwen3-VL-2B-Instruct |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_vl del modelo base Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imagenes y texto en un unico espacio de tokens y genera texto. No se han publicado detalles adicionales sobre el numero de capas, dimensiones ocultas ni mecanismo de atencion en la informacion disponible.

El entrenamiento se realizo mediante minimal-edit on-policy distillation sobre el split de entrenamiento de Geometry3K. El procedimiento es el siguiente: el estudiante (Qwen3-VL-2B-Instruct) muestrea soluciones a problemas de geometria a partir de la imagen y la pregunta; para cada rollout con respuesta final incorrecta, el profesor (Qwen3-VL-8B-Instruct) recibe una descripcion textual de la figura y una solucion de referencia verificada (generada por Qwen3-VL-4B), y se le pide que edite la solucion del estudiante lo minimo posible para hacerla correcta; el estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un termino de KL inversa correctivo en los incorrectos, restringido a los tokens donde el profesor discrepa del estudiante (mascara de tokens correctivos), con un peso de edicion de 0,01. El checkpoint publicado corresponde al paso 540 de entrenamiento del grupo principal. En inferencia, el estudiante solo ve la imagen y la pregunta.

## Capacidades

- Generacion de texto multimodal: recibe imagenes y texto y produce respuestas en lenguaje natural.
- Razonamiento geometrico multimodal: resolucion de problemas de geometria a partir de diagramas, con respuesta final formateada en `\boxed{}`.
- Razonamiento multi-paso: el entrenamiento con soluciones de referencia fomenta cadenas de razonamiento antes de la respuesta final.
- Conversacion: la model card indica pipeline conversacional y el ejemplo de uso emplea `apply_chat_template`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en el Hub).
- Capacidades especiales (vision, audio, thinking mode): vision si; audio y thinking mode no disponibles.

## Casos de uso

- Investigacion en destilacion multimodal: el modelo sirve como caso de estudio reproducible de destilacion on-policy con edicion minima, util para comparar tecnicas de destilacion de profesores grandes a estudiantes pequenos en tareas de razonamiento visual.
- Evaluacion de razonamiento geometrico: permite medir la mejora de un estudiante de 2B frente a su base Qwen3-VL-2B-Instruct en el split de test de Geometry3K, con el mismo protocolo de pregunta y respuesta en `\boxed{}`.
- Linea base para experimentos de edicion minima: al estar entrenado con un peso de edicion de 0,01, es un punto de partida para estudiar el efecto del peso de edicion o de la mascara correctiva en la transferencia de conocimiento.
- Tutoria educativa en geometria (prototipo): dado un diagrama y un enunciado, el modelo genera una solucion paso a paso; su tamano de 2B permite desplegarlo en una GPU consumer para pruebas de concepto en entornos educativos.
- Generacion de datos sinteticos de geometria: el modelo puede producir soluciones razonadas sobre diagramas para aumentar conjuntos de entrenamiento de otros modelos, siempre que se validen las respuestas.
- Analisis de figuras en pipelines de investigacion: integrado via transformers en scripts de evaluacion por lotes que procesan diagramas y preguntas y extraen la respuesta final del bloque `\boxed{}`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,3 GB en fp16/bf16 para los pesos del modelo (2,13B parametros), mas el coste de activaciones y del procesador de vision; en cuantizacion de 8 bits se reduciria a unos 2,2 GB y en 4 bits a unos 1,2 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con margen; A100, H100 o L40S para evaluacion por lotes y mayor throughput.
- GPU consumer: cabe en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-step540 | 2,13B | no disponible | Destilacion on-policy con edicion minima sobre Geometry3K | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-VL-2B-Instruct | 2,13B (aproximado, segun modelo base) | no disponible | Modelo base multimodal instruct | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B (aproximado, segun nombre) | no disponible | Profesor multimodal instruct | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B (aproximado, segun nombre) | no disponible | Generador de soluciones de referencia | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Dominio restringido: el ajuste se realizo exclusivamente sobre Geometry3K, por lo que el modelo puede degradar su comportamiento generalista respecto al base Qwen3-VL-2B-Instruct fuera de tareas de geometria.
- Riesgo de alucinacion: como todo modelo generativo, puede producir soluciones plausibles pero incorrectas; el formato `\boxed{}` no garantiza correccion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se han declarado la longitud de contexto ni los idiomas soportados; no se recomienda asumir capacidades multilingues.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base y los modelos profesor y de referencia tienen sus propias licencias que deben verificarse antes de un uso en produccion.
- Caveat de produccion: el checkpoint corresponde al paso 540 de un experimento de investigacion, con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion externa ni de benchmarks publicados.
- Dependencia del profesor: la calidad del ajuste depende de las soluciones de referencia de Qwen3-VL-4B y de las ediciones de Qwen3-VL-8B; errores en esas referencias pueden propagarse al estudiante.

## Enlaces

- Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-step540
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/hiyouga/geometry3k
