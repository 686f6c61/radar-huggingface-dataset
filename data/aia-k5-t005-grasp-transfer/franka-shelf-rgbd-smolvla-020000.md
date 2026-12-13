# aia-k5-t005-grasp-transfer/franka-shelf-rgbd-smolvla-020000

## Resumen

`franka-shelf-rgbd-smolvla-020000` es un checkpoint de política robótica basado en SmolVLA, publicado por el usuario `aia-k5-t005-grasp-transfer` en Hugging Face. Está entrenado para que un brazo robótico Franka FR3 realice tareas de recogida de objetos de una estantería (shelf-picking) dentro del simulador Isaac Sim. El modelo consume un vector de estado de 8 dimensiones junto con tres cámaras (frontal, de muñeca y de profundidad de muñeca) y produce acciones de 8 dimensiones.

El checkpoint corresponde al paso de entrenamiento 20.000 de un pipeline de aprendizaje por imitación con LeRobot. Su interés es acotado: se trata de un artefacto de investigación de un proyecto concreto (GraspTransfer, equipo T005, AI20K), con cero descargas y cero likes en el momento de la consulta, y sin model card en castellano ni en inglés (la documentación original está en vietnamita).

Es importante señalar que la configuración del modelo no es original: el repositorio fuente solo contenía los pesos (`model.safetensors`) y el conjunto de normalización, por lo que el `config.json` y los `policy_*.json` se reconstruyeron a partir de otro checkpoint del mismo autor. Existen suposiciones explícitas sobre la resolución de la cámara de profundidad y el tamaño del chunk de acciones, lo que condiciona su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, librería LeRobot) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | estado de 8 dimensiones; cámaras front, wrist y wrist_depth |
| Salida | acción de 8 dimensiones |
| Paso de entrenamiento | 20.000 |
| Entorno | Isaac Sim (Franka FR3, shelf-picking) |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es una política visión-lenguaje-acción de la familia LeRobot: combina un codificador visual y un modelo de lenguaje pequeño que condiciona la generación de acciones sobre el estado del robot y las imágenes de cámara. En este checkpoint concreto, la política recibe tres flujos visuales (frontal, muñeca y profundidad de muñeca) más un vector de estado de 8 dimensiones, y emite un vector de acción de 8 dimensiones. El chunk de acciones se asume de 50 pasos, aunque este dato procede de la reconstrucción de la configuración y no de un `train_config.json` original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; el autor indica explícitamente que no conserva el `train_config.json` y que los hiperparámetros, el dataset y el número de pasos de esta ejecución no quedaron registrados. La innovación técnica reseñable es el uso de la cámara de profundidad de muñeca (`wrist_depth`), que diferencia este checkpoint de la versión de referencia, junto con el flujo de reconstrucción de configuración a partir de un checkpoint hermano (paso 040000) asumiendo que todos los tensores comparten nombre y forma.

## Capacidades

- Control robótico de manipulación: genera acciones de 8 dimensiones para un brazo Franka FR3 en tareas de recogida de estantería.
- Percepción multimodal: integra imagen frontal, imagen de muñeca e imagen de profundidad de muñeca.
- Aprendizaje por imitación: política entrenada a partir de demostraciones, no de recompensas explícitas.
- Condicionamiento por estado: incorpora un vector de estado de 8 dimensiones como entrada adicional.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo de pensamiento; el modelo está especializado en control motor.

## Casos de uso

- Investigación en manipulación robótica: sirve como punto de partida para estudiar políticas SmolVLA en entornos simulados Isaac Sim con un Franka FR3, permitiendo comparar el efecto de añadir profundidad de muñeca frente a la versión de referencia.
- Recogida de objetos en estantería (shelf-picking): el modelo está entrenado específicamente para esta tarea, por lo que puede emplearse como baseline en experimentos de picking en simulación.
- Evaluación de robustez con profundidad: al incorporar `wrist_depth`, es útil para analizar si la información de profundidad mejora la precisión de agarre en comparación con políticas que solo usan RGB.
- Reproducción de experimentos de transferencia: el nombre del repositorio (`grasp-transfer`) sugiere su uso en estudios de transferencia sim-to-real o entre entornos; puede servir como referencia de un checkpoint intermedio (paso 20.000).
- Docencia y formación: adecuado para prácticas de aprendizaje por imitación con LeRobot en un caso concreto y acotado, con la salvedad de que la configuración es reconstruida.
- Benchmarking interno de políticas VLA: útil para comparar el rendimiento de SmolVLA frente a otras políticas en la misma tarea y entorno, aunque sin garantías de reproducibilidad exacta por la falta de `train_config.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 450 millones de parámetros, en FP32 los pesos ocupan aproximadamente 1,8 GB y en FP16 unos 0,9 GB, a lo que hay que sumar el coste de los codificadores visuales y del estado de inferencia.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 8 GB de VRAM podría alojar los pesos en FP16, aunque el rendimiento real depende del pipeline LeRobot y de las cámaras.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas como RTX 3060, 4060, 4070 o 4090, siempre que se disponga de suficiente VRAM para los tres flujos de imagen; no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka-shelf-rgbd-smolvla-020000 | 450 M | no disponible | Shelf-picking Franka FR3 en Isaac Sim | no disponible | Hugging Face (0 descargas) |
| franka-shelf-smolvla-pool-pair (mismo autor) | no disponible | no disponible | Shelf-picking, paso 040000, sin profundidad de muñeca | no disponible | Hugging Face |
| Políticas SmolVLA genéricas de LeRobot | variable | no disponible | Manipulación general | según versión | Hugging Face / LeRobot |

La comparación con alternativas externas no está disponible en la información proporcionada; el único punto de referencia directo es el checkpoint hermano del mismo autor, que sirvió para reconstruir la configuración.

## Limitaciones y advertencias

- Configuración reconstruida: el `config.json` y los `policy_*.json` no son originales, sino que se derivaron de otro checkpoint asumiendo nombres y formas de tensor idénticos; esto puede introducir discrepancias.
- Suposiciones no verificadas: la resolución de la cámara `wrist_depth` (3×240×320) y el chunk de acciones de 50 pasos son hipótesis del autor, no datos confirmados.
- Falta de trazabilidad del entrenamiento: no existe `train_config.json`, por lo que se desconocen dataset, hiperparámetros y número exacto de pasos.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas no disponibles: la model card está en vietnamita y no se documentan capacidades multilingües.
- Especialización estrecha: el modelo solo está entrenado para una tarea y un entorno concretos (shelf-picking con Franka FR3 en Isaac Sim); no se espera generalización a otras tareas, robots o entornos reales sin ajuste adicional.
- Riesgo de alucinación y sesgos: no evaluado ni documentado; al tratarse de una política de control, el riesgo se manifiesta como acciones erróneas o agarres fallidos, no como texto inventado.
- Sin validación externa: cero descargas y cero likes; no hay evidencia de que el checkpoint haya sido evaluado por terceros.
- Fecha de creación futura (2026-12-13) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-rgbd-smolvla-020000
- Pesos fuente: https://huggingface.co/aia-k5-t005-grasp-transfer/a100-raw-weights (commit `71697f14`, carpeta `franka-shelf-rgbd-smolvla-20261210/020000`)
- Checkpoint de referencia para la configuración: https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-smolvla-pool-pair (paso 040000)
- LeRobot (librería): no se proporciona enlace en la información disponible.
