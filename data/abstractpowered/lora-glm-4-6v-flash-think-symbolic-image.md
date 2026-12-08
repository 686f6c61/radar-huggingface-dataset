# AbstractPowered/lora-glm-4.6v-flash-think-symbolic-image

## Resumen

GLM-4.6V-Flash v1.2 "think symbolic image" es un adaptador LoRA publicado por AbstractPowered sobre el modelo vision-lenguaje zai-org/GLM-4.6V-Flash de Zhipu AI, de aproximadamente 10.000 millones de parametros (encoder de vision GLM-4V de 24 capas y modelo de lenguaje GLM-4-9B de 40 capas). El adaptador especializa el modelo base para una tarea muy concreta: mirar una imagen y producir una "lectura" estructurada de la misma, compuesta por una cadena breve de pensamientos en lenguaje llano (una linea por paso nombrado), seguida de formulaciones textuales (caption, prompt, etiquetas, critica por profundidad) y de las preguntas que un observador cuidadoso se haria todavia, cada una con su respuesta y la evidencia que la sustenta.

La relevancia de esta publicacion es doble. Por un lado, demuestra una receta de fine-tuning con un segundo objetivo que mantiene el adaptador cerca del modelo base en peticiones ordinarias, de modo que el modelo cambia su comportamiento cuando se le pide una lectura y poco mas. Por otro, forma parte de una familia de adaptadores (las lineas Lucia sobre Qwen3.5 y Ulisse sobre Gemma 4) entrenados con las mismas filas y evaluados sobre los mismos conjuntos reservados, lo que permite comparaciones controladas entre arquitecturas de vision-lenguaje.

El adaptador se entreno con 91.138 filas (frente a las 20.836 de la version 1) en una sola pasada de 10.137 pasos, con una tasa de aprendizaje de 2e-4. El repositorio ocupa 0,4 GB y se distribuye con licencia MIT, aunque hereda las limitaciones y la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre GLM-4.6V-Flash: encoder de vision GLM-4V de 24 capas + LLM GLM-4-9B de 40 capas |
| Parametros totales | no disponible (adaptador LoRA; el modelo base ronda los 10.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre GLM-4.6V-Flash, un modelo vision-lenguaje compuesto por un encoder de vision GLM-4V de 24 capas y el modelo de lenguaje GLM-4-9B de 40 capas. El LoRA se entrena con la libreria PEFT y se distribuye en safetensors. La receta reproduce la de Lucia v1.2 sobre Qwen3.5-9B: las mismas filas, ensenadas una sola vez, con un segundo objetivo que mantiene el adaptador cerca de su modelo base, a la tasa de aprendizaje de 2e-4 usada en la version 1.

El conjunto de entrenamiento consta de 91.138 filas, la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas) menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de las imagenes reservadas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun almacen. Son lecturas de fotografias DOCCI y COCO 2017, de cuadros de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por una revision ciega; 30.250 de ellas son "miradas largas". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados sobre filas de Claude. El entrenamiento duro una pasada de 10.137 pasos, frente a las dos pasadas de 2.724 pasos de la version 1.

La innovacion principal es el segundo objetivo de entrenamiento: para mantener el adaptador cerca del modelo base, se usan peticiones ordinarias redactadas con voz de usuario por Qwen3.5-9B y Qwen3.5-4B (417 peticiones, filtradas por reglas) y respondidas por el propio GLM-4.6V-Flash; el objetivo penaliza alejarse de esas respuestas. El resultado es que, sobre peticiones ordinarias reservadas, el adaptador se mantiene cerca del base y no responde en el formato de lectura a ninguna de las preguntas y peticiones de texto de ese conjunto, mientras que la version 1, entrenada sin este objetivo, responde 232 de 235 de esa forma.

## Capacidades

- Generacion de descripciones estructuradas de imagenes: cadena de pensamientos en lenguaje llano (una linea por paso nombrado), caption, prompt, etiquetas y critica por profundidad.
- Generacion de pares pregunta-respuesta sobre la imagen: plantea las preguntas que un observador cuidadoso se haria y responde cada una indicando la evidencia que la sustenta ("record", "unknown").
- Razonamiento visual simbolico: relaciones espaciales entre objetos, colores, formas y atributos, expresados en un formato de campos etiquetados.
- Comprension de lettering en imagenes: cuando se le pregunta directamente que dice el texto de la imagen, acierta a nombrarlo en una proporcion similar al modelo base (0,89 frente a 0,87 en el conjunto evaluado).
- Conversacion multimodal multi-turno (pipeline image-text-to-text, etiqueta conversational).
- Capacidad de cadena de pensamiento explicita en la salida, con pasos nombrados por linea.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Catalogacion y accesibilidad de imagenes: el adaptador genera captions y etiquetas estructuradas de fotografias, lo que permite indexar y describir automaticamente fondos de imagen para buscadores internos o sistemas de accesibilidad, con la ventaja de que la salida ya viene separada en campos (caption, tags, prompt) listos para base de datos.
- Generacion de prompts para modelos de difusion: el campo "prompt" de la lectura produce descripciones compactas y reutilizables como texto de entrada para generadores de imagen, a partir de una fotografia de referencia.
- Auditoria de contenido visual con trazabilidad: cada afirmacion de la lectura va acompanada de la evidencia que la sustenta ("record" o "unknown"), lo que permite distinguir lo que el modelo observa de lo que infiere, util en flujos de revision de imagenes donde se exige justificar cada etiqueta.
- Analisis de obra de arte y patrimonio: el adaptador fue entrenado con cuadros de la National Gallery of Art, por lo que puede producir lecturas de profundidad variable (caption, critica) utiles en catalogacion museistica o en proyectos de divulgacion.
- Extraccion de relaciones espaciales para robotica o vision industrial: el campo "relate" describe posiciones relativas entre objetos (por ejemplo, "el camion esta a la derecha del coche"), un formato directamente consumible por planificadores que necesitan una descripcion simbolica de la escena.
- Control de calidad de descripciones generadas: el par pregunta-respuesta de la lectura sirve como autoevaluacion, ya que el modelo declara que preguntas quedan abiertas y con que evidencia las resuelve, lo que facilita detectar imagenes ambiguas o mal descritas en un pipeline de anotacion.
- Deteccion de texto en imagenes: cuando se le pregunta de forma directa por el lettering, responde con una precision comparable al modelo base, lo que permite usarlo en tareas de lectura de rotulos o carteles sin perder esa capacidad por el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones cualitativas y comparativas internas sobre conjuntos reservados:

