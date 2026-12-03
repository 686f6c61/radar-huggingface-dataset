# camel-ai/opd_rl-qwen3-8b-think-grpo-biology-step400

## Resumen

opd_rl-qwen3-8b-think-grpo-biology-step400 es un checkpoint de investigación derivado de Qwen/Qwen3-8B mediante aprendizaje por refuerzo con GRPO. Lo publica el equipo de camel-ai como parte de un estudio sobre si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento de un modelo de razonamiento en dominios distintos al de entrenamiento, en comparación con GRPO. Este checkpoint concreto es la rama de control entrenada con GRPO sobre Biología.

El modelo parte de Qwen3-8B con el modo de pensamiento activado y se ajusta únicamente con la recompensa de respuesta correcta (8 respuestas por pregunta, learning rate 1e-6) sobre el split de entrenamiento de SciKnowEval nivel 3 de opción múltiple en Biología, con orden fijo de preguntas y 32 preguntas por paso. Se trata del paso 400 de 400, es decir, el checkpoint final del run.

Su relevancia es metodológica más que de producto: sirve para analizar cómo el RL sobre un dominio estrecho afecta a la precisión en dominios no entrenados (Física, Química, Materiales) y para documentar el fenómeno de regresión entre dominios en modelos con razonamiento explícito. No es una versión afinada para producción, sino un artefacto conservado para análisis reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Qwen3-8B) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales de la comunidad) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen3-8B: un transformer decoder-only denso de 8.190 millones de parámetros, sin mezcla de expertos. El checkpoint no modifica la arquitectura, solo los pesos mediante ajuste por RL. El entrenamiento usa GRPO con recompensa basada exclusivamente en la respuesta final correcta, 8 muestras por pregunta y learning rate 1e-6, sobre el split de entrenamiento de SciKnowEval nivel 3 de Biología (opción múltiple con opciones A-D), con orden fijo de preguntas y 32 preguntas por paso, hasta el paso 400.

El stack de entrenamiento es verl, sobre un fork de lasgroup/SDPO (commit 3175342). Los prompts siguen el formato de SciKnowEval: mensaje de sistema que solicita bloques de razonamiento y de respuesta, la pregunta con opciones y la instrucción de razonar paso a paso. El modo thinking del modelo base permanece activado durante el entrenamiento y la evaluación.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado (bloques de razonamiento y respuesta separados).
- Resolución de preguntas de opción múltiple de nivel universitario en ciencias, específicamente en el formato de SciKnowEval.
- Razonamiento científico en Biología, con transferencia parcial observada a Física, Química y Materiales.
- Soporte de conversación multi-turno vía plantilla de chat de Qwen3 con `enable_thinking=True`.
- Compatible con text-generation-inference y endpoints compatibles según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre regresión entre dominios en RL: usar este checkpoint como rama de control GRPO para comparar con los checkpoints SDPO del mismo estudio y medir la caída de precisión en dominios no entrenados.
- Reproducibilidad de experimentos de razonamiento: el checkpoint permite repetir la evaluación de SciKnowEval con 16 muestras por pregunta, temperatura 0.6, top-p 0.95 y hasta 16.384 tokens nuevos, tal como reporta la model card.
- Análisis de dinámica de entrenamiento: comparar el paso 400 con checkpoints intermedios listados en `results/checkpoints.md` para estudiar la evolución de la precisión en el dominio propio frente a los ajenos.
- Estudio de formatos de razonamiento: analizar cómo el modelo estructura los bloques de razonamiento y respuesta bajo el prompt de SciKnowEval y si el RL estrecho altera la longitud o el estilo de las cadenas de pensamiento.
- Evaluación de metodologías de RL: servir como referencia GRPO frente a SDPO en experimentos que midan si la información privilegiada del profesor mejora o degrada la generalización.
- Docencia y divulgación técnica: ejemplo concreto y reproducible de cómo un ajuste RL sobre 400 pasos y un único dominio afecta a un modelo de 8B, útil en materiales sobre evaluación de modelos.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0.6, top-p 0.95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 67.7 | 71.3 |
| Chemistry | 48.6 | 52.9 |
| Material | 64.3 | 65.8 |
| Biology | 49.1 | 33.6 |

En el dominio propio (Biología) la mejora es de +15,5 puntos (49,1 % frente a 33,6 %), con un intervalo del 95 % sobre preguntas de [−3,2, +32,2]. Según la regla del estudio, este checkpoint no cuenta para la conclusión del mismo porque no supera al modelo sin entrenar más allá del intervalo del 95 % en su propio fichero de test. En los dominios ajenos se observa una caída moderada: −3,6 en Física, −4,3 en Química y −1,5 en Materiales.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,4 GB solo para pesos, más memoria para el contexto y el KV cache; en la práctica se recomiendan 24 GB o más para inferencia cómoda con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto limitado, y en GPUs de 16 GB mediante cuantización a 8 bits o inferior (no publicada por el autor).
- Opciones de despliegue: transformers con `device_map="auto"`, text-generation-inference (tag `text-generation-inference`), y herramientas habituales de la comunidad para Qwen3 como vLLM, llama.cpp u Ollama previa conversión de pesos (no verificadas para este checkpoint).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-biology-step400 | 8,19 B | no disponible | Biología (SciKnowEval) | Apache 2.0 | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Base generalista | Apache 2.0 | Hugging Face (Qwen) |
| Checkpoints SDPO del mismo estudio | 8,19 B | no disponible | Química o Materiales | Apache 2.0 | Hugging Face (camel-ai) |

La comparación relevante es frente al Qwen3-8B sin entrenar, dado que este checkpoint es un ajuste del mismo. Frente a los checkpoints SDPO del estudio, la model card indica que, con thinking activado, SDPO entrenado en Química o Materiales queda 33-37 puntos por debajo de GRPO en los ficheros de test de Física y Materiales en el paso 400, con respuestas 4-10 veces más cortas que mencionan una solución "original" que solo vio el profesor.

## Limitaciones y advertencias

- Es un checkpoint de investigación de un único run, no una versión afinada ni validada para producción.
- El ajuste se limita a un dominio estrecho (Biología, opción múltiple de SciKnowEval) y degrada ligeramente el rendimiento en Física, Química y Materiales.
- La mejora en el dominio propio (+15,5 puntos) tiene un intervalo del 95 % amplio ([−3,2, +32,2]) y no se considera concluyente según la regla del propio estudio.
- Riesgo de alucinación y de sobreajuste al formato de prompt de SciKnowEval; fuera de ese formato el comportamiento no está caracterizado.
- No se documentan sesgos específicos ni cobertura idiomática; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni evaluado para ello; se recomienda no desplegarlo en producción sin evaluación propia.
- El modo thinking debe activarse explícitamente en la plantilla de chat; sin él, el comportamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-biology-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con las salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Fork de SDPO usado: lasgroup/SDPO, commit `3175342`
- Framework de entrenamiento: verl
