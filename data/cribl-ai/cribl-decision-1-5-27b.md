# cribl-ai/cribl-decision-1.5-27B

## Resumen

cribl-decision-1.5-27B es un adaptador LoRA de rango 128 sobre el modelo base Qwen/Qwen3.5-27B, desarrollado por cribl-ai. A diferencia de un modelo generativo convencional, no produce texto libre: implementa una capa de lectura estructurada que proyecta el estado oculto final del backbone contra los embeddings de los tokens correspondientes a las letras candidatas (A, B, C...) en el lm_head, y aplica softmax para devolver una distribucion de probabilidad sobre las opciones presentadas. El modelo esta pensado para tareas de decision estructurada, no para generacion.

Es la continuacion de cribl-decision-1.0-27B, entrenado adicionalmente sobre datos del proyecto tasksource. Su relevancia practica radica en que convierte un LLM grande en un clasificador de opciones multiple con calibracion de probabilidades, lo que permite integrarlo en pipelines de enrutamiento, clasificacion y toma de decisiones automatizada sin necesidad de parsear salidas de texto.

La carga requiere tres pasos: instanciar el modelo base, fusionar el adaptador 1.0 y aplicar encima el adaptador 1.5. El repositorio ocupa 3,8 GB y se distribuye bajo licencia Apache-2.0, sujeta a la licencia del modelo base Qwen3.5-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre transformer Qwen3.5-27B con capa de lectura estructurada |
| Parametros totales | 27B (modelo base); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-27B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta a la licencia de Qwen3.5-27B |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128 aplicado sobre el backbone de Qwen3.5-27B. La innovacion principal no esta en la arquitectura del transformer subyacente, sino en el mecanismo de lectura: en lugar de generar tokens de respuesta, se toma el estado oculto de la ultima posicion, se proyecta contra las filas del lm_head correspondientes a los tokens de las letras candidatas y se aplica softmax sobre esos logits. El resultado es una distribucion de probabilidad normalizada sobre las opciones presentadas, con la etiqueta de formato `Answer: (` como marcador de cierre del prompt.

El entrenamiento se realizo en dos fases encadenadas: primero cribl-decision-1.0-27B y despues esta version 1.5, entrenada adicionalmente sobre datos de tasksource, un repositorio de tareas de NLP convertidas a formato de clasificacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El prompt de inferencia sigue un formato fijo: contexto, pregunta, lista de opciones etiquetadas con letras y el marcador `Answer: (`.

## Capacidades

- Clasificacion de opciones multiple con salida de distribucion de probabilidad sobre las letras candidatas.
- Decision estructurada sobre un conjunto finito de opciones presentadas en el prompt.
- Aprovechamiento del conocimiento del backbone Qwen3.5-27B para interpretar contextos y preguntas complejas.
- Soporte de contextos largos en la medida en que lo permita el modelo base (no especificado).
- Capacidades multilingues heredadas del modelo base (no detalladas en la informacion).
- No genera texto libre: la salida es exclusivamente la distribucion de probabilidad sobre las opciones.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente: dado un mensaje del usuario y un conjunto de categorias o departamentos posibles, el modelo devuelve la probabilidad de cada uno, permitiendo derivar la consulta al equipo adecuado con un umbral de confianza configurable.
- Clasificacion de tickets y triaje: presentar el texto del ticket junto con opciones de prioridad o tipo de incidencia y usar la distribucion resultante para ordenar la cola de trabajo.
- Moderacion de contenido con categorias definidas: evaluar si un texto pertenece a una de varias categorias de riesgo, usando las probabilidades para decidir entre aprobacion automatica y revision humana.
- Seleccion de herramienta en pipelines de agentes: dado un contexto y una lista de herramientas disponibles, el modelo puntua cada opcion y el orquestador elige la de mayor probabilidad, evitando el parseo de texto generado.
- Encuestas y anotacion asistida: clasificar respuestas abiertas en categorias predefinidas con una medida de incertidumbre asociada, util para priorizar la revision manual de los casos ambiguos.
- Toma de decisiones en sistemas de recomendacion o scoring: presentar alternativas discretas (por ejemplo, niveles de riesgo o segmentos) y usar la distribucion como señal calibrada en un sistema mayor.
- Evaluacion de modelos y benchmarking de clasificacion: como clasificador de referencia sobre tareas de tasksource, aprovechando que la salida ya es una probabilidad normalizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3.5-27B en bfloat16 requiere aproximadamente 54 GB de VRAM solo para los pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 80 GB.
- GPU recomendadas para bfloat16: A100 80GB, H100 80GB, o configuraciones multi-GPU con RTX 4090 (24 GB cada una) mediante sharding.
- En una unica RTX 4090 no cabe el modelo en bfloat16; seria necesario cuantizar el modelo base, aunque la informacion no documenta cuantizaciones validadas para este adaptador.
- Opciones de despliegue: la carga documentada usa transformers y peft con `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el mecanismo de lectura personalizado (acceso directo a `lm_head.weight` y al estado oculto) complica su integracion en servidores de inferencia estandar.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cribl-decision-1.5-27B | 27B (base) + LoRA | no disponible | Distribucion sobre opciones | Apache-2.0 | Hugging Face |
| cribl-decision-1.0-27B | 27B (base) + LoRA | no disponible | Distribucion sobre opciones | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B | 27B | no disponible | Texto generado | no disponible | Hugging Face |

No se dispone de informacion sobre otros clasificadores de decision comparables ni sobre el rendimiento relativo entre estos modelos.

## Limitaciones y advertencias

- La salida se limita a las opciones presentadas en el prompt; no puede generar texto, explicaciones ni razonamiento libre.
- El numero de opciones esta acotado por las letras disponibles en el mapeo `ABCDEFGHIJ`, es decir, un maximo de 10 opciones.
- La carga requiere tres pasos (base, fusion del adaptador 1.0 y aplicacion del 1.5); omitir el paso intermedio puede producir resultados incorrectos.
- El formato del prompt es estricto y debe respetarse para que el mecanismo de lectura funcione correctamente.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma especificas; estas dependen del modelo base Qwen3.5-27B.
- La licencia Apache-2.0 esta sujeta a la licencia del modelo base Qwen3.5-27B, que debe revisarse antes de un uso comercial.
- El acceso directo a los pesos del lm_head y al estado oculto implica dependencia de la implementacion interna de transformers y peft, lo que puede romperse con actualizaciones de libreria.
- No hay datos publicados de benchmarks ni de calibracion de las probabilidades, por lo que en produccion conviene validar los umbrales de confianza con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cribl-ai/cribl-decision-1.5-27B
- Modelo predecesor: https://huggingface.co/cribl-ai/cribl-decision-1.0-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio tasksource: https://github.com/sileod/tasksource
