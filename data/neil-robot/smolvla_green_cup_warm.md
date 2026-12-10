# neil-robot/smolvla_green_cup_warm

## Resumen

SmolVLA for Neil: green cup, warm start es una política de visión-lenguaje-acción (VLA) de tipo SmolVLA afinada para controlar a Neil, un manipulador móvil de código abierto construido con piezas de LEGO SPIKE Prime, una Raspberry Pi 4 y un Build HAT. El modelo lee el estado del robot (velocidad de las dos ruedas y posición del brazo y la pinza) junto con dos cámaras y emite secuencias de acciones para los cuatro motores, con el objetivo concreto de recoger una taza verde.

Lo desarrolla el usuario neil-robot y parte de `lerobot/smolvla_base`, aunque en este caso el ajuste fino se hizo por arranque en caliente desde un modelo anterior del mismo robot (`pick_cup_pos2`, entrenado para levantar una taza blanca) en lugar de desde el modelo base directamente. Se trata de un checkpoint intermedio del entrenamiento, concretamente el paso 1.000 de 5.000, elegido por el equipo.

Con 450 millones de parámetros y un repositorio de 0,9 GB en formato safetensors, es un modelo pequeño y especializado, pensado para inferencia en el propio robot o en hardware modesto. Su relevancia es práctica: demuestra un flujo completo de ajuste fino de un VLA sobre un robot de bajo coste con datos de demostración recogidos con mando, dentro del ecosistema LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), basada en `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es un SmolVLA, una política de visión-lenguaje-acción que combina percepción visual con generación de acciones motoras. Recibe como entrada el estado del robot (velocidades de las dos ruedas y posiciones del brazo y la pinza) y dos imágenes de cámara: `camera1`, la Pi Camera frontal del robot, y `camera2`, un teléfono situado sobre la mesa con vista cenital. La salida son bloques de 50 acciones para los cuatro motores, en el modo de acción `delta` que usa el código de inferencia de Neil: grados que aún debe girar cada rueda y posiciones objetivo del brazo y la pinza.

El entrenamiento se realizó con LeRobot 0.6.1 durante 5.000 pasos, con tamaño de lote 32, tasa de aprendizaje 5e-5 y semilla 1000, en una única NVIDIA A100, guardando un checkpoint cada 1.000 pasos. Los datos son 49 demostraciones teleoperadas con mando (`green_cup`), con 5.128 fotogramas a 10 fps, grabadas el 22 de octubre de 2026 en un taller de Physical AI. El punto de partida fue `pick_cup_pos2`, un SmolVLA afinado previamente sobre 47 demostraciones de levantar una taza blanca, lo que constituye el arranque en caliente que da nombre al modelo. Los detalles completos están en `train_config.json`, con las rutas del clúster sustituidas por `/path/to/vla`.

## Capacidades

- Control robótico de manipulador móvil: genera acciones para dos ruedas, brazo y pinza a partir de estado y visión.
- Percepción visual con dos cámaras simultáneas (frontal y cenital).
- Generación de secuencias de acción en bloques de 50 pasos (action chunking).
- Ejecución de una tarea concreta de manipulación: recoger una taza verde.
- Aprendizaje por imitación a partir de demostraciones teleoperadas con mando.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos de pensamiento, visión general o audio más allá de la percepción visual propia de la política.

## Casos de uso

- Recogida de objetos en robot de bajo coste: el modelo ejecuta la tarea de coger una taza verde sobre la mesa, adecuado porque está entrenado específicamente sobre demostraciones de esa tarea y ese robot.
- Investigación en aprendizaje por imitación: sirve como ejemplo reproducible de ajuste fino de un VLA con pocas demostraciones (49 episodios) y un único paso de entrenamiento en A100.
- Arranque en caliente entre tareas: el flujo desde `pick_cup_pos2` (taza blanca) a `green_cup` (taza verde) ilustra cómo reutilizar un checkpoint previo para acelerar una nueva tarea con menos datos.
- Docencia y talleres de robótica: al ejecutarse sobre LEGO SPIKE Prime, Raspberry Pi 4 y Build HAT, es un caso práctico para enseñar pipelines VLA completos en hardware asequible.
- Evaluación de políticas intermedias: al ser el checkpoint del paso 1.000 de 5.000, permite comparar el rendimiento de checkpoints tempranos frente a los finales en la misma tarea.
- Integración en el ecosistema LeRobot: puede cargarse con la librería `lerobot` y servir como referencia para adaptar SmolVLA a otros robots o tareas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, el peso en precisión completa ronda los 0,9 GB, por lo que en fp16 cabría en torno a 1 GB de VRAM más el coste de las dos cámaras y del procesamiento.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA A100; para inferencia no se especifican requisitos.
- Compatibilidad con GPU de consumo: no documentada, aunque por tamaño es plausible en GPUs consumer, sin confirmación del autor.
- Opciones de despliegue: librería `lerobot` (versión de entrenamiento 0.6.1); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neil-robot/smolvla_green_cup_warm | 450.046.176 | no disponible | Recoger taza verde (Neil) | apache-2.0 | Hugging Face, 17 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Política VLA general base | no disponible en la informacion | Hugging Face (modelo base) |
| pick_cup_pos2 (modelo previo de Neil) | no disponible en la informacion | no disponible | Levantar taza blanca (Neil) | no disponible en la informacion | Uso interno del proyecto |

## Limitaciones y advertencias

- Especialización extrema: solo está entrenado para recoger una taza verde con Neil; no es un modelo general.
- Checkpoint intermedio: corresponde al paso 1.000 de 5.000, por lo que su rendimiento puede ser inferior al de checkpoints posteriores del mismo entrenamiento.
- Dependencia de hardware y calibración: asume la configuración exacta de Neil (dos ruedas, brazo, pinza, Pi Camera frontal y cámara cenital) y el modo de acción `delta`; no es portable sin adaptación.
- Datos sensibles: las grabaciones originales muestran personas identificables y el modelo se entrenó con las versiones sin desenfocar; las grabaciones no se publican hasta anonimizar los rostros.
- Riesgo de alucinación y fallos de ejecución: como política de imitación, puede producir acciones incorrectas ante estados o escenas no vistas en las demostraciones.
- Dataset pequeño: 49 demostraciones y 5.128 fotogramas limitan la generalización a variaciones de iluminación, posición de la taza o del robot.
- Licencia Apache-2.0 permite uso comercial, pero las marcas LEGO, SPIKE y Raspberry Pi no patrocinan ni respaldan el proyecto; su uso debe respetar las marcas de terceros.
- No se documentan idiomas, cuantizaciones ni requisitos de contexto, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neil-robot/smolvla_green_cup_warm
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
