# AbstractPhil/glm-4.6v-flash-think-symbolic-image

## Resumen

GLM-4.6V-Flash think symbolic image es un adaptador LoRA entrenado sobre el modelo vision-lenguaje zai-org/GLM-4.6V-Flash de Zhipu AI, un modelo de aproximadamente 10.000 millones de parametros que combina un codificador visual GLM-4V de 24 capas con el modelo de lenguaje GLM-4-9B de 40 capas. El adaptador, desarrollado por AbstractPhil, especializa el modelo base en una tarea muy concreta: la lectura estructurada de imagenes fotograficas mediante una cadena de pensamiento en lenguaje llano, seguida de formulaciones (caption, prompt, etiquetas, critica) y de preguntas con sus respuestas y su justificacion.

El modelo resuelve el problema de generar descripciones visuales razonadas y auditables, en lugar de captions planos. Cada lectura se organiza en pasos nombrados (`see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`) y cada pregunta se etiqueta segun si su respuesta es un hecho de la imagen (`[record]`), una inferencia de la cadena (`[chain]`) o queda sin resolver (`[unknown]`). Es relevante para investigadores interesados en vision-lenguaje con razonamiento explicito y en tecnicas de adaptacion que preservan el comportamiento del modelo base.

La version 1.2 se entreno con 91.138 filas (frente a las 20.836 de la version 1) en una sola pasada de 10.137 pasos, con una tasa de aprendizaje de 2e-4 y un segundo objetivo que mantiene las respuestas del adaptador cerca de las del modelo base en peticiones ordinarias. El repositorio es un registro de investigacion; la release oficial se publica en una cuenta distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer vision-lenguaje (codificador visual GLM-4V de 24 capas + LM GLM-4-9B de 40 capas) |
| Parametros totales | no disponible (modelo base de ~10.000 millones; el adaptador LoRA no declara su recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales, no detalladas en la informacion) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre GLM-4.6V-Flash, cuyo tronco combina un codificador de vision de 24 capas con un decodificador de lenguaje de 40 capas y unos 9.000 millones de parametros. El entrenamiento consistio en una unica pasada sobre 91.138 filas (10.137 pasos) a una tasa de aprendizaje de 2e-4, la misma de la version 1, que a su vez se entreno en dos pasadas sobre 20.836 filas (2.724 pasos). Las filas son lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 son lecturas largas. Las filas se tomaron de la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de COCO 2017 bajo otras licencias, 609 filas reservadas para evaluacion y 16 sin imagen disponible. Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude.

La innovacion principal es el segundo objetivo de entrenamiento: junto a la tarea de lectura, el adaptador se regulariza para mantener sus elecciones de siguiente palabra cerca de las de GLM-4.6V-Flash en peticiones ordinarias (417 peticiones escritas por Qwen3.5-9B y Qwen3.5-4B, filtradas por reglas y respondidas por el modelo base). El resultado es que el adaptador cambia el comportamiento del modelo cuando se le pide una lectura y poco mas: en peticiones ordinarias retenidas responde en la forma de la lectura en 0 de las 235 preguntas y peticiones de texto evaluadas, frente a 232 de 235 en la version 1, entrenada sin ese objetivo. El entrenamiento muestra la imagen de cada fila relativa a una imagen (las especificaciones dibujadas no tienen imagen), y las fotografias COCO 2017 incluidas son solo las de licencia Attribution de sus autores o sin restricciones de copyright conocidas.

## Capacidades

- Generacion de cadenas de pensamiento visuales estructuradas: entre 1 y 2 pensamientos para una mirada rapida, de 3 a 5 para una mirada cercana y de 6 a 10 para una mirada larga, con pasos nombrados de un vocabulario fijo de 16.
- Image captioning en multiples formatos: caption descriptivo, prompt de generacion de imagen, etiquetas y critica, ordenados por profundidad.
- Formulacion de preguntas sobre la imagen con su respuesta y el criterio que la resuelve, etiquetadas como hecho de la imagen, inferencia de la cadena o desconocido.
- Razonamiento visual explicito y auditable: relaciones espaciales (`relate`), conteo (`count`), forma (`form`), iluminacion (`light`), color (`colour`), atmosfera (`mood`), intencion (`intend`) y narracion (`story`).
- Capacidades heredadas del modelo base GLM-4.6V-Flash para conversacion imagen-texto y texto, con comportamiento preservado por el segundo objetivo de entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades de agente y razonamiento multi-paso: parciales; el modelo produce cadenas de pasos, pero no se documenta integracion con agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Catalogacion y descripcion de fondos fotograficos: el modelo genera captions, etiquetas y prompts de forma consistente para lotes de imagenes, con pasos de conteo y relacion espacial que permiten auditar la descripcion frente a la imagen.
- Generacion de prompts para modelos texto-a-imagen: la salida incluye un campo `prompt` derivado de la lectura, util para construir pares imagen-prompt en pipelines de sintesis.
- Revision de calidad de descripciones existentes: el campo de critica y los pasos `check` y `compare` permiten contrastar un caption dado con la lectura del modelo y detectar omisiones o errores.
- Anotacion asistida con trazabilidad: las preguntas etiquetadas como `[record]`, `[chain]` o `[unknown]` separan hechos observados de inferencias, lo que facilita la validacion humana en conjuntos de datos de vision.
- Investigacion en razonamiento visual: el formato de cadena con pasos nombrados sirve como banco de pruebas para estudiar si el razonamiento explicito mejora la fidelidad de las descripciones.
- Analisis de obras de arte y documentos visuales: el entrenamiento incluye pinturas de la National Gallery of Art y especificaciones dibujadas, por lo que el adaptador puede emplearse en tareas de descripcion de material artistico y tecnico.
- Evaluacion de sesgos en descripciones visuales: la metrica de menciones de rotulacion (lettering) permite medir cuanto texto de la imagen incorpora el modelo en sus lecturas, util para estudiar fuga de informacion sensible.

