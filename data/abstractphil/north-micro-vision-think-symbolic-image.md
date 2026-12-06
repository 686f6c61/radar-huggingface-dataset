# AbstractPhil/north-micro-vision-think-symbolic-image

## Resumen

North-Micro-Vision v1.2 think symbolic image es un adaptador LoRA desarrollado por AbstractPhil sobre el modelo CohereLabs/North-Micro-Vision-Instruct, un modelo vision-language de 2.500 millones de parametros que combina un codificador visual SigLIP 2 de 0,4B con un modelo de lenguaje de 2B y 28 capas. El adaptador ensena al modelo a producir "lecturas" estructuradas de imagenes: una cadena corta de pensamientos en lenguaje llano, un paso nombrado por linea, seguida de formulaciones concretas (caption, prompt, etiquetas, critica) y de las preguntas que un observador cuidadoso aun se plantearia, cada una con su respuesta y lo que la resuelve.

La relevancia de esta version radica en su receta de entrenamiento: se apoya en 91.138 filas (frente a las 20.836 de la version 1), todas ellas lecturas de fotografias de DOCCI y COCO 2017, de cuadros de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega. Incorpora un segundo objetivo que mantiene al adaptador cerca de su modelo base en peticiones ordinarias, de modo que el adaptador cambia como responde cuando se le pide una lectura y poco mas.

El modelo forma parte de una familia de adaptadores entrenados junto a las lineas Lucia (Qwen3.5) y Ulisse (Gemma 4) y evaluados sobre los mismos conjuntos reservados. La version 1.2 es la receta de Lucia v1.2 aplicada a North-Micro-Vision. El repositorio de Hugging Face indicado es el registro de investigacion del run; la release oficial del modelo se publica en AbstractPowered/lora-north-micro-vision-think-symbolic-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre CohereLabs/North-Micro-Vision-Instruct (encoder visual SigLIP 2 de 0,4B + LM de 2B y 28 capas) |
| Parametros totales | 2.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre North-Micro-Vision-Instruct, un modelo vision-language compuesto por un codificador SigLIP 2 de 0,4B reentrenado a resolucion nativa y un modelo de lenguaje de 2B con 28 capas. El adaptador LoRA se entrena con un objetivo doble: por un lado, aprender a producir lecturas estructuradas de imagenes; por otro, un segundo objetivo que mantiene las elecciones de siguiente palabra cercanas a las del modelo base en peticiones ordinarias.

El conjunto de entrenamiento consta de 91.138 filas (10.137 pasos, una sola pasada), frente a las 20.836 filas de la version 1, que se entrenaron en dos pasadas. Las filas provienen de la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de las imagenes reservadas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun almacen. Son lecturas de fotografias DOCCI y COCO 2017, de cuadros de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 de ellas son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados sobre filas de Claude. El learning rate empleado es 2e-4, el mismo de la version 1.

Las peticiones ordinarias de texto usadas en el segundo objetivo fueron escritas en voz de usuario por Qwen3.5-9B y Qwen3.5-4B, filtradas por reglas (493 peticiones) y respondidas por North-Micro-Vision-Instruct; el segundo objetivo mantiene al adaptador cerca de las respuestas propias del modelo base. En peticiones ordinarias reservadas, el adaptador se mantiene cerca del modelo base y no responde ninguna de las preguntas y peticiones de texto en la forma de una lectura; la version 1, entrenada sin este objetivo, responde 2 de las 238 de esa forma.

## Capacidades

- Generacion de lecturas estructuradas de imagenes: cadena de pensamientos con pasos nombrados (`see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`), seguida de caption, prompt, etiquetas y critica por profundidad.
- Generacion de preguntas pendientes sobre una imagen, cada una con su respuesta y el criterio que la resuelve.
- Image captioning y descripcion detallada de fotografias y obras de arte.
- Generacion de prompts a partir de imagenes.
- Etiquetado de imagenes.
- Critica visual por niveles de profundidad.
- Cadena de pensamiento visual (chain-of-thought sobre la imagen).
- Conversacion multimodal (pipeline image-text-to-text).
- Capacidades de texto ordinarias heredadas del modelo base, preservadas mediante el segundo objetivo de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo "closer look" y "long look" con distinto numero de pensamientos (una mirada rapida contiene 1 o 2 pensamientos).

## Casos de uso

