# camel-ai/opd_rl-qwen3-8b-think-sdpo-chemistry-best-step390

## Resumen

opd_rl-qwen3-8b-think-sdpo-chemistry-best-step390 es un checkpoint de investigación publicado por camel-ai (grupo de investigación en agentes y sistemas multiagente) sobre el modelo base Qwen3-8B de Alibaba, con el modo de razonamiento (thinking) activado. No es un lanzamiento afinado para producción, sino un artefacto experimental del proyecto opd_rl, cuyo objetivo es medir si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el razonamiento de un modelo en dominios distintos a los del entrenamiento en comparación con GRPO.

El checkpoint corresponde al paso 390 de 400 de un entrenamiento SDPO sobre el nivel 3 de SciKnowEval en la asignatura de Química. En su dominio de entrenamiento mejora de forma clara la precisión (76,7 % frente a 52,9 % del Qwen3-8B sin entrenar), pero el hallazgo central del estudio es negativo: el modelo pierde entre 33 y 37 puntos frente a GRPO en los ficheros de Física y Materiales, y sus respuestas son entre 4 y 10 veces más cortas, mencionando en casi todos los casos una solución "original" que solo el profesor vio.

Es relevante ahora porque documenta un modo de fallo concreto de la autodestilación con información privilegiada en modelos con cadena de pensamiento: sobreajuste al formato y al contenido del profesor, colapso de la longitud de razonamiento y transferencia negativa entre dominios. Con 8.190.735.360 parámetros y licencia Apache 2.0, sirve como referencia reproducible para quien investigue RL sobre modelos de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 16,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros, y conserva su arquitectura intacta: el entrenamiento solo modifica los pesos mediante RL. El método es SDPO (self-distillation con información privilegiada): el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta, con 8 respuestas generadas por pregunta y una tasa de aprendizaje de 1e-5. Los datos son preguntas de elección múltiple de nivel 3 de SciKnowEval en Química (split de entrenamiento), con orden de preguntas fijo y 32 preguntas por paso; el checkpoint del paso 390 es el que obtuvo la mejor validación en su propio dominio.

La infraestructura de entrenamiento es Miles (SGLang + Megatron), sobre el fork Michaelsqj/miles, rama sdpo, commit 4d2a37f3. La model card advierte de un posible efecto de framework: la reproducción de SDPO de verl no cumplió la regla pre-registrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que deben considerarse efectos de esa magnitud atribuibles al framework. No se documentan detalles sobre volumen total de tokens, composición del dataset más allá de la asignatura ni fases de RLHF/DPO adicionales.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con bloques de razonamiento y respuesta según el formato solicitado por SciKnowEval (etiquetas reasoning y answer).
- Resolución de preguntas de elección múltiple (opciones A–D) con razonamiento explícito.
- Razonamiento científico en Química, dominio en el que fue entrenado.
- Capacidades heredadas del Qwen3-8B base (código, matemáticas, multilingüismo), aunque la model card no las valida para este checkpoint y el entrenamiento puede haberlas degradado.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato de respuesta observado es corto y poco exploratorio.
- Capacidades especiales: modo thinking activable mediante `enable_thinking=True` en la plantilla de chat; no hay visión ni audio.

## Casos de uso

