# camel-ai/opd_rl-qwen3-8b-think-grpo-physics-step400

## Resumen

opd_rl-qwen3-8b-think-grpo-physics-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo Qwen3-8B de Alibaba con el modo de razonamiento (thinking) activado. No es un lanzamiento afinado para producción, sino el resultado de un experimento controlado sobre si la autodestilización con información privilegiada en el prompt del profesor (SDPO) degrada el razonamiento de un modelo más que GRPO en dominios para los que no fue entrenado. Este checkpoint concreto corresponde a la rama de control entrenada con GRPO sobre preguntas de física de SciKnowEval.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros, y se distribuye en safetensors con licencia Apache 2.0. Su relevancia es metodológica: sirve como referencia para comparar el efecto de distintas estrategias de RL sobre el olvido catastrófico en dominios científicos, y su model card reporta métricas de exactitud en cuatro ficheros de test de SciKnowEval (física, química, materiales y biología).

El entrenamiento utilizó GRPO con recompensa únicamente sobre la respuesta final, 8 respuestas por pregunta, learning rate 1e-6, 32 preguntas por paso y un total de 400 pasos sobre el split de entrenamiento de física de SciKnowEval nivel 3 (opción múltiple). El checkpoint publicado es el paso 400 de 400.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con modo thinking |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8.190 millones de parámetros con capacidad de razonamiento explícito mediante etiquetas think. El ajuste se realizó con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin crítico que estima la ventaja relativa dentro de un grupo de respuestas muestreadas para la misma pregunta. En este caso se generaron 8 respuestas por pregunta, con recompensa basada exclusivamente en la corrección de la respuesta final, learning rate de 1e-6 y 32 preguntas por paso, durante 400 pasos.

Los datos de entrenamiento son preguntas de opción múltiple de nivel 3 del benchmark SciKnowEval, restringidas al dominio de física y en orden fijo. El código utilizado es verl, en el fork de xinhua del repositorio lasgroup/SDPO (commit 3175342). El experimento global compara esta rama GRPO con variantes SDPO entrenadas en química o materiales, y la conclusión reportada es que SDPO con thinking activado queda 33-37 puntos por debajo de GRPO en los ficheros de test de física y materiales en el paso 400, con respuestas 4-10 veces más cortas que mencionan una solución "original" que solo el profesor vio.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking activado.
- Resolución de preguntas de opción múltiple de dominio científico (física, química, materiales, biología) en formato SciKnowEval.
- Producción de bloques de razonamiento y respuesta según el formato solicitado en el prompt del sistema (`<reasoning>` y `<answer>`).
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del thinking nativo.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible (modelo de texto).

## Casos de uso

- Investigación en RL para LLM: servir como rama de control GRPO frente a variantes SDPO en experimentos de olvido catastrófico entre dominios científicos.
- Evaluación de benchmarks científicos: medir exactitud en SciKnowEval física, química, materiales y biología con el protocolo reportado (16 muestras por pregunta, temperatura 0.6, top-p 0.95, hasta 16.384 tokens nuevos).
- Reproducibilidad de experimentos: al estar el código en el repositorio camel-ai/opd_rl y las salidas crudas en el dataset camel-ai/opd_rl, permite replicar el pipeline de entrenamiento y las evaluaciones.
- Estudio de formato de razonamiento: analizar cómo el modo thinking afecta a la longitud y estructura de las respuestas en tareas de opción múltiple.
- Baseline para comparativas de algoritmos de RL: punto de referencia para medir la degradación en dominios no entrenados (química, materiales, biología) frente al modelo base sin ajustar.
- Docencia y divulgación: ejemplo práctico de cómo se diseña un experimento controlado con GRPO sobre un modelo de razonamiento de 8B.

## Benchmarks y rendimiento

Exactitud (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0.6, top-p 0.95, hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 74,4 | 71,3 |
| Chemistry | 47,0 | 52,9 |
| Material | 61,3 | 65,8 |
| Biology | 29,0 | 33,6 |

En el dominio propio (física), la mejora es de +3,0 puntos con un intervalo del 95% sobre preguntas de [−2,7; +9,1], por lo que no supera al modelo sin entrenar fuera del intervalo y no cuenta para la conclusión del estudio. En los dominios no entrenados se observa una caída de entre 4,6 y 5,9 puntos respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con cuantización o contextos cortos.
- Cuantización: no se documentan ficheros GGUF ni cuantizaciones oficiales en la información disponible; sería necesario generarlos a partir de los safetensors.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag endpoints_compatible) y, previa conversión, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-physics-step400 | 8,19B | no disponible | 74,4% en física SciKnowEval; 47,0% en química | Apache 2.0 | Hugging Face (camel-ai) |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible | 71,3% en física; 52,9% en química | Apache 2.0 | Hugging Face (Qwen) |
| Variantes SDPO del mismo estudio | 8,19B | no disponible | 33-37 puntos por debajo de GRPO en física y materiales en el paso 400 | Apache 2.0 | Hugging Face (camel-ai) |

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única ejecución, no un lanzamiento afinado ni validado para producción.
- El ajuste se limita a preguntas de física de SciKnowEval en orden fijo; la generalización a otros dominios es limitada y se observa degradación en química, materiales y biología.
- La mejora en el dominio propio (+3,0 puntos) no es estadísticamente concluyente según el propio intervalo del 95% reportado.
- Riesgo de alucinación inherente a los modelos de razonamiento; el formato de respuesta con bloques de razonamiento y respuesta puede inducir justificaciones plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no documentados; aunque el modelo base es multilingüe, no hay evaluación específica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación se recomienda no desplegarlo como modelo de producción sin validación adicional.
- El prompt esperado incluye etiquetas reasoning y answer, y la instrucción "Please reason step by step"; fuera de ese formato el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-physics-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl (ruta `experiments/cross-dataset-regression/cross-domain-thinking-model/`, con `results/checkpoints.md`)
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO (commit 3175342, fork de xinhua)
- verl: https://github.com/volcengine/verl
- SciKnowEval: no disponible en la información proporcionada
