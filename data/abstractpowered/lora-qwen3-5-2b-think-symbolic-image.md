# AbstractPowered/lora-qwen3.5-2b-think-symbolic-image

## Resumen

Lucia 2B v1.2 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por AbstractPowered. Su funcion es convertir una imagen en una "lectura" estructurada: una cadena corta de pensamientos en lenguaje llano (una etiqueta por linea), seguida de formulaciones textuales (caption, prompt, tags, critica por profundidad) y, por ultimo, una serie de preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y el criterio que la resuelve. No es un modelo generalista, sino una utilidad especializada en captioning y analisis visual con razonamiento explicito.

El adaptador se entrena sobre dos datasets de AbstractPhil (thought-symbolic-image-recaptioned y thought-symbolic-image-captions) y esta pensado para ejecutarse con el modo de razonamiento desactivado, decodificacion greedy y sin system prompt. La version 1.2 amplia el entrenamiento a 91.138 filas (frente a las 20.836 de la version 1) e incorpora un segundo objetivo que mantiene las respuestas del adaptador cerca de las del modelo base en peticiones ordinarias, de modo que el LoRA cambia el comportamiento principalmente cuando se solicita una lectura de imagen.

Con licencia Apache-2.0, idioma ingles y un tamano de repositorio de 0,1 GB, es un adaptador ligero y facil de desplegar sobre Qwen3.5-2B, adecuado para pipelines de vision-lenguaje donde se necesite salida estructurada y trazable en lugar de descripciones libres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-2B tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre Qwen/Qwen3.5-2B, un modelo base multimodal de 2.000 millones de parametros. El entrenamiento se realizo sobre 91.138 filas (10.137 pasos, una sola pasada), frente a las 20.836 filas y dos pasadas de la version 1. Las filas provienen de la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas), menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas de imagenes reservadas para evaluacion y 16 filas cuyas imagenes no estan disponibles en ningun repositorio. Los datos son lecturas de fotografias DOCCI y COCO 2017, de obras de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas mediante revision ciega; 30.250 de ellas son "long looks". Ninguna fila fue escrita por un modelo Claude ni por modelos del proyecto entrenados con filas de Claude.

Una innovacion destacable es el segundo objetivo de entrenamiento, nuevo en la version 2B: mantiene las elecciones de siguiente palabra cerca de las de Qwen3.5-2B en peticiones ordinarias que el propio modelo base respondio. Sobre peticiones ordinarias reservadas, el adaptador se mantiene cerca del base y no responde ninguna de las preguntas ni peticiones de texto en el formato de lectura (la version 1, sin este objetivo, respondia 270 de 326 de esa forma). El formato de salida sigue una gramatica fija de pasos: see, name, place, count, relate, form, light, colour, mood, mean, intend, story, compare, change, check, say. Una mirada rapida usa 1-2 pensamientos, una cercana 3-5 y una larga 6-10. Las preguntas se marcan con [record], [chain] o [unknown].

## Capacidades

- Generacion de lecturas estructuradas de imagenes: cadena de pensamientos por lineas con etiquetas fijas, caption, prompt, tags y critica por profundidad.
- Generacion de preguntas de seguimiento con respuesta y criterio de resolucion ([record], [chain], [unknown]).
- Image captioning y descripcion detallada de fotografias (DOCCI, COCO 2017) y obras de arte.
- Interpretacion de especificaciones dibujadas (drawn specifications) sin imagen asociada.
- Razonamiento visual explicito en formato chain-of-thought con pasos nombrados.
- Respuesta a preguntas directas sobre el contenido de una imagen, incluido el texto rotulado (lettering), con precision comparable al modelo base (0,93 frente a 0,88 en imagenes reservadas).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible (el multi-paso se limita a la cadena de lectura visual).
- Modo thinking: no aplicable; se ejecuta con el razonamiento desactivado.

## Casos de uso

