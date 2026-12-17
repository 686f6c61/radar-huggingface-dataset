# easylearning/LAM-MathDiag

## Resumen

LAM-MathDiag es un modelo multimodal denso de 27B parámetros especializado en diagnóstico de errores matemáticos con evidencia visual y feedback instruccional, desarrollado por Squirrel Ai Learning. Está construido sobre Qwen/Qwen3.8-27B y post-entrenado para examinar enunciados, diagramas y trabajo manuscrito del estudiante, fundamentando sus juicios estrictamente en evidencia visible sin fabricar pasos no observados. Emite un objeto diagnóstico estructurado de cinco campos (`answer_status`, `observed_evidence`, `first_error`, `correction`, `student_explanation`) tras deliberación con etiquetas think.

El modelo aborda un problema concreto en educación matemática: la corrección automática de ejercicios que requiere no solo detectar si una respuesta es correcta, sino localizar el primer error verificable y explicarlo de forma pedagógica al estudiante. Su relevancia actual radica en que supera a su modelo base en +22,4 puntos en la suite PRECDU Dual-Judge (72,8 frente a 50,4) y compite con modelos propietarios frontera como Claude-Fable-5.1 (73,5) o GPT-6-Astra (71,9).

Se distribuye con pesos BF16 fusionados en safetensors bajo licencia Apache 2.0, con scripts de inferencia para vLLM y transformers. El repositorio ocupa 55,6 GB y no incluye código de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (vision-language), base Qwen/Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; la configuracion de vLLM usa `--max-model-len 16384` |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; compatible con cuantizacion estandar via vLLM/transformers) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | safetensors (BF16 fusionados) |

## Arquitectura y entrenamiento