- Investigación sobre métodos de RL para modelos de razonamiento: replicar la comparación SDPO frente a GRPO en dominios fuera del entrenamiento, usando este checkpoint como evidencia del colapso de longitud y de la transferencia negativa.
- Análisis de colapso de cadena de pensamiento: estudiar por qué las respuestas son 4–10 veces más cortas y por qué mencionan una solución "original" que solo el profesor vio, comparando las salidas crudas publicadas en el dataset camel-ai/opd_rl.
- Evaluación de sobreajuste a formato: medir hasta qué punto el modelo reproduce el esquema de razonamiento del profesor en lugar de razonar de forma autónoma.
- Reproducción de experimentos con Miles: servir como referencia para validar la implementación de SDPO en el fork Michaelsqj/miles y detectar efectos de framework.
- Benchmarking de robustez entre dominios: usar los cuatro ficheros de SciKnowEval (Física, Química, Materiales, Biología) como prueba de transferencia y calibrar metodologías de evaluación con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95.
- Docencia y divulgación técnica: ejemplo didáctico de cómo una mejora del 23,9 puntos en el dominio propio puede convivir con caídas de más de 40 puntos en dominios vecinos.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines de agentes: el checkpoint no está afinado para esas tareas y el entrenamiento degrada el razonamiento general.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 26,8 | 71,3 |
| Chemistry | 76,7 | 52,9 |
| Material | 22,2 | 65,8 |
| Biology | 33,0 | 33,6 |

En su dominio propio (Chemistry), la mejora es de +23,9 puntos (intervalo del 95 %: +17,4 a +30,4 sobre las preguntas). El estudio concluye que, con thinking activado, SDPO entrenado en Química o Materiales queda 33–37 puntos por debajo de GRPO en los ficheros de Physics y Material en el paso 400, ya en su mejor paso de dominio propio.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,4 GB en bfloat16 (tamaño del repo en safetensors); en cuantización de 8 bits bajaría a unos 8–9 GB y en 4 bits a unos 4–5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB u 80 GB, H100 80 GB para bfloat16 con contexto largo; L40S 48 GB como alternativa.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con contexto moderado, y en RTX 3090/4080 mediante cuantización.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (etiqueta endpoints_compatible), vLLM y SGLang (usado en el entrenamiento). No hay GGUF publicado, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; el modo thinking con hasta 16.384 tokens nuevos implica latencias altas por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SciKnowEval Chemistry | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SDPO, paso 390) | 8,19 B | no disponible | 76,7 % | Apache 2.0 | Hugging Face, 109 descargas |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 B | contexto largo (no declarado aquí) | 52,9 % | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio | 8,19 B | no disponible | no disponible (la card solo indica que supera a SDPO en 33–37 puntos en Physics y Material) | Apache 2.0 | repo camel-ai/opd_rl |

No se dispone de datos de benchmarks de otros modelos comparables (por ejemplo, variantes de Qwen3-8B afinadas con RL) en la información proporcionada.

## Limitaciones y advertencias

- Transferencia negativa severa: caídas de 44,5 puntos en Physics y 43,6 en Material respecto al modelo sin entrenar.
- Colapso de la longitud de razonamiento: respuestas 4–10 veces más cortas que las del modelo base o las de GRPO.
- Alucinación de contexto del profesor: casi todas las respuestas mencionan una solución "original" que solo el profesor vio, un artefacto de la información privilegiada en el prompt.
- Sesgo de formato: el modelo está ajustado a las preguntas de SciKnowEval con sistema que pide bloques de razonamiento y respuesta; fuera de ese formato el comportamiento no está validado.
- Un solo run de entrenamiento, guardado para análisis y no como release afinado; no debe usarse en producción.
- Posible efecto de framework: la reproducción de SDPO de verl no cumplió la regla pre-registrada en 2 de 16 guardados (−5,5 y −7,8 puntos).
- Idiomas soportados no declarados; el entrenamiento se limita a preguntas de Química en el formato de SciKnowEval.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del checkpoint desaconseja cualquier despliegue real.
- Riesgo de alucinación elevado en dominios científicos distintos de Química, coherente con las precisiones cercanas al azar en Material (22,2 %) y por debajo del azar en Physics (26,8 % sobre cuatro opciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-chemistry-best-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta experiments/cross-dataset-regression/cross-domain-thinking-model/, con results/checkpoints.md)
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de Miles usado en el entrenamiento: https://github.com/Michaelsqj/miles (rama sdpo, commit 4d2a37f3)
- SciKnowEval: no disponible en la información proporcionada
