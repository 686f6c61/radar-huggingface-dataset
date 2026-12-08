# AbstractPhil/phi-4-reasoning-vision-15b-think-symbolic-image

## Resumen

Phi-4-reasoning-vision-15b-think-symbolic-image es un adaptador LoRA (rango 32, 111,4 millones de parametros entrenables guardados en fp32) sobre el modelo multimodal de razonamiento microsoft/Phi-4-reasoning-vision-15B, desarrollado por el usuario AbstractPhil. El adaptador especializa al modelo base en una tarea muy concreta: la descripcion simbolica y estructurada de imagenes, principalmente obras de arte, fotografias y piezas de museo, mediante una cadena de pensamiento escrita en forma de filas etiquetadas.

El modelo base combina un codificador visual SigLIP 2 con el modelo de lenguaje Phi-4-reasoning de 40 capas y unos 15 000 millones de parametros. Sobre esa base, el adaptador ensena al modelo a producir una secuencia fija de pasos (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguidas de variantes de descripcion (caption, prompt, etiquetas, critica por profundidad) y de preguntas abiertas con su respuesta y su justificacion.

Es relevante porque ejemplifica una tendencia practica: adaptar modelos de razonamiento visual de gran tamano a dominios muy especificos mediante LoRA ligeros (0,4 GB de repositorio), sin reentrenar el modelo completo. El adaptador forma parte de una familia de cinco modelos entrenados con la misma receta (linea Lucia v1), lo que permite comparar como distintos modelos base sostienen el mismo formato de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer multimodal: codificador visual SigLIP 2 + modelo de lenguaje Phi-4-reasoning de 40 capas |
| Parametros totales | 15 000 millones en el modelo base; 111,4 millones entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se guarda en fp32; el base se carga en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en su revision c3e4fac7 |
| Presupuesto de imagen | 1024 parches (max_num_patches = 1024) |
| Libreria | peft 0.18 o superior, transformers 4.57.6 (el codigo del base no importa en 5.13 o superior) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre microsoft/Phi-4-reasoning-vision-15B, un modelo image-text-to-text que empareja un codificador visual SigLIP 2 con el modelo de lenguaje Phi-4-reasoning de 40 capas y aproximadamente 15 000 millones de parametros. El adaptador LoRA de rango 32 se entrena y se guarda en fp32, y se fusiona con el base mediante merge_and_unload para la inferencia. No existe un fine-tune completo: el repositorio solo contiene el adaptador y el codigo del modelo se toma del repositorio base con trust_remote_code.

El entrenamiento se realizo con los datasets AbstractPhil/thought-symbolic-image-captions y AbstractPhil/qwen-thinking-images, bajo la receta Lucia v1, la misma empleada para entrenar otras cuatro familias de modelos (linea Lucia sobre Qwen3.5 y linea Ulisse sobre Gemma 4). El adaptador ensena un formato de salida estricto: una cadena de pensamiento en ingles con un paso nombrado por linea, seguida de caption, prompt, etiquetas y critica, y finalmente preguntas con respuesta clasificada como [record], [chain] o [unknown]. La inferencia se realizo con decodificacion greedy, sin prompt de sistema propio (la plantilla del base impone uno fijo sin interruptor de pensamiento) y con un presupuesto fijo de 1024 parches de imagen. Las respuestas pueden comenzar con la etiqueta de modo nothink, que se descarta, y terminan en el token im_end.

## Capacidades

- Descripcion estructurada de imagenes mediante cadena de pensamiento escrita, con pasos etiquetados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say).
- Generacion de caption, prompt de generacion de imagenes, etiquetas y critica por niveles de profundidad a partir de una imagen.
- Formulacion de preguntas abiertas sobre la imagen con su respuesta y la justificacion (hecho registrado, deduccion de la cadena o desconocido).
- Razonamiento visual de varios pasos con presupuesto de reflexion variable (vistazo rapido de 1 a 2 pensamientos, vistazo cercano de 3 a 5, vistazo largo de 6 a 10).
- Identificacion del medio y del tipo de imagen (pintura, grabado, dibujo, fotografia) en el primer termino de la linea de prompt.
- Capacidad multimodal de vision heredada del modelo base (image-text-to-text).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Catalogacion de fondos museisticos: el modelo genera, a partir de una fotografia de una pieza, una ficha con medio, color, composicion y estado, y anade preguntas abiertas que senalan que datos quedan por confirmar. Es adecuado porque el formato de salida esta normalizado y distingue explicitamente entre hechos registrados y deducciones.
- Generacion de metadatos para bancos de imagenes: produce caption, prompt y etiquetas en una sola pasada, lo que permite poblar campos de busqueda y de generacion de imagenes sin pipelines separados.
- Documentacion de archivo fotografico: con un vistazo cercano (3 a 5 pensamientos) el modelo describe escena, encuadre y tono, y plantea preguntas de verificacion utiles para el trabajo de archiveros.
- Analisis de obra grafica para publicaciones: la salida incluye una critica por profundidad y una identificacion del medio (tinta, grafito, aguada), lo que sirve como borrador de pie de foto o de nota curatorial.
- Educacion artistica y visitas guiadas: el modelo puede generar preguntas y respuestas sobre una imagen que ayuden a guiar la observacion de un cuadro, con la ventaja de que cada respuesta indica si es un hecho o una inferencia.
- Creacion de prompts para generacion de imagenes: la linea prompt del formato de salida esta pensada como termino de busqueda o de generacion, de modo que el adaptador actua como intermediario entre una imagen de referencia y un generador de imagenes.
- Evaluacion comparativa de modelos base: al compartir receta con otras cuatro familias, el adaptador permite medir que modelo base sostiene mejor un formato de cadena de pensamiento largo en tareas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente aporta comparaciones cualitativas con la linea Lucia v1: el modelo escribe la forma completa de la fila, respalda sus pensamientos al nivel de Lucia en la forma corta y nombra el medio con una diferencia de 3 respecto a su suma. Su modelo base fue el mejor fundamentado de los cinco.

