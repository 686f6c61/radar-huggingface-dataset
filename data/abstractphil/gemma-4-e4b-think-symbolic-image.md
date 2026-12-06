# AbstractPhil/gemma-4-e4b-think-symbolic-image

## Resumen

Ulisse E4B v1.2 es un adaptador LoRA sobre el modelo vision-lenguaje google/gemma-4-E4B-it, desarrollado por AbstractPhil. Su funcion es mirar una imagen y producir una lectura estructurada de la misma: una cadena corta de pensamientos en lenguaje natural, un paso nombrado por linea, seguida de formulaciones (caption, prompt, etiquetas, critica por profundidad) y de las preguntas que un observador cuidadoso aun se plantearia, cada una con su respuesta y el criterio que la resuelve. Es el miembro de 4.000 millones de parametros efectivos de la linea Ulisse, la segunda familia de "thinking lookers" del autor junto a Lucia, montada sobre Gemma 4.

La version 1.2 traslada la receta de Lucia 4B v1.2 a Gemma 4: las mismas filas de entrenamiento, ensenadas una sola vez, con un segundo objetivo que mantiene al adaptador cerca de su modelo base. Se entreno con 91.138 filas (frente a las 20.836 de la version 1), procedentes de la parte Apache-2.0 del release 5 del dataset thought-symbolic-image-recaptioned: lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega.

El modelo es relevante por su enfoque: separa explicitamente la fase de razonamiento visual (la cadena de pasos) de la fase de generacion de texto descriptivo, y anade un objetivo de regularizacion que preserva el comportamiento del modelo base en peticiones ordinarias. El repositorio es el registro de investigacion del run; la release oficial vive en AbstractPowered/lora-gemma-4-e4b-think-symbolic-image.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje google/gemma-4-E4B-it |
| Parametros totales | no disponible (adaptador LoRA; el base es un modelo de 4.000 millones de parametros efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el procesador del modelo base se conserva en el repositorio |
| Tamano del repositorio | 0,6 GB |
| Version de transformers requerida | 5.10 o superior |
| Version de peft requerida | 0.18 o superior |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B-it, un modelo vision-lenguaje de la familia Gemma 4 con 4.000 millones de parametros efectivos. El adaptador LoRA modifica el comportamiento del modelo base para que, ante una imagen y una peticion de lectura, genere una estructura fija: primero una cadena de pensamientos con pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), luego las formulaciones (caption, prompt, etiquetas, critica) y finalmente preguntas clasificadas como [record], [chain] o [unknown].

El entrenamiento uso 91.138 filas en una sola pasada (10.137 pasos), frente a las 20.836 filas ensenadas dos veces de la version 1. Las filas provienen del release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas en total), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas sin almacen disponible. 30.250 filas son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude. La innovacion principal es un segundo objetivo de entrenamiento que mantiene las elecciones de siguiente palabra del adaptador cerca de las del modelo base en peticiones ordinarias, de modo que el adaptador cambia la respuesta cuando se pide una lectura y poco mas. En peticiones ordinarias reservadas, el modelo responde 0 de 357 en el formato de lectura, frente a 62 de 357 de la version 1.

## Capacidades

- Generacion de cadenas de pensamiento visual estructuradas con pasos nombrados y control de profundidad (quick look: 1-2 pensamientos; closer look: 3-5; long look: 6-10).
- Image captioning detallado con multiples formatos de salida: caption, prompt, etiquetas y critica.
- Generacion de preguntas de seguimiento clasificadas por origen de la respuesta ([record], [chain], [unknown]).
- Comprension de escenas fotograficas: relaciones espaciales, iluminacion, color, angulo de toma, estado de animo y significado.
- Descripcion de obras de arte y de especificaciones dibujadas.
- Capacidad de lectura de texto en imagen (lettering) en modo directo, con rendimiento cercano al modelo base (0,93 frente a 0,92 en 245 imagenes reservadas).
- Conversacion multi-turno (tag conversational).
- Capacidades heredadas del modelo base Gemma 4 E4B-it, incluyendo generacion de texto y respuesta a peticiones ordinarias.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Catalogacion de patrimonio artistico: el modelo puede generar lecturas estructuradas de obras de la National Gallery of Art con pasos de composicion, luz y color, utiles para fichas de catalogo y metadatos enriquecidos.
- Generacion de alt-text accesible: produce captions descriptivos y detallados de fotografias, con etiquetas y prompt separados, adecuados para pipelines de accesibilidad web.
- Creacion de datasets de image captioning: su salida en formatos multiples (caption, prompt, tags) permite generar pares imagen-texto listos para entrenar otros modelos.
- Analisis fotografico asistido: la cadena de pasos (see, light, colour, mood, form) sirve como herramienta de critica fotografica estructurada para editores o docentes.
- Anotacion de especificaciones tecnicas dibujadas: el modelo fue entrenado con especificaciones dibujadas y puede describir diagramas tecnicos sin necesidad de imagen asociada.
- Generacion de preguntas de verificacion: las preguntas [record]/[chain]/[unknown] permiten construir cuestionarios de comprobacion sobre el contenido de una imagen para tareas de control de calidad o formacion.
- Moderacion y auditoria de descripciones: al mantener el comportamiento del modelo base en peticiones ordinarias, puede combinarse con flujos de texto estandar sin que el adaptador contamine las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas cualitativas de comportamiento:

