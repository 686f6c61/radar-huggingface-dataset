# camel-ai/opd_rl-qwen3-8b-think-sdpo-physics-step400

## Resumen

opd_rl-qwen3-8b-think-sdpo-physics-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado de Qwen/Qwen3-8B con el modo de razonamiento (thinking) activado. No es un modelo pensado para producción, sino el paso 400 de 400 de un único experimento de aprendizaje por refuerzo mediante SDPO (self-distillation con información privilegiada en el prompt del profesor), aplicado sobre preguntas de nivel 3 de tipo test del dominio de Física del conjunto SciKnowEval.

El objetivo del estudio es determinar si la autodestilación con información privilegiada degrada el razonamiento del modelo en dominios distintos a los de entrenamiento más que GRPO. El resultado de este checkpoint es negativo en su propio dominio: la precisión en Física cae al 61,1 % frente al 71,3 % del Qwen3-8B sin entrenar, con un intervalo del 95 % de [−20,2, −0,5] puntos. Por ello, el autor lo marca explícitamente como no válido para extraer la conclusión del estudio.

El modelo conserva la arquitectura y el tamaño del base (8.190.735.360 parámetros, aproximadamente 8B) y se distribuye en safetensors con licencia Apache 2.0. Su interés es fundamentalmente metodológico: sirve para reproducir y auditar el comportamiento de SDPO frente a GRPO en escenarios de generalización cruzada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen3-8B soporta contextos largos; la generacion del estudio usa hasta 16.384 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer decoder-only de unos 8B parámetros, con el modo thinking activado mediante `enable_thinking=True` en la plantilla de chat. El ajuste se realiza con SDPO (self-distillation), donde el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta que el estudiante no ve. Se generan 8 respuestas por pregunta, con learning rate de 1e-5, sobre el split de entrenamiento de preguntas de opción múltiple de nivel 3 de Física de SciKnowEval, en orden fijo y con 32 preguntas por paso. El checkpoint corresponde al paso 400 de 400.

El entrenamiento se ejecutó con Miles (SGLang + Megatron), usando el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`. El autor advierte que la reproducción de SDPO de verl incumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que deben considerarse posibles efectos de framework de ese orden. No se documentan en la información disponible detalles sobre volumen total de tokens, composición del dataset más allá de SciKnowEval-Física, ni uso de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado (bloques `reasoning` y `answer` según el formato de SciKnowEval).
- Resolución de preguntas de opción múltiple (A–D) de contenido científico, particularmente en Física, aunque con degradación respecto al base.
- Razonamiento de múltiples pasos con cadenas largas: el estudio permite hasta 16.384 tokens nuevos por respuesta.
- Conversación multi-turno mediante plantilla de chat de Qwen3 (`apply_chat_template`).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de RL para investigación: el checkpoint permite replicar la comparación SDPO frente a GRPO en dominios científicos y verificar la caída de precisión documentada en Física y en los dominios cruzados.
- Auditoría de metodología de autodestilación: útil para analizar por qué las respuestas del modelo son entre 4 y 10 veces más cortas y por qué casi todas mencionan una solución "original" que solo vio el profesor.
- Estudio de generalización cruzada: sirve para medir la transferencia (o su ausencia) a los ficheros de Química, Materiales y Biología, con precisiones de 41,2 %, 44,9 % y 28,9 % respectivamente.
- Análisis de efectos de framework: al haberse entrenado con un fork concreto de Miles, permite contrastar diferencias de implementación de SDPO frente a verl en rangos de 5 a 8 puntos.
- Generación de datos de evaluación científica: las salidas crudas están publicadas en el dataset `camel-ai/opd_rl`, lo que facilita construir pipelines de comparación de respuestas razonadas.
- Docencia e investigación sobre alineamiento: como ejemplo práctico de cómo una señal de destilación con información privilegiada puede degradar el rendimiento en el propio dominio de entrenamiento, es útil en cursos y seminarios de RL para LLM.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que es un checkpoint de investigación con rendimiento inferior al base.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, con 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 61,1 | 71,3 |
| Chemistry | 41,2 | 52,9 |
| Material | 44,9 | 65,8 |
| Biology | 28,9 | 33,6 |

En Física, el cambio respecto al base es de −10,2 puntos con intervalo del 95 % de [−20,2, −0,5] sobre preguntas. El autor indica que este checkpoint no cuenta para la conclusión del estudio porque no supera al modelo sin entrenar más allá del intervalo del 95 % en su propio fichero de test.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados y 40-80 GB para contextos cercanos a 16.384 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para servicio con contextos largos; L40S o RTX 6000 Ada para inferencia en bfloat16 con contexto reducido.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto limitado, y en RTX 3090/4080 mediante cuantización de 8 o 4 bits (no documentada oficialmente en el repo).
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están documentados para este checkpoint, aunque al ser un Qwen3-8B estándar en safetensors deberían ser viables con conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SciKnowEval-Physics | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-sdpo-physics-step400 | 8,19B | no disponible | 61,1 % | Apache 2.0 | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B (base, thinking on) | ~8B | no disponible en la informacion | 71,3 % | Apache 2.0 | Hugging Face (Qwen) |
| Variantes SDPO entrenadas en Chemistry o Material (mismo estudio) | ~8B | no disponible | 33-37 puntos por debajo de GRPO en Physics y Material | Apache 2.0 | Repositorio `camel-ai/opd_rl` |
| GRPO sobre Qwen3-8B (referencia del estudio) | ~8B | no disponible | Superior a SDPO en dominios cruzados según el hallazgo del experimento | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación de una sola ejecución, no una release ajustada; el propio autor lo describe como material para análisis.
- Degrada el rendimiento frente al modelo base en todos los ficheros evaluados, incluido el dominio de entrenamiento (Física: −10,2 puntos).
- Las respuestas son entre 4 y 10 veces más cortas que las del modelo sin entrenar y casi todas aluden a una solución "original" que solo el profesor pudo ver, lo que indica un artefacto de destilación.
- Posibles efectos de framework: la reproducción de SDPO en verl incumplió la regla preregistrada en 2 de 16 guardados con desviaciones de −5,5 y −7,8 puntos.
- Riesgo de alucinación no cuantificado en la información disponible, pero el patrón de respuestas abreviadas y referencias a información privilegiada sugiere razonamientos poco fiables.
- Idiomas soportados no documentados; el entrenamiento se limita a preguntas en inglés de SciKnowEval.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero su rendimiento inferior al base desaconseja cualquier despliegue en producción.
- No debe citarse como evidencia de la conclusión del estudio: el autor lo excluye explícitamente por no superar al modelo sin entrenar más allá del intervalo del 95 % en su propio test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-physics-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de Miles usado: https://github.com/Michaelsqj/miles (rama `sdpo`, commit `4d2a37f3`)
- SciKnowEval: no disponible en la información proporcionada.
