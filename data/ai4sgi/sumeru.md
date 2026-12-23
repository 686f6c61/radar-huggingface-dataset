# AI4SGI/Sumeru

## Resumen

Sumeru-4B es un modelo denso de razonamiento científico desarrollado por AI4SGI en el Shanghai AI Laboratory. Se construye como un ajuste fino de Qwen3.5-4B y cubre en un único checkpoint matemáticas, física, química, biología y programación científica.

El modelo está orientado a tareas de razonamiento de varios pasos: demostraciones, derivaciones y problemas de competición, además de código científico. Su relevancia radica en que, con aproximadamente 4.660 millones de parámetros, supera a nueve modelos comparables de 4B o menos y a Qwen3.5-9B en ocho benchmarks científicos, con mejoras notables frente a su base (FrontierScience-Olympiad del 42 % al 59 %; SciCode de 11,60 a 32,51).

Incluye un modo de razonamiento explícito activado por defecto, controlable mediante el parámetro `enable_thinking`, lo que permite equilibrar calidad de respuesta y coste de generación según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (aprox. 4,66B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repositorio | 9,3 GB |
| Pipeline | text-generation (etiquetado también como image-text-to-text) |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

Sumeru-4B es un modelo transformer denso obtenido por ajuste fino de Qwen3.5-4B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card únicamente indica que el entrenamiento está orientado a razonamiento científico y matemático, y que el modelo integra matemáticas, física, química, biología y programación científica en un solo checkpoint.

La innovación destacable es el control explícito del modo de razonamiento: el modelo genera etiquetas think por defecto y permite desactivarlas con `enable_thinking=False`. La documentación recomienda mantener el razonamiento activado para demostraciones, derivaciones multi-paso y código complejo, y desactivarlo en tareas cotidianas para reducir la longitud de las respuestas. No se han publicado en la información disponible detalles sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Razonamiento científico en matemáticas, física, química y biología.
- Razonamiento matemático avanzado: demostraciones, problemas de competición (AIME, AMO) y derivaciones multi-paso.
- Programación científica: resolución de problemas de código orientado a ciencia (SciCode).
- Modo de razonamiento controlable mediante `enable_thinking` (etiquetas think activadas por defecto).
- Razonamiento lógico y de sentido común más allá de la ciencia: mejoras de +17,19 en ZebraLogic y +13,86 en BBEH Mini frente a Qwen3.5-4B.
- Generación de texto conversacional (pipeline text-generation, etiquetado conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el modo de razonamiento prolongado es afín a tareas multi-paso.
- Capacidades multilingües: no disponible.
- Capacidades de visión: el tag image-text-to-text aparece en los metadatos del Hub, pero la model card no describe capacidades multimodales; no disponible como capacidad confirmada.

## Casos de uso

- Resolución de problemas de física y matemáticas de nivel olimpiada: el modelo obtiene un 59 % en FrontierScience-Olympiad y 31,30 en HiPhO, por lo que es adecuado para asistir en problemas de competición con razonamiento activado.
- Demostraciones matemáticas formales: con el modo de razonamiento activado, puede generar pruebas paso a paso; en el benchmark Proof alcanza 31,30, por encima de Qwen3.5-9B (25,40).
- Programación científica en pipelines de investigación: con un score de 32,51 en SciCode (frente a 11,60 de Qwen3.5-4B), puede generar y depurar código de simulación, análisis numérico o procesamiento de datos científicos.
- Asistente de estudio para carreras STEM: al cubrir matemáticas, física, química y biología en un único checkpoint de 4,66B, puede desplegarse en hardware modesto para tutoría interactiva multi-turno.
- Razonamiento lógico y resolución de restricciones: la mejora de +17,19 en ZebraLogic lo hace útil para problemas de lógica combinatoria y planificación con restricciones.
- Evaluación y generación de soluciones en entornos de investigación: su rendimiento en AMO-Bench (63,00, el mejor de 17 modelos comparados) lo posiciona para tareas de matemáticas aplicadas y optimización.
- Despliegue en entornos con recursos limitados: al ser un modelo denso de 4,66B con licencia Apache-2.0, puede ejecutarse en una sola GPU consumer para prototipos de razonamiento científico.

## Benchmarks y rendimiento

Resultados publicados en la model card (FS-O = FrontierScience-Olympiad, FS-R = FrontierScience-Research, HiPhO = física, HLE = Humanity's Last Exam, Proof = demostraciones, AIME, AMO = AMO-Bench, SciCode = código científico):

| Modelo | FS-O | FS-R | HiPhO | HLE | Proof | AIME | AMO | SciCode |
|---|---|---|---|---|---|---|---|---|
| Sumeru-4B | 59,00 | 27,40 | no disponible en la tabla | no disponible en la tabla | no disponible en la tabla | no disponible en la tabla | 63,00 | 32,51 |
| Qwen3.5-4B (base) | 42,00 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 11,60 |
| Qwen3.5-9B | 55,00 | 25,70 | 31,30 | 15,80 | 25,40 | 77,50 | 34,50 | 25,50 |
| Qwen3.5-35B-A3B | 64,50 | 26,80 | 38,50 | 19,60 | 31,30 | 94,20 | 53,00 | 40,50 |
| GPT-OSS-20B | 40,75 | 25,44 | 24,63 | 7,60 | 19,11 | 80,83 | 25,00 | 34,81 |
| Inkling-2-Mini | 61,25 | 20,97 | 37,56 | 28,06 | 63,45 | 95,83 | 39,00 | 46,27 |
| Muse-Glimmer-30B | 61,75 | 30,75 | 37,61 | 18,28 | 34,29 | 91,67 | 50,00 | 42,62 |
| DRIFT-8B-Physics | 11,00 | 10,50 | 14,70 | 3,50 | 8,50 | 55,80 | 16,50 | 24,70 |
| Ministral-3-8B-R | 12,00 | 17,60 | 11,30 | 4,30 | 5,00 | 35,80 | 7,00 | 4,70 |

Notas: la model card afirma que Sumeru-4B supera a los nueve modelos comparados de 4B o menos y a Qwen3.5-9B en los ocho benchmarks, y que lidera los 17 modelos comparados en AMO-Bench con 63,00. En FrontierScience-Research obtiene 27,40, por delante de Qwen3.5-35B-A3B (26,80). Las celdas marcadas como "no disponible" corresponden a valores que no figuran en la información proporcionada; no se han inventado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos (coincide con el tamaño del repositorio), más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB (estimación basada en el número de parámetros; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) permite FP16 con margen.
- GPU consumer: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti.
- Opciones de despliegue: la model card enlaza una sección de despliegue, pero en la información disponible no se detallan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); no disponible.
- Latencia y throughput: no disponible. El modo de razonamiento activado por defecto puede generar respuestas largas y aumentar la latencia; se recomienda `enable_thinking=False` para tareas cotidianas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FS-O | SciCode | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sumeru-4B | 4,66B | no disponible | 59,00 | 32,51 | Apache-2.0 | Hugging Face, ModelScope |
| Qwen3.5-4B (base) | ~4B | no disponible | 42,00 | 11,60 | no disponible | Hugging Face |
| Qwen3.5-9B | ~9B | no disponible | 55,00 | 25,50 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 40,75 | 34,81 | no disponible | no disponible |
| Inkling-2-Mini | no disponible | no disponible | 61,25 | 46,27 | no disponible | no disponible |

Sumeru-4B destaca por ofrecer rendimiento de modelos de 9B o superiores con un tamaño de 4,66B y licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en hardware modesto. Frente a Inkling-2-Mini y Muse-Glimmer-30B, modelos de mayor tamaño, queda por detrás en SciCode y HLE, pero lidera en AMO-Bench.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de Qwen3.5-4B, puede heredar los sesgos de su modelo base.
- Riesgo de alucinación: no se cuantifica; en tareas científicas y matemáticas conviene verificar las derivaciones, especialmente con el modo de razonamiento desactivado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, por lo que no se puede garantizar un rendimiento multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft; es una de las licencias más permisivas.
- El modo de razonamiento está activado por defecto y puede producir respuestas muy largas; en producción conviene desactivarlo en tareas simples para controlar latencia y coste.
- El tag image-text-to-text sugiere capacidades multimodales, pero la model card no las describe; no asumir visión sin validación.
- El modelo está especializado en ciencia y matemáticas; para tareas generales de conversación puede no superar a modelos generalistas del mismo tamaño.
- Los benchmarks publicados son del propio autor; no se dispone de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/AI4SGI/Sumeru
- Página del proyecto: https://ai4sgi.github.io/Sumeru
- Informe técnico (arXiv): https://arxiv.org/abs/2612.22238
- Repositorio GitHub: https://github.com/AI4SGI/Sumeru
- ModelScope: https://modelscope.cn/models/AI4SGI/Sumeru
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
