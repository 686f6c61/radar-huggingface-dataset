# AbstractPhil/qwen3.5-4b-think-symbolic-image

## Resumen

Lucia 4B v1.2 es un adaptador LoRA (PEFT) sobre el modelo multimodal Qwen/Qwen3.5-4B, desarrollado por AbstractPhil. Su funcion es convertir una imagen en una "lectura" estructurada: una cadena corta de pensamientos en lenguaje natural con un paso nombrado por linea (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), seguida de formulaciones (caption, prompt, tags, critica) y de preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y la etiqueta que indica si es un hecho de la imagen (`[record]`), una deduccion de la cadena (`[chain]`) o desconocida (`[unknown]`).

La version 1.2 amplia el entrenamiento de la 1.1 de 9.261 a 91.138 filas, extraidas de la parte Apache-2.0 del dataset thought-symbolic-image-recaptioned (95.481 filas), con imagenes de DOCCI, COCO 2017, National Gallery of Art y especificaciones dibujadas. Las lecturas fueron generadas por modelos de OpenAI, Google y DeepSeek y filtradas mediante revision ciega. El adaptador mantiene el modelo base mediante un segundo objetivo que preserva las elecciones de siguiente palabra de Qwen3.5-4B en peticiones ordinarias.

Es relevante porque propone un formato de anotacion visual explicito y verificable (cada afirmacion etiquetada como hecho, inferencia o desconocido), lo que facilita la auditoria de las salidas y su uso en tareas de captioning, generacion de prompts y critica fotografica con trazabilidad del razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3.5-4B (image-text-to-text) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el modelo base admite cuantizacion estandar; no confirmado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal que acepta imagen y texto y genera texto. La receta de Lucia 4B v1.2 entrena el adaptador LoRA durante una sola pasada sobre 91.138 filas (10.137 pasos), frente a las dos pasadas de la version 1.1 (2.102 pasos). Las filas provienen de la release 5 del dataset thought-symbolic-image-recaptioned: 95.481 filas totales, menos 3.718 filas de fotografias COCO 2017 con otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun repositorio. 30.250 filas corresponden a "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos de este proyecto entrenados sobre filas de Claude.

El entrenamiento incluye un segundo objetivo que mantiene las elecciones de siguiente palabra cerca de las del modelo base en peticiones ordinarias, de modo que el adaptador modifica principalmente la respuesta cuando se solicita una lectura. En las peticiones ordinarias retenidas, el modelo no responde en el formato de lectura. La inferencia recomendada es con thinking desactivado, decodificacion greedy y sin system prompt, ya que un turno de sistema no visto en entrenamiento provoca sobreescritura del formato. Requiere transformers 5 y peft 0.18 o superior.

## Capacidades

- Generacion de lecturas estructuradas de imagenes con cadena de pensamiento por pasos nombrados.
- Produccion de caption, prompt, tags y critica con distintos niveles de profundidad (quick look de 1-2 pensamientos, closer look de 3-5, long look de 6-10).
- Formulacion de preguntas sobre la imagen con respuesta y justificacion etiquetada como hecho, deduccion o desconocido.
- Descripcion de fotografias de dominios variados: fotografia general, obras de arte (National Gallery of Art), especificaciones dibujadas y escenas COCO/DOCCI.
- Capacidad de responder preguntas directas sobre el contenido de la imagen, incluido el texto visible (lettering), con una tasa de acierto comparable al modelo base cuando se le pregunta explicitamente (0,92 frente a 0,91 en imagenes retenidas).
- Conversacion multi-turno en ingles (pipeline image-text-to-text, tag conversational).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.

## Casos de uso

