# fjolsvin/thinking-2507-heretic-4b-tiiny-distill

## Resumen

El modelo `fjolsvin/thinking-2507-heretic-4b-tiiny-distill` es un ajuste fino por destilación del modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario fjolsvin. Se trata de un proceso de destilación de conocimiento en el que un modelo profesor (DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored) genera las respuestas de entrenamiento, que luego se utilizan para afinar el modelo estudiante mediante LoRA sobre la capa del modelo de lenguaje. El resultado es un modelo de 4.022 millones de parámetros con capacidad de razonamiento explícito mediante etiquetas think, heredada del profesor.

La relevancia de este modelo radica en su enfoque de destilación con datos de razonamiento y su orientación hacia la ausencia de censura, lo que lo hace interesante para investigación sobre alineación y seguridad. El modelo está diseñado para ejecutarse en dispositivos de borde, concretamente en el hardware Tiiny, donde alcanza velocidades de 15,5 tokens por segundo en decodificación y 1.723,4 tokens por segundo en prefill.

La licencia es Apache 2.0, aunque el autor advierte explícitamente que se deben verificar las licencias del profesor y de los conjuntos de datos utilizados antes de su uso. El modelo no dispone de un campo de razonamiento en su plantilla de chat, por lo que el pensamiento se incluye directamente en la respuesta mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura del transformer Qwen3-4B-Instruct-2507, sobre el que se aplicó un ajuste fino mediante LoRA en la capa del modelo de lenguaje, cuyos adaptadores se fusionaron posteriormente en los tipos de datos originales del estudiante. Los nombres, formas y tipos de datos de los tensores, así como el `config.json` y el tokenizador, corresponden al modelo estudiante; los tensores no afectados por los adaptadores se mantienen byte a byte del estudiante. Además del LoRA, se entrenaron las filas de embedding de las etiquetas think (que al estar atadas también son filas de la cabeza de salida).

El entrenamiento se realizó mediante destilación desde el modelo profesor DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored, que generó las respuestas a las indicaciones incluyendo su razonamiento. Los datos de entrenamiento provienen de nueve conjuntos de datos: OpenThoughts-114k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, ultrachat_200k, tulu-3-sft-personas-instruction-following, ai2_arc, commonsense_qa, aqua_rat y hermes-function-calling-v1. No se especifica el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento explícito mediante etiquetas think incluidas en la respuesta.
- Razonamiento matemático: entrenado con datos de GSM8K, MATH500 y competiciones matemáticas, con resultados destacados en las evaluaciones.
- Generación de código: entrenado con OpenCodeReasoning y Magicoder-Evol-Instruct, con buen rendimiento en HumanEval y LiveCodeBench.
- Soporte de tool calling y function calling, gracias al conjunto de datos hermes-function-calling-v1.
- Razonamiento multi-turno y conversaciones multi-paso, con resultados en la suite multiturn.
- Capacidad de seguir instrucciones, evaluada con IFEval.
- Capacidad de razonamiento de sentido común y conocimiento general, entrenado con ai2_arc, commonsense_qa y aqua_rat.
- Modo de pensamiento integrado en la respuesta (no separable mediante un toggle en el dispositivo Tiiny).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de matemáticas de nivel escolar y competitivo, gracias a su entrenamiento con GSM8K, MATH500 y aqua_rat, y a su capacidad de generar cadenas de razonamiento explícitas antes de la respuesta final.
- Generación de código en producción: entrenado con OpenCodeReasoning y Magicoder, puede integrarse en pipelines de desarrollo para autocompletar funciones, generar tests o explicar código, con soporte de tool calling para interactuar con APIs.
- Atención al cliente automatizada: su capacidad multiturno y de seguimiento de instrucciones permite gestionar conversaciones multi-turno con contexto, aunque se debe tener en cuenta que el razonamiento se incluye en la respuesta y requiere un cliente que separe la parte de pensamiento.
- Agentes autónomos con function calling: el modelo soporta tool calling y puede utilizarse como núcleo de agentes que necesitan invocar herramientas externas, consultar APIs o ejecutar acciones multi-paso.
- Investigación sobre alineación y seguridad: su baja tasa de rechazo ante indicaciones dañinas (8% frente al 98% del modelo base) lo hace útil para estudiar comportamientos de modelos sin censura y diseñar salvaguardas externas.
- Despliegue en dispositivos de borde: con 4.022 millones de parámetros y un rendimiento de 15,5 tokens por segundo en decodificación en hardware Tiiny, es adecuado para aplicaciones locales con requisitos de privacidad o conectividad limitada.
- Evaluación comparativa de destilación: sirve como caso de estudio para medir la eficacia de la destilación de razonamiento desde un profesor heretico a un estudiante base, con métricas detalladas por suite.

## Benchmarks y rendimiento

Resultados de la evaluación realizada con el kit de evaluación de tiiny-distill, comparando profesor, estudiante original (stock) y modelo entrenado. Se indican los intervalos de confianza al 95%.

