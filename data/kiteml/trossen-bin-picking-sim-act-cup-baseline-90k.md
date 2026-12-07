# kiteml/trossen-bin-picking-sim-act-cup-baseline-90k

## Resumen

El modelo `kiteml/trossen-bin-picking-sim-act-cup-baseline-90k` es una política de control robótico basada en ACT (Action Chunking Transformer) desarrollada por Kite (kiteml) y publicada en Hugging Face. No es un modelo de lenguaje, sino un modelo de imitación entrenado para una tarea concreta de manipulación bimanual: recoger una taza roja y depositarla en una bandeja transparente en una estación WidowX AI simulada. El modelo consume las imágenes de cuatro cámaras y las 14 posiciones articulares del robot, y produce 14 objetivos articulares en bloques de 100 pasos.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación (90.000 pasos de entrenamiento) que sirve como referencia de línea base para la tarea del "cup" dentro de un conjunto de experimentos comparativos de Kite sobre datos simulados de bin picking de Trossen Robotics. No lee instrucciones en lenguaje natural y no se ha probado en un robot real, por lo que su uso está restringido a simulación.

Con 51.685.006 parámetros y un repositorio de 0,4 GB en formato safetensors, es un modelo pequeño y ligero que se carga con LeRobot 0.6 o superior. Su interés principal reside en los resultados de evaluación en bucle cerrado sobre dos disposiciones de taza reservadas para test, que muestran una degradación clara del rendimiento según las condiciones de iluminación y la presencia de objetos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin contexto textual; ventana de observación por paso y horizonte de acción de 100 pasos) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación que combina un codificador visual (procesa las cuatro cámaras de la estación) con un transformer que predice secuencias de acciones en lugar de acciones individuales. En este caso, el modelo mapea observaciones (4 cámaras y 14 posiciones articulares) a 14 objetivos articulares, emitiendo 100 pasos de acción por inferencia. Esta predicción por bloques ("action chunking") reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad del control.

El entrenamiento se realizó sobre los 17 episodios de la tarea de la taza del split de entrenamiento del dataset `kiteml/trossen-bin-picking-sim-baseline` (6.867 fotogramas), renderizados el 22 de noviembre de 2026 con el nuevo escritorio. Se ejecutaron 90.000 pasos con batch 8 en una única A100, aproximadamente 4 horas. Los pesos sustituyeron el 24 de noviembre de 2026 a los entrenados sobre renderizados anteriores. No se documenta uso de RLHF, DPO ni refuerzo; es imitación supervisada pura sobre demostraciones simuladas derivadas del dataset público `bin_picking` de Trossen Robotics.

## Capacidades

- Control robótico bimanual: genera objetivos articulares para los dos brazos de una estación WidowX AI simulada.
- Percepción visual multi-cámara: integra cuatro flujos de imagen como entrada.
- Predicción de acciones en bloques de 100 pasos con 14 dimensiones de salida.
- Ejecución de una tarea única y específica: recoger la taza roja y colocarla en la bandeja transparente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües: no procesa instrucciones textuales.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras modalidades fuera de las cámaras de la estación.

## Casos de uso

- Línea base de referencia en experimentos de imitación simulada: sirve para comparar políticas ACT entrenadas con distintos volúmenes de datos (30.000 frente a 90.000 pasos) sobre la misma tarea de la taza, tal como hace Kite en su repositorio de evaluación.
- Estudio de robustez ante iluminación: los resultados publicados (10/20 con luz de sala, 1/20 con poca luz, 0/20 con luz cálida) permiten usar el modelo como caso de análisis de sensibilidad a condiciones visuales en pipelines de simulación.
- Evaluación de sensibilidad a objetos distractores: el rendimiento de 5/20 con objetos adicionales en la mesa lo convierte en un punto de partida para estudiar generalización ante clutter.
- Investigación en action chunking: con horizonte de 100 pasos y 14 dimensiones de salida, es útil para reproducir y analizar el efecto del tamaño del bloque de acción en la estabilidad del control.
- Docencia y prototipado en robótica simulada: al cargarse con LeRobot 0.6 y ocupar 0,4 GB, permite montar entornos de práctica de políticas de imitación sin infraestructura pesada.
- Comparación entre datos reales y simulados: Kite lo contrasta con la política entrenada sobre grabaciones reales (`trossen-bin-picking-act-cup-real`), lo que permite estudiar la brecha sim-a-real en una tarea acotada.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre una copia simulada de la estación, 20 ejecuciones por test sobre dos disposiciones de taza reservadas para test. Todas las colocaciones correctas se producen en la disposición en la que el brazo izquierdo recoge la taza.

