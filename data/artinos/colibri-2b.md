# artinos/Colibri-2B

## Resumen

Colibri-2B es un adaptador LoRA entrenado sobre el modelo base Qwen3.5-2B, desarrollado por Artinos en el marco de la competición White Circle Halo. No es un modelo generativo convencional: su función es leer un estado, una instrucción y un conjunto de opciones con nombre, y puntuar los marcadores de vocabulario asignados a cada opción para emitir una decisión. Está especializado en tareas de decisión estructurada, como determinar si un pasaje contiene información suficiente para responder, seleccionar herramientas o clasificar intenciones.

El modelo se distribuye como adaptador PEFT (safetensors) junto con el backbone congelado de Qwen3.5-2B fijado a una revisión concreta, lo que garantiza reproducibilidad. El repositorio incluye un runner de inferencia (`decide.py`), un manifiesto de release, sumas de verificación SHA-256 y avisos de terceros. Está pensado para inglés y portugués brasileño.

Su relevancia radica en que aborda un problema práctico: convertir un LLM pequeño en un clasificador de decisiones fiable y calibrable, con mejoras medibles frente al modelo base en tareas de answerability (SQuAD 2.0 pasa de 52,73% a 74,61%). El entrenamiento procesó 268.803.035 tokens de entrada nativos y se seleccionó la mejor de cuatro continuaciones sobre una RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; backbone Qwen3.5-2B de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, pt (portugues brasileño) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + backbone safetensors |

## Arquitectura y entrenamiento

