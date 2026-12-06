# AbstractPhil/gemma-4-12b-think-symbolic-image

## Resumen

Ulisse 12B v1.2 es un adaptador LoRA sobre el modelo multimodal google/gemma-4-12B-it, desarrollado por AbstractPhil (con la release oficial publicada bajo la cuenta AbstractPowered). El adaptador especializa al modelo base en una tarea concreta: mirar una imagen y producir una "lectura" estructurada de la misma, consistente en una cadena corta de pensamientos en lenguaje llano (un paso nombrado por linea), seguida de formulaciones (caption, prompt, etiquetas, critica por profundidad) y de preguntas que un observador cuidadoso se haria, cada una con su respuesta y su justificacion.

El modelo forma parte de la linea Ulisse, la familia de "observadores pensantes" del autor, junto a Lucia, y se apoya en Gemma 4. La version 1.2 traslada la receta de Ulisse E4B v1.2 al tamano de 12 mil millones de parametros: mismos datos, una sola pasada de entrenamiento y un segundo objetivo que mantiene al adaptador cerca del modelo base en peticiones ordinarias, de modo que solo cambia su comportamiento cuando se le pide una lectura de imagen.

Es relevante porque ejemplifica el entrenamiento de adaptadores pequenos (1,1 GB) sobre modelos multimodales grandes para tareas de vision-lenguaje con razonamiento explicito y trazable, con un enfasis inusual en la documentacion del proceso (registros de la ejecucion, notebook, versiones) y en la preservacion del comportamiento original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre google/gemma-4-12B-it (transformer multimodal vision-lenguaje) |
| Parametros totales | 12B en el modelo base; el adaptador ocupa 1,1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gemma-4-12B-it, un transformer multimodal de 12 mil millones de parametros que procesa imagen y texto. El adaptador LoRA modifica el comportamiento del modelo base sin reentrenarlo por completo, y se distribuye como pesos PEFT en safetensors.

El entrenamiento uso 91.138 filas (frente a las 20.836 de la version 1), correspondientes a la parte Apache 2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas sobre fotografias COCO 2017 con otras licencias, 609 filas de imagenes reservadas para validacion y 16 filas cuyas imagenes no estan disponibles. Las lecturas cubren fotografias de DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revision ciega; 30.250 son "vistas largas". Se realizo una sola pasada (10.137 pasos) con una tasa de aprendizaje de 5e-5, un cuarto de la del modelo base. Un segundo objetivo mantiene las elecciones de siguiente palabra cerca de las del modelo base en peticiones ordinarias (1.768 peticiones escritas por Qwen3.5-9B y Qwen3.5-4B y respondidas por gemma-4-12B-it). El autor documenta que ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude.

La innovacion principal es el formato de salida estructurado: pasos de cadena nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), con una vista rapida de 1-2 pensamientos, una cercana de 3-5 y una larga de 6-10, y preguntas etiquetadas como [record], [chain] o [unknown] segun su origen.

## Capacidades

- Generacion de descripciones de imagen (image captioning) en formato estructurado.
- Razonamiento visual explicito mediante cadenas de pensamiento con pasos nombrados.
- Generacion de prompts fotograficos y etiquetas a partir de una imagen.
- Critica de imagen por niveles de profundidad.
- Formulacion de preguntas y respuestas sobre el contenido de una imagen, con justificacion.
- Conversacion multimodal multi-turno (pipeline image-text-to-text).
- Capacidad de mantener el comportamiento del modelo base en peticiones de texto ordinarias gracias al segundo objetivo de entrenamiento.
- Solo en ingles.

## Casos de uso

- Generacion de metadatos para catalogos fotograficos: el modelo produce caption, prompt, etiquetas y critica de una imagen en una sola pasada estructurada, adecuado para enriquecer archivos de fotografia con campos homogeneos.
- Descripcion accesible de imagenes: la cadena de pensamientos y el caption final permiten generar texto alternativo detallado para personas con discapacidad visual, con pasos intermedios auditables.
- Anotacion asistida de datasets de vision: las preguntas con respuesta y justificacion ([record], [chain], [unknown]) sirven para generar pares pregunta-respuesta de entrenamiento o validacion sobre imagenes.
- Analisis de obras de arte: al haber sido entrenado con imagenes de la National Gallery of Art, puede producir lecturas con pasos de mood, mean e intend utiles en catalogacion museistica.
- Generacion de prompts para modelos de difusion: el campo prompt del formato de salida proporciona descripciones densas y etiquetadas a partir de una imagen de referencia.
- Control de calidad de descripciones automaticas: la critica por profundidad y las preguntas residuales permiten detectar omisiones en captions existentes, como el propio autor documenta con el ejemplo del camion.
- Investigacion sobre razonamiento visual: el formato de cadena con pasos nombrados facilita estudiar como un modelo multimodal descompone la interpretacion de una escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye evaluaciones cualitativas propias:

| Evaluacion | Resultado |
|---|---|
| Peticiones ordinarias respondidas en formato de lectura (held-out) | 0 (version 1: 47 de 373) |
| Imagenes con rotulacion: nombre de palabra citado en vista cercana | 77 de 245 (modelo base: 207) |
| Imagenes con rotulacion: nombre de palabra citado en vista larga | 129 de 245 |
| Pregunta directa sobre rotulacion: acierto | 0,89 de 245 (modelo base: 0,86) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo multimodal de 12B en precision completa requiere del orden de 24 GB solo para pesos, y mas con cache de vision.
- GPU recomendadas: no disponible; por tamano del modelo base, cabria esperar A100, H100 o RTX 4090 en cuantizaciones adecuadas, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el adaptador en si ocupa 1,1 GB y se suma a los pesos del modelo base.
- Opciones de despliegue: el repositorio usa la libreria peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulisse 12B v1.2 (este) | 12B (base) + LoRA | no disponible | Adaptador LoRA de vision-lenguaje | Apache 2.0 | Hugging Face |
| Ulisse E4B v1.2 | no disponible | no disponible | Adaptador LoRA de vision-lenguaje | no disponible | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | Modelo base multimodal | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta cobertura multilingue.
- Riesgo de error en el conteo y en detalles finos: el propio autor documenta que en el ejemplo de la model card el modelo dice "single" y cuenta un camion cuando hay al menos tres.
- La rotulacion (lettering) de las imagenes se cita con mucha menos frecuencia que en el modelo base en vistas libres (77 frente a 207 de 245), aunque mejora ligeramente en pregunta directa.
- Las peticiones ordinarias de entrenamiento son de baja calidad segun el autor (963 de 1.768 sin puntuacion final; de 30 revisadas a mano, 12 se cortan a mitad de frase y 11 no incluyen el texto o la pregunta necesarios), lo que puede afectar a la robustez fuera de la tarea de lectura.
- El adaptador esta disenado para preservar el comportamiento del modelo base, por lo que fuera del formato de lectura su valor anadido es limitado.
- Licencia Apache 2.0 declarada para el adaptador; deben verificarse las condiciones del modelo base gemma-4-12B-it para uso comercial.
- El repositorio es un registro de investigacion; la release oficial esta en la cuenta AbstractPowered, lo que puede generar confusion sobre cual version usar.
- No hay datos publicados de benchmarks estandar ni de latencia en produccion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AbstractPhil/gemma-4-12b-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-gemma-4-12b-think-symbolic-image
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo hermano E4B: https://huggingface.co/AbstractPhil/gemma-4-e4b-think-symbolic-image
- Dataset principal: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Release 5 del dataset: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Imagen de ejemplo COCO 2017: https://cocodataset.org/#explore?id=376084
