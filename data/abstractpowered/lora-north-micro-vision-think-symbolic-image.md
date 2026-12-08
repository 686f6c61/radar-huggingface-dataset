# AbstractPowered/lora-north-micro-vision-think-symbolic-image

## Resumen

North-Micro-Vision v1.2 (think symbolic image) es un adaptador LoRA publicado por AbstractPowered sobre el modelo vision-language CohereLabs/North-Micro-Vision-Instruct, de 2.500 millones de parametros (un codificador visual SigLIP 2 de 0,4B reentrenado a resolucion nativa y un modelo de lenguaje de 2B con 28 capas). El adaptador ensena al modelo base a producir una "lectura" estructurada de una imagen: una cadena breve de pensamientos en lenguaje llano, seguida de formulaciones (caption, prompt, tags, critica por profundidad) y de las preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y lo que la sustenta. El problema que resuelve es el de la anotacion visual explicita y trazable: en lugar de una caption suelta, devuelve un razonamiento simbolico paso a paso util para pipelines de datos y evaluacion.

La version 1.2 aplica la receta de Lucia v1.2 (Qwen3.5-9B) sobre North-Micro-Vision, con 91.138 filas de entrenamiento (frente a 20.836 de la v1), una sola pasada (10.137 pasos) y una tasa de aprendizaje de 2e-4. Incorpora un segundo objetivo que mantiene al adaptador cerca del modelo base en peticiones ordinarias, de modo que solo cambia el comportamiento cuando se le pide una lectura. Es relevante ahora porque demuestra que un adaptador pequeno (0,2 GB de repositorio) puede anadir un modo de razonamiento estructurado a un VLM de 2,5B sin degradar sus capacidades generales, y porque forma parte de una familia (Lucia, Ulisse, North-Micro) entrenada y evaluada sobre los mismos conjuntos reservados.

El modelo esta pensado como utilidad de anotacion y no como asistente general: su idioma declarado es unicamente el ingles, su licencia es Apache 2.0 y su pipeline es image-text-to-text. Los pesos distribuidos son exclusivamente los del adaptador PEFT en safetensors, por lo que requiere cargar el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM transformer: codificador SigLIP 2 de 0,4B a resolucion nativa + LLM de 2B con 28 capas |
| Parametros totales | 2,5B en el modelo base; el adaptador LoRA no declara su numero de parametros (repositorio de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base CohereLabs/North-Micro-Vision-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre North-Micro-Vision-Instruct, un VLM compuesto por un codificador visual SigLIP 2 de 0,4B reentrenado a resolucion nativa y un modelo de lenguaje de 2B con 28 capas. El adaptador LoRA modifica el comportamiento del LLM para generar lecturas estructuradas de imagenes, manteniendo intacto el codificador visual. La salida sigue un formato fijo por lineas: pasos de pensamiento nombrados (see, relate, mood), formulaciones (caption, prompt, tags), y pares pregunta-respuesta con la evidencia que los sustenta.

El entrenamiento uso 91.138 filas procedentes de la parte Apache 2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), excluyendo 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas sin imagen disponible. Las filas son lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude. Se realizo una sola pasada de 10.137 pasos a tasa 2e-4, con un segundo objetivo que ancla las elecciones de siguiente palabra a las del modelo base en peticiones ordinarias (493 peticiones escritas por Qwen3.5-9B y Qwen3.5-4B, filtradas por reglas y respondidas por el modelo base). El entrenamiento muestra la imagen de cada fila sobre una imagen (las especificaciones dibujadas no tienen imagen).

## Capacidades

