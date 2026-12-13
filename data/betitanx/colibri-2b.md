# betitanx/Colibri-2B

## Resumen

Colibri-2B es un adaptador LoRA desarrollado por Artinos sobre el modelo base Qwen3.5-2B de Qwen Team. No es un modelo generativo de propósito general: es un modelo de decisión que recibe un estado, una instrucción y un conjunto de opciones nombradas, y puntúa los marcadores de vocabulario asignados a cada opción para seleccionar la más adecuada. Está entrenado para tareas de decisión estructurada como selección de intención, elección de herramienta, lectura comprensiva, inferencia y detección de peticiones fuera de alcance.

El modelo se presenta como entrada en la competición White Circle Halo y se distribuye con licencia Apache 2.0. Soporta inglés y portugués brasileño. Su relevancia radica en que aborda un problema concreto —la decisión entre opciones discretas con probabilidades calibrables— en lugar de la generación libre de texto, lo que lo hace adecuado para integrarse en pipelines de agentes y sistemas de enrutamiento.

El adaptador se entrenó sobre 268.803.035 tokens nativos de entrada y se seleccionó entre cuatro continuaciones comparadas en una RTX PRO 6000. El repositorio incluye el backbone congelado de Qwen3.5-2B, el adaptador entrenado, un runner de inferencia y artefactos de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-2B) con adaptador LoRA para puntuación de opciones |
| Parametros totales | No disponible (backbone Qwen3.5-2B + adaptador LoRA; el tamaño del adaptador no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), portugués brasileño (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + backbone Qwen en safetensors |

## Arquitectura y entrenamiento

Colibri-2B es un adaptador LoRA (PEFT) montado sobre un backbone Qwen3.5-2B congelado. En lugar de generar texto libre, el modelo puntúa los marcadores de vocabulario correspondientes a las opciones proporcionadas en la entrada, devolviendo la clave seleccionada y las probabilidades de cada opción. Para campos booleanos devuelve la probabilidad de verdadero. El runner público (`decide.py`) gestiona entradas de texto.

El entrenamiento comenzó con una penalización de evidencia sobre el backbone congelado y continuó con etapas que cubrieron intención, selección de herramienta, lectura, inferencia y peticiones fuera de alcance. El linaje seleccionado procesó 268.803.035 tokens nativos de entrada. El corpus inicial contenía 888.200 decisiones, con fuentes como Procedural Pile, PRESTO, HH-RLHF, WANLI, VitaminC, Taskmaster, MultiEURLEX y DROP. El proyecto registra revisiones de fuente, créditos de creadores y términos de licencia por subconjunto. Se compararon cuatro continuaciones en una RTX PRO 6000 y se liberó la que lideró el panel de retención de seis tareas y la comparación de 15 slices.

## Capacidades

- Decisión entre opciones discretas: recibe un estado, una instrucción y un conjunto de opciones con criterios, y devuelve la opción seleccionada con probabilidades.
- Evaluación de answerability: determina si un pasaje contiene información suficiente para responder (mejora destacada en el slice SQuAD 2.0).
- Selección de intención y de herramienta: entrenado explícitamente en etapas de intención y tool selection.
- Inferencia lógica simple y aplicación de reglas condicionales sobre etiquetas observadas.
- Detección de peticiones fuera de alcance (out-of-scope).
- Campos booleanos: devuelve la probabilidad de verdadero mediante el campo `noul` (también aceptado como `boolean`).
- Multilingüe limitado a inglés y portugués brasileño.
- No dispone de generación de texto libre, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: el modelo clasifica la intención del usuario entre un conjunto predefinido de opciones, devolviendo probabilidades que permiten aplicar umbrales de confianza calibrados.
- Selección de herramienta en agentes: dado un estado y una instrucción, elige qué herramienta o función invocar entre las opciones disponibles, integrándose en pipelines de function calling.
- Verificación de answerability en sistemas RAG: decide si el contexto recuperado contiene información suficiente para responder antes de generar una respuesta, reduciendo alucinaciones.
- Moderación y filtrado de alcance: detecta peticiones fuera de alcance y las deriva a un flujo alternativo o a un rechazo controlado.
- Aplicación de reglas de negocio: evalúa condiciones sobre etiquetas o estados observados (por ejemplo, asignar una categoría según reglas condicionales) y devuelve la decisión con probabilidad.
- Clasificación binaria con umbral calibrable: usando el campo booleano, decide sí/no sobre criterios definidos, con calibración sobre ejemplos etiquetados del dominio objetivo.
- Evaluación de lectura comprensiva: determina si una respuesta es inferible de un pasaje, útil en pipelines de control de calidad de datos.

## Benchmarks y rendimiento

| Medición | Colibri-2B | Comparador |
|---|---:|---:|
| Reserva de seis tareas, accuracy macro · Apple M4 | 74,77% | Qwen3.5-2B: 65,77% |
| Panel de retención de seis tareas, accuracy macro · RTX PRO 6000 | 74,81% | — |
| 15 slices históricos, media ponderada equitativa · RTX PRO 6000 | 67,56% | Nadia 1.5 Small: 53,26% |
| Slice SQuAD 2.0 answerability | 74,61% (desde 52,73% del base) | — |
| Reglas S1Arena | 53,95% | Base: 54,93% |
| Decision Index Public Text 0.3 | 29,49 (140.178 peticiones, 0 no soportadas) | — |

La evaluación en Apple M4 usó 1.184 peticiones de reserva; tres semillas de inferencia dieron las mismas elecciones. Nadia Small es un encoder de 395M parámetros incluido como referencia histórica. Jev 1.14 obtuvo 79,79% por API alojada en el panel de 15 slices.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es de 2B parámetros, por lo que en fp16 rondaría los 4-5 GB, más el adaptador. Cifra no confirmada en la información proporcionada.
- GPU recomendadas: RTX PRO 6000 (usada en evaluación), Apple M4 (evaluación en CPU/GPU integrada). Compatible con CUDA y CPU (`--device cpu` para smoke test).
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del backbone (2B), aunque no se confirma en la documentación.
- Opciones de despliegue: runner propio incluido (`decide.py`) con soporte CUDA y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Rendimiento (15 slices) | Licencia |
|---|---|---|---|---|---|
| Colibri-2B | 2B (backbone) + LoRA | Modelo de decisión | No disponible | 67,56% | Apache 2.0 |
| Qwen3.5-2B (base) | 2B | Generativo | No disponible | 65,77% (6 tareas) | Apache 2.0 |
| Nadia 1.5 Small | 395M | Encoder | No disponible | 53,26% | No disponible |
| Jev 1.14 | No disponible | No disponible | No disponible | 79,79% (API alojada) | No disponible |

## Limitaciones y advertencias

- Modelo especializado en decisión entre opciones; no genera texto libre ni mantiene conversaciones abiertas.
- Solo soporta inglés y portugués brasileño; no hay cobertura multilingüe amplia.
- Los umbrales de confianza deben calibrarse sobre ejemplos etiquetados de la tarea e idioma objetivo; las probabilidades no están calibradas de forma universal.
- Rendimiento inferior al base en reglas S1Arena (53,95% frente a 54,93%), lo que indica degradación en ese dominio específico.
- El proyecto usó los 15 slices históricos durante el desarrollo, lo que puede introducir sobreajuste a esas evaluaciones.
- El tamaño del adaptador y la longitud de contexto no se documentan, lo que dificulta planificar despliegues con requisitos estrictos.
- Riesgo de sesgo heredado del corpus de entrenamiento (Procedural Pile, HH-RLHF, WANLI, entre otros) y de las decisiones humanas presentes en los datos.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los términos de las fuentes de datos y los avisos de terceros incluidos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/betitanx/Colibri-2B
- Modelo compañero Colibri-4B: https://huggingface.co/betitanx/Colibri-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Dataset de entrenamiento: https://huggingface.co/datasets/betitanx/colibri-decision-training
- Resultados del Decision Index: https://huggingface.co/datasets/artinos/colibri-decision-index-results
- Writeup público (Space): https://huggingface.co/spaces/betitanx/colibri-decision-models
- Registros de medición: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/artifacts/selected-checkpoints.json
- Curación y atribución: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/colibri/curation/README.md
- Envío a la competición: https://github.com/betitanx/halo/blob/14a061bdc3c8f38393825895c2a66942575a990b/competition/SUBMISSION.md
- White Circle Halo Competition: https://whitecircle.com/halo/competition
