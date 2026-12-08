# AbstractPhil/ministral-3-14b-think-symbolic-image

## Resumen

Ministral 3 14B, think symbolic image es un adaptador LoRA de tipo vision-language desarrollado por AbstractPhil sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16, el modelo multimodal de 14.000 millones de parametros de Mistral AI. El adaptador especializa al modelo base en una tarea muy concreta: mirar una imagen y producir una "cadena de pensamiento simbolica" estructurada, es decir, una secuencia de pensamientos en lenguaje natural con un paso nombrado por linea (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguida de una caption, un prompt, etiquetas, una critica y una serie de preguntas con sus respuestas y su justificacion.

El modelo forma parte de una familia de cinco "lookers" entrenados junto a las lineas Lucia (Qwen3.5) y Ulisse (Gemma 4) bajo la misma receta, y esta pensado para tareas de descripcion y analisis de imagenes artisticas y fotograficas, con enfasis en museos, pintura, grabado y fotografia. El adaptador tiene rango 32 y 121,9 millones de parametros entrenables, guardado en fp32, y se distribuye como repositorio PEFT de 0,5 GB.

Es relevante ahora porque propone un formato de salida estructurado y auditable para la descripcion de imagenes: cada afirmacion se clasifica como hecho de la imagen (`[record]`), inferencia de la cadena (`[chain]`) o desconocido (`[unknown]`), lo que facilita la verificacion y el uso en catalogacion, archivo y analisis critico de imagenes. Requiere transformers 5 y peft 0.18 o superior, y no dispone de fine-tune completo: solo existe el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (encoder de vision Pixtral de 0,4B y 24 capas + modelo de lenguaje Ministral 3 de 40 capas) |
| Parametros totales | 14B (modelo base) + 121,9 M entrenables (adaptador LoRA, rango 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se guarda en fp32; el base se carga en bf16 en los ejemplos) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-14B-Instruct-2512-BF16, un modelo multimodal compuesto por un encoder de vision Pixtral de 0,4B parametros y 24 capas y un modelo de lenguaje Ministral 3 de 40 capas. El adaptador LoRA tiene rango 32, 121,9 millones de parametros entrenables y se guarda en fp32; no existe version de fine-tune completo. El pipeline declarado es image-text-to-text y la libreria de carga es PEFT.

El entrenamiento se realizo sobre los datasets AbstractPhil/thought-symbolic-image-captions y AbstractPhil/qwen-thinking-images, con un formato de salida fijo: pasos de pensamiento nombrados, caption, prompt, etiquetas, critica por profundidad y preguntas con respuesta clasificada como `[record]`, `[chain]` o `[unknown]`. La receta es compartida con otras cuatro familias de modelos (lineas Lucia y Ulisse), evaluadas sobre los mismos conjuntos held-out. El adaptador fue entrenado sin system prompt propio (la plantilla inserta el mensaje de sistema por defecto de Mistral), con decodificacion greedy, y sus filas terminan en `</s>`, el id en el que se detiene su configuracion de generacion. El tokenizer emite una advertencia de transformers sobre un patron de pre-tokenizador incorrecto (`fix_mistral_regex`), aunque en las filas de entrenamiento ese flag no cambia ningun token (1.000 filas, 142.575 tokens en ambos casos).

## Capacidades

- Descripcion estructurada de imagenes con cadena de pensamiento simbolica: pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say) en orden fijo.
- Generacion de caption, prompt, etiquetas y critica por profundidad de analisis (vista rapida de 1 a 2 pensamientos, vista cercana de 3 a 5, vista larga de 6 a 10).
- Formulacion de preguntas sobre la imagen con respuesta y justificacion clasificada como hecho (`[record]`), inferencia (`[chain]`) o desconocida (`[unknown]`).
- Identificacion del medio artistico (pintura, grabado, dibujo, fotografia) a nivel de la linea Lucia.
- Capacidades de vision heredadas del modelo base Pixtral + Ministral 3.
- Soporte de conversacion multi-turno segun el pipeline declarado (conversational).
- Capacidades de tool calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Catalogacion de fondos artisticos en museos y archivos: el modelo genera una ficha descriptiva estructurada con medio, composicion, color y estado de animo, y separa explicitamente los hechos observados de las inferencias, lo que facilita la revision por parte de documentalistas.
- Generacion de metadatos para bancos de imagenes y bibliotecas digitales: produce caption, prompt y etiquetas en un formato consistente, util para poblar campos de busqueda y sistemas de recomendacion visual.
- Analisis critico asistido de obras: la critica por profundidad y las preguntas con respuesta clasificada permiten construir informes de lectura de imagen con trazabilidad de cada afirmacion.
- Creacion de descripciones accesibles: la caption y el prompt generados pueden alimentar sistemas de texto alternativo para personas con discapacidad visual, con la ventaja de que el modelo distingue lo que ve de lo que infiere.
- Investigacion en vision-lenguaje: el formato de salida etiquetado (`[record]`, `[chain]`, `[unknown]`) sirve como corpus de evaluacion para estudiar la fidelidad de las descripciones generadas respecto a la imagen.
- Preprocesado para pipelines de generacion de imagen: el campo prompt del modelo, con el primer termino indicando el tipo de imagen, puede reutilizarse como entrada para modelos texto-a-imagen en flujos de trabajo creativos.
- Analisis de fotografia documental o de prensa: la distincion entre hechos e inferencias ayuda a redactar pies de foto prudentes, marcando como desconocida la identidad de personas o lugares no confirmados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye observaciones cualitativas comparativas con las otras familias entrenadas bajo la misma receta (nombra el medio al nivel de Lucia y describe tanto como ella, pero es la que menos respaldo tiene en las captions propias de la imagen, la mas baja de las cinco), sin cifras numericas de benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 14B en bf16 requiere del orden de 28 GB solo para pesos, mas el encoder de vision y el coste de activaciones.
- GPU recomendadas: la model card menciona ejecuciones en una RTX PRO 6000 en bf16; por tamano, son adecuadas A100 40/80 GB, H100 y L40S.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; un modelo de 14B en bf16 no cabe en GPUs de 16-24 GB sin cuantizacion, y no se documentan recetas de cuantizacion del adaptador.
- Opciones de despliegue: transformers 5 (probado en 5.21.0) con peft 0.18 o superior, cargando el adaptador con `PeftModel.from_pretrained(...).merge_and_unload()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta un problema de lectura por lotes: en un lote de 64 en RTX PRO 6000 (bf16) las imagenes posteriores a las primeras salieron incorrectas (el medio se nombro 322 veces en 500 frente a 415 procesando una imagen a la vez); los lotes de entrenamiento de 8 se leen correctamente. Para lotes grandes se recomienda ejecutar el vision tower imagen a imagen y dejar que el procesador de imagen rellene las imagenes de distinto tamano (utilidades `family.prepare_model` y `family.prepare_processor` del paquete, desde v0.1.38); con ello, en lote de 64 el medio se lee 414 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B, think symbolic image (este) | 14B + LoRA 121,9 M | no disponible | Adaptador LoRA de descripcion simbolica de imagenes | apache-2.0 | Hugging Face, 44 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | Modelo base multimodal instruct | no disponible en la informacion | Hugging Face |
| Linea Lucia (Qwen3.5) | no disponible | no disponible | Familia entrenada con la misma receta | no disponible | no disponible |
| Linea Ulisse (Gemma 4) | no disponible | no disponible | Familia entrenada con la misma receta | no disponible | no disponible |

La model card situa a este adaptador como el que menos respaldo tiene en las captions propias de la imagen de las cinco familias, aunque nombra el medio al nivel de Lucia y describe tanto como ella. No se aportan datos numericos de rendimiento para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo existe el adaptador LoRA; no hay fine-tune completo ni pesos fusionados publicados en el repositorio.
- El modelo esta entrenado unicamente en ingles; el resto de idiomas no esta soportado de forma declarada.
- Requiere transformers 5 y peft 0.18 o superior; versiones anteriores pueden no cargar el adaptador correctamente.
- Debe ejecutarse como se entreno: sin system prompt propio (la plantilla inserta el de Mistral por defecto), decodificacion greedy y con los prompts exactos de entrenamiento; una peticion reformulada es una entrada distinta y puede degradar la salida.
- El tokenizer emite una advertencia sobre un patron de pre-tokenizador incorrecto (`fix_mistral_regex`); el adaptador se entreno sin ese flag.
- Lectura por lotes problematico: en lotes grandes el vision tower empaqueta todas las imagenes en una secuencia y las imagenes posteriores a las primeras salen incorrectas; es necesario procesar imagen a imagen o usar las utilidades del paquete.
- Menor respaldo en las captions de la propia imagen respecto a las otras cuatro familias de la receta, segun la propia model card.
- Riesgo de alucinacion en las inferencias marcadas como `[chain]`: el formato distingue hechos de inferencias, pero no garantiza que estas ultimas sean correctas.
- No se documentan sesgos conocidos, limitaciones de contexto ni restricciones adicionales de licencia para uso comercial mas alla de la licencia apache-2.0 declarada.
- El modelo base no "piensa": el modo de pensamiento procede del formato de salida aprendido por el adaptador, no de un modo de razonamiento nativo del Instruct.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AbstractPhil/ministral-3-14b-think-symbolic-image
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de imagenes de pensamiento: https://huggingface.co/datasets/AbstractPhil/qwen-thinking-images
- Papers, blogs, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
