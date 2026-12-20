# ecogpt/humanizer-mini-9b-MLX-8bit

## Resumen

EcoGPT Humanizer Mini 9B (MLX 8-bit) es un modelo de generacion de texto de 9.000 millones de parametros, de arquitectura densa basada en Qwen/Qwen3.5-9B, especializado en una unica tarea: reescribir borradores de texto para que suenen a escritura humana manteniendo voz, registro, estructura y datos factuales. Lo desarrollan Karsten Palmer (@karsten-ml) y EcoGPT, y se obtiene por destilacion del modelo profesor ecogpt/humanizer-v195b (122.600 millones de parametros, derivado a su vez de Mistral-Large-Instruct-2411).

Su relevancia practica es que comprime la funcion de "humanizacion" de un profesor de 122,6B en un estudiante de 9B que, segun la evaluacion del autor, iguala o supera al profesor en la suite de pruebas interna (53,1 % frente a 48,4 % de aprobados conjuntos DualDet) y mejora la fidelidad mecanica (67,2 % frente a 53,1 %), con una retencion de numeros del 98,6 %. Esta version concreta esta cuantizada a 8 bits en formato MLX para ejecutarse en Apple Silicon.

El modelo usa una plantilla ChatML directa sin etiquetas think, de modo que devuelve la reescritura en un unico paso, y esta pensado para despliegues ligeros en Mac con 16 GB de memoria unificada o en GPU de 8 GB de VRAM mediante las variantes GGUF y FP8 de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B), destilado del profesor ecogpt/humanizer-v195b |
| Parametros totales | 9B (dato del autor; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existen variantes FP8, GGUF, MLX 4-bit y pesos sin cuantizar en la familia |
| Idiomas soportados | en (ingles) |
| Licencia | other / MRL-0.1 (Mistral AI Research License, solo investigacion y uso no comercial) |
| Formato de pesos | safetensors (formato MLX), tamano de repo 9,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros con la arquitectura de Qwen/Qwen3.5-9B (licencia Apache 2.0) como estudiante. Sobre esa base se ha destilado el comportamiento de ecogpt/humanizer-v195b, un profesor de 122,6B derivado de Mistral-Large-Instruct-2411, para la tarea de reescritura estilo humano en un solo paso. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la destilacion de una tarea muy especifica de un modelo de 122,6B a uno de 9B con preservacion de fidelidad mecanica (longitud, numeros, fechas, citas, encabezados y hedge verbs). El modelo emplea una plantilla ChatML directa sin etiquetas think, lo que elimina la fase de razonamiento previo y reduce la latencia en inferencia de un solo paso. La evaluacion del autor se realiza con ecogpt/dualdet-v3-9b como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no con las API reales de terceros.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana, conservando voz, registro y punto de vista.
- Preservacion de estructura: parrafos, listas numeradas o con vinetas, encabezados de memo o seccion.
- Preservacion de datos factuales: nombres propios, numeros, fechas, citas directas, URL y placeholders.
- Control de longitud: el autor reporta una ratio de longitud mediana de 0,998x respecto al original.
- Instrucciones de salvaguarda y hedge verbs verbatim, segun el prompt recomendado.
- Generacion de texto en ingles unicamente.
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- No dispone de modo de razonamiento explicito (sin etiquetas think).

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo transforma borradores generados por IA en textos con tono humano manteniendo encabezados, cifras y fechas, gracias a su retencion de numeros del 98,6 %.
- Edicion de ensayos academicos: estudiantes o editores pueden pasar un borrador por el modelo para ajustar el estilo sin alterar citas ni datos, con la advertencia de que la licencia MRL restringe el uso comercial.
- Produccion editorial de explicaciones tecnicas: el modelo conserva URL, placeholders y terminos tecnicos verbatim, lo que facilita integrarlo en un pipeline de publicacion de documentacion.
- Localizacion de estilo en ingles: al mantener registro y punto de vista, sirve para adaptar textos de un registro formal a uno conversacional sin reescribir el contenido.
- Despliegue local en Mac: con 8 bits MLX y 9,5 GB de repo, cabe en un Mac de 16 GB de memoria unificada para flujos de reescritura por lotes sin conexion.
- Evaluacion de detectores de IA: el modelo se ha evaluado contra un sustituto calibrado de GPTZero y Pangram, por lo que puede usarse en investigacion para medir la robustez de detectores frente a reescrituras humanizadas.
- Prototipado de asistentes de escritura: la plantilla ChatML directa sin etiquetas think permite respuestas inmediatas en vLLM, llama.cpp, Ollama, LM Studio y MLX.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores escritos por IA estrictamente disjuntos, pasada unica (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no API reales) y comprobaciones mecanicas automaticas:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher v195b-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| Mini 9B (MLX 8-bit) | 34/64 (53,1 %) | 52/64 (81,2 %) | 34/64 (53,1 %) | 67,2 % | 32,8 % | 0,998x | 0,986 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la variante de 9B corre en 8 GB de VRAM o en un Mac de 16 GB de memoria unificada; el repo MLX 8-bit ocupa 9,5 GB.
- GPU recomendadas: no hay recomendaciones especificas del autor; por tamano, la variante MLX esta orientada a Apple Silicon, y las variantes FP8 y GGUF a GPU NVIDIA consumer de 8 GB o superiores.
- Cabe en GPU consumer: si, en tarjetas de 8 GB de VRAM con las variantes cuantizadas (GGUF, FP8) y en Mac de 16 GB con MLX.
- Opciones de despliegue: MLX (mlx-lm), vLLM, llama.cpp, Ollama y LM Studio, segun la model card.
- Latencia y throughput estimados: no disponible.
- Parametros de decodificacion recomendados: temperature 0,95, top_p 0,96, min_p 0,020, presence_penalty 0,08, stop tokens `["<|im_end|>", "<|endoftext|>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 9B (MLX 8-bit) | 9B | no disponible | 53,1 % (suite propia, DualDet) | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer Mini 14B | 14B | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer Mini 27B | 27B | no disponible | no disponible | MRL-0.1 (no comercial) | Hugging Face |
| Teacher EcoGPT Humanizer v195b (FP8) | 122,6B | no disponible | 48,4 % (suite propia, DualDet) | MRL-0.1 (no comercial) | Hugging Face |

No se dispone de comparativas frente a modelos humanizadores de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; el uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo no esta entrenado para otros idiomas, por lo que reescrituras en castellano no estan soportadas.
- Riesgo de alucinacion: aunque el prompt pide no inventar detalles, el modelo puede introducir cambios o afirmaciones no presentes en el borrador; la evaluacion mecanica del autor muestra una fidelidad del 67,2 %, no del 100 %.
- Los resultados de evaluacion son internos y usan un sustituto calibrado de detectores, no las API reales de GPTZero ni Pangram; no deben interpretarse como tasas de evasion verificadas.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Modelo de tarea unica: no es un asistente generalista ni soporta tool calling, agentes o vision.
- Longitud de contexto no publicada: los borradores largos pueden requerir troceado previo.
- El modelo deriva de Mistral-Large-Instruct-2411 via el profesor, por lo que hereda las restricciones de la licencia de Mistral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit
- Profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Detector usado en evaluacion: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes de la familia: https://huggingface.co/ecogpt/humanizer-mini-9b, https://huggingface.co/ecogpt/humanizer-mini-9b-FP8, https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF, https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit, https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Licencia de Mistral AI: https://mistral.ai/contact/
