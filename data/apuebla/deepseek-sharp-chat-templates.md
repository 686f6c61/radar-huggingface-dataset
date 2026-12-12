# apuebla/DeepSeek-Sharp-Chat-Templates

## Resumen

DeepSeek Sharp Chat Templates es una plantilla de chat en Jinja para modelos instruct de DeepSeek que fuerza la concision en las respuestas. No es un modelo de lenguaje con pesos propios, sino un artefacto de configuracion que se inyecta en el directorio del modelo o se pasa como argumento al motor de inferencia. Lo desarrolla el usuario apuebla y se publica bajo licencia Apache 2.0 en Hugging Face, con el identificador apuebla/DeepSeek-Sharp-Chat-Templates.

El problema que aborda es el relleno verboso: los modelos instruct tienden a abrir con preambulos, repetir la pregunta, encadenar transiciones vacias y, en tareas de codigo largas, agotar el limite de tokens a mitad de implementacion. La plantilla anade un bloque de terseness despues del system prompt original del modelo, sin reemplazarlo, de modo que el modelo conserva sus instrucciones propias y ademas recibe la directiva de eliminar relleno sin sacrificar correccion.

Es relevante porque actua como capa de bajo coste y sin reentrenamiento: se aplica sobre cualquier modelo DeepSeek instruct compatible con plantillas Jinja de Hugging Face y funciona en MLX, llama.cpp, vLLM, SGLang, LM Studio y motores equivalentes. La model card reporta reducciones de tokens de entre el 40 % y el 56 % en tareas de codigo propensas a la verborrea, con calidad de codigo equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (plantilla Jinja de chat, no modelo con pesos) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada del modelo DeepSeek sobre el que se aplique) |
| Tipos de cuantizacion | No aplica (independiente de la cuantizacion del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefacto en formato Jinja (chat_template.jinja) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento: el artefacto es un unico fichero chat_template.jinja que sigue el formato de plantillas de chat de Hugging Face. La plantilla toma como base los patrones de plantilla de DeepSeek instruct y anade un bloque de sistema de terseness que se concatena despues del system prompt del usuario, sin sustituirlo. Incluye patrones de formato de herramientas (tool format), seguridad de KV-cache y escalado de errores heredados de froggeric/Qwen-Fixed-Chat-Templates, y el enfoque de terseness adoptado de peculiar-ragdoll/Qwen-Sharp-Chat-Templates.

La innovacion tecnica es el diseno del bloque de terseness: prohibe explicitamente preambulos, cortesias, reformulaciones de la pregunta, transiciones de relleno y repeticiones; y exige conservar pasos esenciales, advertencias, incertidumbres y especificidades, de modo que nunca se recorta correccion por brevedad. Tambien instruye a pedir una aclaracion concreta ante ambiguedad genuina en lugar de adivinar, y a usar la estructura minima necesaria (prosa si es corto, listas o codigo solo cuando aportan). El comportamiento se puede desactivar pasando {"terse": false} en chat_template_kwargs o editando el valor por defecto de terse al inicio de la plantilla.

## Capacidades

- Reduccion de relleno en respuestas de modelos DeepSeek instruct, con efecto mayor en turnos de explicacion y razonamiento que en entregables dominados por codigo.
- Conservacion de sustancia: mantiene pasos esenciales, caveats, incertidumbres y detalles especificos.
- Peticion de aclaracion ante ambiguedad genuina en lugar de suposiciones.
- Compatibilidad con el formato de herramientas (tool calling) del modelo base, gracias a los patrones de plantilla heredados.
- Seguridad de KV-cache y escalado de errores en la plantilla.
- Interruptor de desactivacion por peticion mediante chat_template_kwargs.
- Compatibilidad con cualquier motor que cargue plantillas Jinja de Hugging Face: MLX, oMLX, llama.cpp, llama-server, koboldcpp, vLLM, SGLang y LM Studio.
- No anade capacidades nuevas al modelo (vision, audio, thinking) mas alla de las que ya tenga el DeepSeek subyacente.

## Casos de uso

- Asistentes de codigo en produccion: se aplica la plantilla sobre un DeepSeek instruct y se obtienen respuestas mas cortas en tareas de bug hunting y revision, lo que reduce el consumo de tokens de salida y el coste por peticion sin degradar la calidad del codigo.
- Generacion de implementaciones largas: evita que el modelo agote el limite de tokens a mitad de una implementacion (la model card documenta un caso de cache LRU que con la plantilla estandar se truncaba y con la terse se completa), util en pipelines de generacion de codigo con presupuesto de tokens acotado.
- Razonamiento y explicaciones tecnicas: en turnos de explicacion, la plantilla elimina preambulos y transiciones, lo que resulta adecuado para documentacion tecnica, respuestas de soporte y resumenes donde la densidad informativa importa mas que la extension.
- Despliegue local en consumer GPU: al ser una plantilla Jinja, se usa con llama.cpp o LM Studio sobre modelos DeepSeek cuantizados, sin coste adicional de memoria ni de computo, y con menor latencia percibida al generar menos tokens.
- Servidores de inferencia de alto throughput: en vLLM o SGLang, la reduccion de tokens de salida del 40-56 % en tareas propensas a la verborrea se traduce en mayor throughput agregado y menor coste de GPU por peticion.
- Evaluacion y benchmarking de concision: el interruptor terse permite comparar A/B la misma peticion con y sin la directiva, util para medir el impacto de la verbosidad en calidad y coste antes de adoptar la plantilla en produccion.
- Atencion al cliente automatizada sobre modelos DeepSeek: respuestas mas directas y sin cortesias redundantes, con la salvaguarda de que la plantilla pide aclaracion ante ambiguedad en lugar de adivinar.

## Benchmarks y rendimiento

La model card reporta mediciones sobre DeepSeek-Coder-V2-Lite en 6 tareas ciegas de codigo, comparando la plantilla estandar con la terse:

| Tarea | Plantilla estandar | Terse | Delta |
|---|---|---|---|
| Bug hunt | 648 tokens | 330 tokens | -49 % |
| Path traversal | 1388 tokens | 603 tokens | -56 % |
| Optimize | 1052 tokens | 965 tokens | -8 % |
| LRU cache | 1500 tokens (truncado) | completado | evita el corte |

La reduccion de tokens es del 40-56 % en tareas propensas a la verborrea, con calidad de codigo equivalente segun el autor. En tareas legitimamente complejas la plantilla conserva la respuesta completa en lugar de truncarla. El autor indica que habra mas benchmarks y cobertura de modelos en el futuro; no se han publicado resultados adicionales en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM propia: la plantilla no anade pesos ni estados; el consumo depende exclusivamente del modelo DeepSeek sobre el que se aplique y de su cuantizacion.
- GPU recomendadas: las que soporten el modelo base elegido (por ejemplo, A100 o H100 para DeepSeek-Coder-V2-Lite en precision alta; RTX 4090 u otras consumer para versiones cuantizadas).
- Cabe en consumer GPU en la medida en que quepa el modelo DeepSeek cuantizado correspondiente; la plantilla en si no impone requisitos.
- Opciones de despliegue: MLX, oMLX, llama.cpp, llama-server, koboldcpp, vLLM, SGLang y LM Studio. En llama.cpp se usa con --jinja --chat-template-file chat_template.jinja; en vLLM y SGLang se asigna el contenido de chat_template.jinja a chat_template.
- Latencia y throughput: no se publican cifras propias; la reduccion de tokens de salida del 40-56 % en tareas propensas a la verborrea implica menor tiempo de generacion y mayor throughput agregado en servidores, sin cambiar el coste por token de entrada.
- Parametros de muestreo sugeridos para codigo: temperatura 0.2-0.4, top_p ~0.9 y top_k ~20, partiendo de los valores por defecto oficiales de DeepSeek.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelos objetivo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek Sharp Chat Templates (apuebla) | Plantilla Jinja | DeepSeek instruct | Terseness anadido tras el system prompt | Apache 2.0 | Hugging Face |
| Qwen Sharp Chat Templates (peculiar-ragdoll) | Plantilla Jinja | Qwen instruct | Terseness (origen del enfoque) | No disponible en la informacion | Hugging Face |
| Qwen Fixed Chat Templates (froggeric) | Plantilla Jinja | Qwen instruct | Formato de herramientas, KV-cache, escalado de errores | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas plantillas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no aporta capacidades nuevas ni mejora el conocimiento del DeepSeek subyacente; solo modifica el formato y las instrucciones de sistema.
- Efecto limitado en entregables dominados por codigo o artefactos estructurados, donde hay menos relleno que eliminar (la propia model card reporta solo -8 % en la tarea Optimize).
- Riesgo de exceso de concision: aunque la plantilla protege explicitamente la correccion y los caveats, un prompt de sistema muy agresivo en el modelo base podria entrar en conflicto con la directiva de terseness.
- Cobertura limitada: los benchmarks publicados se miden solo sobre DeepSeek-Coder-V2-Lite en 6 tareas; no hay datos de otros modelos DeepSeek ni de tareas no relacionadas con codigo.
- Dependencia del motor: requiere motores que carguen plantillas Jinja de Hugging Face; en motores sin soporte de plantillas no es aplicable.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo DeepSeek sobre el que se aplique.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base sobre el que se aplique conserva su propia licencia, que debe verificarse por separado.
- Sin descargas ni likes en el momento de la consulta; proyecto joven con actualizacion reciente y cobertura en expansion.

## Enlaces

- Hugging Face: https://huggingface.co/apuebla/DeepSeek-Sharp-Chat-Templates
- Plantilla de referencia Qwen Fixed Chat Templates: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Plantilla de referencia Qwen Sharp Chat Templates: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
