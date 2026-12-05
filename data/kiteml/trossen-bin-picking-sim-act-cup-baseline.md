# kiteml/trossen-bin-picking-sim-act-cup-baseline

## Resumen

El modelo `trossen-bin-picking-sim-act-cup-baseline` es una política de control robótico basada en la arquitectura ACT (Action Chunking with Transformers) desarrollada por Kite (kiteml). Resuelve una tarea concreta de manipulación: una estación bimanual WidowX AI debe recoger una taza roja y depositarla en una bandeja transparente. A partir de cuatro cámaras y 14 posiciones articulares de entrada, el modelo emite 14 objetivos articulares en bloques de 100 pasos.

Con 51.685.006 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto y especializado, no un modelo de lenguaje. Se entrenó sobre 17 episodios de la tarea de la taza (6.867 fotogramas) del split de entrenamiento del dataset `kiteml/trossen-bin-picking-sim-baseline`, con 30.000 pasos de entrenamiento a batch 8 sobre una A100 (aproximadamente 90 minutos).

Es relevante como referencia reproducible de políticas ACT en simulación: incluye evaluación en bucle cerrado sobre dos disposiciones de taza no vistas, con resultados publicados por condición de iluminación y con objetos adicionales, y se publica bajo Apache-2.0 junto con el código de evaluación. No lee instrucciones en lenguaje natural y solo sirve para la tarea de la taza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; horizonte de acción de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador visual y un transformer que predice secuencias de acciones (chunks) en lugar de acciones individuales. En este caso, la entrada son cuatro cámaras y 14 posiciones articulares, y la salida son 14 objetivos articulares emitidos en bloques de 100 pasos. El modelo no procesa instrucciones en lenguaje natural: está especializado únicamente en la tarea de la taza.

El entrenamiento usó los 17 episodios de la taza del split de entrenamiento del dataset `kiteml/trossen-bin-picking-sim-baseline` (6.867 fotogramas), renderizados el 22 de noviembre de 2026 con el nuevo escritorio. Se ejecutaron 30.000 pasos a batch 8 en una A100 (unos 90 minutos). Los pesos publicados son los del paso 30.000; existe una variante entrenada 90.000 pasos con los mismos datos y ajustes. Los datos derivan del dataset público `bin_picking` de Trossen Robotics (Apache-2.0) y se usa el ACT de LeRobot (Apache-2.0).

## Capacidades

- Control robótico de manipulación bimanual: recoger una taza roja y colocarla en una bandeja transparente.
- Fusión de cuatro cámaras y 14 posiciones articulares como entrada.
- Predicción de 14 objetivos articulares en chunks de 100 pasos.
- Ejecución en bucle cerrado en simulación sobre la estación WidowX AI.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni agentes conversacionales.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general ni audio: la visión es específica de las cámaras de la estación.

## Casos de uso

- Evaluación de referencia de políticas ACT: sirve como línea base reproducible para comparar variantes de datos, número de pasos o configuraciones de entrenamiento en la misma tarea de bin picking.
- Estudio de robustez ante iluminación: los resultados publicados por condición (luz de sala, baja, cálida) permiten analizar la sensibilidad del modelo a cambios visuales y diseñar aumentos de datos.
- Estudio de robustez ante distractores: la condición con objetos adicionales sobre la mesa permite medir la degradación del modelo en escenas no vistas.
- Docencia e investigación en imitación robótica: el modelo, el dataset y el código de evaluación forman un ejemplo completo y de bajo coste computacional (0,4 GB) para cursos y laboratorios.
- Prototipado en simulación antes de transferir a hardware: permite iterar sobre la política en un simulador de la estación antes de plantear experimentos en un robot real.
- Comparación de presupuestos de entrenamiento: junto con la variante de 90.000 pasos, permite analizar el efecto del número de pasos en el éxito de la tarea.

## Benchmarks y rendimiento