| Metrica | Resultado |
|---|---|
| Filas de entrenamiento | 91.138 (una pasada, 10.137 pasos) |
| Filas de la version 1 | 20.836 (dos pasadas, 2.724 pasos) |
| Peticiones ordinarias respondidas en formato de lectura (reservadas) | 0 de 357 (version 1: 62 de 357) |
| Nombrado de lettering en closer look (245 imagenes) | 91 (modelo base: 216) |
| Nombrado de lettering en long look (245 imagenes) | 147 |
| Nombrado de lettering en pregunta directa (245 imagenes) | 0,93 (modelo base: 0,92) |

## Requisitos de hardware

- El adaptador LoRA pesa 0,6 GB; requiere cargar el modelo base Gemma 4 E4B-it completo.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; depende del modelo base Gemma 4 E4B-it.
- No se confirma si cabe en GPU de consumo; depende del base.
- Opciones de despliegue: transformers 5.10 o superior con peft 0.18 o superior; el procesador del modelo base se conserva en el repositorio. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.
- Modo de ejecucion recomendado: thinking desactivado mediante el interruptor de la plantilla, decodificacion greedy y sin system prompt (la forma de la fila es aprendida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ulisse E4B v1.2 (este) | LoRA sobre Gemma 4 E4B-it | no disponible | Apache-2.0 | Hugging Face | Cadena de pensamiento visual estructurada con pasos nombrados |
| Lucia 4B v1.2 | LoRA sobre Qwen3.5-4B | no disponible | no disponible | Hugging Face | Misma receta sobre otro base; referencia directa del autor |
| Ulisse E4B v1 | LoRA sobre Gemma 4 E4B-it | no disponible | Apache-2.0 | Tag ulisse-v1 en el mismo repo | Version anterior con 20.836 filas y sin objetivo de preservacion del base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Riesgo de alucinacion en la lectura de imagenes: las preguntas marcadas [unknown] indican incertidumbre, pero la cadena puede afirmar detalles no presentes.
- El nombrado de lettering en closer look es mucho menor que el del modelo base (91 frente a 216 de 245); el modelo tiende a omitir texto leido en la imagen salvo que se le pregunte directamente.
- El entrenamiento excluye filas escritas por modelos Claude y filas de COCO 2017 bajo licencias distintas de Attribution o sin restricciones de copyright conocidas; el comportamiento en esas imagenes no esta garantizado.
- El adaptador esta disenado para peticiones de lectura; en peticiones ordinarias mantiene el comportamiento del base, pero no se garantiza en dominios fuera de la distribucion de entrenamiento.
- La release oficial es AbstractPowered/lora-gemma-4-e4b-think-symbolic-image; este repositorio es el registro de investigacion y puede contener versiones intermedias.
- Requiere versiones concretas de transformers (5.10+) y peft (0.18+); versiones anteriores pueden no cargar el adaptador.
- No se documentan restricciones adicionales de licencia comercial mas alla de Apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base Gemma 4.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbstractPhil/gemma-4-e4b-think-symbolic-image
- Release oficial: https://huggingface.co/AbstractPowered/lora-gemma-4-e4b-think-symbolic-image
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo Lucia 4B v1.2: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Dataset thought-symbolic-image-recaptioned (release 5): https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Imagen COCO 2017 de ejemplo: https://cocodataset.org/#explore?id=376084
