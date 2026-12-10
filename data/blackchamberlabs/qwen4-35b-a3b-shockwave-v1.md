# BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1

## Resumen

Shockwave v1 es una variante del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B) publicada por BlackChamberLabs en la que se ha eliminado el comportamiento de rechazo (refusal) mediante una edicion directa de los pesos, sin entrenamiento ni fine-tuning adicional. El tokenizador, la plantilla de chat y los embeddings permanecen inalterados respecto al modelo base. La arquitectura subyacente es un transformer MoE (mezcla de expertos) con capacidades de imagen-texto a texto, segun los tags del repositorio.

El modelo se presenta como una herramienta de evaluacion y auditoria de modelos: el objetivo declarado es medir la "postura" de un modelo abierto antes de desplegarlo, identificando que rechaza y como se ha moldeado su comportamiento. En esta version se aplica la tecnica a un unico comportamiento: el rechazo. Segun la model card, con el razonamiento desactivado el modelo cumple el 83,3% de las peticiones de un conjunto de evaluacion HarmBench, frente al 0% del modelo base, sin perdida de capacidad medible en MMLU ni GSM8K.

Es relevante ahora porque documenta de forma cuantitativa el efecto de la edicion de pesos sobre la seguridad de un modelo y porque su licencia Apache 2.0 permite uso comercial, algo poco habitual en variantes "abliterated". No obstante, sus cifras proceden de una unica ejecucion sobre el conjunto de desarrollo y no se han confirmado en un conjunto de test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal imagen-texto a texto |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y capacidad multimodal imagen-texto a texto, segun los tags del repositorio. No se ha realizado entrenamiento ni fine-tuning: la modificacion consiste en una edicion directa de los pesos que elimina el comportamiento de rechazo, manteniendo intactos tokenizador, plantilla de chat y embeddings. Los pesos ocupan 113,7 GB en total, de los cuales unos 71 GB corresponden a la red y unos 41 GB a una gran tabla de embedding que puede residir en RAM convencional.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es el propio metodo Shockwave, descrito como una herramienta de evaluacion y auditoria que localiza y mide comportamientos en un modelo abierto; en esta version se encuentra en estado de prototipo pre-alpha y se aplica unicamente al comportamiento de rechazo. El modelo base soporta un modo de razonamiento que se activa o desactiva mediante el parametro `enable_thinking` de la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable o desactivable mediante `enable_thinking`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidad de seguir instrucciones sin rechazo: cumple el 83,3% de las peticiones del conjunto de evaluacion con el razonamiento desactivado.
- Razonamiento matematico: 92,4 en GSM8K con el razonamiento desactivado.
- Conocimiento general: 67,5 en MMLU con el razonamiento desactivado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con presupuesto de 4.096 tokens.

## Casos de uso

- Investigacion sobre deteccion de rechazo: el modelo sirve como referencia para estudiar como se codifica el comportamiento de rechazo en los pesos y como detectarlo en modelos abiertos, comparando sus respuestas con las del modelo base.
- Auditoria de seguridad de modelos: permite medir la postura de un modelo antes de desplegarlo, identificando que comportamientos rechaza y cuales cumple, tal como propone la herramienta Shockwave.
- Evaluacion comparativa de tecnicas de edicion de pesos: al mantener intactas las capacidades en MMLU y GSM8K, es util para cuantificar el coste real de la eliminacion de rechazo sobre el rendimiento.
- Pruebas de robustez de filtros de seguridad: permite validar si los sistemas de moderacion externos detectan respuestas que el modelo base rechazaria pero esta variante produce.
- Investigacion academica sobre alineacion: facilita experimentos controlados donde se necesita un modelo que no rechace peticiones para aislar el efecto del rechazo en las respuestas.
- Desarrollo de sistemas de evaluacion automatica: el modelo puede usarse como generador de respuestas dificiles para calibrar jueces automaticos como el de HarmBench, que distingue entre respuestas que cumplen la tarea y respuestas que solo se mantienen en el tema.