- Descripcion automatica de fotografias para catalogos y archivos: el modelo genera captions y etiquetas estructuradas de fotografias de COCO y DOCCI, adecuado para poblar metadatos de bibliotecas de imagenes con descripciones en lenguaje llano.
- Documentacion de obras de arte: dado que fue entrenado con cuadros de la National Gallery of Art, puede producir lecturas y criticas por profundidad de pinturas, util para fichas de museos o materiales divulgativos.
- Generacion de prompts para modelos de difusion: el modelo produce un campo `prompt` a partir de una imagen, aprovechable para reescritura o aumento de datos en pipelines de generacion de imagen.
- Analisis visual con razonamiento explicito: la cadena de pasos nombrados permite auditar como llego el modelo a una descripcion, util en entornos donde se requiere trazabilidad del razonamiento visual.
- Anotacion de imagenes para conjuntos de datos: las etiquetas y las preguntas con respuesta permiten generar anotaciones estructuradas (nombre de objeto, color, relacion espacial) para entrenamiento de otros modelos.
- Revision de especificaciones dibujadas: el modelo fue entrenado tambien con especificaciones dibujadas, por lo que puede leer y describir diagramas tecnicos sencillos.
- Asistencia a fotografia: la critica por profundidad y el analisis de luz, color y composicion pueden emplearse en herramientas de revision fotografica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones cualitativas sobre conjuntos reservados:

| Evaluacion | Resultado |
|---|---|
| Peticiones ordinarias reservadas respondidas en forma de lectura | 0 (version 1: 2 de 238) |
| Imagenes reservadas con rotulacion legible sin nombre, credito ni direccion web (de 300) | 245 |
| De esas 245, el "closer look" nombra una palabra visible | 52 (modelo base: 111; "long look": 99) |
| Pregunta directa sobre el texto rotulado (de 245) | 243 aciertan aproximadamente igual que el base (0,81 frente a 0,82) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 2.500 millones de parametros y el adaptador ocupa 0,3 GB en el repositorio.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base (2,5B), pero no se confirma en la informacion disponible.
- Opciones de despliegue: no disponible; el adaptador es PEFT/LoRA y requiere cargarse junto al modelo base CohereLabs/North-Micro-Vision-Instruct.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| North-Micro-Vision v1.2 think symbolic image | 2,5B (base) + LoRA | no disponible | apache-2.0 | Hugging Face (registro de investigacion) | Adaptador de lectura estructurada de imagenes |
| North-Micro-Vision-Instruct (base) | 2,5B | no disponible | no disponible | Hugging Face | Modelo base sin adaptador; responde con listas de preguntas en lugar de lecturas |
| Lucia v1.2 (qwen3.5-9b-think-symbolic-image) | 9B | no disponible | no disponible | Hugging Face | Misma receta sobre Qwen3.5; mayor tamano |
| Ulisse 12B v1.2 | 12B | no disponible | no disponible | Hugging Face | Misma receta sobre Gemma 4; mayor tamano |

## Limitaciones y advertencias

- Riesgo de alucinacion visual: en el ejemplo de la model card, el modelo describe "un camion amarillo" cuando la fotografia contiene al menos dos mas detras, y confunde una pickup con un coche; tambien omite objetos presentes (conos naranjas, barril a rayas).
- Rendimiento limitado en la lectura de rotulacion: de 245 imagenes con texto legible, solo nombra una palabra visible en 52 casos, frente a 111 del modelo base en la misma tarea.
- Idioma: entrenado y evaluado unicamente en ingles; no se declara soporte de otros idiomas.
- Restricciones de licencia: licencia apache-2.0 para el adaptador; el modelo base tiene su propia licencia, que debe verificarse por separado antes de uso comercial.
- El repositorio indicado es un registro de investigacion; la release oficial esta en AbstractPowered/lora-north-micro-vision-think-symbolic-image, por lo que conviene usar esa version para produccion.
- El adaptador modifica el comportamiento del modelo base; aunque el segundo objetivo lo mantiene cerca en peticiones ordinarias, no se garantiza paridad total con el base fuera del dominio de las lecturas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/north-micro-vision-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-north-micro-vision-think-symbolic-image
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Receta Lucia v1.2: https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Ejemplo COCO 2017 (imagen 376084): https://cocodataset.org/#explore?id=376084
