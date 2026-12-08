# AbstractPowered/lora-qwen3.5-9b-think-symbolic-image

## Resumen

Lucia v1.2 es un adaptador LoRA sobre el modelo multimodal Qwen/Qwen3.5-9B, publicado por el proyecto AbstractPowered. Su funcion es especifica y acotada: dado un par imagen-texto, produce una "lectura" estructurada de la imagen que combina una cadena corta de pensamientos en lenguaje natural (una etiqueta por linea: `see`, `relate`, `mood`, etc.), una serie de formulaciones textuales (caption, prompt, tags, critica) y una lista de preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y la fuente que la respalda.

El adaptador no modifica el modelo base de forma general: incorpora un segundo objetivo de entrenamiento que mantiene las elecciones de siguiente palabra del adaptador cerca de las de Qwen3.5-9B en peticiones ordinarias, de modo que el modelo cambia su comportamiento principalmente cuando se le pide una lectura de imagen. Fue entrenado con 91.138 filas (frente a las 9.261 de la version 1.1) en una sola pasada de 10.137 pasos, sobre lecturas de fotografias DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas, generadas por modelos de OpenAI, Google y DeepSeek y filtradas por revision ciega.

Es relevante ahora porque ejemplifica una tendencia practica: adaptadores pequenos y de bajo coste (0,3 GB) que especializan un modelo base grande en una tarea concreta con un formato de salida rigido y verificable, sin sacrificar el comportamiento general del modelo subyacente. El formato de salida con etiquetas y marcas `[record]`/`[unknown]` lo hace especialmente apto para pipelines automatizados de anotacion y control de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B |
| Parametros totales | no disponible (adaptador; el base Qwen3.5-9B tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un modelo vision-lenguaje de 9.000 millones de parametros. El entrenamiento empleo 91.138 filas en una unica pasada de 10.137 pasos, con un segundo objetivo que ancla las predicciones del adaptador a las del modelo base en peticiones ordinarias que el propio Qwen3.5-9B respondio. Este anclaje limita la deriva del adaptador fuera de la tarea de lectura de imagen: en peticiones ordinarias retenidas, el adaptador no responde ninguna en el formato de lectura, frente a 157 de 328 de la version 1, entrenada sin ese objetivo.

Los datos de entrenamiento son lecturas de fotografias DOCCI y COCO 2017 (solo aquellas con licencia de atribucion o sin restricciones conocidas de copyright), obras de la National Gallery of Art y especificaciones dibujadas. Las lecturas fueron escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude. El formato de cadena de pensamiento usa dieciseis etiquetas de paso (`see`, `name`, `place`, `count`, `relate`, `form`, `light`, `colour`, `mood`, `mean`, `intend`, `story`, `compare`, `change`, `check`, `say`), con 1-2 pensamientos para una mirada rapida, 3-5 para una cercana y 6-10 para una larga.

## Capacidades

- Generacion de cadenas de pensamiento estructuradas sobre imagenes, con una etiqueta de paso por linea.
- Generacion de caption, prompt, tags y critica de una imagen, con niveles de profundidad configurables.
- Formulacion de preguntas de seguimiento con respuesta y fuente (`[record]` para hechos registrados, `[unknown]` para lo no determinado).
- Descripcion de relaciones espaciales entre objetos (`relate`), color, iluminacion, composicion y atmosfera.
- Analisis de obras de arte y de especificaciones dibujadas, ademas de fotografia.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling ni de razonamiento multi-paso fuera del formato de lectura.

## Casos de uso

- Anotacion automatica de datasets de imagen: el adaptador genera captions, tags y prompts en un formato fijo y parseable, lo que permite poblar metadatos de catalogos fotograficos sin postprocesado complejo.
- Control de calidad de descripciones: la lista de preguntas con marca `[record]`/`[unknown]` permite auditar que afirmaciones de una descripcion estan respaldadas por la imagen y cuales son inferencias no verificadas.
- Generacion de prompts para modelos de difusion: la salida `prompt` y `tags` esta pensada para alimentar directamente pipelines de generacion de imagen a partir de una referencia visual.
- Catalogacion de patrimonio artistico: el entrenamiento incluye obras de la National Gallery of Art, por lo que puede redactar fichas descriptivas de pinturas con pasos de `light`, `colour`, `form` y `mean`.
- Analisis de especificaciones tecnicas dibujadas: el modelo fue entrenado con especificaciones dibujadas (sin imagen asociada en algunos casos), lo que permite extraer lecturas estructuradas de diagramas y esquemas.
- Investigacion sobre cadenas de pensamiento visuales: el formato con etiquetas de paso y la separacion entre hechos registrados e incognitas lo hace util como banco de pruebas para estudiar razonamiento grounded en imagenes.
- Moderacion y revision de contenido visual: la salida estructurada por pasos facilita la revision humana de las afirmaciones del modelo sobre una imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento y evaluacion cualitativa:

| Metrica | Valor |
|---|---|
| Filas de entrenamiento | 91.138 |
| Pasos de entrenamiento | 10.137 (una pasada) |
| Peticiones ordinarias respondidas en formato de lectura (retenidas) | 0 (frente a 157/328 en v1) |
| Imagenes retenidas con rotulacion legible sin nombre/credito/URL (245 de 300) | 245 |
| De esas 245, "closer look" nombra una palabra visible | 50 (base: 226; "long look": 97) |
| Pregunta directa sobre rotulacion, acierto relativo al base | 0,91 frente a 0,91 |

## Requisitos de hardware

- El adaptador ocupa 0,3 GB en safetensors; el requisito real lo determina el modelo base Qwen3.5-9B.
- Inferencia del base en BF16: aproximadamente 18 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; se recomienda A100 40 GB, H100 o L40S para produccion.
- En cuantizacion de 8 bits cabe en una RTX 4090 (24 GB); en 4 bits podria caber en GPUs consumer de 12-16 GB, aunque no se documentan cuantizaciones especificas del adaptador.
- Despliegue: al ser un adaptador PEFT, se carga junto al base con transformers + PEFT; para serving de alto throughput se puede usar vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia v1.2 (este) | 9B (base) + LoRA | no disponible | Lectura estructurada de imagen | apache-2.0 | Hugging Face, 44 descargas |
| Lucia 4B v1.2 | 4B (base) + LoRA | no disponible | Lectura estructurada de imagen | no disponible en la informacion | Hugging Face (AbstractPhil) |
| Qwen3.5-9B base | 9B | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face (Qwen) |
| qwen3.5-9b-think-symbolic-image-nc (v1.1-nc) | 9B (base) + LoRA | no disponible | Lectura de imagen (uso no comercial) | CC BY-NC-SA 4.0 | Hugging Face (AbstractPhil) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en la descripcion de rotulacion: el "closer look" nombra una palabra visible en solo 50 de 245 imagenes con rotulacion legible, frente a 226 del modelo base, lo que indica una tendencia a omitir texto visible.
- El adaptador esta disenado para no alterar el comportamiento general del base; no debe esperarse de el un rendimiento superior al de Qwen3.5-9B en tareas ajenas a la lectura de imagen.
- Las lecturas de entrenamiento fueron generadas por modelos de terceros (OpenAI, Google, DeepSeek) y filtradas por revision ciega; pueden heredar sesgos de esos generadores.
- El entrenamiento excluyo filas escritas por modelos Claude, lo que puede introducir un sesgo de estilo respecto a otros datasets.
- Licencia apache-2.0 en el adaptador, pero el uso comercial esta sujeto tambien a la licencia del modelo base Qwen3.5-9B, que debe verificarse por separado.
- El formato de salida es rigido (etiquetas de paso y marcas `[record]`/`[unknown]`); desviarse de el puede degradar la calidad de la respuesta.
- No se documentan cuantizaciones oficiales ni pesos fusionados; el despliegue en llama.cpp/Ollama requiere conversion manual no soportada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lora-qwen3.5-9b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Registro de investigacion: https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion de la familia: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset principal: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Hermano no comercial: https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image-nc
- Version 4B: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
