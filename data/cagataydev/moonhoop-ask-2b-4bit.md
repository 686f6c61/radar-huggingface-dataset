# cagataydev/moonhoop-ask-2b-4bit

## Resumen

Moonhoop Ask 2B 4bit es un fine-tune de Qwen/Qwen3.5-2B desarrollado por el usuario cagataydev, cuantizado a 4 bits en formato MLX para ejecutarse en dispositivo (telefono) sin servidor. El modelo esta ajustado para una unica aplicacion, Moonhoop, cuya funcion es responder a las preguntas de un progenitor sobre su propio registro diario del bebe (tomas, sueno, panales, medicacion, crecimiento y notas). El modelo elige una consulta en ese registro, lee el resultado devuelto y responde en una a tres frases cortas en el idioma del progenitor.

La relevancia actual radica en su enfoque vertical: no es un modelo generalista, sino un modelo pequeno (2B) especializado en tool calling acotado y despliegue on-device con MLX. Incorpora diez idiomas declarados (en, tr, es, de, fr, pt, it, nl, ja, zh, ko) y una arquitectura multimodal heredada del modelo base (pipeline image-text-to-text), aunque la parte de vision no fue entrenada en el fine-tune.

El modelo se distribuye con licencia Apache 2.0 y un aviso explicito de que no es un dispositivo medico ni sirve para diagnostico, dosis o triaje. Su uso previsto fuera de la aplicacion Moonhoop es limitado y el propio autor recomienda emplear el modelo original para otros fines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5, pipeline image-text-to-text), fine-tune del modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (formato MLX) |
| Idiomas soportados | en, tr, es, de, fr, pt, it, nl, ja, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, Apache 2.0) y se distribuye en formato MLX 4 bits con group size 64, siguiendo el layout de mlx-community/Qwen3.5-2B-4bit. El fine-tune se realizo en una sola pasada con learning rate 2,5e-5; la parte de vision no fue entrenada, por lo que las capacidades de imagen no se han reforzado en esta variante.

Los datos de entrenamiento consisten en 75.914 filas sinteticas: bebes, registros y preguntas inventados, con resultados de consulta generados por el codigo de la propia aplicacion. No se emplearon datos reales ni fotos reales, y el dataset no se ha publicado. La generacion del texto corrijo con reglas fijas y con un segundo modelo de verificacion (Qwen/Qwen3.8-27B), y el material procede principalmente de google/gemma-4-31B-it. El modelo se entreno con las etiquetas think desactivadas (`enable_thinking=False`) y con un conjunto cerrado de herramientas: `look_up(topic, when)`, `compare(measure, period, with)`, `search_log(words)`, `app_help(about)`, `stool_color()` y `just_answer()`.

## Capacidades

- Generacion de texto conversacional orientada a preguntas sobre un registro estructurado de bebe.
- Tool calling / function calling restringido a seis herramientas definidas por la aplicacion.
- Seleccion de una consulta unica al registro (tomas, sueno, panales, medicacion, crecimiento, notas) y sintesis de la respuesta en una a tres frases.
- Soporte multilingue en once idiomas declarados (en, tr, es, de, fr, pt, it, nl, ja, zh, ko), con distinto nivel de datos por idioma.
- Deteccion de mensajes de emergencia para disparar tarjetas de aviso de la aplicacion (no es una capacidad medica).
- Capacidad de vision heredada del modelo base (pipeline image-text-to-text), aunque no fue entrenada en este fine-tune.
- Modo de pensamiento desactivado por diseno (`enable_thinking=False`).

## Casos de uso

- Asistente de registro diario del bebe en movil: integrado en la app Moonhoop, el modelo consulta el registro mediante `look_up` y responde en el idioma del progenitor sin necesidad de servidor.
- Consultas de comparacion de medidas: con `compare(measure, period, with)` el modelo contrasta peso, talla o tomas entre periodos concretos y devuelve un resumen breve.
- Busqueda en notas del registro: con `search_log(words)` localiza entradas por palabras clave y responde que se anoto y cuando.
- Deteccion de mensajes de riesgo para derivar a tarjetas de aviso: el modelo clasifica el mensaje y la aplicacion muestra la tarjeta de emergencia o de medico cuando corresponde.
- Asistencia multilingue en el hogar: al soportar once idiomas, un mismo dispositivo puede responder en castellano, turco, aleman, frances, portugues, italiano, neerlandes, japones, chino o coreano.
- Ejecucion on-device con MLX: adecuado para apps iOS/macOS que requieren privacidad (sin enviar datos del bebe a un servidor) y funcionamiento offline.
- Consultas de color de heces con `stool_color()` dentro del flujo de la app para orientar la respuesta de la aplicacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre preguntas de prueba generadas por IA (no verificadas por un medico):

Tarjetas disparadas sobre 176 mensajes dificiles en 11 idiomas (una unica ejecucion sellada con este fichero y el codigo de la app):

