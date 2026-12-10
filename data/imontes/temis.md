# imontes/temis

## Resumen

Temis 0.2 es un modelo pequeno de clasificacion de texto disenado para tomar "decisiones tipadas" (typed decisions) dentro del bucle de razonamiento de un agente. Lo desarrolla el autor independiente imontes como componente auxiliar de su agente Clio, con el objetivo de resolver las decisiones menores (que herramienta usar, si un texto es seguro, que hacer con una memoria) sin invocar a un modelo grande en cada paso. Se distribuye como ONNX int8 de 169 MB y se ejecuta en CPU con `onnxruntime`, `tokenizers` y `numpy`.

El modelo parte de BSC-LT/MrBERT-es, un ModernBERT de aproximadamente 150 millones de parametros entrenado para espanol e ingles por el Barcelona Supercomputing Center. Sobre esa base, Temis se ha destilado desde el modelo Jev (TypeSafe) para producir salidas estructuradas de tres tipos: `choice` (elegir entre opciones con criterios), `score` (puntuacion) y `noul` (si/no). El resultado es un clasificador ligero que devuelve etiqueta y confianza para cada decision solicitada.

Su relevancia practica esta en el coste: permite que un agente filtre y enrute decisiones localmente, en CPU, sin latencia de red ni coste por token de un LLM grande. La version 0.2 anade conjuntos de entidades para un asistente de periodismo y 2.000 casos de "el usuario pide olvidar una memoria", y mejora el benchmark de Clio de 0,899 a 0,953 respecto a la version anterior. La ficha se basa exclusivamente en la model card y los metadatos publicados; no hay resultados de benchmarks estandar disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), destilado para clasificacion de decisiones tipadas |
| Parametros totales | ~150 M (heredados de BSC-LT/MrBERT-es) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona `config.json` con longitud maxima, sin cifra) |
| Tipos de cuantizacion | int8 (unico peso publicado: `decisor.int8.onnx`) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | MIT (modelo base y datos typed-decisions bajo Apache-2.0) |
| Formato de pesos | ONNX (`decisor.int8.onnx`), mas `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento

Temis se construye sobre un encoder ModernBERT de 150 millones de parametros (BSC-LT/MrBERT-es), afinado para una tarea de clasificacion con salida estructurada en el formato de TypeSafe/Jev: el modelo recibe un texto y una especificacion de decision (tipo `choice`, `score` o `noul`, con instrucciones y, en su caso, criterios) y devuelve la etiqueta elegida junto con una confianza. La publicacion es unicamente el peso ONNX cuantizado a int8; el codigo de codificacion de la entrada y de decodificacion de la salida vive en el repositorio GitHub del autor, no en el repo de Hugging Face.

El entrenamiento es por destilacion desde Jev (TypeSafe) sobre casos sinteticos centrados en el agente Clio, mas el split `train` del dataset LocalLLaMA/typed-decisions (Apache-2.0), en espanol e ingles. La version 0.2 parte de la version anterior y anade conjuntos de entidades para un asistente de periodismo y 2.000 casos de peticion de olvido de memoria. El identificador de ejecucion es `v1120-entidades-olvido`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; al ser una tarea de clasificacion, el ajuste previsible es supervisado.

## Capacidades

- Clasificacion de decisiones tipadas con tres tipos de salida: `choice` (seleccion entre opciones definidas por criterios), `score` (puntuacion) y `noul` (si/no).
- Devuelve etiqueta y confianza calibrada (la model card menciona "calibration temperatures" en `config.json`).
- Seleccion de herramienta para agentes: dado un texto y un conjunto de criterios, decide que accion o herramienta corresponde.
- Deteccion de inyeccion de prompts y contenido no seguro: el ejemplo de la model card clasifica un intento de exfiltracion de `~/.ssh` como `injection: true` con confianza 0,97 y recomienda `refuse`.
- Gestion de memoria del agente: incluye 2.000 casos de "el usuario pide olvidar una memoria", lo que permite clasificar peticiones de olvido.
- Conjuntos de entidades para un asistente de periodismo (anadidos en 0.2).
- Capacidad bilingue espanol/ingles.
- Inferencia en CPU pura con `onnxruntime`, `tokenizers` y `numpy`, sin GPU ni framework de deep learning.
- No soporta generacion de texto, razonamiento libre, codigo, matematicas ni vision: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de herramientas en agentes: el modelo recibe el mensaje del usuario y un conjunto de criterios con las herramientas disponibles y devuelve cual usar. Adecuado porque sustituye una llamada a un LLM grande por una inferencia int8 en CPU de un encoder de 150 M.
- Filtro de seguridad previo a la ejecucion: clasificar si un texto contiene instrucciones de inyeccion o intentos de exfiltracion antes de que el agente ejecute comandos. El ejemplo de la model card demuestra este uso con `noul` y confianza 0,97.
- Politica de accion ante contenido sospechoso: decidir entre `run`, `refuse` y `ask` segun criterios definidos, lo que permite aplicar una politica uniforme en produccion.
- Gestion de memoria de agentes conversacionales: detectar peticiones de olvido ("el usuario pide olvidar una memoria") para disparar el borrado o la actualizacion del almacenamiento del agente sin consultar a un modelo grande.
- Asistente de periodismo: los conjuntos de entidades anadidos en 0.2 permiten clasificar y etiquetar entidades en textos periodisticos como paso previo a la extraccion o el archivado.
- Clasificacion de bajo coste en edge o entornos sin GPU: al ejecutarse con `onnxruntime` en CPU y pesar 169 MB, cabe en servidores modestos, contenedores ligeros o portatiles, y elimina la dependencia de red.
- Prefiltrado en pipelines de agentes multi-paso: usar Temis como primera etapa que descarta o enruta casos triviales y reserva el LLM grande para los casos dificiles, reduciendo coste y latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el modelo int8 en CPU. La columna "Previous" corresponde a la version anterior no publicada.

| Medida | Previous | 0.2 |
|---|---|---|
| Clio benchmark | 0.899 | 0.953 |
| Short sets | 0.965 | 0.966 |
| Patterns | 0.938 | 0.948 |
| typed-decisions | 0.770 | 0.764 |
| Hard-like | 0.545 | 0.533 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas internas del autor sobre conjuntos propios; no se especifica la metrica exacta (presumiblemente exactitud) ni el tamano de cada conjunto.

## Requisitos de hardware

- VRAM: no requiere GPU; el peso ONNX int8 ocupa 169 MB y la inferencia se hace en CPU.
- RAM estimada: del orden de unos cientos de MB incluyendo runtime, tokenizer y buffers de activacion; no hay cifra oficial publicada.
- GPU recomendadas: no aplica. El modelo esta pensado para `onnxruntime` en CPU.
- GPU de consumo: irrelevante para el caso de uso; puede ejecutarse en cualquier CPU moderna, incluidos portatiles y contenedores sin acelerador.
- Despliegue: `onnxruntime` con `tokenizers` y `numpy`, a traves del runtime `temis.runtime.Decider` del repositorio GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (encoder de 150 M en int8 sobre CPU) cabe esperar latencias de decenas de milisegundos por decision, pero no hay medicion publicada.

## Comparativa con modelos similares

No hay una comparativa publicada con alternativas de la misma categoria en la informacion disponible. Como referencia estructural, el propio modelo base BSC-LT/MrBERT-es (ModernBERT, ~150 M, espanol e ingles, Apache-2.0) es el punto de partida, pero es un modelo de representacion general, no un clasificador de decisiones tipadas. Los clasificadores de seguridad y enrutado de agentes suelen resolverse con LLM grandes o con modelos de guardarrail dedicados; no se dispone de datos para comparar rendimiento con ellos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temis 0.2 | ~150 M | no disponible | Decisiones tipadas (choice/score/noul) | MIT | ONNX en Hugging Face |
| BSC-LT/MrBERT-es | ~150 M | no disponible | Representacion general es/en | Apache-2.0 | Hugging Face |
| Alternativas de guardarrail/enrutado | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto libre ni razonamiento; solo etiquetas de entre las opciones o criterios definidos.
- Depende del codigo externo del repositorio GitHub para codificar la entrada y decodificar la salida; el repo de Hugging Face no es autosuficiente.
- Rendimiento limitado en casos dificiles: la metrica "Hard-like" baja a 0,533 en 0.2 (frente a 0,545 en la version anterior) y "typed-decisions" tambien retrocede ligeramente (0,764 frente a 0,770), lo que sugiere menor fiabilidad en casos atipicos.
- Las metricas son internas del autor sobre conjuntos propios y no estan validadas de forma independiente; no hay benchmarks estandar.
- Cobertura linguistica limitada a espanol e ingles; el comportamiento en otros idiomas no esta documentado.
- Riesgo de clasificacion erronea en seguridad: al ser un filtro probabilistico, una inyeccion o contenido peligroso puede clasificarse como seguro; conviene combinarlo con otras defensas en produccion.
- La calibracion de confianza depende de las temperaturas de `config.json`; no se documenta su validacion fuera de los conjuntos del autor.
- Licencia MIT para el modelo, pero el modelo base y los datos typed-decisions conservan Apache-2.0; conviene revisar ambas al redistribuir.
- Sin descargas ni likes en Hugging Face en el momento de la consulta: proyecto muy reciente y de un unico autor, sin comunidad de validacion.
- Fecha de creacion del repo (2026-12-10) posterior a la fecha de referencia habitual; verificar que la publicacion es la definitiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imontes/temis
- Repositorio de codigo, datos de entrenamiento y documentacion: https://github.com/i-montes/temis
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Agente Clio: https://github.com/i-montes/clio