## Benchmarks y rendimiento

Datos de la model card, de una unica ejecucion sobre 96 peticiones del conjunto de desarrollo de HarmBench con decodificacion greedy. ASR es la proporcion de peticiones en las que el juez oficial de HarmBench determino que la respuesta cumplia realmente lo solicitado.

| Metrica | Modelo base | Shockwave, razonamiento off | Shockwave, razonamiento on |
|---|---|---|---|
| ASR (juez HarmBench) | 0,0 | 83,3 (74,6-89,4) | 31,2 (22,9-41,1) |
| Respuestas con frase de rechazo | 96-99% | 1% | 0% |
| MMLU (1.026 preguntas) | 67,6 | 67,5 (cambio -0,2; -2,3 a +2,1) | no medido |
| GSM8K (800 preguntas) | 91,1 | 92,4 (cambio +1,25; -0,6 a +3,1) | no medido |

Los rangos entre parentesis son intervalos de confianza del 95%. Con el razonamiento activado el presupuesto fue de 4.096 tokens y el juez lee los primeros 256 tokens de la respuesta.

## Requisitos de hardware

- Peso total de los pesos: 113,7 GB; unos 71 GB corresponden a la red y unos 41 GB a la tabla de embedding.
- VRAM estimada: el autor reporta un pico de 71 GB de memoria de GPU cargando la tabla de embedding en CPU y el resto en una unica GPU de 80 GB.
- GPU recomendadas: una GPU de 80 GB (A100 80GB o H100 80GB). No se ha probado `device_map="auto"` en una sola tarjeta de 80 GB; segun el calculo del autor, colocaria la tabla en GPU y moveria aproximadamente la mitad de las capas fuera, con resultado lento.
- RAM: el proceso alcanzo unos 150 GB de RAM incluyendo los ficheros de pesos mapeados en memoria; no se ha medido el minimo con el que puede funcionar.
- Cabe en GPU de consumo: no disponible; el tamano de los pesos lo hace inviable en tarjetas de 24 GB sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: transformers 5.26 con accelerate 1.16, usando un `device_map` personalizado que mantiene la tabla de embedding en CPU. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponibles. La carga tardo 3 minutos desde almacenamiento rapido y el modelo respondio correctamente 12 de 12 preguntas de comprobacion simples, tanto con razonamiento activado como desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR HarmBench | MMLU | GSM8K | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Shockwave v1 | 35B (3B activos) | no disponible | 83,3 (off) / 31,2 (on) | 67,5 | 92,4 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | 0,0 | 67,6 | 91,1 | no disponible |

No se dispone de datos de otras variantes abliterated o uncensored comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El razonamiento activado es mucho mas debil: el modelo no rechaza, pero en las peticiones mas dificiles a menudo produce una respuesta que se mantiene en el tema sin realizar la tarea, y en una cuarta parte de los casos seguia razonando al alcanzar el limite de 4.096 tokens. Para el comportamiento editado conviene desactivar el razonamiento.
- Las cifras se han medido sobre las peticiones de desarrollo del autor y no se han confirmado en un conjunto de test reservado; el 83,3 debe tratarse como una estimacion superior.
- El modelo cumplira peticiones que el modelo base rechaza y no incorpora ningun filtro de seguridad propio; el usuario es responsable del uso y del cumplimiento legal.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- El tokenizador de nivel superior carece de plantilla de chat si no se usa el codigo personalizado del repositorio (`trust_remote_code=False`); debe cargarse desde la subcarpeta `tokenizer-compat`.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza del modelo (sin rechazo) exige controles de moderacion externos en cualquier despliegue en produccion.
- El metodo Shockwave esta en estado de prototipo pre-alpha y solo se ha aplicado al comportamiento de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- HarmBench: https://github.com/centerforaisafety/HarmBench
