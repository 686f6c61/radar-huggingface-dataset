# AUVR/sublaser-state-tag-v1

## Resumen

Sub-LAser state-tag-v1 es un adaptador LoRA (QLoRA, r=16) sobre el modelo base google/gemma-4-E2B-it, desarrollado por AUVR como componente del sistema LAser de gestión de estado conversacional. No es un modelo de chat autónomo ni puede cargarse de forma independiente: su única función es clasificar cada cláusula de un diálogo mediante tres clasificaciones binarias independientes (done, todo, constraints) que después un código de ensamblado (`tools/state_tags.py`) utiliza para comprimir el estado de conversaciones largas.

El problema que resuelve es concreto: en diálogos multi-turno extensos, el contexto se satura y se pierde el hilo de lo ya entregado, lo pendiente y las restricciones fijadas por el usuario. En lugar de generar un JSON completo (con el riesgo de que un fallo de formato invalide toda la ronda), el adaptador emite un único carácter (是/否) por cláusula y por pregunta, y la lógica de negocio se encarga de la deduplicación, la sobrescritura y el presupuesto de longitud.

Es relevante ahora por su enfoque de "compresión de estado" desacoplada del modelo generador: permite mantener contexto útil en ventanas limitadas con un coste de inferencia mínimo (una pasada forward, sin decodificación) y con un adaptador de apenas 110 MiB que cabe en GPUs de 8 GB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y está orientado exclusivamente a chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only (Gemma 4 E2B) |
| Parametros totales | no disponible (adaptador de ~110 MiB; el base es google/gemma-4-E2B-it) |
| Parametros activos | no disponible (el base no se documenta como MoE en la informacion proporcionada) |
| Longitud de contexto | no disponible (la entrada se construye con la clausula anterior de 80 caracteres + clausula actual + una pregunta) |
| Tipos de cuantizacion | base cargado en 4 bits (unsloth/gemma-4-E2B-it-bnb-4bit); adaptador en safetensors |
| Idiomas soportados | chino (zh); ingles no evaluado sistematicamente |
| Licencia | Apache 2.0 (adaptador y base Gemma 4 E2B); codigo LAser bajo MIT |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 16 y dropout 0.05, entrenado con QLoRA sobre el modelo base google/gemma-4-E2B-it cargado en cuantizacion de 4 bits (unsloth/gemma-4-E2B-it-bnb-4bit). La innovacion no esta en la arquitectura del transformer subyacente, sino en el planteamiento de la tarea: en lugar de generar texto estructurado, el modelo recibe un prompt con una definicion de sistema (las tres preguntas), la clausula anterior (hasta 80 caracteres) y la clausula actual junto con una de las tres preguntas, y se realiza una unica pasada forward tomando los logits del ultimo token para decidir entre 是 (si) y 否 (no), sin fase de decodificacion.

El entrenamiento se realizo sobre datos de conversaciones multi-turno en chino; la model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque remite al repositorio GitHub `PTAVUR/sub-LAser` para la documentacion de datos y codigo de entrenamiento. No se menciona el uso de RLHF o DPO. La evaluacion se realizo sobre 52 sesiones escritas a mano con 246 entradas gold, con umbrales especificos por campo (done 0.10, todo 0.95, constraints 0.05). El diseno prioriza deliberadamente la exhaustividad sobre la precision: la salida se usa como contexto y omitir un elemento (especialmente un todo) es mas costoso que incluir uno de mas, que luego se recorta por presupuesto.

## Capacidades

- Clasificacion binaria de clausulas en tres etiquetas independientes: done (resultado ya entregado por el asistente), todo (accion pendiente del usuario) y constraints (restriccion fijada por el usuario). Las tres pueden ser simultaneamente verdaderas.
- Salida de un unico caracter (是/否) por consulta, sin generacion de JSON ni texto libre, lo que elimina los fallos de formato.
- Inferencia de una sola pasada forward con lectura de logits del ultimo token; no requiere decodificacion autoregresiva.
- Integracion como servicio local de estado conversacional dentro del ecosistema LAser (`tools/state_service.py`).
- Capacidad multilingue limitada al chino; no hay evaluacion sistematica en otros idiomas.
- No soporta tool calling, function calling, agentes autonomos, vision, audio ni modo de razonamiento extendido; no es un modelo de chat.

## Casos de uso

