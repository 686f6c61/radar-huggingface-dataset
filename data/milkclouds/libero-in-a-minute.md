# MilkClouds/libero-in-a-minute

## Resumen

libero-in-a-minute es una política de imitación para robótica de 23 millones de parámetros, publicada por el desarrollador independiente MilkClouds. El modelo está entrenado para resolver las cuatro suites de tareas del benchmark LIBERO (Spatial, Object, Goal y Long) y su principal reclamo es la eficiencia del entrenamiento: 50 segundos sobre una única GPU H100 para cada semilla, con tres semillas publicadas. No es un modelo de lenguaje ni un VLA generalista, sino una política visomotora compacta que mapea observaciones (imágenes y estado del robot) a acciones de control.

El repositorio contiene únicamente los checkpoints que genera el script `train.py` del proyecto en GitHub, junto con el código de evaluación necesario para reproducir los resultados bajo el protocolo estándar de LIBERO de vla-eval. La relevancia es metodológica: demuestra que con un diseño de entrenamiento bien ajustado se pueden alcanzar tasas de éxito cercanas al 95 % en LIBERO con un coste de cómputo mínimo, lo que lo convierte en una referencia útil para experimentos de imitación rápida y para comparar pipelines de evaluación.

La licencia Apache 2.0 permite uso comercial y modificación. El repositorio ocupa 0,1 GB y no se han publicado datos sobre idiomas, cuantizaciones ni formatos de pesos más allá de los checkpoints de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación visomotora (detalles no disponibles en la información proporcionada) |
| Parametros totales | 23 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (carpetas `seed1`, `seed2`, `seed3` generadas por `train.py`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la política más allá de que se trata de un modelo de imitación de 23 M de parámetros implementado en PyTorch y orientado al benchmark LIBERO. No se especifican el tipo de codificador visual, el mecanismo de fusión multimodal ni la cabeza de acciones. El pipeline declarado es `robotics` y las etiquetas del repositorio incluyen `imitation-learning`, lo que confirma que el entrenamiento es por imitación supervisada sobre demostraciones, sin indicios de RLHF ni DPO.

El dato técnico más relevante es el régimen de entrenamiento: 50 segundos en una H100 por semilla, con tres semillas independientes. Los resultados publicados en la model card son reruns con el código del repositorio y difieren ligeramente de las semillas del README de GitHub. No se indica el número de tokens, episodios ni la composición del dataset de demostraciones empleado.

## Capacidades

- Control robótico visomotor en las suites Spatial, Object, Goal y Long del benchmark LIBERO.
- Ejecución de tareas de manipulación de horizonte corto y largo (la suite Long es la de mayor complejidad).
- Aprendizaje por imitación a partir de demostraciones, sin necesidad de recompensas explícitas.
- Reproducibilidad completa mediante el script `train.py` y el pipeline de evaluación `eval.sh` del repositorio GitHub.
- Entrenamiento reproducible con tres semillas publicadas para estimar varianza entre ejecuciones.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües ni modo thinking: es una política específica de robótica, no un modelo generativo de propósito general.

## Casos de uso

- Evaluación de referencia en LIBERO: usar los checkpoints como línea base rápida para comparar nuevas políticas de imitación con un coste de entrenamiento de menos de un minuto por semilla.
- Investigación en imitación de bajo coste: reproducir el pipeline completo en una sola GPU para estudiar el efecto de hiperparámetros sin grandes presupuestos de cómputo.
- Prototipado de manipulación robótica: desplegar la política en entornos simulados compatibles con LIBERO para validar tareas de pick-and-place antes de escalar a modelos mayores.
- Docencia y formación: el reducido tamaño (23 M de parámetros) y el tiempo de entrenamiento permiten usar el modelo en cursos de aprendizaje por imitación con recursos limitados.
- Estudio de varianza entre semillas: las tres semillas publicadas permiten analizar la estabilidad de los resultados (94,5 %, 95,05 % y 95,9 % de media) en tareas de robótica.
- Base para fine-tuning específico: al ser Apache 2.0 y pesar 0,1 GB, sirve como punto de partida para adaptar la política a variantes del entorno o a nuevos conjuntos de demostraciones.
- Validación de pipelines de evaluación: el comando `./eval.sh ckpt/seed1 eval/seed1` permite verificar la integración con vla-eval antes de evaluar modelos propios.

## Benchmarks y rendimiento

Tasa de éxito (%) bajo el protocolo estándar de LIBERO de vla-eval, según la model card:

| Semilla | Spatial | Object | Goal | Long | Media |
|---|---:|---:|---:|---:|---:|
| `seed1` | 95,2 | 98,4 | 95,6 | 88,8 | 94,5 |
| `seed2` | 95,6 | 100,0 | 94,8 | 89,8 | 95,05 |
| `seed3` | 96,6 | 99,2 | 94,8 | 93,0 | 95,9 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (23 M de parámetros, aproximadamente 92 MB en fp32 y unos 46 MB en fp16); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el entrenamiento de referencia se realizó en una H100, pero no se especifica el mínimo necesario para entrenar.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: PyTorch nativo y el script `eval.sh` del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de política para LIBERO (como OpenVLA, Diffusion Policy o similares) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Modelo específico para el benchmark LIBERO: no generaliza a tareas fuera de las suites Spatial, Object, Goal y Long sin reentrenamiento o fine-tuning.
- No es un modelo de lenguaje: carece de capacidades de generación de texto, razonamiento simbólico, código o matemáticas.
- Sesgos conocidos: no documentados en la model card; al entrenarse con demostraciones, puede heredar sesgos de la distribución de datos de LIBERO.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede producir acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de idioma y contexto: no aplicables; el modelo no procesa lenguaje natural de forma declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveat para producción: los resultados publicados son reruns con el código del repositorio y difieren de las semillas del README de GitHub; conviene reproducir la evaluación antes de usar el modelo como referencia.
- Sin datos de cuantización ni de formatos alternativos de pesos: el despliegue está limitado a PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/MilkClouds/libero-in-a-minute
- Repositorio GitHub: https://github.com/MilkClouds/libero-in-a-minute
