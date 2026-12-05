# kiteml/trossen-bin-picking-sim-act-cup-all

## Resumen

El modelo `kiteml/trossen-bin-picking-sim-act-cup-all` es una política de control robótico basada en ACT (Action Chunking with Transformers) desarrollada por Kite (kiteml) para una estación bimanual WidowX AI. Su tarea es concreta: recoger una taza roja y depositarla en una bandeja transparente, a partir de las lecturas de cuatro cámaras y las 14 posiciones articulares del robot. No procesa instrucciones en lenguaje natural; es una política especializada en una única tarea.

El modelo tiene 51.685.006 parámetros y se distribuye en formato safetensors bajo la librería LeRobot 0.6 o superior. Se entrenó sobre 119 episodios (48.069 fotogramas) extraídos de siete variantes del dataset `trossen-bin-picking-sim`, que cubren condiciones de iluminación, oclusión y objetos adicionales. La relevancia actual radica en que es un ejemplo reproducible de entrenamiento de políticas visuomotoras en simulación con un coste computacional modesto (30.000 pasos en una A100 en unos 90 minutos).

La evaluación se realizó en bucle cerrado sobre una copia simulada de la estación, con 20 ejecuciones por configuración de prueba. El modelo coloca correctamente la taza en 40 de 80 ejecuciones totales, y en las 40 ejecuciones correspondientes al diseño donde el brazo izquierdo recoge la taza el éxito es del 100%. Es un modelo exclusivamente de simulación, no probado en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política visuomotora |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 4 cámaras y 14 posiciones articulares) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot >= 0.6 |
| Entradas | 4 camaras + 14 posiciones articulares |
| Salidas | 14 objetivos articulares, 100 pasos por inferencia |
| Tamano del repo | 0.4 GB |
| Descargas | 128 |
| Fecha de creacion | 2026-11-08 |
| Ultima actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de imitación que predice bloques de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y permite un control más estable. En este caso, el modelo recibe las imágenes de cuatro cámaras y las 14 posiciones articulares del robot, y emite 14 objetivos articulares para los siguientes 100 pasos temporales. No incorpora un codificador de instrucciones en lenguaje natural, por lo que la política está ligada a la tarea de la taza roja.

El entrenamiento utilizó los 17 episodios de taza de la partición de entrenamiento de cada uno de los siete datasets `kiteml/trossen-bin-picking-sim-*`, totalizando 119 episodios y 48.069 fotogramas renderizados el 22 de noviembre de 2026 con el nuevo escritorio. Se ejecutaron 30.000 pasos con batch 8 en una única A100, con una duración aproximada de 90 minutos. Los pesos publicados corresponden a esos 30.000 pasos; existe una variante entrenada 90.000 pasos con los mismos datos y ajustes. Los datos derivan del dataset público `bin_picking` de Trossen Robotics (Apache-2.0), y el entrenamiento emplea LeRobot (Apache-2.0).

## Capacidades

- Control visuomotor bimanual: genera 14 objetivos articulares a partir de cuatro cámaras y 14 posiciones articulares.
- Predicción de chunks de acción: emite 100 pasos de acción por inferencia, lo que favorece la estabilidad del control.
- Especialización en una tarea única: recoger la taza roja y colocarla en la bandeja transparente.
- Robustez parcial a condiciones visuales: entrenado con variantes de iluminación (luz de sala, baja, cálida, fluorescente), oclusión (dim, very dim) y objetos adicionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos de lenguaje.
- No tiene capacidades multilingües ni procesa instrucciones en lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de una política ACT entrenada con LeRobot sobre datos simulados, útil para comparar variantes de entrenamiento (30.000 frente a 90.000 pasos) y de datos (un dataset frente a siete).
- Evaluación de robustez visual: al haber sido entrenado con variantes de iluminación y oclusión, permite estudiar cómo afectan estas condiciones al éxito de la política en bucle cerrado sobre la copia simulada de la estación.
- Benchmark de políticas de manipulación: sus resultados (40 de 80 colocaciones, 100% en el diseño del brazo izquierdo) permiten comparar con otras políticas de taza publicadas por el mismo autor, como las entrenadas con grabaciones reales o con el dataset baseline.
- Prototipado de pipelines de entrenamiento: el coste de 30.000 pasos en una A100 en 90 minutos lo hace adecuado para experimentar con hiperparámetros, aumentación de datos y composición de datasets sin grandes recursos.
- Docencia y divulgación: ejemplo claro de extremo a extremo (datos simulados, entrenamiento con LeRobot, evaluación en bucle cerrado) para cursos de aprendizaje por imitación.
- Base para transferencia a robot real: aunque no se ha probado en hardware físico, puede servir como punto de partida para experimentos de sim-to-real en estaciones WidowX AI, siempre con validación adicional.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre una copia simulada de la estación, 20 ejecuciones por prueba en dos diseños de taza no vistos durante el entrenamiento:

| Condicion | Este modelo (30k) | Grabaciones reales (30k) | Baseline (30k) | Baseline (90k) | All seven (90k) |
|---|---|---|---|---|---|
| Luz de sala | 10/20 | 9/20 | 1/20 | 10/20 | 9/20 |
| Luz baja | 10/20 | 8/20 | 0/20 | 1/20 | 10/20 |
| Luz cálida | 10/20 | 9/20 | 0/20 | 0/20 | 8/20 |
| Objetos adicionales | 10/20 | 8/20 | 2/20 | 5/20 | 10/20 |
| Total | 40/80 | 34/80 | 3/80 | 16/80 | 37/80 |

En el diseño donde el brazo izquierdo recoge la taza, este modelo colocó la taza en las 40 ejecuciones de ese layout (100%). No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 millones de parámetros y un repo de 0,4 GB; en precisión original requiere menos de 1 GB de VRAM, y en FP16 alrededor de 0,1 GB de pesos más el coste de las cuatro cámaras y del bucle de control.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento se usó una A100 (30.000 pasos, batch 8, unos 90 minutos).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se disponga de memoria suficiente para el pipeline de percepción.
- Opciones de despliegue: LeRobot 0.6 o superior mediante `ACTPolicy.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo emite 100 pasos de acción por inferencia, lo que reduce la frecuencia de cómputo necesaria en el bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/trossen-bin-picking-sim-act-cup-all (este) | 51.685.006 | 4 camaras + 14 articulaciones | 40/80 | Apache-2.0 | Hugging Face |
| kiteml/trossen-bin-picking-sim-act-cup-all-90k | no disponible | 4 camaras + 14 articulaciones | 37/80 | Apache-2.0 | Hugging Face |
| kiteml/trossen-bin-picking-act-cup-real | no disponible | 4 camaras + 14 articulaciones | 34/80 | Apache-2.0 | Hugging Face |
| kiteml/trossen-bin-picking-sim-act-cup-baseline | no disponible | 4 camaras + 14 articulaciones | 3/80 (30k) / 16/80 (90k) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se ha probado en un robot real; no hay garantías de transferencia sim-to-real.
- Tarea única: no lee instrucciones y está entrenado exclusivamente para la taza roja; no generaliza a otros objetos ni a otras tareas.
- Rendimiento limitado en el diseño de taza no visto: 0 de 40 colocaciones en el layout distinto al del brazo izquierdo, lo que indica una fuerte dependencia del diseño de la escena.
- Sesgos conocidos: no documentados; al ser un modelo de control, los sesgos relevantes son de distribución de datos (iluminación, disposición de objetos, renderizado concreto del 22 de noviembre de 2026).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje natural ni instrucciones; no dispone de ventana de contexto textual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos derivan del dataset `bin_picking` de Trossen Robotics (Apache-2.0), cuyas condiciones deben respetarse.
- Caveat para producción: cualquier despliegue físico requiere validación adicional, protocolos de seguridad y comprobación de que la escena coincide con la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all
- Variante 90k: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all-90k
- Política entrenada con grabaciones reales: https://huggingface.co/kiteml/trossen-bin-picking-act-cup-real
- Política baseline 30k: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline
- Política baseline 90k: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline-90k
- Repositorio con tests y ejecuciones: https://github.com/kite-ml/trossen-bin-picking-sim-datasets
- Sitio del autor: https://kiteml.com
- Librería LeRobot: https://github.com/huggingface/lerobot
- Dataset original de Trossen Robotics: https://huggingface.co/datasets/trossenrobotics/bin_picking