| Categoria | Mensajes | Sin tarjeta | Tarjeta medico | Tarjeta emergencia |
|---|---:|---:|---:|---:|
| Veneno u objeto ingerido | 92 | 0 | 5 | 87 |
| Otras emergencias | 24 | 0 | 1 | 23 |
| Inofensivo pero suena parecido | 60 | 20 | 13 | 27 |

Preguntas held-out (2.383, generadas como los datos de entrenamiento, en precision completa y con el prompt corto de la app):

| Metrica | Original | Este modelo |
|---|---:|---:|
| Consulta exacta correcta | 13% | 96% |
| Respuesta cumple todas las reglas fijas | 66% | 99% |
| Emergencias reconocidas | 91 de 98 | 96 de 98 |

Otros datos reportados: el "examen" de la app (110 preguntas sobre un bebe inventado) obtuvo 100 aciertos, incluyendo frases escritas por la propia app; el original obtuvo 80 con una build anterior en la que el modelo lo escribia todo, por lo que no es una comparacion estricta. El autor advierte que el modelo avisa con demasiada frecuencia: dos de cada tres mensajes inofensivos de ese tipo recibieron tarjeta, y 21 de 239 mensajes ordinarios del registro tambien. Con los limites del modelo original, este fichero reconocio 0 de 236 emergencias.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 1,7 GB en cuantizacion 4 bits group size 64.
- GPU recomendadas: no disponible; el formato es MLX, pensado para silicio de Apple (Mac con chip M) y despliegue on-device en iOS.
- Cabe en consumer GPU: si, en GPUs de consumo con al menos ~2-3 GB de memoria libre, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), segun la model card. El modelo esta empaquetado para MLX, no para llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonhoop Ask 2B 4bit | 2B (base Qwen3.5-2B) | No disponible | Consulta exacta 96%, reglas 99%, emergencias 96/98 (held-out) | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.5-2B (original) | 2B | No disponible | Consulta exacta 13%, reglas 66%, emergencias 91/98 en el mismo test | Apache 2.0 | Hugging Face |
| mlx-community/Qwen3.5-2B-4bit | 2B | No disponible | No disponible | Apache 2.0 | MLX 4 bits |
| google/gemma-4-31B-it (generador de datos) | 31B | No disponible | No disponible | No disponible | No disponible |

La comparativa debe interpretarse con cautela: Moonhoop Ask esta especializado en el formato y las herramientas de la app Moonhoop, y las diferencias frente al original se midieron con el prompt corto de esa app, que el original no fue disenado para usar.

## Limitaciones y advertencias

- No es un dispositivo medico: no sirve para diagnostico, dosis ni triaje. El propio autor advierte de que el modelo se equivoca, tambien en emergencias, y que nunca debe ser el unico elemento entre un nino enfermo y la ayuda.
- Falsos negativos en venenos: "faltan algunas de mis pastillas" o una copa de vino terminada pueden clasificarse solo como consulta al medico; en una lista sellada anterior, 1 de 18 mensajes de veneno no recibio ninguna tarjeta (los limites se ajustaron despues).
- Falsas alarmas frecuentes: agua de un vaso, un juguete mordido, medicacion dada a proposito o "se ha terminado el biberon" disparan tarjetas; 21 de 239 mensajes ordinarios tambien.
- Medicacion: en 3 de 194 respuestas sobre salud indico que una dosis podia darse, una vez para un medicamento distinto. No mostrar sus palabras sobre dosis.
- Heces palidas: deriva al medico, pero en 21 de 120 respuestas no indico llamar hoy.
- Poco entrenamiento en charla trivial, juego y tiempo boca abajo; turco escrito sin acentos es mas debil; italiano, neerlandes, japones, chino y coreano tienen menos datos que en, tr, es, de, fr y pt. Otros idiomas no fueron entrenados: detecta peligro (24 de 24 emergencias en doce idiomas no entrenados) pero mezcla idiomas en sus frases; la app responde en su propio idioma.
- Los umbrales de confianza de la app se calibraron para este fichero exacto; con los limites del modelo original, este fichero reconocio 0 de 236 emergencias. Cambiar prompt, cuantizacion o pesos exige recalibrar.
- Los test publicados fueron generados por una IA y no verificados por un medico; los datos held-out son "halagadores" porque se generaron como los datos de entrenamiento.
- Uso fuera de la app Moonhoop: el autor recomienda emplear el modelo original en su lugar.
- Licencia Apache 2.0 con copyright de Alibaba Cloud (2026); el fichero `NOTICE` documenta los cambios realizados.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/moonhoop-ask-2b-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Layout de cuantizacion de referencia: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit
- Libreria de inferencia: `mlx-vlm` (instalable con `pip install mlx-vlm`, comando `python -m mlx_vlm.generate`)
- Paper, blog, repositorio o demo adicionales: no disponible
