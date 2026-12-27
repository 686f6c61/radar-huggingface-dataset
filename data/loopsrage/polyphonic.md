# loopsrage/Polyphonic

## Resumen

Polyphonic v11 es un modelo de generación de texto extremadamente pequeno (853.120 parametros) desarrollado por el usuario loopsrage y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero, sin partir de ningun modelo base externo, orientado especificamente a la generacion de JSON estricto a partir de reglas y estados suministrados en el prompt.

El modelo resuelve un problema muy acotado: enrutamiento y clasificacion determinista mediante JSON con esquemas definidos por el llamante. A partir de una entrada con un estado (por ejemplo, un codigo de estado HTTP) y una regla de transicion, Polyphonic devuelve un objeto JSON con claves y literales de enum copiados directamente del prompt, junto con un valor numerico flotante en el rango 0.0-1.0.

Su relevancia radica en su naturaleza demostrativa: con apenas 853.120 parametros y un tamanio de repositorio practicamente nulo (0,0 GB), ilustra hasta donde puede llevarse la especializacion de un transformer diminuto en tareas de routing estructurado, ejecutable en CPU sin dependencias pesadas y con `trust_remote_code=False`. La ventana de contexto configurada es de 4.096 tokens, aunque el autor declara una longitud efectiva verificada de 2.663 tokens (3.235 bytes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama` en el Hub) |
| Parametros totales | 853.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens configurados; 2.663 tokens efectivos verificados (3.235 bytes) |
| Tipos de cuantizacion | No disponible (el autor verifica la inferencia en `float32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, segun los tags publicados en el Hub, pero con un numero de parametros tan reducido (853.120) que lo situa en la categoria de modelos de juguete o de demostracion tecnica. Fue entrenado desde cero, sin modelo base externo, lo que implica que no hereda capacidades de un modelo preentrenado generalista y que todo su comportamiento proviene del entrenamiento especifico realizado por el autor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni innovaciones tecnicas concretas mas alla de la configuracion de la ventana de contexto. La model card unicamente detalla ejemplos de uso verificados (mas de 60 prompts y llamadas API en 12 secciones) con decodificacion greedy determinista (`do_sample=False`), lo que sugiere que el modelo ha sido ajustado para producir salidas reproducibles y estrictamente parseables como JSON.

## Capacidades

- Generacion de texto orientada a la produccion de JSON estricto, con claves y literales de enum copiados directamente del prompt del usuario.
- Enrutamiento basado en reglas y transiciones de estado: evalua un estado numerico (por ejemplo, codigos HTTP 201, 429, 502) contra una regla declarada en el prompt y selecciona la rama correspondiente.
- Generacion de valores numericos flotantes en el rango 0.0-1.0 dentro del JSON de salida.
- Zero-shot con esquemas personalizados: la model card documenta 19 ejemplos repartidos en 9 esquemas distintos, incluyendo booleanos y cadenas tipadas.
- No dispone de capacidades de razonamiento general, codigo, matematicas complejas, vision, audio ni tool calling en el sentido habitual de los modelos grandes.
- No hay informacion sobre capacidades multilingues; los ejemplos documentados estan en ingles.
- No hay modo de pensamiento (thinking) ni etiquetas think en la documentacion del modelo.

## Casos de uso

- Enrutamiento de transacciones distribuidas por codigo de estado HTTP: dado un estado (201, 429, 502) y una regla de transicion, el modelo devuelve el siguiente paso (`commit`, `backoff`, `failover`) y un ratio de confianza. Es adecuado porque la tarea es puramente determinista y el modelo produce JSON estrictamente parseable.
- Controlador de despliegue canary: a partir del estado de salud de un despliegue y una regla declarada, devuelve la accion (`promote`, `pause`, `rollback`) y un valor de salud. Su naturaleza ligera permite integrarlo como filtro rapido en pipelines de CI/CD sin coste de GPU.
- Politica de acceso en API gateway: el modelo clasifica solicitudes en `grant`, `limit` o `block` segun reglas de estado y genera un valor de confianza, util como componente de decision explicable y auditable.
- Enrutamiento de colas de webhooks: clasificar eventos en `ack`, `queue` o `deadletter` con una puntuacion asociada, para sistemas de mensajeria donde interesa un modelo minusculo desplegado en el propio servicio.
- Maquina de estados de liquidacion de pagos: asignar estados (`settled`, `deferred`, `reversed`) y probabilidades a eventos de pago, como ejemplo de logica de negocio encapsulada en un modelo de 853.120 parametros ejecutable en CPU.
- Demostracion educativa de entrenamiento desde cero: util como referencia didactica para ilustrar como un transformer diminuto puede aprender tareas de copia estructurada y transicion de estados sin modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la verificacion de mas de 60 prompts y llamadas API en 12 secciones con `trust_remote_code=False` y decodificacion greedy determinista (`do_sample=False`), sin metricas cuantitativas comparativas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: practicamente inapreciable. Con 853.120 parametros en `float32` (el tipo usado en los ejemplos del autor), el peso ocupa aproximadamente 3,4 MB, por lo que cabe en cualquier GPU, CPU o incluso en memoria de un telefono.
- GPU recomendadas: ninguna en concreto; el modelo se ha verificado en `mps` (Apple Silicon), `cuda` y `cpu`.
- Cabe en cualquier GPU de consumo (e incluso en CPU sin aceleracion), dado su tamanio.
- Opciones de despliegue: la model card verifica `transformers` + `torch` con `AutoModelForCausalLM` y `AutoTokenizer` y `trust_remote_code=False`. El Hub indica compatibilidad con `text-generation-inference` y `endpoints_compatible`. No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. Dado el tamanio del modelo, cabria esperar latencias de milisegundos en CPU, pero no hay datos publicados que lo confirmen.
- Nota: la model card recomienda fijar `model.generation_config.max_length = None` antes de generar.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformer de ~853.120 parametros entrenado desde cero para JSON routing). Cualquier comparacion con modelos generalistas de mayor tamanio no seria significativa por la diferencia de escala y de proposito.

## Limitaciones y advertencias

- Modelo extremadamente pequeno (853.120 parametros): no debe esperarse capacidad de razonamiento general, comprension de lenguaje natural complejo ni generalizacion fuera del dominio de JSON routing con reglas explicitas.
- Longitud efectiva de contexto limitada a 2.663 tokens (3.235 bytes), muy por debajo de la ventana configurada de 4.096 tokens; prompts largos pueden truncarse o degradar la salida.
- Idiomas no disponibles en los metadatos; no hay garantia de funcionamiento fuera del ingles de los ejemplos documentados.
- Riesgo de alucinacion en las claves o literales de enum si el prompt no sigue el formato esperado; el modelo copia del prompt, por lo que prompts mal formados producen salidas imprevisibles.
- No se han publicado evaluaciones independientes ni benchmarks; la unica evidencia de calidad son los ejemplos verificados por el propio autor.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios, pero el modelo no incluye garantias.
- El repo indica un tamanio de 0,0 GB y 0 likes con 562 descargas en el momento de la consulta; se trata de un proyecto de autor individual sin comunidad consolidada.
- La model card no documenta sesgos conocidos; al estar entrenado desde cero con datos no especificados, no es posible evaluar sesgos sistematicos.
- No hay informacion sobre cuantizacion; los ejemplos usan `float32`, lo que debe tenerse en cuenta si se intenta convertir a otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loopsrage/Polyphonic

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
