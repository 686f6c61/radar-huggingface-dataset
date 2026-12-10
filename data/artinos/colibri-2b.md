# artinos/Colibri-2B

## Resumen

Colibri-2B es un adaptador LoRA sobre el modelo base Qwen3.5-2B desarrollado por Artinos en colaboración con White Circle dentro del marco Halo. No es un modelo generativo de propósito general: es un modelo de decisión que recibe un estado, una instrucción y un conjunto de opciones nombradas, y puntúa los marcadores de vocabulario asignados a cada opción para devolver la elección más probable junto con sus probabilidades. El backbone permanece congelado y solo se entrena el adaptador.

El modelo está orientado a tareas de clasificación y enrutamiento: selección de intención, elección de herramienta, lectura y respuesta a preguntas, inferencia y detección de peticiones fuera de alcance. Su mejora más destacada se produce en la decisión de si un pasaje contiene información suficiente para responder, con un salto del 52,73% al 74,61% en la porción de respuesta de SQuAD 2.0.

Es relevante porque ofrece una vía ligera (adaptador de bajo rango sobre un backbone de 2B) para construir capas de decisión deterministas y auditables en pipelines de agentes, con soporte para inglés y portugués brasileño, licencia Apache 2.0 y un runner de inferencia incluido. La documentación advierte de que la puntuación completa en el panel Decision Index Public 0.3 aún no ha sido verificada para estos pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3.5-2B con backbone congelado |
| Parametros totales | no disponible (adaptador LoRA; backbone Qwen3.5-2B de 2B parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), portugués brasileño (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre una revisión fijada (pinned revision) de Qwen/Qwen3.5-2B, cuyo backbone permanece congelado durante todo el entrenamiento. La inferencia no genera texto libre: puntúa los marcadores de vocabulario asociados a las opciones proporcionadas en la petición y devuelve la clave seleccionada con sus probabilidades, o bien la probabilidad de verdadero para campos booleanos.

El entrenamiento comenzó con una penalización de evidencia y continuó con etapas que cubrieron intención, selección de herramienta, lectura, inferencia y peticiones fuera de alcance. El linaje seleccionado procesó 268.803.035 tokens de entrada nativos. Se compararon cuatro continuaciones sobre una RTX PRO 6000 y se liberó la que lideró la familia en el panel de retención de seis tareas y en la comparación de 15 porciones. El corpus inicial contenía 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP, con registro separado de revisiones, créditos de creadores y términos de licencia por subconjunto.

## Capacidades

- Selección entre opciones nombradas: devuelve la clave elegida y las probabilidades de cada opción.
- Decisión booleana: campo `noul` (también aceptado como `boolean`) que devuelve la probabilidad de verdadero.
- Clasificación de intención y enrutamiento de peticiones.
- Selección de herramienta (tool selection) dentro de un conjunto de opciones definido.
- Lectura y respuesta a preguntas, incluida la decisión de si el pasaje contiene información suficiente (answerability).
- Inferencia sobre reglas declaradas en la instrucción, como en el ejemplo de aplicar una regla a una etiqueta observada.
- Detección de peticiones fuera de alcance.
- Capacidades multilingües limitadas a inglés y portugués brasileño.
- No soporta generación de texto libre, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Capa de decisión en agentes: dado un estado de conversación, una instrucción y un conjunto de herramientas disponibles, el modelo devuelve qué herramienta invocar y con qué probabilidad, lo que permite umbrales de confianza y fallback controlado.
- Enrutamiento de intenciones en asistentes: clasificar la petición del usuario entre un conjunto fijo de intenciones antes de derivar a un modelo generativo mayor, reduciendo coste y latencia en producción.
- Filtro de respuesta en sistemas RAG: decidir si el contexto recuperado contiene información suficiente para responder, usando la mejora documentada en la porción de answerability de SQuAD 2.0 (52,73% a 74,61%).
- Moderación de alcance: detectar peticiones fuera de alcance y derivarlas a un mensaje de rechazo o a un flujo alternativo, gracias a la etapa de entrenamiento específica para out-of-scope.
- Validación de reglas de negocio: aplicar reglas declaradas en lenguaje natural sobre etiquetas o estados observados, como en el ejemplo incluido con una regla condicional en portugués brasileño.
- Clasificación documental multilingüe: etiquetar documentos o segmentos en inglés y portugués brasileño con opciones definidas por el operador, devolviendo probabilidades calibrables por tarea.
- Pre-filtro barato antes de un LLM grande: ejecutar el adaptador en CPU o GPU consumer para descartar o preseleccionar casos antes de invocar un modelo mayor, reduciendo el coste por petición.

## Benchmarks y rendimiento

| Medicion | Colibri-2B | Comparador |
|---|---:|---:|
| Reserva de seis tareas, exactitud macro · Apple M4 | 74,77% | Qwen3.5-2B 65,77% |
| Panel de retención de seis tareas, exactitud macro · RTX PRO 6000 | 74,81% | — |
| 15 porciones históricas de benchmark, media equiponderada · RTX PRO 6000 | 67,56% | Nadia 1.5 Small 53,26% |
| Porción de answerability de SQuAD 2.0 | 74,61% | base 52,73% |
| Reglas S1Arena | 53,95% | base 54,93% |
| Panel de 15 porciones vía API alojada | — | Jev 1.14 79,79% |

La evaluación en Apple M4 usó 1.184 peticiones de reserva y tres semillas de inferencia dieron las mismas elecciones. Nadia Small es un encoder de 395M parámetros incluido como referencia histórica. El proyecto usó las 15 porciones históricas durante el desarrollo, y la puntuación completa e independiente en Decision Index Public 0.3 aún no ha sido verificada para estos pesos liberados.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al ser un adaptador sobre un backbone de 2B, la huella corresponde esencialmente al backbone más el adaptador.
- GPU recomendadas: la evaluación se realizó en una RTX PRO 6000 y en un Apple M4; el runner admite `--device cuda` y `--device cpu`.
- GPU consumer: previsiblemente viable en GPUs consumer por el tamaño del backbone de 2B, aunque no se publican cifras concretas de VRAM.
- Despliegue: el repositorio incluye un runner propio (`decide.py`) con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El runner descarga el backbone fijado en el primer uso; se puede pasar `--base-dir` para usar una copia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-2B | Adaptador LoRA sobre Qwen3.5-2B | no disponible | Modelo de decisión (elección entre opciones) | Apache 2.0 | Hugging Face (artinos y betitanx) |
| Qwen3.5-2B (base) | 2B | no disponible | Generación de texto general | según modelo base | Hugging Face |
| Nadia 1.5 Small | 395M | no disponible | Encoder de referencia histórica | no disponible | no disponible |
| Jev 1.14 | no disponible | no disponible | Evaluado vía API alojada | no disponible | API alojada |

La comparación directa con Qwen3.5-2B en la reserva de seis tareas muestra una ventaja de 9 puntos de exactitud macro para Colibri-2B. Frente a Nadia 1.5 Small, la ventaja en la media de 15 porciones es de más de 14 puntos, aunque se trata de un encoder de 395M usado como referencia histórica y no de un competidor directo. Jev 1.14 supera a Colibri en el panel de 15 porciones (79,79% frente a 67,56%) pero se evalúa por API alojada, sin pesos publicados comparables.

## Limitaciones y advertencias

- No es un modelo generativo: solo selecciona entre opciones predefinidas o devuelve una probabilidad booleana; no produce texto libre.
- Los umbrales de confianza deben calibrarse con ejemplos etiquetados de la tarea y el idioma de destino; las probabilidades no son directamente transferibles entre tareas.
- Idiomas limitados a inglés y portugués brasileño; no se documenta rendimiento en castellano.
- En las reglas S1Arena el modelo queda ligeramente por debajo del base (53,95% frente a 54,93%), lo que indica que la mejora no es uniforme en todas las tareas.
- La puntuación completa en Decision Index Public 0.3 no ha sido verificada de forma independiente para estos pesos.
- El proyecto usó las 15 porciones históricas durante el desarrollo, por lo que esas cifras no constituyen una evaluación completamente fuera de muestra.
- Riesgo de sesgo heredado del corpus de entrenamiento (Procedural Pile, HH-RLHF, WANLI, entre otros) y del backbone Qwen3.5-2B; no se documentan análisis de sesgo específicos.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los términos de las fuentes de datos y las notas de terceros incluidas en THIRD_PARTY_NOTICES.md.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artinos/Colibri-2B
- Modelo compañero Colibri-4B: https://huggingface.co/artinos/Colibri-4B
- Backbone Qwen3.5-2B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Liberación de competición (mismos pesos): https://huggingface.co/betitanx/Colibri-2B/tree/4a862fd3b302414d4f75f5c95791fa4ae11c3553
- Registros de medición: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curación y atribución de datos: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
- Envío a la competición: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/SUBMISSION.md