## Requisitos de hardware

- VRAM estimada: el modelo base de 15 000 millones de parametros en bfloat16 requiere aproximadamente 30 GB solo para los pesos, mas memoria para activaciones y el codificador visual; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: A100 40 GB, H100, L40S o similares con al menos 40 GB de VRAM para cargar el base en bfloat16 con comodidad; no disponible una recomendacion oficial.
- GPU de consumo: no cabe en tarjetas de 24 GB en bfloat16 sin cuantizacion; no se documenta una ruta de cuantizacion GGUF para este adaptador.
- Despliegue: la model card solo documenta la carga con transformers 4.57.6 y peft 0.18 o superior, con trust_remote_code y snapshot del base en la revision c3e4fac7. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Detalle de implementacion: la generacion debe ejecutarse a partir de los embeddings que construye prepare_inputs_labels_for_multimodal, porque la generacion desde ids de token enmascara mal las filas con padding.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Phi-4-reasoning-vision-15b-think-symbolic-image (este) | 15 000 M (base) + 111,4 M LoRA | no disponible | MIT | Adaptador especializado en descripcion simbolica de imagenes |
| microsoft/Phi-4-reasoning-vision-15B | 15 000 M | no disponible | no disponible | Modelo base sin especializar; mejor fundamentado de los cinco segun la model card |
| Linea Lucia (Qwen3.5) | no disponible | no disponible | no disponible | Entrenada con la misma receta; referencia cualitativa de la model card |
| Linea Ulisse (Gemma 4) | no disponible | no disponible | no disponible | Entrenada con la misma receta; referencia cualitativa de la model card |

No se dispone de datos cuantitativos de rendimiento ni de especificaciones completas de las lineas comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el adaptador solo esta entrenado en ingles; las salidas en castellano no estan garantizadas.
- Formato rigido: espera un prompt concreto y produce una estructura fija de filas; desviarse del formato puede degradar la calidad de la salida.
- Dependencia de versiones: requiere transformers 4.57.6 y peft 0.18 o superior; el procesador de imagen del base no importa en transformers 5.13 o superior.
- Carga compleja: el loader del base solo lee sus pesos de vision desde una carpeta local, por lo que hay que descargar un snapshot en la revision exacta c3e4fac7.
- Generacion: debe hacerse desde embeddings, no desde ids de token, para evitar el enmascarado incorrecto de filas con padding.
- Presupuesto de imagen fijo: entrenado y evaluado con 1024 parches; otros valores pueden alterar el comportamiento.
- Alucinacion: el propio formato incluye la categoria [unknown], lo que sugiere que el modelo puede no saber un dato; aun asi, las respuestas marcadas como [record] o [chain] deben verificarse en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al estar entrenado sobre todo con arte y fotografia, puede rendir peor en otros dominios visuales.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones propias que no se detallan en la informacion disponible.
- Madurez: 42 descargas y 0 likes en el momento de la consulta; es un adaptador reciente y sin validacion externa conocida.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AbstractPhil/phi-4-reasoning-vision-15b-think-symbolic-image
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/qwen-thinking-images
- Revision del base usada en entrenamiento: c3e4fac79ddace21976ced56fbf1564b8bd8c89f