- Generacion de descripciones alternativas (alt text) auditables: el formato separa hechos de la imagen (`[record]`) de inferencias (`[chain]`), lo que permite revisar que afirmaciones son verificables antes de publicarlas en un catalogo o CMS.
- Creacion de prompts para modelos de generacion de imagen: la linea `prompt` produce descripciones compactas con sujeto, composicion y elementos de escena, utiles como entrada para pipelines text-to-image.
- Etiquetado y metadatos de fotografia: las lineas `tags` y `caption` sirven para poblar campos de busqueda en bibliotecas fotograficas, con la ventaja de que el modelo distingue entre lo que ve y lo que infiere.
- Critica fotografica asistida: los pasos `form`, `light`, `colour` y `mood` permiten generar comentarios estructurados sobre composicion e iluminacion para herramientas de formacion o revision de portafolios.
- Documentacion de obras de arte y material grafico: el entrenamiento incluye pinturas de la National Gallery of Art y especificaciones dibujadas, por lo que puede describir contenido visual no fotografico con el mismo esquema.
- Control de calidad de anotaciones: las preguntas con etiqueta `[unknown]` identifican explicitamente lo que la imagen no permite determinar (por ejemplo, la hora del dia), lo que ayuda a detectar anotaciones que sobreafirman.
- Analisis de texto en imagen bajo peticion directa: aunque la lectura espontanea rara vez incluye el lettering (56 de 245 imagenes retenidas frente a 227 del modelo base), al preguntar directamente por el texto la tasa de acierto iguala a la del modelo base, lo que permite usarlo en tareas de lectura de rotulos cuando se formula la pregunta adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente metricas internas de evaluacion sobre imagenes retenidas:

| Metrica | Lucia 4B v1.2 | Qwen3.5-4B (base) |
|---|---|---|
| Imagenes retenidas con lettering nombrado en la lectura (de 245) | 56 | 227 |
| Imagenes con lettering nombrado al preguntar directamente | 0,92 | 0,91 |
| Filas de entrenamiento | 91.138 | no aplica |
| Pasos de entrenamiento | 10.137 (una pasada) | no aplica |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo de 4B, los requisitos son los del modelo base mas el adaptador (el repositorio ocupa 0,7 GB). En bfloat16, un modelo de 4B requiere del orden de 8-10 GB de VRAM para inferencia, aunque esta cifra no la confirma la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo base cabe en GPU de consumo con suficiente VRAM; no se confirma compatibilidad con modelos concretos.
- Despliegue: la model card documenta carga con transformers 5 y peft 0.18 o superior, fusionando el adaptador con `merge_and_unload()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia 4B v1.2 (este) | LoRA sobre 4B | no disponible | Lectura estructurada de imagenes con cadena de pensamiento etiquetada | apache-2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-4B | 4B | no disponible | Modelo base multimodal image-text-to-text | no disponible en la informacion | Hugging Face |
| Lucia 4B v1.2-nc (hermano no comercial) | LoRA sobre 4B | no disponible | Misma receta con filas adicionales (COCO 2017, FFHQ, DeepFashion-MultiModal) | CC BY-NC-SA 4.0 | Hugging Face |
| Lucia 4B v1.1 | LoRA sobre 4B | no disponible | Version anterior, 9.261 filas, dos pasadas | apache-2.0 | Hugging Face (tag `lucia-v1.1`) |

No se dispone de datos de benchmarks para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles.
- Tiende a omitir el texto visible (lettering) en sus lecturas espontaneas: solo lo nombra en 56 de 245 imagenes retenidas con texto legible, frente a 227 del modelo base.
- Requiere condiciones de inferencia estrictas: thinking desactivado, decodificacion greedy y sin system prompt. Un system prompt no visto en entrenamiento provoca que sobreescriba el formato.
- Depende de transformers 5 y peft 0.18 o superior; versiones anteriores pueden no cargar el adaptador correctamente.
- Las lecturas de entrenamiento fueron generadas por modelos de terceros (OpenAI, Google, DeepSeek) y filtradas por revision ciega, por lo que pueden heredar sesgos de esos generadores.
- Riesgo de alucinacion en los pasos inferenciales (`[chain]`): el propio formato distingue hechos de deducciones, pero las deducciones pueden ser erroneas aunque esten bien etiquetadas.
- El modelo base conserva su comportamiento en peticiones ordinarias, de modo que los sesgos y limitaciones de Qwen3.5-4B siguen presentes fuera del modo lectura.
- La licencia apache-2.0 cubre el adaptador, pero el uso comercial del modelo base Qwen3.5-4B debe verificarse en su propia licencia, no disponible en la informacion proporcionada.
- Existe una variante no comercial (v1.2-nc) bajo CC BY-NC-SA 4.0; no debe confundirse con este repositorio si se pretende uso comercial.
- El repositorio es un registro de investigacion: la version oficial se publica en AbstractPowered/lora-qwen3.5-4b-think-symbolic-image.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Version oficial: https://huggingface.co/AbstractPowered/lora-qwen3.5-4b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Release 5 del dataset: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned/tree/cac40b93d7b063aafd0cb70d3c1b1a7a100562ef
- Variante no comercial: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image-nc
- Imagen de ejemplo COCO 2017 (id 376084): https://cocodataset.org/#explore?id=376084
