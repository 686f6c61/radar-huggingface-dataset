# camel-ai/opd_rl-qwen3-8b-think-sdpo-biology-step400

## Resumen

`opd_rl-qwen3-8b-think-sdpo-biology-step400` es un checkpoint de investigación publicado por camel-ai sobre el modelo base Qwen/Qwen3-8B, con el modo de razonamiento (thinking) activado. No se trata de un lanzamiento afinado para producción, sino de un artefacto experimental conservado para análisis: el paso 400 de 400 de un entrenamiento con SDPO (self-distillation con información privilegiada en el prompt del profesor) sobre preguntas de nivel 3 de biología del benchmark SciKnowEval. El modelo desarrolla 8.190.735.360 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El propósito del experimento es metodológico: comprobar si la autodestilización con información privilegiada (el profesor es una copia EMA del estudiante que ve una respuesta hermana correcta en su prompt) degrada el rendimiento en dominios no entrenados más que GRPO. Este checkpoint concreto es el caso de biología y sirve como referencia positiva: mejora su dominio propio (54,0 % frente a 33,6 % del modelo sin entrenar) pero sufre una regresión severa fuera de él, con caídas de hasta 38,7 puntos en Material.

Es relevante ahora porque documenta un fallo reproducible de un paradigma de RL aplicado a modelos de razonamiento: respuestas mucho más cortas (4-10 veces) y menciones a una solución "original" que solo el profesor veía. Para desarrolladores e investigadores, es una pieza de análisis sobre generalización y contaminación de profesor en pipelines de RL, no un modelo para desplegar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking activado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | no disponible en la información proporcionada; pesos publicados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B con thinking activado y se entrena mediante SDPO (self-distillation policy optimization): el profesor es una copia EMA del propio estudiante cuyo prompt incluye una respuesta hermana correcta, con 8 respuestas generadas por pregunta y un learning rate de 1e-5. Los datos son preguntas de elección múltiple de nivel 3 de SciKnowEval del dominio de biología (split de entrenamiento), en orden fijo y con 32 preguntas por paso. El checkpoint corresponde al paso 400 de 400.

El entrenamiento se ejecutó con Miles (SGLang + Megatron), en el fork `Michaelsqj/miles`, rama `sdpo`, commit `4d2a37f3`. El autor advierte de un posible efecto de framework: la reproducción de SDPO de verl no cumplió la regla preregistrada en 2 de 16 guardados (−5,5 y −7,8 puntos), por lo que deben considerarse efectos de esa magnitud atribuibles al framework. No se documentan detalles adicionales sobre composición del dataset, número de tokens vistos ni fases de RLHF/DPO.

## Capacidades

- Generación de texto con razonamiento explícito en modo thinking, con bloques `<reasoning>` y `<answer>` según el formato de prompt de SciKnowEval.
- Resolución de preguntas de elección múltiple (A-D) con razonamiento paso a paso.
- Razonamiento científico en el dominio de biología, donde el entrenamiento produjo una mejora medible.
- Capacidades heredadas de Qwen3-8B (código, matemáticas, multilingüismo) presentes en la base, pero no evaluadas ni garantizadas en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a QA de elección múltiple.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de generalización en RL: usar el checkpoint para reproducir la regresión cruzada entre dominios (biología frente a física, química y material) y estudiar cómo la información privilegiada del profesor induce atajos.
- Investigación sobre self-distillation: comparar SDPO con GRPO en el mismo modelo base y mismo dataset para aislar el efecto del profesor con respuesta hermana.
- Auditoría de longitudes de respuesta: analizar la caída de 4-10 veces en la longitud de las respuestas y la aparición de referencias a soluciones "originales" que solo el profesor veía, como señal de contaminación.
- Reproducción de experimentos: el repositorio `camel-ai/opd_rl` y el dataset de salidas crudas permiten replicar las métricas con 16 muestras por pregunta, temperatura 0,6 y top-p 0,95.
- Evaluación de frameworks de RL: contrastar Miles (SGLang + Megatron) frente a verl usando el mismo checkpoint y las mismas reglas preregistradas.
- Docencia y formación: ejemplo didáctico de cómo un checkpoint con buena accuracy en su dominio puede ser peor que el modelo base fuera de él, útil en cursos de evaluación de modelos.
- No recomendado para atención al cliente, generación de código en producción ni despliegues comerciales: el autor lo describe explícitamente como un checkpoint de una sola ejecución conservado para análisis.