## Benchmarks y rendimiento

La model card no presenta resultados en benchmarks estandar (MMLU, HumanEval, GSM8K y similares). Los unicos datos cuantitativos publicados son metricas internas de evaluacion sobre conjuntos retenidos:

| Metrica | Resultado |
|---|---|
| Peticiones ordinarias respondidas en forma de lectura (v1.2) | 0 de 235 |
| Peticiones ordinarias respondidas en forma de lectura (v1) | 232 de 235 |
| Imagenes retenidas con rotulacion sin nombre, credito ni URL (de 300) | 245 |
| Mencion de una palabra rotulada en mirada cercana (de 245) | 59 (modelo base: 211) |
| Mencion de una palabra rotulada en mirada larga (de 245) | 119 |
| Acierto al preguntar directamente por la rotulacion (de 245) | 0,89 (modelo base: 0,87) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador LoRA ocupa 0,8 GB en el repositorio y se suma a los pesos del modelo base de ~10.000 millones de parametros.
- El modelo base en precision bf16 requiere del orden de 20 GB de VRAM; en cuantizacion de 8 bits, alrededor de 10-12 GB; en 4 bits, alrededor de 6-8 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 o H100 para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 justo o en cuantizacion de 8 bits; RTX 3090 y graficas de 16 GB viables solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo con cuantizacion de 8 o 4 bits; el adaptador debe cargarse sobre el modelo base con PEFT.
- Opciones de despliegue: vLLM, TGI y llama.cpp para el modelo base con soporte de adaptadores LoRA alli donde este disponible; Ollama no documentado para esta combinacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash think symbolic image (este) | ~10.000 M (base) + LoRA | no disponible | Lectura visual con cadena de pensamiento estructurada | MIT | Hugging Face |
| zai-org/GLM-4.6V-Flash (base) | ~10.000 M | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| AbstractPhil/qwen3.5-9b-think-symbolic-image (Lucia v1.2) | ~9.000 M | no disponible | Misma tarea sobre Qwen3.5 | no disponible en la informacion | Hugging Face |
| Gemma 4 12B (linea Ulisse v1.2) | ~12.000 M | no disponible | Misma tarea sobre Gemma 4 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion visual documentado por el propio autor: en el ejemplo de la model card, el modelo cuenta "One" camion amarillo cuando la imagen contiene al menos tres, y confunde una pickup con un coche.
- El formato de salida es rigido: pasos de un vocabulario fijo y etiquetas de pregunta concretas; usos fuera de ese esquema pueden degradar la calidad.
- El adaptador esta disenado para preservar el comportamiento del modelo base en peticiones ordinarias, pero no se garantiza que no haya deriva en dominios no cubiertos por el segundo objetivo.
- Sesgos: no documentados de forma especifica; al heredar el modelo base, puede reproducir sesgos de sus datos de entrenamiento y de las descripciones generadas por modelos de OpenAI, Google y DeepSeek.
- La licencia MIT del adaptador no exime de las condiciones del modelo base GLM-4.6V-Flash, cuyos terminos deben verificarse por separado para uso comercial.
- El repositorio es un registro de investigacion; la version oficial se publica en otra cuenta (AbstractPowered), por lo que conviene usar esa release en produccion.
- El entrenamiento excluyo filas escritas por modelos Claude, lo que puede introducir diferencias de estilo frente a datasets generados con esos modelos.
- No se documentan limites de contexto, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AbstractPhil/glm-4.6v-flash-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-glm-4.6v-flash-think-symbolic-image
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Modelo hermano Lucia v1.2 (Qwen3.5): https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Dataset thought-symbolic-image-recaptioned (release 5): https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Imagen de ejemplo COCO 2017: https://cocodataset.org/#explore?id=376084
