# camel-ai/opd_rl-qwen3-8b-think-sdpo-material-step400

## Resumen

opd_rl-qwen3-8b-think-sdpo-material-step400 es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por el equipo de camel-ai. No es un modelo de propósito general ni un lanzamiento ajustado para producción: es el estado en el paso 400 (de 400) de un experimento que estudia si la autodestilación con información privilegiada en el prompt del profesor (SDPO, self-distillation with privileged information) degrada el razonamiento de un modelo en dominios distintos a los de entrenamiento más de lo que lo hace GRPO. El modelo mantiene el modo thinking activo de Qwen3 y se ha entrenado sobre preguntas de opción múltiple de nivel 3 del dominio Material del benchmark SciKnowEval.

Arquitectura y tamaño son los del modelo base: un transformer denso de 8.190.735.360 parámetros, pesos en safetensors y bfloat16, con licencia Apache 2.0. El repositorio ocupa 16,4 GB. La relevancia del checkpoint es metodológica: documenta un fallo reproducible de SDPO (caída de 33 a 37 puntos frente a GRPO en los ficheros de test de Physics y Material en el paso 400) y sirve como evidencia empírica para quien investigue recetas de RL sobre modelos con razonamiento explícito.

El resultado propio del modelo es una mejora de +9,0 puntos en su dominio de entrenamiento (74,7 % frente a 65,8 % del Qwen3-8B sin entrenar), pero con un coste severo de olvido catastrófico en el resto de dominios: Physics cae de 71,3 % a 35,2 %, Chemistry de 52,9 % a 44,6 % y Biology de 33,6 % a 30,5 %. Por tanto, debe tratarse como material de análisis, no como un modelo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), modo thinking |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B con el modo thinking activado y se entrena mediante SDPO: autodestilación en la que el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta a la misma pregunta. Se generan 8 respuestas por pregunta, con learning rate 1e-5, sobre el split de entrenamiento de SciKnowEval nivel 3, dominio Material, en orden fijo de preguntas y 32 preguntas por paso. El checkpoint corresponde al paso 400 de 400.

El entrenamiento se ejecutó con Miles (SGLang + Megatron), usando el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`. La model card advierte de un posible efecto de framework: la reproducción de SDPO de verl incumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que deben considerarse efectos del orden de esas magnitudes atribuibles a la implementación. No se documentan en la información disponible el número total de tokens vistos, la composición completa del dataset ni fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, con bloques de razonamiento y respuesta solicitados por el prompt del sistema.
- Respuesta a preguntas de opción múltiple (formato A–D) sobre contenido científico.
- Razonamiento científico en los dominios de SciKnowEval (Physics, Chemistry, Material, Biology), con rendimiento desigual según el dominio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: modo thinking heredado de Qwen3; no se documentan visión ni audio.

## Casos de uso

- Análisis de olvido catastrófico en RL: usar el checkpoint como punto de comparación frente a Qwen3-8B sin entrenar para medir la degradación en dominios no vistos (Physics, Chemistry, Biology) con el mismo protocolo de evaluación de la model card.
- Reproducción de experimentos de autodestilación: servir el modelo con el fork de Miles indicado y comparar curvas de precisión por paso frente a ejecuciones GRPO sobre el mismo dataset.
- Auditoría de efectos de framework: contrastar las salidas de este checkpoint con las de la reproducción de SDPO en verl para cuantificar la variación de 5 a 8 puntos documentada.
- Estudio de longitud de respuesta: analizar la reducción de 4 a 10 veces en la longitud de las respuestas y la aparición de referencias a una solución "original" que solo vio el profesor, como indicador de fuga de información privilegiada.
- Evaluación de benchmarks científicos: ejecutar SciKnowEval con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95 para validar la metodología de evaluación del estudio.
- Docencia e investigación en técnicas de RL para LLM: emplear el checkpoint como ejemplo práctico de por qué una receta con buen resultado en dominio propio puede ser inferior a GRPO en transferencia.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 35,2 | 71,3 |
| Chemistry | 44,6 | 52,9 |
| Material | 74,7 | 65,8 |
| Biology | 30,5 | 33,6 |

En su dominio propio (Material), la mejora es de +9,0 puntos con intervalo del 95 % de [+1,1, +17,8] sobre preguntas. La conclusión del estudio asociado es que SDPO entrenado en Chemistry o Material queda 33–37 puntos por debajo de GRPO en los ficheros de test de Physics y Material en el paso 400.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo de pesos, más caché KV y activaciones; en la práctica se recomienda 24 GB o más para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para despliegue con contexto extendido; RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-sdpo-material-step400 | 8,19 B | no disponible | Material 74,7 %; Physics 35,2 % | Apache 2.0 | Hugging Face (113 descargas) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | no disponible | Material 65,8 %; Physics 71,3 % | Apache 2.0 | Hugging Face |
| Checkpoints GRPO del mismo estudio | no disponible | no disponible | 33–37 puntos por encima en Physics y Material según la model card | no disponible | Repositorio `camel-ai/opd_rl` |

## Limitaciones y advertencias

- Olvido catastrófico severo: pierde 36,1 puntos en Physics y 8,3 en Chemistry respecto al modelo base; no es apto para uso general.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: elevado en dominios no entrenados, con respuestas que mencionan una solución "original" que solo el profesor vio durante el entrenamiento.
- Longitud de respuesta muy reducida (4 a 10 veces menor), lo que puede indicar razonamiento truncado.
- Contexto e idiomas: sin datos en la información proporcionada; hereda las limitaciones de Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero el autor lo describe explícitamente como checkpoint de investigación de una sola ejecución, no como versión ajustada.
- Posible efecto de framework de 5 a 8 puntos atribuible a la implementación de Miles frente a verl.
- No se han publicado datos de tool calling, agentes ni multimodalidad para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-material-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: `camel-ai/opd_rl` en GitHub, ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/` (incluye `results/checkpoints.md`)
- Dataset con salidas crudas: `camel-ai/opd_rl` en Hugging Face
- Fork de código de entrenamiento: `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`
