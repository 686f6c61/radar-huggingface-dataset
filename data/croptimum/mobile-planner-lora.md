# croptimum/mobile-planner-lora

## Resumen

`croptimum/mobile-planner-lora` es un adaptador LoRA de rango 16, publicado en formato GGUF (f16), que se aplica sobre el modelo base Qwen3-0.6B para tareas de planificacion estructurada de operaciones. Su funcion es transformar un mensaje de usuario y un listado de operaciones disponibles en un plan de ejecucion concreto: que operaciones invocar, con que entradas y como se encadenan los resultados entre ellas. El adaptador esta pensado para entornos moviles o de recursos limitados, dado que el modelo base tiene 0,6 mil millones de parametros y el autor recomienda una cuantizacion Q4_K_M.

El modelo resuelve un problema acotado pero relevante en sistemas agenticos: convertir lenguaje natural en una secuencia de llamadas a funciones verificable, con soporte para entradas opcionales, obligatorias y referencias a resultados previos. Lee la lista de operaciones directamente del prompt, por lo que puede planificar sobre operaciones no vistas durante el entrenamiento. Se publica bajo licencia Apache 2.0 y esta orientado exclusivamente al ingles.

El proyecto se encuentra en fase temprana: el repositorio tiene un tamano de 0,0 GB, no registra descargas ni "likes", y los resultados publicados son comprobaciones de progreso sobre preguntas generadas, no una evaluacion ciega. Es un adaptador experimental para integrar en pipelines controlados por codigo, no un asistente autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre Qwen3-0.6B (transformer decoder-only) |
| Parametros totales | No disponible (del adaptador); modelo base Qwen3-0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF f16 para el adaptador; base recomendada Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

Datos adicionales: SHA-256 del artefacto `d72b7ff522c797f528f736d0919094d147399caae1cba08fb214b833806a5eae`; formato de prompt `plan-v1` (Qwen3 ChatML con bloque think vacio); decodificacion greedy con gramatica construida a partir de las operaciones listadas.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen3-0.6B, un transformer decoder-only pequeno. El autor indica que el adaptador solo funciona con el modelo base `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-0.6B-GGUF` y que no es compatible con otros modelos. La inferencia se realiza con llama.cpp usando decodificacion greedy y una gramatica generada dinamicamente a partir de la lista de operaciones incluida en el prompt, lo que restringe la salida a planes sintacticamente validos.

El entrenamiento se realizo sobre 10.000 mensajes generados sinteticamente en ingles, que, segun el autor, no han sido revisados por ningun agricultor. El formato de prompt `plan-v1` utiliza Qwen3 ChatML con un bloque think vacio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de planes estructurados: dado un mensaje y una lista de operaciones con firmas, produce una secuencia de invocaciones separadas por "; ".
- Encadenamiento de resultados: permite referenciar la salida de una operacion previa mediante `@1`, `@2`, etc., como entrada de otra.
- Manejo de entradas opcionales y obligatorias: usa `-` para dejar una entrada opcional vacia y `?` para marcar una entrada obligatoria ausente.
- Generalizacion a operaciones no vistas: lee la lista de operaciones del prompt, por lo que puede planificar sobre operaciones no incluidas en el entrenamiento (el autor reporta 332 de 420 aciertos en un adaptador hermano con la misma receta).
- Respuesta `none` cuando ninguna operacion encaja con la peticion.
- Salida restringida por gramatica: la decodificacion con gramatica derivada de las operaciones limita el espacio de salida a planes validos.
- Idioma: exclusivamente ingles.

## Casos de uso

- Planificacion de acciones en asistentes moviles: el adaptador convierte una peticion en lenguaje natural en una secuencia de llamadas a funciones del dispositivo (consultas, calculos, notificaciones), con el bajo coste computacional de un modelo de 0,6B en cuantizacion Q4_K_M.
- Orquestacion de herramientas en agentes ligeros: se integra en un bucle donde el codigo valida cada plan antes de ejecutarlo, usando el adaptador como capa de traduccion entre intencion del usuario y API disponibles.
- Agricultura de precision (dominio de entrenamiento): el ejemplo de la model card muestra la planificacion de operaciones como `forecast(Place, Date)` y `fertilizer(Crop, Forecast?)`, encadenando la prevision meteorologica como entrada del plan de fertilizacion.
- Enrutamiento de peticiones en pipelines de backend: dado un catalogo de operaciones internas, el modelo decide que operaciones ejecutar y en que orden, reduciendo la necesidad de reglas manuales.
- Generacion de grafos de dependencias: al soportar referencias `@1`, `@2`, el adaptador puede producir planes con dependencias explicitas que un motor de ejecucion interpreta como un DAG.
- Prototipado de sistemas agenticos en dispositivos con recursos limitados: al caber en un modelo de 0,6B cuantizado, permite experimentar con planificacion basada en LLM sin infraestructura de GPU dedicada.
- Filtrado y validacion de peticiones: la respuesta `none` permite descartar mensajes que no corresponden a ninguna operacion del catalogo antes de invocar componentes mas costosos.

## Benchmarks y rendimiento

El autor publica comprobaciones de progreso sobre el modelo base en 4 bits, midiendo el porcentaje de planes completos correctos:

| Prueba | Resultado |
|---|---|
| Sujetos vistos en entrenamiento, formulaciones nuevas | 509 de 600 |
| Peticiones parcialmente respondibles, implicitas y similares | 349 de 400 |
| Operaciones nunca vistas en entrenamiento (adaptador hermano, misma receta) | 332 de 420 |

El propio autor advierte de que estas cifras son comprobaciones de progreso sobre preguntas en ingles generadas, no una evaluacion ciega. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-0.6B en Q4_K_M ocupa del orden de cientos de megabytes, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponibles; por el tamano del modelo base, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: si, dado el tamano de 0,6B en cuantizacion Q4_K_M; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (formato GGUF, con gramatica para restringir la salida); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el adaptador se apoya en Qwen3-0.6B y compite en el nicho de planificacion estructurada con modelos de menos de 1.000 millones de parametros, pero no se han facilitado metricas de alternativas como SmolLM2-360M, Llama-3.2-1B o Gemma-3-270M para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| croptimum/mobile-planner-lora (sobre Qwen3-0.6B) | 0,6B (base) | No disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo ingles: el adaptador no soporta otros idiomas.
- Entrenado con 10.000 mensajes generados que ningun agricultor ha revisado, lo que limita la fiabilidad en el dominio agricola real.
- A veces se detiene tras la primera de dos operaciones conectadas, produciendo planes incompletos.
- Solo planifica: no ofrece asesoramiento agricola ni ejecuta las operaciones.
- El codigo debe comprobar cada plan antes de ejecutarlo; no es seguro ejecutar la salida sin validacion.
- Compatibilidad restringida: solo funciona con `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-0.6B-GGUF`; no es compatible con otros modelos.
- Requiere el formato de prompt `plan-v1` (Qwen3 ChatML con bloque think vacio), decodificacion greedy y una gramatica construida a partir de las operaciones listadas; desviarse de esta configuracion puede degradar la calidad del plan.
- Los resultados publicados son comprobaciones de progreso sobre preguntas generadas, no una evaluacion ciega.
- Riesgo de alucinacion en la seleccion de operaciones o entradas no presentes en el catalogo, aunque la gramatica reduce las salidas invalidas.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador es experimental y no cuenta con validacion en produccion.
- Repositorio sin descargas ni "likes" y con tamano de 0,0 GB, lo que sugiere un proyecto en fase muy temprana.

## Enlaces

- Hugging Face: https://huggingface.co/croptimum/mobile-planner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- GGUF del modelo base: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