- Compresion de estado en asistentes conversacionales de larga duracion: antes de cada turno, el adaptador clasifica las clausulas nuevas del dialogo y el codigo de ensamblado construye un resumen estructurado (done/todo/constraints) que se inyecta como contexto, reduciendo el consumo de ventana sin perder informacion operativa.
- Seguimiento de tareas pendientes en flujos de soporte tecnico: el modelo detecta que el usuario ha expresado una accion aun no realizada (todo) y el sistema puede recordarsela en el siguiente turno o priorizarla en la cola de atencion.
- Registro de restricciones del usuario en configuradores o asistentes de compra: las condiciones fijadas por el usuario (presupuesto, idioma, formato) se extraen como constraints y se mantienen vigentes aunque la conversacion se alargue o derive.
- Control de entregables en pipelines de agentes multi-paso: el adaptador marca que resultados ya ha entregado el asistente (done), evitando duplicar trabajo o repetir respuestas en cadenas de razonamiento largas.
- Moderacion de coherencia en sistemas de atencion automatizada con ventanas de contexto reducidas: al condensar el estado en tres listas, el modelo generador principal puede operar con menos tokens de historial y menor coste por turno.
- Despliegue en hardware de gama baja o en el borde: con 8 GB de VRAM (3-5 GB en servicio residente) y un adaptador de 110 MiB, puede ejecutarse junto al modelo principal en estaciones de trabajo modestas o en servidores compartidos.
- Investigacion sobre compresion de estado conversacional: sirve como componente reproducible para experimentar con umbrales, presupuestos de longitud y estrategias de ensamblado en sistemas de memoria a corto plazo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 52 sesiones escritas a mano y 246 entradas gold, con umbrales done 0.10 / todo 0.95 / constraints 0.05:

| Campo | Recall | Aciertos / total |
|---|---|---|
| done | 97.5% | 78/80 |
| todo | 92.3% | 36/39 |
| constraints | 89.0% | 113/127 |
| Total | 92.3% | 227/246 |

Precision global: 55.1%. Tasa de cifras inventadas: 0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el adaptador no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada: 3-5 GB en servicio residente con el base en 4 bits; 8 GB de VRAM suficientes para ejecutar el conjunto.
- Memoria del sistema: aproximadamente 8 GB de RAM en servicio.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); en el extremo profesional, A100 o H100 no son necesarias para este adaptador.
- Cabe en GPU consumer: si, el requisito declarado es de 8 GB de VRAM.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el base cuantizado en 4 bits), con integracion en el servicio local de LAser (`tools/state_service.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de una unica pasada forward por clasificacion, el coste por clausula es bajo en terminos relativos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Este adaptador cubre una tarea de clasificacion de estado conversacional muy especifica y no existe una categoria estandar de modelos con la que contrastarlo directamente. Como referencia estructural, se puede comparar con el propio base y con clasificadores dedicados:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AUVR/sublaser-state-tag-v1 | adaptador ~110 MiB sobre gemma-4-E2B-it | no disponible | clasificacion binaria de estado (done/todo/constraints) | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-E2B-it | no disponible | no disponible | generacion de texto general | Apache 2.0 | Hugging Face (modelo base) |
| Clasificadores BERT chinos (genericos) | no disponible | no disponible | clasificacion de texto generica | variable | no disponible |

No se han encontrado datos de rendimiento comparativos con alternativas en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de chat ni puede cargarse de forma independiente; requiere el base gemma-4-E2B-it y el codigo de ensamblado de LAser para producir un estado utilizable.
- Clasificacion clausula a clausula con solo la clausula anterior (80 caracteres) como contexto: las restricciones que solo se sostienen a lo largo de varios turnos pueden escaparse.
- Cuando una misma clausula contiene varias restricciones, tiende a extraer solo la mas prominente.
- Alta sensibilidad a los umbrales: bajar el umbral de todo (0.95 por defecto) llena la lista de pendientes; subirlo provoca omisiones.
- Precision global del 55.1%: el diseno prioriza el recall sobre la precision, por lo que se generan falsos positivos que el codigo debe recortar por presupuesto de longitud.
- Solo cubre chino; el rendimiento en ingles y otros idiomas no se ha evaluado sistematicamente.
- El conjunto de evaluacion (52 sesiones) no se distribuye en el repositorio, lo que dificulta la reproduccion externa.
- Licencia: el adaptador se distribuye bajo Apache 2.0 como obra derivada de Gemma 4 E2B; el codigo LAser es MIT, pero MIT no cubre el adaptador ni el modelo base. "Gemma" es marca registrada de Google y su uso aqui es meramente descriptivo.
- Riesgo de alucinacion de cifras declarado como nulo en la evaluacion, pero al ser un clasificador binario cualquier error se manifiesta como falso positivo o falso negativo de estado, no como texto inventado.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AUVR/sublaser-state-tag-v1
- Repositorio principal LAser: https://github.com/PTAVUR/LAser-public
- Codigo de entrenamiento y datos: https://github.com/PTAVUR/sub-LAser
- Documentacion de plan de entrenamiento incremental: https://github.com/PTAVUR/LAser-public (ruta `docs/33_增量训练计划.md`)
- Issues y feedback: https://github.com/PTAVUR/LAser-public/issues
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base cuantizado en 4 bits: https://huggingface.co/unsloth/gemma-4-E2B-it-bnb-4bit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