- Generacion de lecturas estructuradas de imagenes: cadena de pensamientos en lenguaje llano con un paso nombrado por linea.
- Produccion de formulaciones multiples: caption, prompt, tags y critica por profundidad.
- Generacion de preguntas de seguimiento con su respuesta y la evidencia que las sustenta (formato pregunta -> respuesta [record]).
- Image captioning y anotacion de fotografias (DOCCI, COCO 2017), obras de arte (National Gallery of Art) y especificaciones dibujadas.
- Modo de "long look" para descripciones extendidas.
- Conservacion del comportamiento del modelo base en peticiones ordinarias gracias al segundo objetivo de entrenamiento.
- Respuesta directa sobre texto en la imagen (lettering) cuando se le pregunta explicitamente.
- Capacidades generales heredadas del modelo base (vision-language conversacional), aunque no documentadas en detalle en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Anotacion automatica de datasets de imagen: generar captions, tags y prompts a partir de fotografias para construir corpus de entrenamiento, aprovechando la salida estructurada y verificable del adaptador.
- Generacion de prompts para modelos generativos: el campo prompt de la lectura sirve como entrada directa a modelos texto-a-imagen, con descripciones derivadas de la imagen original.
- Auditoria y evaluacion de VLMs: usar las preguntas de seguimiento con evidencia como senal de calidad para comparar modelos sobre los mismos conjuntos reservados.
- Catalogacion de patrimonio artistico: describir obras de la National Gallery of Art con critica por profundidad y tags, util para metadatos de museos y archivos.
- Extraccion controlada de texto en imagen: preguntar directamente por el lettering cuando se necesita leer rotulos, con un comportamiento comparable al del modelo base segun la model card.
- Moderacion y revision de contenido visual con trazabilidad: la cadena de pensamientos explicita permite auditar por que el modelo afirma algo sobre una imagen.
- Prototipado en local: al ser un adaptador de 0,2 GB sobre un VLM de 2,5B, permite experimentar con anotacion visual estructurada en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluaciones cualitativas y comparativas internas: en 245 imagenes reservadas con lettering sin datos personales, el modelo nombra una palabra visible en 52 casos (frente a 111 del modelo base y 99 en su modo long look); preguntado directamente por el lettering, acierta en 243 de 245 casos con una tasa de 0,81 frente a 0,82 del modelo base. En peticiones ordinarias reservadas, responde 0 de 238 en el formato de lectura, frente a 2 de 238 de la version 1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el modelo base es de 2,5B parametros, por lo que en FP16 requiere aproximadamente 5 GB y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU consumer con 8 GB o mas deberia ser suficiente en cuantizacion.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, aunque no hay confirmacion oficial.
- Opciones de despliegue: el adaptador es PEFT y se carga con la libreria peft sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| North-Micro-Vision v1.2 (este) | 2,5B (base) + LoRA | no disponible | Lectura simbolica estructurada de imagenes | Apache 2.0 | Hugging Face (adaptador) |
| North-Micro-Vision-Instruct (base) | 2,5B | no disponible | VLM conversacional e instruct | no disponible en la informacion | Hugging Face |
| Lucia v1.2 (Qwen3.5-9B) | 9B | no disponible | Lectura simbolica estructurada de imagenes | no disponible en la informacion | Hugging Face |
| Ulisse v1.2 (Gemma 4, 12B) | 12B | no disponible | Lectura simbolica estructurada de imagenes | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Alucinacion: el modelo genera afirmaciones sobre relaciones espaciales y atributos que pueden ser incorrectas; la propia model card muestra un ejemplo con una relacion redundante ("la camioneta esta a la derecha de la camioneta").
- Lettering: nombra palabras visibles en menos de la mitad de los casos con lettering limpio (52 de 245), por lo que no es fiable como OCR.
- Sesgos: entrenado con lecturas de modelos de OpenAI, Google y DeepSeek sobre fotografias DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas; puede heredar sesgos de esos generadores y de la composicion del dataset.
- Cobertura de datos: excluye fotografias COCO 2017 bajo licencias distintas de Attribution y filas sin imagen; las especificaciones dibujadas no tienen imagen asociada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base CohereLabs/North-Micro-Vision-Instruct tiene sus propios terminos que deben verificarse por separado.
- Produccion: es un adaptador de utilidad, no un asistente general; el segundo objetivo reduce pero no elimina el riesgo de que el formato de lectura se filtre en peticiones ordinarias.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lora-north-micro-vision-think-symbolic-image
- Modelo base: https://huggingface.co/CohereLabs/North-Micro-Vision-Instruct
- Registro de investigacion: https://huggingface.co/AbstractPhil/north-micro-vision-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Receta Lucia v1.2 (Qwen3.5-9B): https://huggingface.co/AbstractPhil/qwen3.5-9b-think-symbolic-image
- Perfil del autor: https://huggingface.co/AbstractPowered
