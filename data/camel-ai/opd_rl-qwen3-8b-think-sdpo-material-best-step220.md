# camel-ai/opd_rl-qwen3-8b-think-sdpo-material-best-step220

## Resumen

opd_rl-qwen3-8b-think-sdpo-material-best-step220 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo de camel-ai. No es un lanzamiento de producto, sino el punto de guardado (step 220 de 400) con mejor validación en su dominio propio dentro de un estudio sobre SDPO (self-distillation con información privilegiada en el prompt del profesor) aplicado a razonamiento con modo thinking activado. El modelo conserva la arquitectura transformer densa de Qwen3-8B y sus 8.190.735.360 parámetros, y se distribuye en safetensors con licencia Apache 2.0.

El problema que aborda es metodológico: comprobar si la autodestilización con información privilegiada degrada el razonamiento fuera del dominio de entrenamiento más que GRPO. El entrenamiento se realizó sobre preguntas de opción múltiple de nivel 3 del conjunto SciKnowEval, subdominio Material, con 32 preguntas por paso y 8 respuestas por pregunta. El resultado en dominio propio mejora (77,3 % frente a 65,8 % del Qwen3-8B sin entrenar), pero el modelo pierde de forma acusada en otros dominios científicos, lo que lo convierte en material de análisis más que en un modelo para producción.

Es relevante ahora porque documenta un fallo concreto de un método de RL aplicado a modelos de razonamiento: las respuestas se acortan entre 4 y 10 veces y mencionan una solución "original" que solo el profesor vio. Para desarrolladores e investigadores, sirve como referencia reproducible de regresión entre dominios y como ejemplo de checkpoint que no debería desplegarse fuera de su ámbito de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen3-8B en modo thinking activado, un transformer denso de 8,19 mil millones de parámetros. El ajuste se realizó con SDPO: el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta (información privilegiada), con 8 respuestas generadas por pregunta, tasa de aprendizaje de 1e-5 y 32 preguntas por paso. El conjunto de entrenamiento es el split de entrenamiento de SciKnowEval nivel 3, subdominio Material, con orden de preguntas fijo. La infraestructura fue Miles (SGLang + Megatron) sobre el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`.

El checkpoint corresponde al paso 220 de 400, seleccionado por mejor puntuación de validación en dominio propio. La model card advierte de que la reproducción de SDPO de verl dentro de Miles no cumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que deben contemplarse efectos del framework de ese orden. Es un único entrenamiento, conservado para análisis, no una versión ajustada para uso general.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con prompts que solicitan bloques de razonamiento y de respuesta.
- Respuesta a preguntas de opción múltiple (formato A–D) sobre contenido científico, especialmente del subdominio Material.
- Razonamiento científico en física, química, materiales y biología, con rendimiento desigual según el dominio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: modo thinking; no se documentan visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL sobre razonamiento: sirve como checkpoint de referencia para comparar SDPO frente a GRPO con el mismo presupuesto de entrenamiento y las mismas preguntas de SciKnowEval.
- Análisis de regresión entre dominios: permite medir la caída de precisión en física, química y biología cuando el ajuste se limita a materiales, con los cuatro ficheros de test de SciKnowEval como banco de evaluación.
- Estudio del acortamiento de respuestas: al generar salidas 4–10 veces más cortas que el modelo base, es útil para analizar cómo la destilación con información privilegiada colapsa las cadenas de razonamiento.
- Auditoría de frameworks de entrenamiento: el desajuste documentado entre Miles y verl en la reproducción de SDPO permite evaluar la sensibilidad de los resultados a la implementación.
- Docencia e investigación en métodos de autodestilización: como ejemplo didáctico de cómo la información privilegiada del profesor se filtra en las respuestas del estudiante ("solución original").
- Evaluación de protocolos de selección de checkpoints: el criterio de elegir el mejor paso en dominio propio frente a un criterio global es un caso práctico para estudiar el sobreajuste al dominio de validación.
- No se recomienda su uso en atención al cliente, generación de código en producción ni asistentes generalistas, por la degradación observada fuera de Material.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 48,3 | 71,3 | −23,0 |
| Chemistry | 48,0 | 52,9 | −4,9 |
| Material | 77,3 | 65,8 | +11,6 [+4,3, +19,3] |
| Biology | 37,8 | 33,6 | +4,2 |

El intervalo del +11,6 en Material es del 95 % sobre preguntas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16,4 GB solo de pesos, más caché KV y activaciones; con contexto largo se recomienda al menos 24 GB.
- Cuantización a 8 bits: aproximadamente 8,2 GB de pesos; a 4 bits, en torno a 4,1 GB, aunque no se documentan ficheros GGUF en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bfloat16 con contexto extendido; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 12–16 GB, siempre que se genere el formato cuantizado por cuenta propia.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están confirmados en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en SciKnowEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SDPO, Material) | 8,19 B | no disponible | Material 77,3; Physics 48,3; Chemistry 48,0; Biology 37,8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 B | no disponible | Material 65,8; Physics 71,3; Chemistry 52,9; Biology 33,6 | Apache 2.0 | Hugging Face |
| GRPO sobre Qwen3-8B (referencia del estudio) | 8,19 B | no disponible | 33–37 puntos por encima de SDPO en Physics y Material en el paso 400 | no disponible | no disponible |
| Checkpoints SDPO de Chemistry del mismo estudio | 8,19 B | no disponible | no disponible en detalle | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación relevante es con el modelo base y con la rama GRPO del mismo experimento: SDPO gana en su dominio de entrenamiento pero queda muy por debajo en física y pierde buena parte de la ventaja en química.

## Limitaciones y advertencias

- Es un checkpoint de investigación de un único entrenamiento, no una versión ajustada ni validada para producción.
- Degradación severa fuera del dominio: −23,0 puntos en Physics y −4,9 en Chemistry frente al modelo base.
- Las respuestas son 4–10 veces más cortas que las del modelo sin entrenar y casi todas mencionan una solución "original" que solo el profesor vio, señal de filtración de información privilegiada.
- Riesgo de alucinación y de razonamiento incompleto por el colapso de las cadenas de pensamiento.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el uso está orientado a prompts en inglés de SciKnowEval.
- Efectos del framework: la reproducción de SDPO en Miles incumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que parte de la variación puede atribuirse a la implementación.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo desaconseja cualquier despliegue fuera de evaluación e investigación.
- Longitud de contexto y cuantizaciones oficiales no documentadas; cualquier cuantización debe generarse y validarse por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-material-best-step220
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: `camel-ai/opd_rl` en GitHub, ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/` (con `results/checkpoints.md`)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de entrenamiento: `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`
- SciKnowEval (conjunto de evaluación): no se proporciona enlace en la información disponible
