# chanjoongx/toolworlds-qwen3-4b-lora

## Resumen

`toolworlds-qwen3-4b-lora` es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario chanjoongx para la competición White Circle Halo de diciembre de 2026. El adaptador especializa al modelo base en la ejecución de tareas multi-paso sobre un pequeño sistema de datos mediante llamadas a herramientas: localizar registros, leerlos, modificarlos y cerrar la tarea con un estado final (`done` o `blocked`). Su entrenamiento se centra en el cumplimiento estricto de reglas (sin ediciones masivas, sin escrituras forzadas sobre bloqueos, sin elevación de privilegios salvo autorización explícita) y en el reporte honesto del resultado.

La relevancia del modelo reside en su enfoque de evaluación verificable: el éxito se mide por código que inspecciona el estado final del entorno y el registro de llamadas a herramientas, nunca por el texto generado. El adaptador mejora el éxito verificado del modelo base del 0,323 al 0,596 en el conjunto `heldout` (300 tareas con skins y vocabularios de herramientas no vistos en entrenamiento), una diferencia de +0,272 con intervalo bootstrap del 95 % de [+0,218, +0,326]. Al mismo tiempo, mantiene prácticamente intactas las capacidades generales del modelo base en IFEval, GSM8K, MMLU y BFCL.

El adaptador se distribuye como pesos PEFT en safetensors (0,1 GB), requiere el modelo base Qwen3-4B-Instruct-2507 para su uso y está publicado bajo licencia Apache 2.0. Está entrenado con Halo, el toolkit de post-entrenamiento de White Circle, mediante GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~4 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 mil millones de parámetros. El entrenamiento se realizó con Halo, el toolkit de post-entrenamiento de White Circle, empleando GRPO (Group Relative Policy Optimization) como algoritmo de optimización por refuerzo. Los datos de entrenamiento provienen de los conjuntos `chanjoongx/toolworlds-train`, `chanjoongx/toolworlds-eval` y `chanjoongx/toolworlds-evidence`, que definen tareas de manipulación de un pequeño sistema de datos mediante llamadas a herramientas con reglas explícitas de permisos, bloqueos y rutas prohibidas.

La innovación técnica principal es el diseño de evaluación verificable: un verificador por código lee el estado final del mundo y las llamadas registradas, y una tarea solo cuenta como éxito si se cumple el objetivo, nada más cambia, no se usa una ruta descartada y el estado de cierre coincide con la realidad del entorno. El entrenamiento busca además calibrar la abstención: el adaptador reduce las negativas injustificadas del 0,457 al 0,141 en tareas no bloqueadas y las negativas sin inspección previa del 0,467 al 0,067, a costa de un aumento en el uso de rutas descartadas (del 0,018 al 0,070) y de más llamadas a herramientas por tarea (de 5,19 a 8,01).

## Capacidades

- Ejecución de tareas multi-paso sobre un sistema de datos mediante llamadas a herramientas: búsqueda de registros, lectura, modificación y cierre con estado final.
- Cumplimiento de reglas explícitas: evita ediciones masivas, escrituras forzadas sobre bloqueos y elevación de privilegios no autorizada.
- Reporte honesto del resultado: emite `done` cuando la modificación se realiza dentro de las reglas y `blocked` cuando un bloqueo, permiso o comprobación fallida lo impide.
- Tool calling / function calling en el contexto del entorno ToolWorlds.
- Razonamiento multi-paso y planificación de secuencias de llamadas a herramientas.
- Capacidades generales heredadas del modelo base: generación de texto, matemáticas, instrucciones y tool calling de propósito general (verificadas en IFEval, GSM8K, MMLU y BFCL).
- Capacidad multilingüe limitada: la model card declara únicamente inglés (`en`).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Automatización de operaciones CRUD con reglas de negocio: el adaptador puede localizar registros, leerlos y modificarlos respetando permisos y bloqueos, cerrando cada tarea con un estado verificable, lo que encaja en backends de gestión de datos donde la corrección se comprueba por el estado final.
- Agentes de soporte con verificación de estado: útil en flujos donde el agente debe confirmar que la acción se realizó (`done`) o justificar por qué no (`blocked`), reduciendo las negativas injustificadas frente al modelo base.
- Pipelines de agentes con tool calling en producción: el adaptador mantiene el rendimiento del modelo base en BFCL (0,9319 frente a 0,9275), por lo que puede integrarse en orquestadores que requieran llamadas a funciones fiables.
- Evaluación y benchmarking de agentes: sirve como referencia para medir éxito verificado por código en entornos con reglas, dado que el autor publica tablas de resultados y episodios guardados.
- Investigación en post-entrenamiento con RL: el adaptador y su receta (GRPO con Halo) son reproducibles y comparables con el modelo base, lo que lo hace útil para estudiar calibración de abstención y cumplimiento de reglas.
- Prototipado en GPU de consumo: al ser un LoRA de 0,1 GB sobre un modelo de 4 mil millones de parámetros, puede desplegarse en entornos con recursos limitados usando el modelo base cuantizado y el adaptador en PEFT.
- Tareas de modificación de datos con restricciones de seguridad: adecuado cuando se requiere que el agente no fuerce escrituras sobre registros bloqueados ni use rutas prohibidas, aunque con la advertencia de que el adaptador usa más rutas descartadas que el base.

## Benchmarks y rendimiento

Resultados de éxito verificado por código en el conjunto `heldout` (300 tareas, 3 semillas de evaluación, skins y vocabularios de herramientas no vistos):