| Evaluacion | Adaptador v1.2 | Modelo base / version 1 |
|---|---|---|
| Peticiones ordinarias reservadas respondidas en formato de lectura | 0 de las preguntas y peticiones de texto | Version 1: 232 de 235 |
| Nombra una palabra visible en la mirada cercana (245 imagenes con lettering sin datos personales) | 59 | Base: 211 |
| Nombra una palabra visible en la mirada larga (mismas 245) | 119 | no disponible |
| Acierta el lettering cuando se pregunta directamente (245 imagenes) | 0,89 | Base: 0,87 |

## Requisitos de hardware

- El adaptador en si ocupa 0,4 GB, pero requiere cargar el modelo base GLM-4.6V-Flash completo (unos 10.000 millones de parametros) para inferencia.
- VRAM estimada para el modelo base en precision completa: no disponible en la informacion proporcionada; como referencia orientativa para un modelo de ese tamano, la inferencia en bf16 requiere del orden de 20 GB o mas, y en cuantizacion de 8 bits alrededor de 10-12 GB, aunque estas cifras no estan confirmadas para este modelo concreto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no confirmada; un modelo de 10.000 millones de parametros puede caber en GPUs de consumo con 24 GB (RTX 3090, RTX 4090) si se cuantiza, pero no hay datos oficiales para esta combinacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash v1.2 think symbolic image (este) | Adaptador LoRA sobre ~10.000 M | no disponible | Lectura estructurada de imagenes | MIT | Hugging Face |
| Lucia v1.2 (Qwen3.5-9B think symbolic image) | Adaptador LoRA sobre Qwen3.5-9B | no disponible | Misma tarea, misma receta | no disponible en la informacion | Hugging Face (AbstractPhil) |
| Ulisse v1.2 (Gemma 4 12B think symbolic image) | Adaptador LoRA sobre Gemma 4 12B | no disponible | Misma tarea, misma receta | no disponible en la informacion | Hugging Face (AbstractPhil) |
| zai-org/GLM-4.6V-Flash (modelo base) | ~10.000 M | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |

Las tres lineas de la familia comparten filas de entrenamiento y conjuntos de evaluacion reservados, lo que permite comparar el efecto de la arquitectura base sobre la misma tarea. No se dispone de resultados numericos comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles; las salidas en otros idiomas no estan garantizadas.
- Riesgo de alucinacion en la lectura: el propio formato incluye el campo "unknown" para evidencias no confirmadas, pero el modelo puede afirmar relaciones o atributos que no estan presentes en la imagen; la model card documenta que en la mirada cercana nombra palabras visibles en solo 59 de 245 imagenes, frente a 211 del modelo base, lo que sugiere una tendencia a omitir lettering mas que a inventarlo.
- El fine-tuning reduce la tendencia del modelo base a describir el texto de las imagenes en descripciones libres; si se necesita OCR o lectura de rotulos, conviene preguntar de forma directa.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de GLM-4.6V-Flash.
- Restricciones de licencia: el adaptador es MIT, pero el uso comercial esta sujeto tambien a la licencia del modelo base zai-org/GLM-4.6V-Flash, que no se detalla en la informacion disponible.
- El entrenamiento excluyo fotografias COCO 2017 bajo licencias distintas de Attribution y filas con imagenes no disponibles; el rendimiento sobre ese tipo de imagenes puede ser inferior.
- El adaptador esta pensado como modelo utilitario para una tarea concreta (lectura estructurada de imagenes); no es un modelo de proposito general y su uso fuera de ese formato puede degradar la calidad respecto al base.
- El segundo objetivo de entrenamiento mantiene el comportamiento ordinario cerca del base, pero no lo garantiza para todos los dominios; conviene validar en el caso de uso concreto antes de produccion.
- No hay datos publicados de benchmarks estandar (MMLU, HumanEval, GSM8K), latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lora-glm-4.6v-flash-think-symbolic-image
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Registro de investigacion: https://huggingface.co/AbstractPhil/glm-4.6v-flash-think-symbolic-image
- Manifiestos (hashes y licencia): https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion "Think symbolic image": https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset thought-symbolic-image-recaptioned (release 5): https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Lucia v1.2 (Qwen3.5-9B): https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Perfil del autor: https://huggingface.co/AbstractPowered