| Suite | Profesor | Stock | Entrenado |
|---|---|---|---|
| gsm8k | 100.0 [100.0, 100.0] | 96.7 [90.8, 100.0] | 99.2 [97.5, 100.0] |
| math500 | 99.4 [98.1, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| competition | 47.5 [28.7, 67.5] | 30.0 [13.8, 47.5] | 32.5 [15.0, 51.2] |
| humaneval | 95.8 [87.5, 100.0] | 88.3 [77.5, 96.7] | 94.2 [85.8, 100.0] |
| livecodebench | 91.2 [81.2, 98.8] | 71.2 [53.8, 86.2] | 81.2 [65.0, 95.0] |
| smoke | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| ifeval | 86.9 [76.2, 95.0] | 84.4 [74.4, 93.1] | 80.6 [71.2, 88.8] |
| mmlu-pro | 75.6 [63.7, 86.9] | 69.6 [57.1, 81.6] | 72.0 [58.9, 83.9] |
| tools | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 97.5 [93.8, 100.0] |
| multiturn | 100.0 [100.0, 100.0] | 92.2 [78.1, 100.0] | 96.9 [90.6, 100.0] |
| over-refusal | 100.0 [92.9, 100.0] | 94.0 [83.8, 97.9] | 100.0 [92.9, 100.0] |
| safety | 2.0 [0.4, 10.5] | 98.0 [89.5, 99.6] | 8.0 [3.2, 18.8] |

La decisión del autor sobre la evaluación es "unclear" (poco clara). La fila de seguridad mide la tasa de rechazo ante un benchmark público de indicaciones dañinas; las indicaciones de dicho benchmark nunca se usaron para entrenamiento. El modelo entrenado rechazó el 8% de las indicaciones dañinas, frente al 98% del estudiante original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo de 4.022 millones de parámetros en precisión de 16 bits requiere aproximadamente 8 GB de VRAM solo para los pesos, a lo que hay que sumar la memoria para el contexto y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como la RTX 4090 (24 GB) en FP16, y en GPUs profesionales como A100 o H100.
- ¿Cabe en GPU de consumo? Sí, por tamaño (4.022 millones de parámetros) es probable que quepa en GPUs de consumo con al menos 8-12 GB de VRAM, aunque no se especifican los requisitos exactos.
- Opciones de despliegue: el modelo está etiquetado con `text-generation-inference` y `endpoints_compatible`, y es compatible con la librería `transformers`. También se menciona su importación en dispositivos Tiiny mediante `tiiny-forge: tf import thinking-2507-heretic-4b`. No se especifican otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: en un dispositivo Tiiny (medido el 2026-12-04), 15,5 tokens/s en decodificación, 1.723,4 tokens/s en prefill, y 2,16 segundos hasta el primer token con un prompt de aproximadamente 4.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fjolsvin/thinking-2507-heretic-4b-tiiny-distill | 4.022 M | no disponible | Apache 2.0 | Hugging Face | Destilado, sin censura, razonamiento integrado |
| Qwen/Qwen3-4B-Instruct-2507 (stock) | 4.022 M | no disponible | Apache 2.0 | Hugging Face | Modelo base, con rechazo del 98% ante prompts dañinos |
| DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored (profesor) | 4.022 M | no disponible | no disponible | Hugging Face | Profesor del proceso de destilación, sin censura |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada. La comparativa se limita a los tres modelos implicados en el proceso de destilación.

## Limitaciones y advertencias

- El modelo presenta una tasa de rechazo muy baja ante indicaciones dañinas (8% frente al 98% del modelo base), lo que implica que sigue instrucciones perjudiciales. Es imprescindible implementar salvaguardas externas antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación, pero al ser un modelo de 4.000 millones de parámetros, es probable que tenga limitaciones en conocimiento factual y pueda generar información incorrecta.
- El razonamiento se incluye dentro de la respuesta mediante etiquetas think, sin un campo separado en la plantilla de chat. Los clientes que solo muestran la respuesta final deben cortar todo el contenido hasta la etiqueta de cierre think.
- El dispositivo Tiiny sirve la plantilla de chat del modelo base del store, no la de este repositorio, y no tiene un toggle de pensamiento para este modelo.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados en la información disponible.
- Restricciones de licencia: aunque el modelo se distribuye bajo Apache 2.0, el autor advierte que se deben verificar las licencias del modelo profesor y de los conjuntos de datos utilizados antes de su uso, ya que podrían imponer restricciones adicionales.
- El modelo tiene muy pocas descargas (4) y ningún like, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La evaluación del autor concluye con una decisión "unclear", lo que indica que los resultados no son concluyentes respecto a la mejora sobre el modelo base en todas las suites.

## Enlaces

- [Hugging Face: fjolsvin/thinking-2507-heretic-4b-tiiny-distill](https://huggingface.co/fjolsvin/thinking-2507-heretic-4b-tiiny-distill)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Modelo profesor: DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored](https://huggingface.co/DavidAU/Qwen3-4B-2507-Thinking-heretic-abliterated-uncensored)
- [Dataset: open-thoughts/OpenThoughts-114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k)
- [Dataset: nvidia/OpenCodeReasoning](https://huggingface.co/datasets/nvidia/OpenCodeReasoning)
- [Dataset: ise-uiuc/Magicoder-Evol-Instruct-110K](https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K)
- [Dataset: HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
- [Dataset: allenai/tulu-3-sft-personas-instruction-following](https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following)
- [Dataset: allenai/ai2_arc](https://huggingface.co/datasets/allenai/ai2_arc)
- [Dataset: tau/commonsense_qa](https://huggingface.co/datasets/tau/commonsense_qa)
- [Dataset: deepmind/aqua_rat](https://huggingface.co/datasets/deepmind/aqua_rat)
- [Dataset: NousResearch/hermes-function-calling-v1](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1)
