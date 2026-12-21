# LinChou/physical-ai26-cup-stacking-entry-act-v1

## Resumen

El modelo `LinChou/physical-ai26-cup-stacking-entry-act-v1` es un checkpoint de la arquitectura ACT (Action Chunking Transformer) entrenado con la librería LeRobot para una tarea concreta de robótica simulada: apilar una taza azul sobre una taza rosa dentro del curso "Physical AI 2026". Lo publica el usuario LinChou como entrada del curso y no es un modelo de lenguaje ni de visión generalista, sino una política de control (policy) que mapea observaciones de imagen frontal y de muñeca junto con observaciones de articulaciones a secuencias de acciones del robot.

El checkpoint se entrenó con 252 demostraciones del dataset de entrada del curso y se evaluó en el evaluador público del mismo, alcanzando 92 éxitos sobre 100 ensayos en la semilla reservada 2026, tras obtener 23/24 en la semilla de desarrollo 42. Su relevancia es acotada: sirve como referencia funcional para reproducir la tarea de cup stacking en el entorno del curso y como ejemplo de pipeline LeRobot ACT con action chunking de 100 pasos y replanificación cada 100 pasos.

El repositorio ocupa 0,2 GB y los metadatos del Hub reportan 51.673.736 parámetros. No dispone de descargas ni likes, no declara licencia ni idiomas, y su uso fuera del entorno de simulación del curso no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Pipeline | robotics |
| Libreria | lerobot |
| Chunk de acciones | 100 pasos, replanificación cada 100 pasos |
| Checkpoint | 50.000 pasos de entrenamiento |
| SHA-256 de pesos | 1907e0dfba7d4a47b47f0ed868c6cc7c89a267fb7338584a240383704c8a1a93 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer de chunking de acciones diseñado para imitación robótica que predice bloques de acciones futuras en lugar de una acción por paso. En este checkpoint el chunk es de 100 pasos y se replanifica cada 100 pasos, lo que reduce la frecuencia de inferencia y suaviza la ejecución. Las entradas son imágenes de la cámara frontal y de la cámara de muñeca, junto con observaciones de articulaciones (joint observations). No se detalla en la información disponible el número de capas, dimensiones de embedding, mecanismo de atención ni el esquema exacto de fusión de modalidades.

El entrenamiento se realizó con 252 demostraciones del dataset `LinChou/physical-ai26-cup-stacking-entry-v1` del curso. No se especifican el número total de tokens, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste por refuerzo; en el contexto de ACT lo habitual es entrenamiento supervisado por imitación, pero la model card no lo confirma explícitamente. La evaluación se hizo con el evaluador y el runtime del proyecto del curso en la revisión `38ee8af`, que incluye las correcciones de controles del 15 de diciembre. El checkpoint seleccionado es el de 50.000 pasos.

## Capacidades

- Control robótico simulado para la tarea específica de apilar una taza azul sobre una taza rosa.
- Política de imitación basada en ACT con predicción de chunks de 100 acciones y replanificación cada 100 pasos.
- Consumo de observaciones multimodales: imagen frontal, imagen de muñeca y observaciones de articulaciones.
- Ejecución en el entorno de simulación del curso "Physical AI 2026" con el runtime y evaluador del proyecto `iamal12/physical-ai-2026-cup-stacking`.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes conversacionales.
- No tiene capacidades multilingües ni de visión generalista fuera del dominio de la tarea entrenada.

## Casos de uso

- Reproducción de la tarea del curso: ejecutar el checkpoint con el evaluador público en la revisión `38ee8af` para verificar los 92/100 éxitos en la semilla 2026 y comparar con otras entradas del curso.
- Línea base de referencia para participantes: usar este ACT de 50.000 pasos como punto de partida para comparar políticas propias en la misma tarea de cup stacking y en el mismo entorno simulado.
- Estudio de action chunking: analizar el efecto del chunk de 100 pasos y la replanificación cada 100 pasos sobre la tasa de éxito y la suavidad de la trayectoria en una tarea de manipulación de precisión.
- Pipeline de entrenamiento LeRobot: servir como ejemplo reproducible de carga de un dataset de demostraciones (252 episodios), entrenamiento ACT y evaluación con el runtime del curso.
- Evaluación de robustez a semillas: emplear el checkpoint para medir la variabilidad de éxito entre la semilla de desarrollo 42 (23/24) y la semilla reservada 2026 (92/100) en un único entorno.
- Docencia y formación en robótica de imitación: ilustrar el flujo completo observación multimodal (frontal + muñeca + joints) a acción en un caso acotado y verificable.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Contexto |
|---|---|---|
| Semilla de desarrollo 42 | 23/24 exitos | Evaluacion de desarrollo |
| Semilla reservada 2026 (evaluador publico del curso) | 92/100 exitos | Un entorno, revision `38ee8af` con correcciones del 15 de diciembre |
| Pasos de entrenamiento del checkpoint | 50.000 | Checkpoint seleccionado |
| Demostraciones de entrenamiento | 252 | Dataset `physical-ai26-cup-stacking-entry-v1` |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no aplican a una política robótica de tarea específica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos safetensors en un repositorio de 0,2 GB, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se especifica el pico de memoria durante la inferencia con las dos cámaras.
- GPU recomendadas: no disponible; por tamaño de parámetros, cualquier GPU con unos pocos GB de VRAM libre debería ser suficiente, pero la model card no lo confirma.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del checkpoint, sin dato explícito del autor.
- Opciones de despliegue: librería LeRobot con el runtime del proyecto `iamal12/physical-ai-2026-cup-stacking` en la revisión `38ee8af`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la replanificación cada 100 pasos implica una inferencia por cada bloque de 100 acciones, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de información sobre otros checkpoints ACT del mismo curso ni de políticas comparables con métricas públicas en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LinChou/physical-ai26-cup-stacking-entry-act-v1 | 51.673.736 | no disponible | 92/100 en semilla 2026; 23/24 en semilla 42 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de tarea única: solo está entrenado para apilar la taza azul sobre la taza rosa en el entorno simulado del curso; no generaliza a otras tareas ni a robots distintos sin reentrenamiento.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial o la redistribución no están autorizados de forma explícita.
- Sin idiomas declarados: no es un modelo de lenguaje y no tiene capacidades de texto.
- Evaluación limitada a un único entorno y a dos semillas (42 y 2026); no hay datos de robustez ante cambios de iluminación, posiciones iniciales, fricción u otras variaciones de simulación.
- Dependencia del runtime: los resultados de 92/100 están ligados a la revisión `38ee8af` del proyecto del curso y a las correcciones de controles del 15 de diciembre; otras revisiones pueden dar métricas distintas.
- Sin cuantizaciones documentadas ni requisitos de hardware publicados; el despliegue fuera del runtime del curso no está validado.
- Riesgo de sobreajuste a las 252 demostraciones del dataset de entrada; no se reportan métricas de generalización fuera de las semillas evaluadas.
- SHA-256 de pesos publicado (`1907e0dfba7d4a47b47f0ed868c6cc7c89a267fb7338584a240383704c8a1a93`) para verificación de integridad, pero sin firma ni procedencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LinChou/physical-ai26-cup-stacking-entry-act-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/LinChou/physical-ai26-cup-stacking-entry-v1
- Proyecto del curso (revisión `38ee8af`): https://github.com/iamal12/physical-ai-2026-cup-stacking/tree/38ee8aff82afcb60e9dd650f807f8d98bb21b0f9
- Librería LeRobot: no disponible en la información proporcionada (referenciada por el tag `lerobot`).
