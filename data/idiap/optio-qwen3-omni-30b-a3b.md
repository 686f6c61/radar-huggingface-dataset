# Idiap/Optio-Qwen3-Omni-30B-A3B

## Resumen

Optio-Qwen3-Omni-30B-A3B es un modelo de decision multimodal sobre audio desarrollado por Idiap, construido como un fine-tuning de Qwen/Qwen3-Omni-30B-A3B-Instruct. En lugar de generar texto, el modelo responde preguntas de decision sobre audio ("que opcion", "si o no", "que puntuacion de 1 a 5") devolviendo una probabilidad calibrada para cada opcion en un unico forward pass. Cada opcion se codifica mediante el hidden state de un token especial `[OPT]` que la sigue, y la decision se representa como otro hidden state; la probabilidad de una opcion es funcion de la cercania entre ambos.

El modelo emplea una arquitectura MoE derivada de Qwen3-Omni, con aproximadamente 30B de parametros totales y unos 3B activos por token, y mantiene intacta la cabeza de lenguaje del modelo base, por lo que puede alternar dinamicamente entre modo decision y generacion de texto (transcripciones, captions, respuestas abiertas). Su relevancia radica en que unifica en un solo checkpoint tareas de clasificacion de audio con numero variable de opciones, preguntas binarias y escalas de puntuacion, con pesos, codigo y recetas de entrenamiento publicados bajo Apache-2.0.

El modelo esta orientado a investigacion y despliegue en produccion de pipelines de decision sobre audio, y se integra con el pipeline `decision` de Hugging Face transformers (con `trust_remote_code=True`) y con la libreria `optio` de Idiap, ademas de exponerse via HTTP a traves de la System One API de TypeSafe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen3-Omni (transformer multimodal de audio y texto) |
| Parametros totales | ~30B |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0.1 GB; el modelo base Qwen3-Omni-30B-A3B-Instruct se descarga aparte) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal de Qwen con arquitectura Mixture-of-Experts de aproximadamente 30B de parametros totales y 3B activos. Sobre esa base, Idiap introduce el mecanismo Optio: cada opcion candidata se tokeniza seguida de un token `[OPT]`, y el modelo aprende a alinear el hidden state de la decision con el hidden state del `[OPT]` de la opcion correcta. La probabilidad de cada opcion se obtiene por similitud entre representaciones, sin generar texto ni requerir una cabeza de clasificacion dedicada por tarea.