Evaluación en bucle cerrado sobre una copia simulada de la estación, 20 ejecuciones por test en dos disposiciones de taza no vistas:

| Condición | Colocaciones (de 20) |
|---|---|
| Luz de sala | 1 |
| Luz baja | 0 |
| Luz cálida | 0 |
| Objetos adicionales en la mesa | 2 |
| Total | 3 de 80 |

Levantó la taza en 33 ejecuciones y la colocó en 3, todas en la disposición en la que el brazo izquierdo la recoge. Comparativa con otras políticas de la taza sobre los mismos inicios y en el mismo orden (luz de sala, luz baja, luz cálida, objetos adicionales):

| Política | Pasos | Resultados |
|---|---|---|
| Este modelo | 30.000 | 1, 0, 0, 2 |
| Grabaciones reales | 30.000 | 9, 8, 9, 8 |
| Baseline | 90.000 | 10, 1, 0, 5 |
| All seven | 30.000 | 10, 10, 10, 10 |
| All seven | 90.000 | 9, 10, 8, 10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y pesos en safetensors, la huella es muy reducida (el repositorio completo ocupa 0,4 GB).
- GPU de entrenamiento documentada: una A100 para 30.000 pasos a batch 8 en unos 90 minutos.
- GPU recomendadas para inferencia: no disponible; por tamaño, cualquier GPU consumer moderna debería ser suficiente, aunque no se documenta.
- Cabe en GPU consumer: probablemente sí por tamaño de parámetros, sin confirmación del autor.
- Opciones de despliegue: LeRobot 0.6 o posterior mediante `ACTPolicy.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Resultado (total de 80) | Licencia |
|---|---|---|---|---|
| Este modelo (30.000 pasos) | 51,7 M | Taza, datos simulados | 3 | Apache-2.0 |
| `trossen-bin-picking-sim-act-cup-baseline-90k` | no disponible | Taza, mismos datos, 90.000 pasos | 16 | Apache-2.0 |
| `trossen-bin-picking-act-cup-real` | no disponible | Taza, grabaciones reales | 34 | no disponible |
| `trossen-bin-picking-sim-act-cup-all` (30.000 pasos) | no disponible | Taza, todos los episodios | 40 | no disponible |

## Limitaciones y advertencias

- Solo simulación: el autor indica que no se ha probado en un robot real.
- Solo tarea de la taza: no lee instrucciones y no generaliza a otros objetos u objetivos.
- Rendimiento bajo en bucle cerrado: 3 colocaciones de 80; falla sistemáticamente con luz baja y luz cálida.
- Dependencia de la disposición: todas las colocaciones exitosas ocurrieron en la disposición en la que el brazo izquierdo recoge la taza.
- Entrenado con solo 17 episodios (6.867 fotogramas), lo que limita la diversidad de escenas.
- El autor sustituyó los pesos entrenados con renders anteriores el 24 de noviembre de 2026; conviene verificar la versión al reproducir resultados.
- Riesgo de sobreajuste a la apariencia del simulador y del escritorio nuevo.
- Licencia Apache-2.0 permite uso comercial, pero los datos derivan del dataset público `bin_picking` de Trossen Robotics (Apache-2.0); conviene revisar las condiciones de ese dataset para usos derivados.
- No apto para producción en robótica real sin validación adicional y sin datos de la estación física.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/trossen-bin-picking-sim-baseline
- Variante de 90.000 pasos: https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-baseline-90k
- Política entrenada con grabaciones reales: https://huggingface.co/kiteml/trossen-bin-picking-act-cup-real
- Política con todos los episodios (30.000 pasos): https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all
- Política con todos los episodios (90.000 pasos): https://huggingface.co/kiteml/trossen-bin-picking-sim-act-cup-all-90k
- Repositorio de tests y evaluación: https://github.com/kite-ml/trossen-bin-picking-sim-datasets
- Sitio del autor: https://kiteml.com
