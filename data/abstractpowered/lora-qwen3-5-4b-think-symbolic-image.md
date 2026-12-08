# AbstractPowered/lora-qwen3.5-4b-think-symbolic-image

## Resumen

Lucia 4B v1.2 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, publicado por AbstractPowered bajo licencia Apache 2.0. Su funcion es mirar una imagen y escribir una "lectura" estructurada de la misma: una cadena de pensamientos en lenguaje natural (chain-of-thought), seguida de formulaciones concretas (caption, prompt, tags, critica) y de las preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y la justificacion del tipo de respuesta. Es, por tanto, un modelo de vision-lenguaje especializado en image captioning y analisis visual reflexivo.

El adaptador se entrena sobre 91.138 filas (frente a las 9.261 de la version 1.1), todas ellas lecturas de fotografias de DOCCI y COCO 2017, obras de la National Gallery of Art y especificaciones dibujadas, generadas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revision ciega. El modelo base Qwen3.5-4B se mantiene practicamente intacto en sus respuestas ante peticiones ordinarias gracias a un segundo objetivo de entrenamiento que ancla las elecciones de siguiente token a las del base.

La relevancia actual del modelo reside en su enfoque: no se limita a describir una imagen, sino que produce un razonamiento visual explicito y estructurado por pasos (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say), lo que lo hace util para aplicaciones donde la trazabilidad del analisis visual importa. La version 1.2 esta publicada en el tag `lucia-v1.2` del repositorio, con versiones anteriores conservadas en los tags `lucia-v1.1` y `lucia-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer multimodal Qwen3.5-4B (vision-lenguaje) |
| Parametros totales | no disponible (el adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un modelo multimodal de 4.000 millones de parametros que acepta imagen y texto como entrada. La LoRA modifica el comportamiento del base para que, ante una peticion de lectura de imagen, produzca una cadena de pensamientos estructurada por pasos nombrados, seguida de las formulaciones (caption, prompt, tags, critica por profundidad) y de las preguntas con sus respuestas clasificadas como `[record]`, `[chain]` o `[unknown]`. El entrenamiento se realizo en un solo pase sobre 91.138 filas (10.137 pasos), frente a los dos pases de la version 1.1.

Los datos de entrenamiento proceden de la parte Apache 2.0 de la release 5 del dataset `thought-symbolic-image-recaptioned` (95.481 filas en total), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes retenidas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun almacen. Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados sobre filas de Claude. El modelo ve la imagen de cada fila durante el entrenamiento. Se aplico un segundo objetivo que mantiene las elecciones de siguiente token cerca de las del base en peticiones ordinarias, de modo que el adaptador cambia principalmente la respuesta cuando se solicita una lectura. La decodificacion recomendada es greedy, con thinking desactivado y sin system prompt, y requiere transformers 5 y peft.

## Capacidades

- Generacion de cadenas de pensamiento visuales estructuradas por pasos nombrados (see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say).
- Image captioning: produce caption, prompt y tags a partir de una imagen.
- Critica visual por niveles de profundidad (lectura rapida de 1-2 pensamientos, cercana de 3-5, larga de 6-10).
- Generacion de preguntas y respuestas sobre la imagen, clasificando cada respuesta como hecho de la imagen, inferencia de la cadena o desconocida.
- Analisis de escena: conteo de objetos, colores, estados, relaciones espaciales, iluminacion, composicion y estado de animo.
- Capacidad de nombrar texto visible en la imagen cuando se le pregunta directamente (0,92 de las imagenes frente a 0,91 del base), aunque tiende a omitirlo en descripciones libres (56 de 245 imagenes frente a 227 del base).
- Mantiene el comportamiento conversacional y de texto del modelo base en peticiones ordinarias.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Generacion de metadatos para bancos de imagenes: el modelo produce caption, prompt y tags en una sola pasada estructurada, lo que permite poblar catalogos fotograficos con descripciones consistentes y etiquetas reutilizables.
- Accesibilidad visual: convertir una imagen en una descripcion detallada y razonada para lectores de pantalla o sistemas de asistencia, con la ventaja de que la cadena de pensamientos explicita el razonamiento seguido.
- Curaduria de colecciones de arte: analisis de obras de la National Gallery of Art con pasos de composicion, luz, color y significado, util para fichas museisticas o catalogos academicos.
- Generacion de prompts para modelos de difusion: la salida incluye una linea de prompt optimizada (tipo de plano, sujeto, localizacion, composicion) que puede alimentar directamente un pipeline de generacion de imagenes.
- Control de calidad de descripciones: el formato de preguntas con respuesta clasificada permite auditar si una descripcion se basa en hechos observables, en inferencias o en informacion desconocida, lo que facilita la deteccion de alucinaciones.
- Analisis de imagenes tecnicas o especificaciones dibujadas: el modelo fue entrenado con especificaciones dibujadas, por lo que puede leer diagramas y describir sus componentes y relaciones.
- Investigacion en razonamiento visual: la estructura por pasos nombrados y la separacion entre hechos, inferencias y desconocidos lo hace adecuado para estudiar como los modelos multimodales justifican sus descripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta metricas cualitativas internas:

| Metrica | Lucia 4B v1.2 | Modelo base Qwen3.5-4B |
|---|---|---|
| Nombra texto visible en descripcion libre (245 imagenes con texto legible) | 56 | 227 |
| Nombra texto visible al preguntar directamente (proporcion de imagenes) | 0,92 | 0,91 |
| Filas de entrenamiento | 91.138 | no aplica |
| Pasos de entrenamiento | 10.137 (un pase) | no aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al tratarse de un adaptador sobre un modelo de 4B, la VRAM depende de la cuantizacion del base (orientativamente entre 8 y 16 GB en precision reducida, aunque este dato no se confirma en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable al tratarse de un modelo de 4B, pero no confirmado en la documentacion.
- Opciones de despliegue: la model card indica ejecucion con transformers 5 y peft, decodificacion greedy, thinking desactivado y sin system prompt. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Lucia 4B v1.2 (este) | 4B (base) + LoRA | no disponible | Apache 2.0 | Lectura visual estructurada con chain-of-thought |
| Qwen3.5-4B (base) | 4B | no disponible | no disponible | Vision-lenguaje generalista |
| qwen3.5-4b-think-symbolic-image-nc (hermano no comercial) | 4B (base) + LoRA | no disponible | CC BY-NC-SA 4.0 | Misma tarea, entrenado con filas COCO 2017, FFHQ y DeepFashion-MultiModal |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- Tiende a omitir el texto visible en las imagenes en sus descripciones libres (solo lo nombra en 56 de 245 imagenes con texto legible, frente a 227 del base), aunque acierta al preguntarle directamente.
- Requiere un modo de ejecucion especifico (transformers 5, peft, greedy, thinking off, sin system prompt); un system prompt no entrenado provoca sobreescritura del formato.
- El adaptador esta disenado para cambiar el comportamiento solo ante peticiones de lectura de imagen; en peticiones ordinarias se mantiene cerca del base, pero no se garantiza paridad total.
- Riesgo de alucinacion en las inferencias marcadas como `[chain]`: la cadena de pensamientos puede derivar conclusiones no sustentadas por la imagen.
- Restricciones de licencia: la version publicada en este repositorio es Apache 2.0, pero existe una version hermana no comercial (CC BY-NC-SA 4.0) entrenada con datos adicionales; verificar que se usa la version adecuada para uso comercial.
- El dataset de entrenamiento excluye filas de COCO 2017 bajo licencias distintas de Attribution, lo que puede limitar la diversidad de escenas.
- No se documentan sesgos especificos, pero al entrenarse sobre obras de la National Gallery of Art y fotografias COCO/DOCCI, puede heredar sesgos de composicion y tematica de esas fuentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbstractPowered/lora-qwen3.5-4b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Registro de investigacion: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Version hermana no comercial: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image-nc
- Perfil del autor: https://huggingface.co/AbstractPowered