Esta formulacion permite tres tipos de decision con un mismo mecanismo: `choice` (elegir entre N opciones arbitrarias en texto libre), `noul` (si/no, comparando la decision con los hidden states de "yes" y "no") y `score` (puntuacion ordinal, comparando con cada nivel de la escala). El modelo conserva la cabeza de lenguaje del base sin modificar, por lo que puede seguir generando texto cuando se le solicita. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de audio ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decision sobre audio en tres modalidades: eleccion entre opciones arbitrarias (`choice`), preguntas binarias si/no (`noul`) y puntuacion ordinal (`score`).
- Numero de opciones variable y definidas en texto libre por el usuario, incluyendo opciones no vistas en entrenamiento.
- Probabilidades calibradas por opcion en un unico forward pass, sin generacion de texto.
- Generacion de texto conservada del modelo base (transcripciones, captions, respuestas abiertas) con cambio dinamico de modo.
- Procesamiento de audio en multiples formatos de entrada: ruta a fichero, array con sampling rate propio (remuestreado a 16 kHz), multiples clips en una misma pregunta (por ejemplo, comparacion de hablantes) y assets en base64.
- Soporte de preguntas multiples sobre un mismo audio en una sola llamada al pipeline.
- Integracion con el pipeline `decision` de transformers y con la System One API sobre HTTP.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Clasificacion de escenas acusticas: preguntar "donde se grabo esto" con opciones como cafeteria, parque, calle o autobus, obteniendo la opcion mas probable y su distribucion de probabilidad en una sola pasada.
- Deteccion de voz en grabaciones: pregunta binaria si/no sobre presencia de habla, util como filtro previo en pipelines de ASR o de anonimizacion.
- Evaluacion automatica de calidad de audio: escala ordinal de 1 a 5 (bad a excellent) para priorizar revision humana o descartar grabaciones en un pipeline de datos.
- Verificacion de hablante: comparar dos clips en una misma pregunta ("son del mismo hablante") para tareas de enrolamiento y test en sistemas de biometria de voz.
- Moderacion y triaje de contenido audio: preguntas si/no o de eleccion sobre categorias definidas por el equipo para enrutar audios hacia revision humana o procesamiento automatico.
- Enrutamiento de llamadas y atencion al cliente: clasificar el tipo de llamada (soporte, ventas, reclamacion) con opciones arbitrarias definidas por negocio, sin reentrenar el modelo.
- Anotacion asistida en investigacion: generar probabilidades calibradas para preguntas de decision sobre corpus de audio, aprovechando el modo de generacion de texto del mismo checkpoint para producir transcripciones o captions complementarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 65 GB en bf16 segun la model card.
- GPU recomendadas: una GPU de 80 GB (por ejemplo A100 80GB o H100) para cargar el modelo completo en bf16.
- Configuracion multi-GPU: dos GPUs mas pequenas con `OPTIO_DEVICE_MAP=balanced`.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en bf16; no se documentan opciones de cuantizacion en la informacion disponible.
- Opciones de despliegue: pipeline `decision` de transformers con `trust_remote_code=True`, libreria `optio` (instalable desde `git+https://github.com/idiap/optio-audio-jev`) y servidor HTTP con la System One API de TypeSafe (`POST /v1/systemone`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optio-Qwen3-Omni-30B-A3B | ~30B totales / ~3B activos | no disponible | Modelo de decision sobre audio + generacion de texto | Apache-2.0 | Hugging Face (Idiap) |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | ~30B totales / ~3B activos | no disponible | Modelo multimodal generativo (audio y texto) | no disponible en la informacion proporcionada | Hugging Face (Qwen) |
| Modelos de decision con salidas fijas | no disponible | no disponible | Clasificadores de audio con conjunto fijo de clases | no disponible | no disponible |

La diferencia principal frente al modelo base es que Optio no genera texto para responder, sino que devuelve probabilidades calibradas por opcion en un solo forward pass, manteniendo la generacion de texto como modo secundario. Frente a clasificadores de audio con salidas fijas, Optio admite opciones arbitrarias en texto libre y un numero variable de ellas sin reentrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3-Omni hereda los sesgos del modelo base.
- Riesgo de alucinacion: el modo decision devuelve probabilidades, no texto, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento; el modo de generacion de texto conserva el riesgo de alucinacion del modelo base.
- Limitaciones de idioma: el modelo esta declarado solo para ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-Omni-30B-A3B-Instruct, cuya licencia no se detalla en la informacion proporcionada.
- Requiere `trust_remote_code=True` y el paquete `optio` para cargarse con transformers; no existe clase de modelo nativa en transformers para Optio.
- El pipeline `decision` de transformers no acepta audio de forma nativa, por lo que cada repositorio declara su propio pipeline.
- La primera carga descarga el modelo base Qwen3-Omni-30B-A3B-Instruct, con el coste de almacenamiento y ancho de banda correspondiente.
- El repo del modelo ocupa solo 0.1 GB, lo que indica que los pesos efectivos dependen del modelo base descargado aparte.
- No hay datos publicados de benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Idiap/Optio-Qwen3-Omni-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Repositorio de codigo y recetas: https://github.com/idiap/optio-audio-jev
- Documentacion de uso de Optio: https://github.com/idiap/optio-audio-jev/blob/main/docs/usage.md#asking-questions
- Blog sobre el pipeline decision de Hugging Face: https://huggingface.co/blog/decision
- System One API de TypeSafe: https://docs.typesafe.ai/api/system-one
- Paper referenciado en los tags: arxiv:2612.04027
