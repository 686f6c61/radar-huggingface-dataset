# aegean-ai/minivla-clawgrab-grpo-g16

## Resumen
MiniVLA ClawGrab GRPO G16 es un modelo de visión-lenguaje-acción (VLA) de pequeña escala desarrollado por aegean-ai. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) de la política de imitación previa `aegean-ai/minivla-clawgrab-bc@v1`, entrenado contra una recompensa dispersa de reparto ("sparse delivery reward") durante 400.000 pasos de entorno. El modelo está pensado para control robótico en tareas de manipulación tipo "claw-grab", donde un agente debe recoger y entregar objetos.

El interés de esta ficha radica en que documenta un caso de aplicación de RL con GRPO a un VLA de juguete, con un grupo de 16 muestras por prompt, clip de 0,2 y KL máximo de 0,01. El checkpoint contiene 915.853 parámetros totales según el recuento de safetensors, lo que lo sitúa en la categoría de modelos extremadamente pequeños, aptos para experimentación educativa y despliegue en hardware muy limitado.

La relevancia actual es doble: por un lado, muestra cómo aplicar GRPO fuera del ámbito puramente lingüístico, en un dominio de control con recompensa dispersa; por otro, la model card publica el historial de entrenamiento completo, lo que permite analizar la estabilidad del algoritmo en un régimen de recompensa escasa. No se dispone de información sobre idiomas soportados ni sobre el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA; detalles no publicados en la model card) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base MiniVLA. Se sabe que es un modelo de visión-lenguaje-acción ajustado desde una política de behavioral cloning (`minivla-clawgrab-bc@v1`) mediante GRPO. La configuración de entrenamiento incluye clip 0,2, 4 épocas por actualización, grupo de 16, learning rate 1e-5, KL máximo 0,01, minibatch de 1024, 128 entornos paralelos, temperatura 0,5 y semilla 7. El entrenamiento se prolongó durante 400.000 pasos de entorno, con evaluaciones cada 8 iteraciones.

El historial de métricas muestra una recompensa de entrega greedy que parte de 0,66 en el paso 0 y oscila entre 0,728 y 0,824 a lo largo del entrenamiento, sin una mejora monótona clara. La `rollout_delivery` (recompensa con muestreo) alcanza un máximo de 0,898 en los primeros tramos y decae hasta 0,633 en el paso 260.700, para recuperarse a 0,82 al final. La proporción de episodios con todas las entregas completadas (`all_delivered_share`) se mantiene baja, entre 0,0417 y 0,188, y la de fallos totales (`all_failed_share`) entre 0 y 0,0625. Estos datos sugieren un entrenamiento con alta varianza y sin convergencia estable hacia el éxito completo de la tarea.

## Capacidades
- Control robótico de manipulación: el modelo genera acciones para una tarea de agarre y entrega de objetos ("claw-grab").
- Percepción viso-motora: al ser un VLA, procesa observaciones visuales y produce acciones motoras, aunque la model card no especifica la modalidad exacta de entrada.
- Aprendizaje por refuerzo con recompensa dispersa: entrenado con GRPO contra una señal de recompensa de entrega.
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código ni matemáticas.
- No se documenta soporte de tool calling ni de agentes multi-paso en el sentido de LLM.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso
- Investigación educativa en RL para robótica: el modelo sirve como ejemplo reproducible de aplicación de GRPO a un VLA con recompensa dispersa, tal como se describe en la página del curso enlazada en la model card.
- Experimentación con algoritmos de RL: investigadores pueden comparar la configuración GRPO G=16, clip 0,2 y KL 0,01 frente a otras variantes sobre el mismo entorno de entrega.
- Benchmark de estabilidad de entrenamiento: el historial de métricas publicado permite analizar la varianza de la recompensa greedy y de rollout en un régimen de recompensa escasa.
- Prototipado de políticas de manipulación en simulación: el modelo puede integrarse en entornos simulados de agarre y entrega para evaluar políticas iniciales antes de escalar a modelos mayores.
- Docencia en visión-lenguaje-acción: por su tamaño reducido (menos de un millón de parámetros) y licencia Apache 2.0, es adecuado para cursos y talleres donde se requiera inspeccionar y modificar un VLA completo.
- Estudio de fallos en tareas de entrega: la baja proporción de episodios con todas las entregas completadas lo hace útil para analizar modos de fallo y diseñar recompensas intermedias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente proporciona el historial de entrenamiento con métricas del entorno:

| steps | seconds | rollout_delivery | greedy_delivery | all_delivered_share | all_failed_share |
|---|---|---|---|---|---|
| 0 | 0 | n/a | 0.66 | n/a | n/a |
| 52532 | 20.5 | 0.898 | 0.76 | 0.141 | 0 |
| 104928 | 45.1 | 0.898 | 0.816 | 0.156 | 0.0156 |
| 156443 | 68.7 | 0.742 | 0.822 | 0.0938 | 0.0469 |
| 209211 | 93 | 0.719 | 0.824 | 0.188 | 0.0156 |
| 260700 | 117 | 0.633 | 0.778 | 0.125 | 0.0625 |
| 314553 | 142 | 0.75 | 0.728 | 0.109 | 0.0469 |
| 366832 | 165 | 0.805 | 0.772 | 0.172 | 0.0156 |
| 405831 | 184 | 0.82 | 0.746 | 0.0417 | 0.0208 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 915.853 parámetros, el peso en fp32 ocupa aproximadamente 3,7 MB, por lo que la VRAM vendrá dominada por el procesamiento de observaciones visuales y el bucle de simulación, no por el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para el modelo en sí; el cuello de botella será el entorno de simulación.
- Cabe en GPU consumer: sí, con amplio margen; incluso podría ejecutarse en CPU para inferencia del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un VLA de control, requeriría un entorno de simulación o un stack robótico específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la familia MiniVLA de aegean-ai, con un checkpoint previo de behavioral cloning (`aegean-ai/minivla-clawgrab-bc@v1`) que sirve como línea base, pero no se han publicado comparativas con otros VLA de la literatura en la información disponible.

## Limitaciones y advertencias
- Entrenamiento con alta varianza: la recompensa greedy no mejora de forma monótona y la `all_delivered_share` se mantiene por debajo de 0,19 en todos los puntos registrados.
- Tasa de fallo total no despreciable: la `all_failed_share` alcanza 0,0625 en el paso 260.700, lo que indica episodios completos sin entrega.
- Especialización estrecha: el modelo está ajustado para una única tarea de agarre y entrega; no es un modelo generalista.
- Sin información sobre sesgos: la model card no documenta sesgos conocidos ni evaluación de robustez.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras en el dominio robótico.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Caveat para producción: con menos de un millón de parámetros y métricas de éxito parcial bajas, no se recomienda su despliegue en entornos reales sin un ajuste adicional y una evaluación exhaustiva.

## Enlaces
- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g16
- Checkpoint base (behavioral cloning): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Página del curso sobre GRPO para VLA: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