- Catalogacion automatizada de fondos fotograficos: el adaptador genera captions, tags y prompts consistentes para cada imagen, lo que permite indexar y buscar en grandes colecciones sin intervencion manual.
- Accesibilidad y descripcion de imagenes: produce descripciones detalladas y estructuradas (see, place, mood, caption) utiles para lectores de pantalla o audiodescripcion en ingles.
- Generacion de prompts para modelos de difusion: la linea prompt y los tags sirven como entrada directa para pipelines de generacion de imagen a partir de texto.
- Analisis de obras de arte: la lectura por pasos (form, light, colour, mean, intend) permite documentar piezas de museos con un vocabulario controlado y trazable.
- Control de calidad de datasets visuales: las preguntas con marca [unknown] senalan que aspectos de la imagen no pueden determinarse, lo que ayuda a detectar anotaciones incompletas o ambiguas.
- Extraccion de texto rotulado en imagenes: responde a preguntas directas sobre el lettering visible con una tasa de acierto cercana a la del modelo base, util para tareas de moderacion o verificacion de marcas.
- Prototipado rapido en investigacion de vision-lenguaje: al ser un LoRA de 0,1 GB sobre un base de 2B, permite experimentar con salidas estructuradas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas cualitativas internas: en 245 imagenes reservadas con rotulacion sin nombres propios, el adaptador nombra una palabra visible en 57 casos (frente a 160 del modelo base en descripcion libre y 119 en su long look); preguntado directamente por el lettering, acierta en 0,93 de las imagenes frente a 0,88 del base. En peticiones ordinarias reservadas, responde 0 de 326 en el formato de lectura, frente a 270 de 326 de la version 1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; al ser un adaptador LoRA sobre un modelo de 2B, el requisito depende del base. En fp16 el base ronda los 4-5 GB; en cuantizacion de 4 bits puede caber en torno a 2 GB.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para el base en fp16 o cuantizado; A100/H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 6 GB o mas, segun la cuantizacion del base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen/Qwen3.5-2B y aplicar el LoRA; compatible con frameworks que soporten PEFT (transformers + peft) y, previsiblemente, con vLLM o TGI si admiten adaptadores LoRA para el base. No se distribuye en GGUF.
- Latencia y throughput: no disponible.
- Modo de ejecucion recomendado por el autor: razonamiento desactivado, decodificacion greedy y sin system prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lucia 2B v1.2 (este) | 2B (base) + LoRA | no disponible | Lectura visual estructurada con cadena de pensamientos | Apache-2.0 | Hugging Face (adaptador) |
| Lucia 4B v1.2 | 4B (base) + LoRA | no disponible | Misma receta a mayor escala | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | Modelo base multimodal generalista | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado para otros idiomas.
- Requiere ejecutarse con el razonamiento desactivado, decodificacion greedy y sin system prompt; un turno de sistema no entrenado puede degradar la salida.
- El adaptador esta disenado para producir lecturas de imagen; en peticiones ordinarias intenta mantenerse cerca del modelo base, pero puede desviarse en dominios no cubiertos por el segundo objetivo.
- Riesgo de alucinacion en la identificacion de objetos, texto rotulado y atributos visuales; las marcas [unknown] indican incertidumbre, pero no eliminan el riesgo.
- El modelo base Qwen3.5-2B puede introducir sesgos propios; no se documentan sesgos especificos del adaptador.
- Restricciones de datos: el entrenamiento excluyo fotografias COCO 2017 bajo licencias distintas de Attribution y filas de imagenes no disponibles; el uso comercial esta permitido por Apache-2.0, pero conviene verificar las licencias de las imagenes de entrada.
- El formato de salida es rigido (etiquetas fijas y estructura de pasos); no es adecuado para generacion de texto libre ni para tareas de agente general.
- No se distribuyen pesos en GGUF ni cuantizaciones listas; el despliegue exige cargar el base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lora-qwen3.5-2b-think-symbolic-image
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Registro de investigacion: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Manifiestos y hashes: https://huggingface.co/datasets/AbstractPowered/manifests
- Coleccion Think symbolic image: https://huggingface.co/collections/AbstractPowered/think-symbolic-image-6b0a6900a4b91c8cf5d4f3b4
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Lucia 4B v1.2: https://huggingface.co/AbstractPhil/qwen3.5-4b-think-symbolic-image
- Perfil del autor: https://huggingface.co/AbstractPowered