LAM-MathDiag es un modelo vision-language denso derivado de Qwen/Qwen3.8-27B, con 27,78B parámetros en el backbone de lenguaje y capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`, tag `qwen3_5`). El post-entrenamiento se orienta a una tarea específica: diagnóstico de errores matemáticos fundamentado en evidencia, con salida estructurada en JSON de cinco campos tras deliberación interna con etiquetas think.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo fue post-entrenado para inspeccionar enunciados, diagramas y trabajo manuscrito, y para fundamentar sus juicios estrictamente en evidencia visible sin fabricar pasos no observados. El repositorio incluye pesos fusionados y scripts de inferencia (`inference/`), pero no el código de entrenamiento. El despliegue recomendado usa vLLM con `--gdn-prefill-backend triton` y `--enable-prefix-caching`, lo que sugiere soporte de mecanismos de atención lineal (GDN) en el backbone.

## Capacidades

- Generación de texto y razonamiento matemático con deliberación interna (etiquetas think) antes de emitir la respuesta final.
- Procesamiento multimodal: análisis de enunciados, diagramas y trabajo manuscrito del estudiante (hasta 4 imágenes por prompt según la configuración de vLLM).
- Diagnóstico estructurado de errores: emite un objeto JSON con `answer_status`, `observed_evidence`, `first_error`, `correction` y `student_explanation`.
- Fundamentación en evidencia: el modelo está entrenado para citar pasos verbatim y señales visuales realmente visibles, evitando fabricar pasos no observados.
- Corrección pedagógica: genera explicaciones respetuosas dirigidas al estudiante, con verificación del error y una comprobación de prevención reutilizable.
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el flujo de deliberación con etiquetas think permite razonamiento interno antes de la salida.
- Modo thinking: soportado mediante `enable_thinking=True`.
- Visión: soportada (image-text-to-text). Vídeo: deshabilitado en la configuración recomendada (`"video":0`).
- Audio: no disponible.

## Casos de uso

- Corrección automática de ejercicios manuscritos: el modelo recibe la foto del trabajo del estudiante junto con el enunciado y devuelve el estado de la respuesta, la evidencia observada y el primer error verificable. Es adecuado porque está entrenado específicamente para fundamentar juicios en evidencia visual y evitar inventar pasos.
- Tutoría matemática personalizada: a partir de `student_explanation`, se puede generar feedback dirigido al estudiante que explique el error y ofrezca una comprobación de prevención reutilizable, integrándose en plataformas de aprendizaje adaptativo.
- Evaluación formativa en K-12 y universidad: procesamiento por lotes (JSONL con `--concurrency 8`) para calificar miles de ejercicios y agregar estadísticas de errores frecuentes por tema.
- Detección temprana de misconceptions: el campo `first_error` identifica el mecanismo subyacente del fallo, lo que permite a los docentes agrupar estudiantes por tipo de error y diseñar intervenciones.
- Verificación de pasos intermedios en problemas de varias etapas: el modelo analiza el trabajo completo y localiza la primera desviación verificable, útil para exámenes con puntuación parcial.
- Asistente de revisión para profesores: como segunda opinión automatizada sobre correcciones manuales, con salida JSON estructurada fácil de auditar.
- Investigación en educación matemática: la suite PRECDU y los campos estructurados permiten medir consistencia de diagnóstico y comparar con otros modelos en estudios controlados.

## Benchmarks y rendimiento

Resultados en la suite PRECDU Dual-Judge (8.718 problemas, seis benchmarks, rúbrica de seis dimensiones y 18 criterios, escala 0-100, media de dos jueces: GLM-5.3-Flash y DeepSeek-V4.1-Flash):

| Modelo | Overall | MathTrace | ErrorRadar | DrawEduMath | ScratchMath | StepVerify | TutorBench |
|---|---|---|---|---|---|---|---|
| Claude-Fable-5.1 | 73,5 | 80,9 | 79,2 | 54,9 | 75,0 | 84,0 | 78,2 |
| GPT-6-Astra | 71,9 | 80,4 | 77,6 | 53,5 | 74,7 | 78,7 | 73,5 |
| Gemini-4-Argon | 70,4 | 78,0 | 77,3 | 52,4 | 71,3 | 77,7 | 73,7 |
| Omni-Edu-27B | 50,8 | 57,3 | 58,0 | 34,4 | 52,4 | 55,2 | 46,4 |
| Qwen3.8-27B (Base) | 50,4 | 58,0 | 58,2 | 29,1 | 53,9 | 57,7 | 50,6 |
| Qwen3.5-9B | 49,0 | 52,9 | 55,1 | 34,8 | 48,9 | 57,3 | 52,9 |
| LAM-MathDiag (27B) | 72,8 | 81,1 | 78,5 | 63,0 | 69,6 | 73,1 | 74,2 |

Aspectos destacados según la model card:
- Ganancia de +22,4 puntos en overall sobre su modelo base Qwen3.8-27B (+33,9 en DrawEduMath, +23,1 en MathTrace).
- Primer puesto overall bajo el juez GLM-5.3-Flash (77,9).
- Primer puesto bajo ambos jueces en DrawEduMath (63,0, +8,1 sobre el segundo mejor) y MathTrace (81,1).
- 97,6% de aprobación humana conjunta y 100,0% de acuerdo inter-juez en la auditoría.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan aproximadamente 55,6 GB, por lo que se requiere una GPU de 80 GB para inferencia en un solo dispositivo.
- GPU recomendadas: H100 80GB o A100 80GB para despliegue en un solo dispositivo; en GPUs de 40-48 GB se recomienda tensor parallelism (`--tensor-parallel-size 2`).
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB) en BF16 sin cuantización; no se proporcionan datos de cuantización disponibles.
- Opciones de despliegue: vLLM (recomendado, con `--dtype bfloat16`, `--gpu-memory-utilization 0.88`, `--max-model-len 16384`, `--enable-prefix-caching`, `--gdn-prefill-backend triton`) y Hugging Face Transformers (`AutoModelForImageTextToText`). No se mencionan Ollama, llama.cpp ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall PRECDU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAM-MathDiag | 27,78B | No disponible (config vLLM 16384) | 72,8 | Apache 2.0 | Abierto en Hugging Face |
| Qwen3.8-27B (Base) | 27B | No disponible | 50,4 | Apache 2.0 | Abierto en Hugging Face |
| Omni-Edu-27B | 27B | No disponible | 50,8 | No disponible | No disponible |
| Qwen3.5-9B | 9B | No disponible | 49,0 | No disponible | Abierto en Hugging Face |
| Claude-Fable-5.1 | No disponible | No disponible | 73,5 | Propietaria | API propietaria |
| GPT-6-Astra | No disponible | No disponible | 71,9 | Propietaria | API propietaria |
| Gemini-4-Argon | No disponible | No disponible | 70,4 | Propietaria | API propietaria |

LAM-MathDiag es el mejor modelo abierto de la comparativa y se sitúa a 0,7 puntos del mejor propietario (Claude-Fable-5.1), superando a los demás modelos abiertos por más de 22 puntos.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación: aunque el modelo está entrenado para fundamentar juicios en evidencia visible, no se publican tasas de error ni evaluaciones de robustez fuera de la suite PRECDU.
- Sesgos conocidos: no se documentan sesgos específicos en la model card.
- La longitud de contexto real no se declara explícitamente; la configuración de vLLM sugiere 16384 tokens como valor de referencia, pero no se confirma el máximo nativo.
- No se incluye código de entrenamiento en el repositorio, lo que limita la reproducibilidad del post-entrenamiento.
- El modelo está especializado en diagnóstico matemático; su uso fuera de ese dominio no está evaluado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda de Qwen/Qwen3.8-27B y conviene verificar las condiciones del modelo base.
- El modo vídeo está deshabilitado en la configuración recomendada; el modelo está orientado a imágenes estáticas.
- La salida JSON estructurada depende de usar la plantilla de prompt recomendada (`inference/diagnose.py`) y `enable_thinking=True`; sin ella, el formato de salida puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/easylearning/LAM-MathDiag
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del autor (resultado de búsqueda, sin relación confirmada con el modelo): https://easylearning.eu/
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