| Condición de test | Colocaciones correctas (de 20) |
|---|---|
| Luz de sala | 10 |
| Poca luz | 1 |
| Luz cálida | 0 |
| Objetos adicionales en la mesa | 5 |
| Total | 16 de 80 |

Comparativa con otras políticas de la taza sobre los mismos inicios y en el mismo orden:

| Política | Luz de sala | Poca luz | Luz cálida | Objetos extra |
|---|---|---|---|---|
| Este modelo (baseline, 90k) | 10 | 1 | 0 | 5 |
| Grabaciones reales, 30k | 9 | 8 | 9 | 8 |
| Baseline, 30k | 1 | 0 | 0 | 2 |
| Las siete tareas, 30k | 10 | 10 | 10 | 10 |
| Las siete tareas, 90k | 9 | 10 | 8 | 10 |

No se han publicado resultados de benchmarks estándar de lenguaje o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los 51,7 millones de parámetros; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el entrenamiento se realizó en una A100, pero la inferencia es muy ligera.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: LeRobot 0.6 o superior mediante `lerobot.policies.act.modeling_act.ACTPolicy`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento de 90.000 pasos con batch 8 en una A100 tardó aproximadamente 4 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (baseline cup, 90k) | 51.685.006 | Recoger taza roja (simulación) | 17 episodios, 6.867 fotogramas | Apache-2.0 | Hugging Face |
| `kiteml/trossen-bin-picking-sim-act-cup-baseline` | no disponible | Recoger taza roja (simulación) | Mismos datos, 30.000 pasos | Apache-2.0 | Hugging Face |
| `kiteml/trossen-bin-picking-act-cup-real` | no disponible | Recoger taza roja (datos reales) | Grabaciones reales | Apache-2.0 | Hugging Face |
| `kiteml/trossen-bin-picking-sim-act-cup-all-90k` | no disponible | Las siete tareas (simulación) | Dataset completo, 90.000 pasos | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se ha probado en un robot real, por lo que no hay garantía de transferencia sim-a-real.
- Tarea única: no lee instrucciones y está especializado exclusivamente en la taza roja; no sirve para otras tareas del dataset.
- Fuerte dependencia de la iluminación: 10/20 con luz de sala frente a 1/20 con poca luz y 0/20 con luz cálida.
- Sensibilidad a distractores: el rendimiento cae a 5/20 cuando hay objetos adicionales en la mesa.
- Cobertura limitada de disposiciones: todas las colocaciones correctas se dan en la disposición en la que el brazo izquierdo recoge la taza; no se evalúa la variante con el brazo derecho.
- Riesgo de sobreajuste a los renderizados: los pesos se reentrenaron tras cambiar el escritorio, lo que sugiere dependencia de la apariencia visual del entorno.
- Sin capacidades de lenguaje: no procesa texto, no admite tool calling ni razonamiento multi-paso, y no tiene sesgos lingüísticos que evaluar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo deriva de datos simulados de Trossen Robotics (también Apache-2.0) y de LeRobot ACT (Apache-2.0); conviene revisar las condiciones de los datasets originales antes de un despliegue comercial.
- Alucinación en el sentido robótico: puede generar trayectorias plausibles pero incorrectas (por ejemplo, fallos de agarre o colocación) sin señal de incertidumbre, lo que exige validación externa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline-90k
- Checkpoint de 30.000 pasos (misma tarea): https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline
- Política entrenada con grabaciones reales: https://huggingface.co/kiteml/trossen-bin-picking-act-cup-real
- Política de las siete tareas, 30.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all
- Política de las siete tareas, 90.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all-90k
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/trossen-bin-picking-sim-baseline
- Repositorio de tests y límites: https://github.com/kite-ml/trossen-bin-picking-sim-datasets
- Sitio del autor: https://kiteml.com
