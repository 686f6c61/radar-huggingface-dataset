# Juro2008/act_jenga_parallel_v3_25ep

## Resumen

`act_jenga_parallel_v3_25ep` es un checkpoint de politica robótica entrenado con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. Lo publica el usuario Juro2008 en el Hub de Hugging Face bajo el ecosistema LeRobot, y se ha entrenado sobre el dataset `Juro2008/jenga_parallel_v3`, presumiblemente con 25 épocas según indica el nombre del repositorio.

El modelo resuelve el problema de generar trayectorias de control continuas para un robot a partir de demostraciones teleoperadas, lo que resulta relevante para tareas de manipulación como el montaje o desmontaje de piezas de Jenga en configuración paralela. Con 51.668.614 parámetros en pesos completos y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de consumo o estaciones de trabajo con GPU.

Su relevancia actual radica en que ACT es una de las referencias establecidas en imitación robótica (paper arXiv:2304.13705) y LeRobot facilita el entrenamiento, la evaluación y el despliegue reproducible de estas políticas mediante comandos de línea de órdenes, sin necesidad de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/jenga_parallel_v3 |
| Epocas indicadas | 25 (segun nombre del repositorio) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de aprendizaje por imitación basada en transformer que combina un codificador de observaciones (típicamente imágenes de cámara más estado propioceptivo del robot) con un decodificador que genera un chunk de acciones futuras de forma conjunta. Al predecir varios pasos de acción en una sola pasada, el modelo reduce el error de acumulación y la varianza que aparecen en políticas que predicen una acción por paso, lo que se traduce en trayectorias más suaves y mayores tasas de éxito en tareas de manipulación fina. El paper de referencia introduce además el uso de una consulta latente tipo CVAE para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se ha realizado con LeRobot sobre el dataset `Juro2008/jenga_parallel_v3`, que contiene episodios teleoperados de una tarea de Jenga en configuración paralela. El nombre del checkpoint sugiere 25 épocas de entrenamiento. No se dispone de información sobre el número total de tokens o frames, la composición exacta del dataset, el número de episodios, las cámaras utilizadas ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se indica si hubo etapas de RLHF o DPO, algo poco habitual en políticas de imitación robótica.

## Capacidades

- Generación de chunks de acciones para control robótico a partir de observaciones visuales y de estado.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Control de manipuladores tipo SO-100 follower, según el ejemplo de evaluación de la model card.
- Ejecución de tareas de manipulación fina (Jenga en configuración paralela) con trayectorias suaves gracias a la predicción por chunks.
- Integración con el flujo de LeRobot para entrenamiento, evaluación y registro de episodios.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Manipulación de piezas de Jenga en configuración paralela: el modelo predice chunks de acciones que permiten extraer o colocar bloques con movimientos suaves, reduciendo el riesgo de derribar la torre gracias a la coherencia temporal de las trayectorias.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para reproducir experimentos de ACT con LeRobot y comparar variantes de arquitectura o de datos sobre una tarea concreta.
- Evaluación de políticas robóticas en laboratorio: se puede desplegar con `lerobot-record` sobre un SO-100 follower para medir tasas de éxito en 10 episodios, tal como propone la model card.
- Prototipado de pipelines de datos teleoperados: el modelo permite validar que el dataset `jenga_parallel_v3` es consistente y que el formato de observaciones y acciones es correcto antes de escalar a tareas más complejas.
- Formación y docencia en robótica: al ser un modelo compacto (51,7 M de parámetros) y con licencia Apache 2.0, es adecuado para demostrar el ciclo completo de entrenamiento y despliegue de una política de imitación en un curso o taller.
- Base para fine-tuning en tareas de ensamblaje similares: al compartir arquitectura ACT y formato LeRobot, puede reentrenarse con nuevos datasets de manipulación fina sin cambiar el pipeline de inferencia.
- Integración en bancos de pruebas de simulación o gemelo digital: el checkpoint puede cargarse en entornos que repliquen la cinemática del SO-100 para evaluar la política antes de llevarla al robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,2 GB en pesos, por lo que la VRAM necesaria vendrá dominada por las imágenes de entrada y los buffers de inferencia, habitualmente por debajo de 2 GB en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el ejemplo de la model card usa `--policy.device=cuda`. Una RTX 3060 o superior es más que adecuada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en GPUs integradas con suficiente memoria si se ejecuta en fp16.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte para checkpoints locales o del Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. Al predecir chunks de acciones, la frecuencia de control efectiva depende del tamaño del chunk y de la velocidad del codificador visual, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_v3_25ep | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper arXiv:2304.13705) | no disponible | no disponible | tasas de éxito publicadas en el paper para tareas de manipulación | no disponible | paper y código de referencia |
| Difusion Policy (referencia habitual en imitación robótica) | no disponible | no disponible | no disponible en esta ficha | no disponible | repositorio público |
| Otros checkpoints ACT en LeRobot Hub | variable | no disponible | variable | variable | Hugging Face |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas concretas; la comparativa anterior es meramente cualitativa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente con demostraciones teleoperadas de una tarea concreta (Jenga en configuración paralela), la política puede sobreajustarse a las condiciones de iluminación, posiciones de cámara y configuración física del montaje utilizado durante la recogida de datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización incorrecta ante objetos, posiciones o perturbaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; no hay soporte multilingüe ni ventana de contexto textual.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el aviso de cambios.
- Caveats para producción: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; no se han publicado métricas de éxito ni detalles del dataset, por lo que no se recomienda su uso en producción sin una evaluación propia en el robot objetivo.
- Dependencia del ecosistema LeRobot: la inferencia y el entrenamiento requieren esta librería y sus dependencias, lo que condiciona el despliegue.
- No se documenta el número de episodios, la frecuencia de control, el tamaño del chunk ni la configuración de cámaras, datos necesarios para reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v3_25ep
- Dataset de entrenamiento: https://huggingface.co/datasets/Juro2008/jenga_parallel_v3
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