Colibri-2B es un adaptador LoRA aplicado sobre un backbone Qwen3.5-2B congelado (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`). En lugar de generar texto libre, el modelo puntúa los marcadores de vocabulario asignados a las opciones de una pregunta estructurada, devolviendo la clave seleccionada y las probabilidades de cada opción. El entrenamiento comenzó con una penalización de evidencia y avanzó por etapas que cubrieron intención, selección de herramientas, lectura, inferencia y peticiones fuera de alcance.

El corpus inicial contenía 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP. El linaje seleccionado procesó 268.803.035 tokens de entrada nativos. Se compararon cuatro continuaciones sobre una RTX PRO 6000 y se liberó la que lideró el panel de retención de seis tareas y la comparación de 15 slices. El proyecto registra revisiones de fuentes, créditos de creadores y términos de licencia por subconjunto.

## Capacidades

- Decisión estructurada sobre opciones con nombre: dado un estado, una instrucción y un conjunto de opciones, devuelve la clave elegida y las probabilidades.
- Preguntas de tipo elección (`choice`) y booleanas (`noul`/`boolean`, que devuelve la probabilidad de verdadero).
- Evaluación de answerability: determinar si un pasaje contiene información suficiente para responder.
- Selección de herramientas e identificación de intención.
- Detección de peticiones fuera de alcance.
- Capacidades multilingües limitadas a inglés y portugués brasileño.
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso en el sentido habitual; su salida es una decisión puntuada.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo clasifica la intención del usuario entre un conjunto fijo de opciones, lo que permite dirigir la petición al flujo adecuado sin invocar un LLM generativo grande.
- Verificación de answerability en pipelines RAG: antes de generar una respuesta, decide si el contexto recuperado contiene información suficiente, reduciendo respuestas no fundamentadas (mejora medida en SQuAD 2.0 del 52,73% al 74,61%).
- Selección de herramientas en agentes: dado el estado de la conversación y un catálogo de herramientas con nombre, puntúa qué herramienta corresponde ejecutar.
- Moderación y clasificación de alcance: detecta peticiones fuera de alcance y las deriva a un flujo de rechazo o escalado.
- Aplicación de reglas de negocio estructuradas: el ejemplo incluido aplica una regla condicional sobre una etiqueta observada en portugués brasileño, útil para validaciones deterministas asistidas por modelo.
- Clasificación documental multilingüe (inglés y portugués): asignación de categorías a pasajes o registros con opciones predefinidas.
- Filtrado previo en sistemas de atención al cliente: decide si una consulta es respondible con la base de conocimiento disponible antes de escalar a un humano.

## Benchmarks y rendimiento

| Medición | Colibri-2B | Comparador |
|---|---:|---:|
| Reserva de seis tareas, exactitud macro · Apple M4 | 74,77% | Qwen3.5-2B 65,77% |
| Panel de retención de seis tareas, exactitud macro · RTX PRO 6000 | 74,81% | — |
| 15 slices históricos, media equiponderada · RTX PRO 6000 | 67,56% | Nadia 1.5 Small 53,26% |
| SQuAD 2.0 answerability | 74,61% | base 52,73% |
| S1Arena rules | 53,95% | base 54,93% |
| Decision Index Public Text 0.3 | 29,49 | — |
| 15 slices, referencia por API | — | Jev 1.14 79,79% |

La evaluación en Apple M4 usó 1.184 peticiones de reserva; tres semillas de inferencia dieron las mismas elecciones. El Decision Index Public Text 0.3 se evaluó sobre 140.178 peticiones con 0 no soportadas. Nadia Small es un encoder de 395M de parámetros incluido como referencia histórica.

## Requisitos de hardware

- El adaptador LoRA es ligero, pero la inferencia requiere cargar el backbone Qwen3.5-2B completo.
- VRAM estimada: no disponible de forma explícita; un backbone de 2B en fp16 requiere del orden de 4-5 GB, más overhead del runner (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor evaluó en RTX PRO 6000 y Apple M4; también soporta `--device cpu` para pruebas de humo.
- Cabe en GPU de consumo (por ejemplo, RTX 4090) con holgura para un modelo de 2B, aunque el autor no publica cifras de VRAM.
- Despliegue: runner propio `decide.py` con `requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (15 slices) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colibri-2B | LoRA sobre 2B | no disponible | 67,56% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | 65,77% (seis tareas) | Apache 2.0 | Hugging Face |
| Nadia 1.5 Small | 395M (encoder) | no disponible | 53,26% | no disponible | referencia histórica |
| Jev 1.14 | no disponible | no disponible | 79,79% (por API) | no disponible | API hosted |
| Colibri-4B | LoRA sobre 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: solo emite decisiones puntuadas sobre opciones predefinidas; no sirve para generación de texto, código ni razonamiento abierto.
- Los umbrales de confianza deben calibrarse con ejemplos etiquetados de la tarea y el idioma objetivo.
- Cobertura lingüística limitada a inglés y portugués brasileño.
- En S1Arena rules el modelo queda por debajo del base (53,95% frente a 54,93%), lo que indica degradación en algunas tareas.
- El Decision Index Public Text 0.3 arroja 29,49, muy por debajo de Jev 1.14 (79,79%), lo que sugiere brecha frente a alternativas en ese panel.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración errónea en las probabilidades de opción.
- Sesgos heredados del backbone Qwen3.5-2B y del corpus de entrenamiento (Procedural Pile, HH-RLHF, etc.).
- Aunque la licencia es Apache 2.0, deben respetarse los avisos de terceros y las licencias por subconjunto de datos documentadas en `THIRD_PARTY_NOTICES.md`.
- El proyecto usó los 15 slices históricos durante el desarrollo, por lo que esos resultados pueden estar optimizados y no reflejar generalización a datos nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artinos/Colibri-2B
- Modelo companion Colibri-4B: https://huggingface.co/artinos/Colibri-4B
- Modelo base Qwen3.5-2B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Dataset de entrenamiento: https://huggingface.co/datasets/betitanx/colibri-decision-training
- Resultados del Decision Index: https://huggingface.co/datasets/artinos/colibri-decision-index-results
- Writeup público de la competición: https://huggingface.co/spaces/betitanx/colibri-decision-models
- Registros de medición (checkpoints seleccionados): https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curación y atribución: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
- Envío a la competición: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/SUBMISSION.md
- White Circle Halo Competition: https://whitecircle.com/halo/competition
