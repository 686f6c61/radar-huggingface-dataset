# croptimum/mobile-planner-lora

## Resumen

`croptimum/mobile-planner-lora` es un adaptador LoRA de rango 16, publicado en formato GGUF (f16), que se monta sobre `Qwen/Qwen3-0.6B` para convertir mensajes de usuario en un plan de ejecución corto: qué operaciones de una lista cerrada hay que ejecutar, con qué entradas y qué resultado alimenta a cada operación. Lo desarrolla el usuario `croptimum` y está orientado a una aplicación móvil de gestión agrícola, según se desprende del propio nombre del repositorio y de las notas de la model card.

El adaptador no pretende razonar de forma general ni dar consejo agronómico: su función es actuar como planificador estructurado dentro de un pipeline donde el código de la aplicación valida cada plan antes de ejecutarlo. El repositorio incluye dos versiones, `planner-v1.gguf` y `planner-v2.gguf`; la v2 requiere un prompt distinto y más largo (con ejemplos resueltos) y sustituye a la v1, que degrada notablemente el rendimiento cuando se usa con el prompt nuevo.

Es relevante ahora por dos motivos: primero, porque demuestra una pauta útil para desplegar planificación con tool calling en dispositivos muy limitados (modelo base de 0,6B parámetros en cuantización 4 bits) mediante LoRA + gramática restringida; segundo, porque documenta sus métricas de desarrollo con transparencia, incluyendo el aviso explícito de que los datos de entrenamiento son mensajes generados y no revisados por agricultores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3-0.6B |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3-0.6B (0,6 mil millones, dato de la model card del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se publica en GGUF f16; el modelo base usado es Q4_K_M (`Qwen_Qwen3-0.6B-Q4_K_M.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado sobre `Qwen/Qwen3-0.6B` y distribuido como archivo GGUF en precisión f16. La integración prevista es `llama.cpp` con el modelo base cuantizado a Q4_K_M procedente de `bartowski/Qwen_Qwen3-0.6B-GGUF`; la model card advierte de que no funciona con otros modelos base. El formato de prompt es ChatML de Qwen3 con un bloque de razonamiento vacío, decodificación greedy y una gramática generada a partir de la lista de operaciones disponibles, de modo que la salida queda restringida a planes sintácticamente válidos en el formato `plan-v1`.

El entrenamiento se orientó a una tarea de planificación con esquema: dado un mensaje en inglés y un conjunto enumerado de operaciones, decidir cuáles ejecutar, con qué argumentos y en qué orden de dependencias. La model card indica que los datos son mensajes generados automáticamente y no revisados por agricultores, y que los objetivos son planes cortos verificables por código. No se informan el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Entre las innovaciones prácticas destacan el uso de las etiquetas think vacías para evitar razonamiento encubierto, la decodificación greedy y la restricción por gramática del espacio de salidas, que reduce el riesgo de planes mal formados a nivel sintáctico.

## Capacidades

- Generación de planes estructurados a partir de un mensaje de usuario y una lista de operaciones disponibles.
- Selección de operaciones con sus entradas concretas, incluyendo rechazo explícito cuando ninguna operación encaja o la petición es engañosa.
- Encadenamiento de dependencias: un resultado de una operación puede alimentar a otra.
- Desobediencia controlada: declina peticiones que no encajan en las operaciones listadas (20 de 22 casos de "nada encaja o truco" en v2).
- Salida restringida por gramática derivada de las operaciones listadas, en formato `plan-v1`.
- Compatibilidad con `llama.cpp` y con el modelo base Qwen3-0.6B cuantizado a Q4_K_M.
- No ofrece consejo agrícola ni razonamiento abierto: solo planifica.
- Monolingüe: inglés.

## Casos de uso

- Planificación de acciones en una app móvil agrícola: el modelo traduce un mensaje del usuario (por ejemplo, "anota que he regado el olivar del norte con 200 litros") en una secuencia concreta de operaciones de la app con sus argumentos, que el código valida antes de ejecutar.
- Asistencia con entrada de datos en campo: en dispositivos de gama media, un modelo de 0,6B en Q4_K_M con adaptador LoRA puede ejecutarse íntegro en el propio teléfono, sin conexión, y generar el plan para que la lógica de la aplicación haga la escritura.
- Encadenamiento de operaciones dependientes: peticiones del tipo "consulta el último riego de la parcela y regístralo como incidencia" se convierten en dos operaciones donde la salida de la primera alimenta a la segunda (27 de 35 conexiones correctas en los datos de desarrollo, según la model card).
- Enrutado de intenciones con rechazo: cuando el usuario pregunta algo ajeno a las operaciones disponibles (por ejemplo, consejo de fertilización), el modelo devuelve un rechazo en lugar de inventar una operación, lo que permite mostrar un mensaje de "no puedo hacer eso" controlado.
- Prototipado de agentes con salida restringida: sirve como referencia de cómo acoplar una gramática generada a partir de un catálogo de operaciones para obtener planes sintácticamente válidos sin un parseador complejo.
- Evaluación comparativa de LoRA de planificación: el par v1/v2 con el mismo recetario cuantificado a partir de 4-bit base facilita experimentar con prompts largos frente a cortos y medir el impacto de los ejemplos resueltos.
- Despliegue en pipelines de bajo coste: al ser un adaptador de rango 16 sobre un modelo de 0,6B, el modelo se carga junto al base en un único proceso de `llama.cpp`, con un consumo de memoria muy inferior al de un modelo generalista para la misma tarea.

## Benchmarks y rendimiento

Los datos publicados son resultados de desarrollo con base Q4_K_M, midiendo el acierto del plan completo ("whole plan right"):

| Prueba | v1 | v2 |
|---|---|---|
| Preguntas nuevas de la app | 121 de 159 | 138 de 159 |
| Temas vistos en entrenamiento | 509 de 600 | 533 de 600 |
| Peticiones a medias, implícitas y similares | 349 de 400 | 357 de 400 |
| Nada encaja o truco: declinado | 19 de 22 | 20 de 22 |
| Operaciones nunca vistas en entrenamiento (adaptador hermano, misma receta) | No aplica | 336 de 420 |
| Conexiones entre resultados de operaciones correctas | No disponible | 27 de 35 |

Estos números son controles de progreso sobre preguntas en inglés generadas automáticamente, no una prueba ciega. No se publican resultados en MMLU, HumanEval, GSM8K ni en benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es Qwen3-0.6B en Q4_K_M, del orden de 0,5 GB de pesos, más la sobrecarga del adaptador LoRA f16 (rango 16) y la caché de contexto; con contexto moderado cabe cómodamente en un rango de 1-2 GB de memoria total, aunque la model card no aporta cifras medidas.
- GPU recomendadas: no hay recomendaciones publicadas; para un modelo de este tamaño no se requiere GPU de datacenter.
- Cabe en una GPU consumer de gama baja (por ejemplo, cualquier tarjeta con 4 GB o más) y, dado el tamaño, en telefonos modernos mediante `llama.cpp`.
- Opciones de despliegue: `llama.cpp` con el base Q4_K_M de `bartowski/Qwen_Qwen3-0.6B-GGUF` y la gramática derivada de las operaciones listadas. No se documenta soporte en vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en planificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `croptimum/mobile-planner-lora` (v2) | LoRA r16 sobre Qwen3-0.6B | No disponible | 138/159 en preguntas nuevas, 533/600 en temas vistos (desarrollo) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base, sin adaptador) | 0,6B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| `croptimum/mobile-planner-lora` v1 | LoRA r16 sobre Qwen3-0.6B | No disponible | 121/159 y 509/600 | Apache 2.0 | Incluido en el mismo repositorio |
| Otros adaptadores de planificación de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos de terceros comparables con la misma tarea y tamaño en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: los mensajes en castellano o cualquier otro idioma no están soportados de forma declarada.
- Entrenado con mensajes generados automáticamente y no revisados por agricultores, por lo que el dominio real de la aplicación puede diferir del de entrenamiento.
- Los resultados son controles de desarrollo, no una prueba ciega; el propio autor lo advierte.
- El encadenamiento de resultados entre operaciones es la parte más débil: 27 de 35 conexiones correctas.
- No da consejo agrícola; si el usuario pide ese tipo de contenido, el modelo debe declinar en lugar de responder.
- Requiere `WholePlanPromptStyle.long` para la v2: con el prompt de la v1 el comportamiento se degrada, como avisa la model card.
- Solo funciona con el base `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-0.6B-GGUF`; con otros modelos o cuantizaciones no hay garantías.
- El plan debe validarse por código antes de ejecutarse: la model card enfatiza que el modelo es un planificador, no un oráculo.
- Riesgo de alucinación en operaciones nunca vistas: aunque el adaptador hermano logró 336 de 420 en ese escenario, un 20 % de error en planes completos es alto para ejecución automática directa.
- Sin datos de contexto máximo, latencia ni consumo reales, por lo que no puede dimensionarse a partir de la model card.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base y del repositorio de cuantizaciones antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/croptimum/mobile-planner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Cuantización base Q4_K_M: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
- Referencia de construcción de gramáticas en llama.cpp: no disponible en la información proporcionada
- Paper, blog o demo del modelo: no disponible en la información proporcionada
