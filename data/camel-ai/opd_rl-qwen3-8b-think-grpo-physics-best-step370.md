# camel-ai/opd_rl-qwen3-8b-think-grpo-physics-best-step370

## Resumen

opd_rl-qwen3-8b-think-grpo-physics-best-step370 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado de Qwen/Qwen3-8B con el modo de razonamiento (thinking) activado. Se trata de un ajuste mediante GRPO (Group Relative Policy Optimization) sobre el conjunto SciKnowEval de nivel 3 de la categoría Física, con el objetivo de estudiar si el auto-destilado con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento en dominios no entrenados en comparación con GRPO. El checkpoint corresponde al paso 370 de 400, seleccionado por obtener la mejor puntuación de validación en su propio dominio.

El modelo tiene 8.190.735.360 parámetros en formato safetensors (bfloat16), ocupa 16,4 GB en el repositorio y se distribuye bajo licencia Apache 2.0. No es una versión afinada para producción, sino una instantánea conservada para análisis dentro de un estudio sobre regresión entre dominios en modelos de razonamiento.

Su relevancia es metodológica: permite reproducir y auditar los resultados del experimento sobre cómo el entrenamiento con recompensa basada únicamente en la respuesta afecta a la generalización fuera del dominio de entrenamiento. La precisión en Física mejora del 71,3 % al 76,1 %, pero cae en Química, Materiales y Biología respecto al modelo base sin entrenar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros, y conserva su arquitectura intacta; el ajuste se realiza exclusivamente mediante RL. El entrenamiento emplea GRPO con recompensa basada únicamente en la respuesta correcta, 8 respuestas por pregunta, tasa de aprendizaje 1e-6 y 32 preguntas por paso, sobre el split de entrenamiento de SciKnowEval nivel 3 de Física con orden de preguntas fijo. El checkpoint publicado es el paso 370 de 400, elegido por su mejor puntuación de validación en el dominio propio.

La implementación usa verl, en el fork de xinhua de lasgroup/SDPO (commit 3175342). El experimento marco estudia si el auto-destilado con información privilegiada en el prompt del profesor (SDPO) empeora a un modelo de razonamiento frente a GRPO en dominios no entrenados. El hallazgo principal: con thinking activado, SDPO entrenado en Química o Materiales queda 33-37 puntos por debajo de GRPO en los ficheros de test de Física y Materiales en el paso 400, con respuestas 4-10 veces más cortas y casi todas mencionando una solución "original" que solo vio el profesor. Este checkpoint concreto no cuenta para la conclusión del estudio según la regla establecida (superar al modelo sin entrenar más allá del intervalo del 95 % en su propio fichero de test).

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado (bloques de razonamiento y respuesta).
- Resolución de preguntas de opción múltiple (A-D) de nivel universitario en dominios científicos.
- Razonamiento científico en Física, con rendimiento transferido parcial a Química, Materiales y Biología.
- Soporte de plantilla de chat de Qwen3 con `enable_thinking=True`.
- Generación de hasta 16.384 tokens nuevos por respuesta (configuración de evaluación del autor).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre regresión entre dominios en RL: reproducir el experimento de camel-ai para analizar cómo el entrenamiento GRPO en un dominio científico afecta al rendimiento en otros, usando este checkpoint como referencia del paso 370.
- Auditoría de metodologías de RL para razonamiento: comparar las curvas de precisión por paso y por asignatura frente al modelo base sin entrenar, con los ficheros de test de SciKnowEval.
- Estudio de estabilidad del entrenamiento: analizar por qué el mejor paso en dominio propio (370) no supera al modelo base más allá del intervalo de confianza del 95 %, lo que ayuda a diseñar criterios de selección de checkpoints.
- Evaluación de decodificación con thinking: medir el efecto de temperatura 0.6, top-p 0.95 y 16 muestras por pregunta sobre la precisión en preguntas de opción múltiple científicas.
- Reproducción de pipelines de evaluación: ejecutar el flujo de SciKnowEval con el formato de system message que pide bloques de razonamiento y respuesta, para validar resultados publicados.
- Base para experimentos comparativos SDPO vs GRPO: usar este checkpoint como rama GRPO del estudio y contrastarlo con los checkpoints SDPO del mismo repositorio de proyecto.
- Docencia e investigación en ajuste por RL: servir como ejemplo práctico de configuración GRPO con verl y recompensa basada solo en la respuesta final.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0.6, top-p 0.95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 76,1 | 71,3 |
| Chemistry | 48,7 | 52,9 |
| Material | 60,9 | 65,8 |
| Biology | 28,0 | 33,6 |

En el dominio propio (Physics), la mejora es de +4,8 puntos con un intervalo del 95 % de [−0,3, +10,0] sobre las preguntas, por lo que no supera al modelo sin entrenar más allá del intervalo. En el resto de dominios se observa una caída de entre 1,7 y 5,6 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluación a contexto completo (hasta 16.384 tokens nuevos); RTX 4090 (24 GB) puede servir en bfloat16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto limitado, o en GPUs de 16 GB mediante cuantización a 8 bits o 4 bits.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-physics-best-step370 | 8,19 B | no disponible | Apache 2.0 | GRPO sobre SciKnowEval Física | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B | 8,19 B | no disponible | Apache 2.0 | Modelo base con thinking | Hugging Face (Qwen) |
| Checkpoints SDPO del mismo estudio (camel-ai/opd_rl) | 8,19 B | no disponible | Apache 2.0 | Auto-destilado con información privilegiada | Hugging Face (camel-ai) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única ejecución, no una versión afinada para producción; el propio autor lo describe como material para análisis.
- Degrada el rendimiento respecto al modelo base en Química (−4,2), Materiales (−4,9) y Biología (−5,6) puntos porcentuales, lo que indica regresión entre dominios.
- La mejora en su dominio propio no es concluyente estadísticamente: intervalo del 95 % de [−0,3, +10,0] incluye el cero.
- Riesgo de alucinación en razonamiento científico fuera del dominio entrenado, especialmente en Biología, donde la precisión cae al 28,0 %.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento se realizó sobre preguntas en inglés de SciKnowEval.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su rendimiento en producción sería inferior al del base en la mayoría de dominios.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que las requieran.
- El formato de prompt esperado es específico (system message con bloques de razonamiento y respuesta, opciones A-D y "Please reason step by step"), lo que limita su uso fuera de ese esquema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-physics-best-step370
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Fork de SDPO usado: https://github.com/lasgroup/SDPO (fork de xinhua, commit 3175342)
- Framework de RL: https://github.com/volcengine/verl
