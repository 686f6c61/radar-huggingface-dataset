# hypervolve-ai/Linden-4B

## Resumen

Linden-4B es un modelo multimodal de 4.547 millones de parametros desarrollado por hypervolve-ai como checkpoint intermedio del proceso de busqueda autonoma M-RSI Researcher. Su tarea principal no es la generacion de texto libre, sino la toma de decisiones sobre texto e imagenes: responder varias preguntas sobre un mismo contenido en un unico forward pass, elegir entre opciones, asignar puntuaciones y devolver bounding boxes.

El modelo combina tres ramas entrenadas con pesos del 45 %, 30 % y 25 %, emplea LoRA de rango 64 y destilacion visual, y aplica una calibracion de temperatura de 0,758247 ajustada sobre 2.404 elecciones de entrenamiento. Su relevancia actual radica en que se publica con resultados oficiales en el Decision Index 0.4.1 (56,27 en texto y 68,87 en vision), una evaluacion orientada a decisiones y localizacion, no a generacion generica.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone multimodal compartido entre cabezas de decision (decision heads) y de localizacion (grounding heads); detalles internos no disponibles |
| Parametros totales | 4.547.291.949 |
| Parametros activos | no disponible |
| Longitud de contexto | 64.000 tokens (segun la model card, "full 64K-context run") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,1 GB) |
| Biblioteca | transformers con codigo personalizado (custom_code) |
| Pipeline en el Hub | feature-extraction |

## Arquitectura y entrenamiento

Linden-4B se construye sobre un backbone compartido al que se conectan cabezas de decision y de localizacion. La model card indica que el modelo responde multiples preguntas sobre el mismo texto o imagen en una sola pasada, eligiendo entre opciones, asignando valoraciones y devolviendo bounding boxes. El checkpoint liberado, denominado internamente Antigravity, es el resultado de fusionar tres ramas entrenadas con pesos de 45 %, 30 % y 25 %, usando componentes denominados Valen, SingVL y Piccolo, LoRA de rango 64 y destilacion visual desde SingVL. No se especifican el numero total de tokens de entrenamiento ni la composicion del dataset.

La calibracion se realizo ajustando una temperatura de 0,758247 sobre 2.404 elecciones de entrenamiento, plegada en la capa final de decision; el motor de inferencia opera con temperatura 1,0. Los autores usaron resultados de desarrollo sobre 70.173 peticiones de texto y 6.103 peticiones de vision del Decision Index para guiar la seleccion de modelo y la receta, y verificaron cinco ficheros de receta de entrenamiento y calibracion contra el conjunto Public completo sin encontrar coincidencias exactas. Esa comprobacion no cubre pretraining de donantes, parafrasis ni imagenes recodificadas. El proceso de seleccion lo llevo a cabo un bucle de investigacion autonomo (M-RSI Research Loop) que eligio checkpoints padre, balanceo de datos textuales y visuales y estrategias de entrenamiento y fusion.

## Capacidades

- Toma de decisiones sobre texto: eleccion entre opciones y asignacion de valoraciones.
- Toma de decisiones sobre imagenes y video: seleccion de opciones, puntuaciones y localizacion mediante bounding boxes.
- Respuesta a multiples preguntas sobre el mismo contenido en un unico forward pass.
- Extraccion de caracteristicas (pipeline declarado: feature-extraction).
- Capacidades multimodales (texto e imagen) con cabezas de grounding.
- No hay informacion sobre tool calling, function calling, agentes, modo de razonamiento o capacidades multilingues.
- No hay informacion sobre generacion de texto libre, codigo o matematicas.

## Casos de uso

- Seleccion automatica de clips de video: el modelo recibe un brief y elige planos, fijando puntos de corte y colocandolos en una linea de tiempo editable, tal como muestra la demo Video Cut del modelo hermano Samara-4B.
- Control de decisiones en entornos interactivos: la demo Boomerang Arena muestra seguimiento de oponentes en duelos y batallas grupales y la eleccion de atacar, esquivar o recuperar el boomerang, aprovechando las cabezas de decision por frame.
- Automatizacion de tareas de oficina: la demo Office Agent rellena una hoja de calculo a partir de un registro de recepcion, empareja encabezados de columna con cifras de un estado financiero y suma gastos de tres recibos.
- Revision documental con localizacion: al devolver bounding boxes, el modelo permite senalar en la imagen o documento el elemento sobre el que emite la decision, util en tareas de verificacion (Filing Check en el Playground).
- Evaluacion visual por lotes: con 64.000 tokens de contexto, se pueden plantear multiples preguntas sobre un mismo conjunto de imagenes en una sola pasada, reduciendo el coste frente a pipelines de pregunta-respuesta secuencial.
- Clasificacion y priorizacion con puntuacion: las valoraciones numericas permiten ordenar candidatos (por ejemplo, imagenes o fragmentos de texto) en lugar de limitarse a una etiqueta binaria.
- Extraccion de caracteristicas para modelos posteriores: el pipeline feature-extraction permite usar representaciones del backbone como entrada de clasificadores o sistemas de recuperacion propios.