## Benchmarks y rendimiento

Accuracy (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar | Diferencia |
|---|---|---|---|
| Physics | 41,8 | 71,3 | −29,5 |
| Chemistry | 44,0 | 52,9 | −8,9 |
| Material | 27,1 | 65,8 | −38,7 |
| Biology | 54,0 | 33,6 | +20,4 [+5,5, +34,1] |

El intervalo del +20,4 en biología es al 95 % sobre preguntas. El hallazgo del experimento al que pertenece el checkpoint: con thinking activado, SDPO entrenado en Chemistry o Material queda 33-37 puntos por debajo de GRPO en los ficheros de test de Physics y Material en el paso 400, ya en su mejor paso de dominio propio; sus respuestas son 4-10 veces más cortas y casi todas mencionan una solución "original" que solo vio el profesor. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más caché KV y activaciones; en la práctica, 24 GB o más para contexto moderado.
- Cuantización: no se documentan versiones GGUF ni AWQ en el repo; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado, y RTX 3090/4080 con cuantización de 8 bits si se genera.
- Cabe en GPU consumer de gama alta (24 GB) en bf16 con contexto corto; para contextos largos conviene cuantización o GPU profesional.
- Despliegue: transformers (código de ejemplo del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp si se convierten los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-sdpo-biology-step400 | 8,19 B | no disponible | Biología 54,0 %; Física 41,8 %; Material 27,1 % | Apache 2.0 | Hugging Face (139 descargas) |
| Qwen/Qwen3-8B (base sin entrenar) | 8,19 B | no disponible | Biología 33,6 %; Física 71,3 %; Material 65,8 % | Apache 2.0 | Hugging Face |
| Checkpoints SDPO de Chemistry y Material del mismo estudio | 8,19 B | no disponible | 33-37 puntos por debajo de GRPO en Physics y Material al paso 400 | Apache 2.0 | Repo `camel-ai/opd_rl` |
| GRPO sobre Qwen3-8B (referencia del estudio) | 8,19 B | no disponible | Mejor que SDPO en dominios cruzados según el hallazgo del experimento | no disponible | no disponible |

## Limitaciones y advertencias

- Regresión severa fuera de dominio: −29,5 puntos en Física, −38,7 en Material y −8,9 en Química respecto al modelo base; no debe usarse como modelo generalista.
- Sesgo inducido por el profesor: las respuestas mencionan una solución "original" que solo el profesor veía, señal de contaminación por información privilegiada.
- Respuestas 4-10 veces más cortas que las del modelo base, lo que puede degradar tareas que requieren razonamiento extenso.
- Checkpoint de una sola ejecución, conservado para análisis y no afinado para producción; el autor lo califica explícitamente como no tuned release.
- Efecto de framework posible: la reproducción de SDPO en verl incumplió la regla preregistrada en 2 de 16 guardados con desviaciones de −5,5 y −7,8 puntos.
- Idiomas soportados no documentados; el entrenamiento se limita a preguntas en inglés de SciKnowEval.
- Riesgo de alucinación no cuantificado en la información disponible; el formato exige bloques `<reasoning>` y `<answer>`, pero no hay evaluación de fidelidad fuera del benchmark.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y las regresiones medidas desaconsejan cualquier despliegue en producción.
- Contexto máximo no documentado en la ficha; debe consultarse la configuración de Qwen3-8B antes de asumir ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-sdpo-biology-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Dataset de salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Fork de Miles usado: https://github.com/Michaelsqj/miles (rama `sdpo`, commit `4d2a37f3`)
- SciKnowEval: no disponible en la información proporcionada
- Paper de SDPO: no disponible en la información proporcionada
