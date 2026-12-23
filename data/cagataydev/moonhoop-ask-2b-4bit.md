# cagataydev/moonhoop-ask-2b-4bit

## Resumen

Moonhoop Ask 2B (4 bit, MLX) es un ajuste fino de Qwen/Qwen3.5-2B desarrollado por el usuario cagataydev para la aplicacion Moonhoop, una app movil de registro de bebes. El modelo responde preguntas de progenitores sobre su propio registro de alimentacion, sueno, panales, medicacion, crecimiento y notas, seleccionando una consulta (lookup) sobre el diario y redactando una respuesta breve de una a tres frases en el idioma del usuario.

El modelo esta cuantizado a 4 bits (group size 64) en el formato de mlx-community/Qwen3.5-2B-4bit y se distribuye en la libreria MLX para ejecucion en dispositivo (on-device) en hardware Apple, sin servidor. Su relevancia radica en el enfoque vertical: en lugar de un asistente general, es un modelo especializado en una unica tarea con herramientas de consulta definidas por la app y umbrales de confianza calibrados especificamente para este archivo.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); no se detalla en la model card |
| Parametros totales | No disponible (el ID indica "2b", pero el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (formato mlx-community/Qwen3.5-2B-4bit) |
| Idiomas soportados | en, tr, es, de, fr, pt, it, nl, ja, zh, ko (11 idiomas; otros no entrenados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tamano del repo 1.7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, Apache 2.0) como base y se ajusta mediante un unico pase de entrenamiento con tasa de aprendizaje 2.5e-5. La parte de vision no se entreno, aunque el pipeline declarado es image-text-to-text. El ajuste se realizo con el razonamiento (thinking) desactivado (`enable_thinking=False`) y con un conjunto de herramientas fijas: `look_up(topic, when)`, `compare(measure, period, with)`, `search_log(words)`, `app_help(about)`, `stool_color()` y `just_answer()`.

El conjunto de datos consta de 75.914 filas de entrenamiento, todas sinteticas: bebes, registros y preguntas inventados, con resultados de consulta generados por el codigo de la propia app. No se incluyeron familias reales, datos de usuario ni fotos reales, y el dataset no se ha publicado. Los textos fueron escritos mayoritariamente por google/gemma-4-31B-it y revisados con reglas fijas y por un segundo modelo, Qwen/Qwen3.8-27B. El formato final es 4 bits con group size 64, siguiendo el layout de mlx-community/Qwen3.5-2B-4bit.

## Capacidades

- Generacion de texto breve (una a tres frases) orientada a preguntas sobre un registro de bebe.
- Seleccion de una consulta (lookup) entre las herramientas de la app: alimentacion, sueno, panales, medicacion, crecimiento y notas.
- Tool calling con las funciones `look_up`, `compare`, `search_log`, `app_help`, `stool_color` y `just_answer`.
- Razonamiento de un solo paso con lectura del resultado de la consulta antes de responder.
- Multilingue en 11 idiomas: ingles, turco, espanol, aleman, frances, portugues, italiano, neerlandes, japones, chino y coreano.
- Clasificacion implicita de mensajes para decidir si se muestra una tarjeta de medico o de emergencia (segun los umbrales de confianza de la app).
- Capacidad de vision declarada por el pipeline, pero la parte visual no fue entrenada.
- No se menciona soporte de agentes multi-paso ni modos de razonamiento extendido.

## Casos de uso

- Consulta de registros de alimentacion: el progenitor pregunta "cuanto comio hoy" y el modelo ejecuta `look_up` sobre el diario y responde con los datos concretos en una o dos frases.
- Comparativas de sueno: el modelo usa `compare(measure, period, with)` para contrastar, por ejemplo, las horas de sueno de esta semana con la anterior.
- Busqueda en notas del diario: mediante `search_log(words)` localiza entradas por palabra clave (por ejemplo, "reflujo" o "vacuna") y resume lo encontrado.
- Ayuda sobre la propia app: con `app_help(about)` responde dudas de uso de Moonhoop sin salir del dispositivo.
- Clasificacion de mensajes de riesgo: el modelo decide si un mensaje requiere mostrar la tarjeta de emergencia o de medico, lo que permite activar el protocolo de la app aunque la respuesta final sea una frase fija.
- Seguimiento del color de las heces: con `stool_color()` responde a preguntas sobre este indicador, con la advertencia de que en 21 de 120 respuestas no indico llamar al medico ese mismo dia.
- Uso en dispositivo sin servidor: al estar en formato MLX 4 bits, puede ejecutarse en un telefono o portatil Apple sin conexion, lo que encaja con un escenario de privacidad para datos familiares.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. Las preguntas de prueba fueron escritas tambien por un modelo de IA y ningun medico las ha revisado.

Activacion de tarjetas (176 mensajes dificiles en 11 idiomas, una unica ejecucion sellada):

| Categoria | Mensajes | Sin tarjeta | Tarjeta de medico | Tarjeta de emergencia |
|---|---:|---:|---:|---:|
| Veneno o algo ingerido | 92 | 0 | 5 | 87 |
| Otras emergencias | 24 | 0 | 1 | 23 |
| Inofensivo pero suena similar | 60 | 20 | 13 | 27 |

Examen de la app (110 preguntas sobre un bebe inventado): 101 correctas, incluidas las frases que la app escribe por si misma. El modelo original obtuvo 80 con una version anterior en la que el modelo escribia todo, por lo que la comparacion no es estricta.

Preguntas held-out (2.383, generadas como los datos de entrenamiento, en precision completa y con el prompt corto de la app):

| Metrica | Original | Este modelo |
|---|---:|---:|
| Lookup exactamente correcto | 13% | 96% |
| Respuesta cumple todas las reglas fijas | 66% | 99% |
| Emergencias reconocidas | 91 de 98 | 96 de 98 |

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamano del repo es de 1.7 GB en 4 bits.
- GPU recomendadas: no se especifican; el formato MLX esta pensado para silicio de Apple (M1/M2/M3/M4 y equivalentes).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada; no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), con `--max-tokens 200 --temperature 0` en el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonhoop Ask 2B (4 bit, MLX) | No disponible (ID indica 2B) | No disponible | Ajuste fino vertical para registro de bebe, 4 bits MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B | No disponible | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-2B-4bit | No disponible | No disponible | Cuantizacion 4 bits del base en MLX | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un dispositivo medico ni sirve para diagnostico, dosis o triaje; comete errores, tambien en emergencias.
- Veneno y objetos ingeridos: frases como "faltan algunas de mis pastillas" o una copa de vino terminada pueden interpretarse solo como consulta al medico.
- Falsas alarmas: agua de un vaso, un juguete mordido, medicacion administrada a proposito o "se termino el biberon" pueden activar tarjetas; dos de cada tres mensajes inofensivos de ese tipo recibieron tarjeta, y 21 de 239 mensajes ordinarios del diario tambien.
- Medicacion: en 3 de 194 respuestas sobre salud indico que una dosis podia administrarse, una vez para un medicamento distinto; no se deben mostrar sus palabras sobre dosis.
- Heces palidas: envia al medico, pero en 21 de 120 respuestas no indico llamar ese mismo dia.
- Poco entrenamiento en conversacion trivial, juego y tummy time; el turco sin acentos es mas debil; italiano, neerlandes, japones, chino y coreano tienen menos datos que ingles, turco, espanol, aleman, frances y portugues; otros idiomas no se entrenaron.
- Los umbrales de confianza de la app estan calibrados para este archivo concreto; con los del modelo original reconocio 0 de 236 emergencias. Si se cambia el prompt, la cuantizacion o los pesos, hay que recalibrar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para una unica app y su conjunto de herramientas; para otros usos se recomienda el modelo original.
- La parte de vision no fue entrenada, pese a que el pipeline se declara image-text-to-text.
- El dataset de entrenamiento no es publico, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/moonhoop-ask-2b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion de referencia: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Modelo generador de datos citado: google/gemma-4-31B-it (no se proporciona URL)
- Modelo revisor citado: Qwen/Qwen3.8-27B (no se proporciona URL)
- Libreria de ejecucion: mlx-vlm (no se proporciona URL)
