# neil-robot/smolvla_pick_cup_angle

## Resumen

SmolVLA for Neil: pick up the cup es un checkpoint de política vision-language-action (VLA) afinado a partir de `lerobot/smolvla_base` para controlar a Neil, un manipulador móvil de código abierto construido con piezas LEGO SPIKE Prime, una Raspberry Pi 4 y un Build HAT. El modelo resuelve una tarea concreta: llevar al robot hasta un vaso de papel sobre una mesa y levantarlo. No es un modelo de lenguaje general, sino un controlador neuronal que traduce observaciones sensoriales (estado de los motores e imágenes de dos cámaras) en comandos de actuación.

El checkpoint corresponde al paso 10.000 del entrenamiento, seleccionado por su autora, Qiqian Qiu, como el mejor de su serie de modelos para la tarea del vaso. Se entrenó con 46 demostraciones teleoperadas con mando (4.989 fotogramas a 10 fps) durante unos 50 minutos en una NVIDIA A100, usando LeRobot 0.6.1. El modelo tiene 450.046.176 parámetros y se distribuye en formato safetensors bajo licencia Apache-2.0.

Su relevancia es práctica: demuestra el flujo completo de afinado de un VLA pequeño sobre hardware robótico de bajo coste, reproducible con la librería LeRobot y con requisitos de cómputo modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA); detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo recibe una instruccion de tarea en texto; en el entrenamiento se uso la frase "pick up the cup") |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA afinada desde `lerobot/smolvla_base`. Recibe como entradas el estado del robot (ángulo de cada rueda desde el inicio de la ejecución, y posiciones del brazo y la pinza), la instrucción de tarea "pick up the cup" y dos imágenes: `camera1` (Pi Camera frontal del robot) y `camera2` (teléfono situado sobre la mesa, con vista cenital). Genera como salida bloques de 50 acciones para los cuatro motores (dos ruedas, brazo y pinza), en el modo de acción denominado `angle`.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `pick_cup_angle`: 46 demostraciones teleoperadas con mando, 4.989 fotogramas a 10 fps. Se ejecutaron 10.000 pasos con tamaño de lote 32, tasa de aprendizaje 1e-4, 1.000 pasos de calentamiento y decaimiento coseno, semilla 1000, en una única NVIDIA A100 durante aproximadamente 50 minutos. Se guardó un checkpoint cada 2.000 pasos y se seleccionó el final (paso 10.000). Los hiperparámetros completos están en `train_config.json`, con las rutas del clúster sustituidas por `/path/to/vla`. No se documentan detalles de composición del dataset más allá de las demostraciones, ni fases de RLHF o DPO.

## Capacidades

- Control robótico de manipulación móvil: genera comandos de motor para las dos ruedas, el brazo y la pinza.
- Percepción visual multimodal: procesa simultáneamente una vista frontal y una vista cenital.
- Condicionamiento por instrucción de tarea en lenguaje natural (entrenado con "pick up the cup").
- Predicción de acciones en bloques de 50 pasos (action chunking).
- Ejecución de una tarea específica de recogida de objetos (un vaso de papel) sobre una mesa.
- Integración con el ecosistema LeRobot para inferencia en el robot Neil.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto libre ni otras modalidades (audio).

## Casos de uso

- Recogida de objetos en laboratorio: el modelo ejecuta la secuencia de aproximación al vaso y levantamiento con la pinza, usando la vista frontal y la cenital para localizar el objetivo.
- Base para nuevos afinados: sirve como punto de partida para entrenar políticas de otras tareas sobre el mismo robot Neil, reutilizando la arquitectura SmolVLA y el pipeline de LeRobot.
- Reproducción de experimentos de VLA de bajo coste: permite replicar el flujo completo (teleoperación, dataset, entrenamiento en A100, despliegue) con hardware LEGO SPIKE Prime y Raspberry Pi 4.
- Evaluación de action chunking en robótica: útil para estudiar cómo afecta la predicción de bloques de 50 acciones a la estabilidad del control en un manipulador móvil.
- Demostraciones educativas: ejemplo didáctico de entrenamiento de políticas robóticas con instrucciones en lenguaje natural para cursos y talleres.
- Pruebas de robustez perceptual: al depender de dos cámaras, permite analizar el efecto de cambios de iluminación o punto de vista sobre el éxito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en precisión completa (fp32) serían aproximadamente 1,8 GB de pesos, y en fp16 unos 0,9 GB, sin contar activaciones ni buffers de imagen.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100; para inferencia no se especifica GPU concreta.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM, aunque no está documentado por el autor.
- Opciones de despliegue: LeRobot 0.6.1 (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neil-robot/smolvla_pick_cup_angle | 450.046.176 | no disponible | Recogida de vaso en robot Neil | Apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA base para afinado | no disponible | Hugging Face |
| Otros VLA de la familia LeRobot | no disponible | no disponible | Manipulación robótica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado únicamente para la tarea "pick up the cup" con el robot Neil; no generaliza a otras tareas ni a otro hardware sin nuevo afinado.
- Dataset pequeño: 46 demostraciones y 4.989 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación o apariencia del objeto.
- Dependencia de dos cámaras y de una configuración física concreta (LEGO SPIKE Prime, Raspberry Pi 4, Build HAT).
- Riesgo de fallo en la manipulación sin métricas publicadas de tasa de éxito; no hay benchmarks que cuantifiquen su fiabilidad.
- Privacidad: las grabaciones originales muestran personas identificables en el laboratorio y el modelo se entrenó con las grabaciones sin difuminar los rostros; el dataset no se publica hasta aplicar el desenfoque.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea se usó en inglés.
- Licencia Apache-2.0 permite uso comercial, pero las marcas LEGO y Raspberry Pi tienen restricciones de uso de marca ajenas a la licencia del modelo.
- No se documentan sesgos específicos más allá del posible sesgo de las condiciones del laboratorio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neil-robot/smolvla_pick_cup_angle
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Librería LeRobot: https://github.com/huggingface/lerobot