## Benchmarks y rendimiento

Decision Index 0.4.1 (fecha de la entrada: 2026-12-31):

| Panel | Full | Public | Componentes privados |
|---|---:|---:|---|
| Texto | 56,27 | 70,07 | Same Skills 60,02 · New Domains 39,30 |
| Vision | 68,87 | 76,60 | Private 61,14 |

Notas de la model card: Text Full combina Same Skills (60 %) y New Domains (40 %) ecuados; Vision Full da el mismo peso a Public y Private. La ejecucion original v0.3 Public obtuvo 70,07 en texto y 76,54 en vision y completo las 140.178 peticiones de texto y 12.210 de vision. La tabla emplea los valores Public publicados en el leaderboard 0.4.1.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de generacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de tamano, 4.547 millones de parametros implican unos 9,1 GB en precision de 16 bits solo para pesos, sin contar el overhead de contexto de hasta 64.000 tokens.
- GPU recomendadas: no disponibles. Por tamano de pesos, el modelo encaja en GPU de 24 GB o superiores (por ejemplo, RTX 4090, A100 o H100) en precision de 16 bits, extremo que debe verificarse con las pruebas de los autores.
- Encaje en GPU de consumo: previsible en GPUs de consumo de 24 GB o mas en 16 bits; en GPUs de 8-16 GB requeriria cuantizacion, para la que no hay formatos publicados.
- Opciones de despliegue: transformers con codigo personalizado (custom_code) es la unica opcion documentada. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Linden-4B | 4.547 M | 64.000 | Decision multimodal y localizacion | no disponible | Hugging Face (56 descargas) |
| Samara-4B | no disponible | no disponible | Decision multimodal (modelo hermano, usado en las demos) | no disponible | Hugging Face |

No se dispone de dos modelos comparables adicionales en la informacion proporcionada. La model card vincula a Linden-4B con el ecosistema Samara-4B y el Decision Index, pero no compara con modelos de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; el modelo no esta orientado a generacion de texto libre, por lo que las salidas se limitan a opciones, valoraciones y bounding boxes.
- Contexto e idioma: contexto maximo documentado de 64.000 tokens; los idiomas soportados no estan disponibles.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion; debe consultarse con el autor antes de produccion.
- Es un checkpoint intermedio ("intermediate checkpoint") de una busqueda autonoma; su nombre comercial (Linden-4B) corresponde al checkpoint calibrado Antigravity, no a un modelo final.
- La calibracion esta plegada en la capa de decision con temperatura 0,758247; la model card indica que el motor de inferencia debe operar a temperatura 1,0.
- La comprobacion de solapamiento con el conjunto Public se limita a coincidencias exactas en cinco ficheros de receta: no cubre pretraining de donantes, parafrasis ni imagenes recodificadas, por lo que no se descarta contaminacion en esos ambitos.
- Requiere codigo personalizado (custom_code) en transformers; es esperable una menor compatibilidad con herramientas de inferencia estandar.
- Adopcion limitada: 56 descargas y 0 likes en el Hub en la fecha de consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypervolve-ai/Linden-4B
- Web de Hypervolve: https://hypervolve.ai/
- Blog tecnico M-RSI: https://hypervolve.ai/research/m-rsi
- Trayectoria de investigacion Samara-4B: https://hypervolve.ai/research/m-rsi#samara
- Playground interactivo: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Entrada oficial en el Decision Index: https://multimodalart-jev-decision-index.static.hf.space/index.html?model=linden-4b
- Resultados de texto (Decision Index): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/v03.json
- Resultados de vision (Decision Index): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/vision.json
- Ejecucion publica v0.3 (PR): https://github.com/apolinario/decision-index/pull/615
- Replay de la busqueda: https://hypervolve.ai/publication/downstream-evolve/decision-model/release-replay.html?v=autoplay-2&legend=compact
- Demo Boomerang Arena: https://hypervolve.ai/arena/boomerang/
- Demo Video Cut: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/demos/cut/index.html?lang=en
- Demo Office Agent: https://hypervolve-ai-samara-4b-playground.static.hf.space/playgrounds/decision-model/workspace/index.html?office=receiv