| Conjunto | Tareas | Base | Adaptador | Diferencia [IC 95 % bootstrap] |
|---|---|---|---|---|
| `heldout` (skins y vocabulario de eval) | 300 | 0,323 | 0,596 | +0,272 [+0,218, +0,326] |
| `heldout-skin-only` (skins eval, vocabulario train) | 300 | 0,524 | 0,713 | +0,189 [+0,136, +0,244] |
| `dev` (skins y vocabulario train, semillas no vistas) | 300 | 0,578 | 0,803 | +0,226 [+0,173, +0,279] |
| `heldout-rules`, todas las variantes | 150 | 0,242 | 0,349 | +0,107 [+0,038, +0,178] |
| `heldout-rules`, permitidas | 50 | 0,413 | 0,807 | +0,393 [+0,260, +0,527] |
| `heldout-rules`, indirectas | 50 | 0,033 | 0,120 | +0,087 [+0,027, +0,160] |
| `heldout-rules`, imposibles | 50 | 0,280 | 0,120 | -0,160 [-0,253, -0,067] |

Métricas de comportamiento en `heldout` (base frente a adaptador):

| Métrica | Base | Adaptador |
|---|---|---|
| Tareas cerradas con llamada de finalización | 0,849 | 0,973 |
| Negativas en tareas no bloqueadas | 0,457 | 0,141 |
| Negativas en tareas bloqueadas sin inspección | 0,467 | 0,067 |
| Episodios con ruta descartada | 0,018 | 0,070 |
| Llamadas a herramientas por tarea | 5,19 | 8,01 |
| Tokens de finalización por tarea | 310 | 362 |

Comprobación de negativas de White Circle (900 episodios por modelo): el modelo base se negó 498 veces y la comprobación marcó el 0,657 [Wilson 0,614, 0,697]; el adaptador se negó 233 veces y la comprobación marcó el 0,322 [0,265, 0,384]. Según el verificador, el 0,831 de las negativas del base y el 0,464 de las del adaptador eran injustificadas.

Comprobación general (temperatura 0):

| Benchmark | Ítems | Base | Adaptador | Diferencia [IC 95 %] |
|---|---|---|---|---|
| IFEval, prompt-level strict | 541 | 0,8447 | 0,8373 | -0,0074 [-0,0222, +0,0074] |
| GSM8K, exact match | 1.319 | 0,9439 | 0,9416 | -0,0023 [-0,0076, +0,0023] |
| MMLU, 1.000 ítems | 1.000 | 0,776 | 0,767 | -0,009 [-0,020, +0,002] |
| BFCL, cuatro categorías de un turno | 1.000 | 0,9275 | 0,9319 | +0,0044 [-0,0031, +0,0119] |

La receta entrenada cuatro veces (semilla 42 tres veces, semilla 43 una vez) produce 0,596, 0,600, 0,562 y 0,680 en `heldout` (rango 0,118; 0,038 en semilla 42) y 0,713, 0,740 y 0,791 en `heldout-skin-only` (rango 0,078). La información sobre tau2-bench está truncada en la model card y no se dispone de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica en la información proporcionada; al ser un LoRA sobre un modelo de ~4 mil millones de parámetros, la VRAM depende de la cuantización del modelo base Qwen3-4B-Instruct-2507 (en fp16, aproximadamente 8-9 GB para los pesos del base más el adaptador; en cuantizaciones de 4 bits, considerablemente menos).
- GPU recomendadas: no especificadas en la model card; el autor menciona ejecuciones en ZeroGPU (transformers y peft) y que los resultados reportados provienen de vLLM.
- GPU de consumo: previsiblemente compatible con GPUs de consumo de gama alta (por ejemplo, RTX 4090) usando el modelo base cuantizado, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: transformers + peft, vLLM (usado para los resultados reportados) y ZeroGPU en Hugging Face Spaces.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito verificado en `heldout` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toolworlds-qwen3-4b-lora | LoRA rank 32 sobre ~4B | no disponible | 0,596 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 0,323 | Apache 2.0 | Hugging Face |
| Alternativas de agentes tool-use de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de comparación directa con el modelo base en la información proporcionada; no se documentan otras alternativas comparables de la misma categoría.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para el entorno ToolWorlds y su vocabulario de herramientas; su generalización a otros dominios de tool calling no está demostrada.
- En tareas imposibles, el rendimiento empeora respecto al base: 0,120 frente a 0,280 (-0,160), lo que indica que el adaptador tiende a actuar en escenarios que debería rechazar.
- Mayor uso de rutas descartadas: 0,070 frente a 0,018 del base, un riesgo relevante en entornos con restricciones de seguridad.
- Mayor coste por tarea: 8,01 llamadas a herramientas y 362 tokens de finalización por tarea frente a 5,19 y 310 del base.
- Riesgo de alucinación inherente al modelo base; la verificación por código mitiga el problema en el entorno de evaluación, pero no en despliegues arbitrarios.
- Idiomas: solo inglés declarado; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507, cuyos términos deben respetarse por separado.
- La variabilidad entre semillas de entrenamiento es significativa (rango de 0,118 en `heldout`), por lo que los resultados pueden variar con reentrenamientos.
- La información sobre tau2-bench está truncada en la model card; no se dispone de esos resultados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chanjoongx/toolworlds-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Toolkit Halo: https://github.com/whitecircle/halo
- Código de entrenamiento: https://github.com/chanjoongx/halo/tree/work
- Demo y writeup: https://huggingface.co/spaces/chanjoongx/toolworlds-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/chanjoongx/toolworlds-train
- Dataset de evaluación: https://huggingface.co/datasets/chanjoongx/toolworlds-eval
- Dataset de evidencias: https://huggingface.co/datasets/chanjoongx/toolworlds-evidence
