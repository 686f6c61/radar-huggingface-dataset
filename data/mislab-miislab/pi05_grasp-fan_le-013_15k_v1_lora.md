# MISLab-MiiSLab/pi05_grasp-fan_Le-013_15k_v1_Lora

## Resumen

`pi05_grasp-fan_Le-013_15k_v1_Lora` es un adaptador LoRA publicado por el usuario MISLab-MiiSLab sobre el modelo base `lerobot/pi05_base`, un modelo de politica robotica (vision-language-action) de la familia LeRobot. El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors (0,2 GB), no un modelo completo, y por su nombre parece vinculado a una tarea de agarre de un objeto concreto ("grasp-fan") entrenado durante 15.000 pasos o episodios ("15k_v1").

La relevancia de este tipo de artefacto es acotada: sirve para reproducir o reutilizar un ajuste fino especifico de manipulacion robotica sobre `pi05_base` sin necesidad de reentrenar desde cero. La model card esta practicamente vacia (todas las secciones contienen el texto de plantilla "[More Information Needed]"), por lo que la mayoria de los datos tecnicos —datos de entrenamiento, hiperparametros, licencia, evaluacion— no estan disponibles y deben tratarse como desconocidos.

Pese a la escasez de documentacion, la ficha se completa con los metadatos verificables del repositorio (tags, libreria, tamano, fechas) y con las implicaciones tecnicas de ser un adaptador LoRA sobre un modelo base de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card; por trazabilidad, adaptador LoRA sobre `lerobot/pi05_base` (politica vision-language-action) |
| Parametros totales | no disponible (repo de 0,2 GB; corresponde solo a los pesos del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador estan en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft (PEFT 0.21.0 segun la model card) |
| Modelo base | `lerobot/pi05_base` (adapter) |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation, paper arXiv:1910.09700, referenciado en los tags) que modifica los pesos de `lerobot/pi05_base`. No se especifica en la model card que modulos del modelo base se adaptan, ni el rango de la descomposicion de bajo rango, ni el factor alpha. Tampoco se documenta la arquitectura interna de `pi05_base` en esta ficha, aunque por la nomenclatura de LeRobot corresponde a un modelo de politica para robotica que produce acciones a partir de observaciones multimodales.

No hay informacion sobre el conjunto de datos de entrenamiento, el numero de tokens o episodios, la composicion del dataset, ni si se aplico RLHF/DPO u otra tecnica de alineacion. El identificador sugiere un entrenamiento de 15.000 pasos o ciclos ("15k") sobre una tarea de agarre de ventilador/abanico ("grasp-fan"), version 1 ("v1"), pero esto es una inferencia a partir del nombre y no esta confirmado en la model card. Los hiperparametros de entrenamiento figuran como "[More Information Needed]".

## Capacidades

- Adaptacion especifica de politica robotica sobre `lerobot/pi05_base`: el uso esperado es la ejecucion de tareas de manipulacion (agarre de un objeto tipo ventilador/abanico, segun el identificador) condicionada a observaciones del entorno.
- No se documentan capacidades de generacion de texto, codigo, matematicas o razonamiento general; el artefacto es un adaptador de politica, no un LLM conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la model card; el modelo base pertenece a la familia de modelos LeRobot para robotica, pero no se detallan modalidades concretas.

## Casos de uso

- Reproduccion de experimentos de manipulacion robotica: cargar el adaptador junto con `lerobot/pi05_base` mediante PEFT para replicar la politica entrenada para la tarea de agarre descrita en el identificador, evitando reentrenar el modelo base.
- Evaluacion comparativa de adaptadores: servir como punto de referencia frente a otros LoRA entrenados sobre el mismo modelo base para medir el efecto de distintos conjuntos de datos o numero de pasos (por ejemplo, comparar "15k_v1" con otras versiones).
- Ajuste incremental en simulacion: partir de este adaptador como inicializacion para continuar el entrenamiento con datos nuevos de la tarea (fine-tuning continuado con PEFT), reduciendo el coste frente a entrenar desde el modelo base.
- Despliegue en robotica de bajo coste: al ser un adaptador de bajo rango, puede combinarse con el modelo base cuantizado o en precision reducida para ejecutar politicas en hardware de gama media, siempre que se valide el rendimiento de la tarea.
- Integracion en pipelines de LeRobot: enchufar el adaptador en el ecosistema LeRobot para ejecutar politicas sobre entornos simulados o fisicos compatibles.
- Investigacion en tecnicas de adaptacion eficiente: usar el repositorio como ejemplo de aplicacion de LoRA (arXiv:1910.09700) a modelos de robotica, comparando el tamano del adaptador (0,2 GB) frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna seccion de evaluacion con datos (todas las metricas figuran como "[More Information Needed]").

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El adaptador ocupa 0,2 GB en disco; el requisito real depende del modelo base `lerobot/pi05_base`, cuyos parametros no se documentan aqui. Como orientacion general, un LoRA sobre un modelo de varios miles de millones de parametros requiere cargar el base completo (o su version cuantizada) ademas del adaptador.
- GPUs recomendadas: no disponibles. Para inferencia de un modelo base de robotica de escala media, serian razonables GPUs con 16-24 GB (por ejemplo, RTX 4090, A100 40 GB o H100) si el base se carga en bf16/fp16, pero esto no esta confirmado por el autor.
- Cabe en GPU consumer: no confirmado; depende del tamano y cuantizacion del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador), y las compatibles con `lerobot/pi05_base` (no documentadas); no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos de rendimiento ni especificaciones del modelo base o de adaptadores comparables en la informacion proporcionada, por lo que no es posible construir una comparativa fiable.

## Limitaciones y advertencias

- La model card esta sin completar: todos los campos relevantes (desarrollador, licencia, datos de entrenamiento, evaluacion) aparecen como "[More Information Needed]".
- Licencia no disponible: sin licencia explicita, no puede asumirse permiso para uso comercial; hay que contactar con el autor o consultar la licencia de `lerobot/pi05_base` antes de desplegar.
- Sesgos conocidos: no documentados; en modelos de robotica los sesgos se manifiestan como fallos de generalizacion fuera de las condiciones de entrenamiento (iluminacion, posicion del objeto, tipo de efector).
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero existe riesgo de generalizacion deficiente de la politica fuera de la tarea de agarre para la que fue entrenado.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es textual.
- Caveats para produccion: el adaptador esta entrenado para una tarea concreta ("grasp-fan"); no debe asumirse que funcione en otras tareas de manipulacion sin reentrenamiento o validacion. El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros en el momento de la consulta.
- Dependencia fuerte del modelo base: cualquier cambio o indisponibilidad de `lerobot/pi05_base` afecta directamente a la capacidad de usar este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-013_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
- Paper de Lacoste et al. (referenciado en la model card): https://arxiv.org/abs/1910.09700
