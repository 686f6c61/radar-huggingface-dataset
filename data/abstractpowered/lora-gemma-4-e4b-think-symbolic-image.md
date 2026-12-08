# AbstractPowered/lora-gemma-4-e4b-think-symbolic-image

## Resumen

Ulisse E4B v1.2 es un adaptador LoRA publicado por AbstractPowered sobre el modelo base google/gemma-4-E4B-it. Su funcion es especializada: recibe una imagen y produce una "lectura" estructurada de la misma, compuesta por una cadena breve de pensamientos en lenguaje llano (un paso nombrado por linea), seguida de formulaciones textuales (caption, prompt, etiquetas y critica por profundidad) y, finalmente, las preguntas que un observador cuidadoso aun se plantearia, cada una con su respuesta y el criterio que la resuelve. Es un modelo de utilidad orientado a image captioning y cadena de pensamiento visual, no un asistente general.

El adaptador pertenece a la linea Ulisse, la segunda familia de "thinking lookers" del proyecto tras Lucia, y se construye sobre Gemma 4 con aproximadamente 4.000 millones de parametros efectivos. La version 1.2 replica la receta de Lucia 4B v1.2 trasladada a Gemma 4: los mismos datos de entrenamiento, ensenados una sola vez, con un segundo objetivo que mantiene al adaptador cerca de su modelo base. Se entreno con 91.138 filas, mas de cuatro veces las de la version 1.

Es relevante ahora porque demuestra un patron de bajo coste (un adaptador LoRA de 0,3 GB) para especializar un modelo vision-lenguaje en una tarea concreta sin degradar el comportamiento general del base, gracias al objetivo de anclaje. Su licencia Apache-2.0 y su formato PEFT lo hacen directamente desplegable sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; el base tiene ~4B efectivos) |
| Parametros activos | no disponible (el base es de tipo effective-4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compatible con las del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo vision-lenguaje de aproximadamente 4.000 millones de parametros efectivos. El adaptador en si es un LoRA gestionado con la libreria PEFT, con pesos en safetensors y un tamano de repositorio de 0,3 GB. La tarea objetivo es image-text-to-text con generacion de cadena de pensamiento estructurada por pasos.

El entrenamiento uso 91.138 filas (frente a 20.836 de la version 1), correspondientes a la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas sin imagen disponible. Las filas son lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revision ciega; 30.250 de ellas son "long looks". Ninguna fila fue escrita por modelos Claude. El entrenamiento se hizo en una sola pasada (10.137 pasos). La innovacion destacable es un segundo objetivo que mantiene las elecciones de siguiente palabra del adaptador cerca de las del modelo base en peticiones ordinarias, de modo que el adaptador cambia principalmente la respuesta cuando se le pide una lectura. En peticiones ordinarias reservadas, ninguna de las preguntas ni peticiones de texto entre ellas se responde en el formato de lectura (la version 1, sin este objetivo, respondia 62 de 357 de esa forma).

## Capacidades

- Generacion de lecturas estructuradas de imagenes: cadena de pensamientos por pasos nombrados y formulaciones posteriores (caption, prompt, etiquetas, critica).
- Cadena de pensamiento visual con pasos definidos: see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say.
- Generacion de preguntas de seguimiento con su respuesta y el criterio que las resuelve.
- Image captioning y generacion de prompts y etiquetas a partir de imagenes.
- Modo de lectura rapida (quick look) y lectura larga (long look), con distinto nivel de detalle.
- Capacidades heredadas del modelo base (generacion de texto conversacional), aunque el adaptador se centra en la tarea de lectura.
- Capacidad multilingue limitada: solo ingles declarado.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Catalogacion y descripcion de fotografias: el modelo genera captions y etiquetas detalladas de imagenes de forma consistente, util para poblar metadatos en bibliotecas y archivos fotograficos.
- Generacion de prompts para modelos de difusion: a partir de una imagen de referencia produce un prompt descriptivo con detalles de composicion, luz y color, reutilizable en pipelines de generacion de imagen.
- Analisis critico de imagenes: la critica por profundidad y los pasos mood, light y colour permiten obtener una lectura interpretativa util en educacion artistica o curaduria.
- Evaluacion de calidad de descripciones: las preguntas de seguimiento con su criterio de resolucion sirven para auditar si una descripcion cubre los elementos relevantes de la imagen.
- Anotacion asistida de datasets: el adaptador puede preanotar pares imagen-texto que luego se revisan, reduciendo coste de etiquetado en proyectos de vision-lenguaje.
- Prototipado de asistentes visuales especializados: al ser un LoRA de 0,3 GB sobre Gemma 4, permite experimentar con un comportamiento de lectura estructurada sin desplegar un modelo mayor.
- Analisis de obras de arte: entrenado tambien con obras de la National Gallery of Art, puede describir pinturas y plantear preguntas interpretativas sobre ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye evaluaciones cualitativas y de comportamiento: en peticiones ordinarias reservadas el adaptador se mantiene cerca del base y no responde en formato de lectura; en 245 imagenes reservadas con rotulacion legible sin nombres ni creditos, su lectura cercana nombra una palabra visible en 91 casos (frente a 216 del base) y su lectura larga en 147, mientras que preguntado directamente por el texto de la rotulacion acierta a nombrarlo en 0,93 de los casos (frente a 0,92 del base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base gemma-4-E4B-it y de su cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el base de ~4B efectivos sugiere que puede caber en GPUs de consumo con cuantizacion, pero no se confirma en la informacion.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ulisse E4B v1.2 | ~4B efectivos (LoRA) | no disponible | apache-2.0 | Lectura estructurada de imagenes con cadena de pensamiento |
| Lucia 4B v1.2 | ~4B | no disponible | no disponible | Misma receta sobre otro base; familia hermana del proyecto |
| Ulisse E4B v1 | ~4B efectivos (LoRA) | no disponible | apache-2.0 | Version previa, sin objetivo de anclaje al base; 20.836 filas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- Especializado en la tarea de lectura de imagenes; su uso como asistente general no es su proposito y el comportamiento fuera de esa tarea depende del modelo base.
- La rotulacion (lettering) se omite en gran medida en la lectura cercana: de 245 imagenes con rotulacion legible, solo nombra una palabra visible en 91 casos, frente a 216 del base; preguntado directamente rinde de forma comparable al base.
- Riesgo de alucinacion: como modelo generativo, puede producir descripciones o respuestas no sustentadas por la imagen; la propia estructura de preguntas con criterio de resolucion busca mitigarlo, pero no lo elimina.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset combina fuentes (DOCCI, COCO 2017, National Gallery of Art, especificaciones dibujadas) con posibles sesgos de composicion.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso comercial esta sujeto tambien a la licencia del modelo base google/gemma-4-E4B-it.
- Para produccion: requiere cargar el modelo base ademas del adaptador; el tamano del repositorio es de 0,3 GB y la version 1.2 incorpora un objetivo de anclaje que reduce derivas respecto al base en peticiones ordinarias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AbstractPowered/lora-gemma-4-e4b-think-symbolic-image
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Registro de investigacion: https://huggingface.co/AbstractPhil/gemma-4-e4b-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Lucia 4B v1.2: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
