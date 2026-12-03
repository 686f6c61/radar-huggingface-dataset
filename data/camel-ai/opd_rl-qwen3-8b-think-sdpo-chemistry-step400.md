# camel-ai/opd_rl-qwen3-8b-think-sdpo-chemistry-step400

## Resumen

opd_rl-qwen3-8b-think-sdpo-chemistry-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado de Qwen/Qwen3-8B con el modo de razonamiento (thinking) activado. No es un lanzamiento ajustado para producción, sino el paso 400 de 400 de un único entrenamiento con SDPO (self-distillation con información privilegiada en el prompt del profesor), un método que destila el propio modelo hacia sí mismo usando una copia EMA del estudiante como profesor, con una respuesta hermana correcta incluida en el prompt del profesor. El modelo tiene 8.190.735.360 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que aborda es experimental: comprobar si la autodestilación con información privilegiada degrada el razonamiento fuera del dominio de entrenamiento más que GRPO. El entrenamiento se realizó sobre preguntas de opción múltiple de nivel 3 de SciKnowEval en la materia de Química (split de entrenamiento), con 32 preguntas por paso, 8 respuestas por pregunta y una tasa de aprendizaje de 1e-5. El checkpoint es relevante ahora como evidencia empírica reproducible: mejora su dominio propio en +24,0 puntos (76,9 % frente a 52,9 % del modelo sin entrenar) pero cae de forma drástica en Física, Material y Biología.

La conclusión del estudio al que pertenece es que, con thinking activado, SDPO entrenado en Química o Material queda 33-37 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, con respuestas entre 4 y 10 veces más cortas y casi todas mencionando una solución "original" que solo vio el profesor. Es, por tanto, un artefacto de análisis sobre regresión entre dominios, no una base recomendada para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de aproximadamente 8,19 mil millones de parámetros, y conserva su tokenizador y su plantilla de chat con `enable_thinking=True`. El ajuste se realizó con SDPO: el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta (información privilegiada), y se generan 8 respuestas por pregunta. El entrenamiento usó 32 preguntas por paso en orden fijo, tasa de aprendizaje 1e-5 y un total de 400 pasos. La infraestructura fue Miles (SGLang + Megatron), sobre el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`.

Los datos de entrenamiento son preguntas de opción múltiple de nivel 3 del dataset SciKnowEval en la materia de Química (split de entrenamiento). Los prompts siguen el formato de SciKnowEval: un mensaje de sistema que pide bloques de razonamiento y de respuesta, la pregunta con opciones A-D y la instrucción de razonar paso a paso. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni fases de RLHF o DPO adicionales. La model card advierte de un posible efecto de framework: la reproducción de SDPO de verl no alcanzó la regla preregistrada en 2 de 16 guardados (-5,5 y -7,8 puntos), por lo que deben considerarse efectos de esa magnitud atribuibles a la implementación.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con salida estructurada en bloques de razonamiento y respuesta según el formato de SciKnowEval.
- Resolución de preguntas de opción múltiple (A-D) sobre conocimiento científico, con rendimiento alto en Química dentro de su dominio de entrenamiento.
- Razonamiento multi-paso con cadenas de pensamiento explícitas, aunque la model card señala que las respuestas resultantes son entre 4 y 10 veces más cortas que las de referencia.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y multi-step reasoning autónomo: no documentadas; el entrenamiento se limita a preguntas de opción múltiple.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.
- Modo thinking activable mediante la plantilla de chat de Qwen3 (`enable_thinking=True`).

## Casos de uso

- Investigación sobre regresión entre dominios: usar el checkpoint como referencia reproducible para medir cómo SDPO con información privilegiada afecta a materias no entrenadas (Física, Material, Biología) frente a GRPO.
- Análisis de longitud de respuesta: comparar la brevedad de las salidas (4-10 veces más cortas) con las de modelos entrenados con GRPO para estudiar el efecto del profesor con información privilegiada.
- Auditoría de metodologías de autodestilación: reproducir el pipeline Miles (SGLang + Megatron) con el fork y commit indicados para validar los resultados del estudio.
- Evaluación de benchmarks científicos: ejecutar SciKnowEval nivel 3 con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95 para replicar las cifras reportadas.
- Estudio de formatos de prompt estructurado: analizar cómo el modelo sigue instrucciones de bloques de razonamiento y respuesta en preguntas de opción múltiple.
- Docencia e ilustración de fallos de generalización: mostrar en entornos académicos cómo un ajuste que mejora +24 puntos en su dominio puede perder más de 40 puntos en dominios vecinos.
- Base para experimentos controlados de RL: servir como punto de partida (step 400) para comparaciones con otros checkpoints del mismo proyecto listados en `results/checkpoints.md`.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 26,3 | 71,3 | -45,0 |
| Chemistry | 76,9 | 52,9 | +24,0 |
| Material | 26,3 | 65,8 | -39,5 |
| Biology | 27,8 | 33,6 | -5,8 |

El intervalo de confianza al 95 % para la mejora en Química es [+17,4, +30,7] sobre preguntas. El checkpoint cumple la regla del estudio para contar en su conclusión: supera al modelo sin entrenar más allá del intervalo del 95 % en su propio fichero de test. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más memoria para el contexto y la caché KV; en la práctica se recomienda al menos 24 GB para secuencias cortas y bastante más para contextos largos con hasta 16.384 tokens nuevos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bfloat16 con contexto amplio; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 pero queda muy justa con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) con contexto moderado; en GPUs de 16 GB sería necesario cuantizar, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente vLLM o SGLang, dado que el entrenamiento usó SGLang; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quimica (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-sdpo-chemistry-step400 | 8,19 B | no disponible | 76,9 % | Apache 2.0 | Hugging Face (109 descargas) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | no disponible | 52,9 % | Apache 2.0 | Hugging Face |
| GRPO sobre Qwen3-8B (referencia del estudio) | 8,19 B | no disponible | no disponible | no disponible | no disponible |

La comparación principal es contra el modelo base sin entrenar, ya que el estudio menciona GRPO como referencia pero no publica sus cifras de Química en la información disponible. En Física y Material, GRPO supera a este checkpoint en 33-37 puntos según la conclusión del experimento.

## Limitaciones y advertencias

- Regresión severa entre dominios: pierde 45,0 puntos en Física, 39,5 en Material y 5,8 en Biología respecto al modelo sin entrenar.
- Respuestas anómalamente cortas: entre 4 y 10 veces más breves que las de referencia, con menciones casi universales a una solución "original" que solo el profesor vio durante el entrenamiento.
- Es un checkpoint de investigación de una sola ejecución, conservado para análisis y no un lanzamiento ajustado; no debe usarse como base de producción.
- Posible efecto de framework: la reproducción de SDPO de verl no alcanzó la regla preregistrada en 2 de 16 guardados (-5,5 y -7,8 puntos), por lo que hay incertidumbre metodológica de esa magnitud.
- Riesgo de alucinación: no cuantificado en la información disponible, pero el patrón de referirse a una solución privilegiada sugiere respuestas poco fiables fuera del dominio entrenado.
- Idiomas soportados no documentados; el entrenamiento se limita a preguntas científicas en el formato de SciKnowEval.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue real.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-chemistry-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de Miles usado: https://github.com/Michaelsqj/miles (rama `sdpo`, commit `4d2a37f3`)
- Dataset SciKnowEval: no disponible en la información proporcionada
