# advanced-control/act_piper_pour_rice_return3

## Resumen

`advanced-control/act_piper_pour_rice_return3` es una política de imitación robótica basada en el método Action Chunking with Transformers (ACT), publicada por el usuario `advanced-control` en Hugging Face dentro del ecosistema LeRobot. No es un modelo de lenguaje: es un modelo de visión-a-acción que, dados el estado articular del robot y tres cámaras (mano, pecho y vista superior), predice un vector de acción de 7 dimensiones. El nombre sugiere una tarea de manipulación con un robot Piper: verter arroz y volver.

El modelo se entrenó con el dataset `advanced-control/piper_pour_rice_return_1215b`, compuesto por 50 episodios y 13.390 fotogramas a 15 FPS, mediante 100.000 pasos de entrenamiento con AdamW, batch size 8 y learning rate 1e-5. Cuenta con 51.670.663 parámetros en formato safetensors, ocupa 0,2 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada pero práctica: es un ejemplo reproducible de entrenamiento de una política ACT con LeRobot 0.6.1 para un robot concreto y una tarea concreta, útil como referencia de pipeline de imitación, no como modelo generalista. No tiene descargas ni likes registrados y el autor no ha publicado resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por fotograma) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de aprendizaje por imitación que predice bloques cortos de acciones futuras en lugar de una única acción por paso. La arquitectura combina un codificador de observaciones visuales (tres cámaras de 360x640 con 3 canales) y un codificador del estado articular de 7 dimensiones, con un decodificador transformer que genera un chunk de acciones de 7 dimensiones. Esta formulación reduce el error de composición acumulado típico de las políticas que predicen acción a acción y suele alcanzar tasas de éxito altas con datos de teleoperación.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_return_1215b`: 50 episodios, 13.390 fotogramas, 15 FPS, tarea etiquetada como "task". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta composición del dataset más allá del número de episodios ni si hubo aumentos de datos, regularización o técnicas adicionales como decodificación especulativa.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones (posición/orientación o articulaciones, según el robot Piper) a partir de observaciones visuales y estado articular.
- Predicción por chunks de acción (ACT), lo que permite movimientos más suaves y robustos que el control paso a paso.
- Fusión de tres vistas de cámara: `camera_hand`, `camera_chest` y `camera_top`, cada una de 360x640 con 3 canales.
- Consumo de `observation.state` de forma `(7,)` y producción de `action` de forma `(7,)`.
- Ejecución en robot real mediante `lerobot-rollout` con estrategia `base`.
- Entrenamiento y reentrenamiento con `lerobot-train` usando `--policy.type=act`.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general ni modo thinking: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Automatización de la tarea de verter arroz y volver con un robot Piper: la política está entrenada específicamente para esa secuencia y puede ejecutarse en bucle con `lerobot-rollout --duration=60` sobre el robot calibrado.
- Referencia de pipeline de imitación con LeRobot: sirve para validar la instalación de LeRobot 0.6.1, la configuración de cámaras y el flujo `lerobot-train` → `lerobot-rollout` antes de entrenar políticas propias.
- Reentrenamiento con datos propios: el checkpoint puede usarse como punto de partida o como plantilla de configuración (`--policy.type=act`) para adaptar la tarea a otro objeto o a otra posición inicial.
- Evaluación de robustez visual: al consumir tres cámaras simultáneas, permite estudiar cómo afectan cambios de iluminación, oclusiones o distracciones a una política ACT concreta.
- Banco de pruebas de hardware: útil para comprobar latencia de inferencia y sincronización de cámaras en un robot de bajo coste antes de escalar a tareas más complejas.
- Docencia y formación en robótica de imitación: ejemplo completo y pequeño (0,2 GB) para explicar chunking de acciones, codificación visual y despliegue con LeRobot en un taller práctico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la sección de evaluación sin rellenar y el autor indica explícitamente que no hay resultados de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros en safetensors, el peso en memoria es de aproximadamente 0,2 GB en fp32; el consumo real depende de los tres flujos de vídeo de 360x640 y del tamaño del chunk de acción, no documentado.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer con al menos 4-6 GB de VRAM debería ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4070, RTX 4090), aunque no está confirmado por el autor.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=advanced-control/act_piper_pour_rice_return3`; entrenamiento con `lerobot-train --policy.type=act --policy.device=cuda`. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponible. La frecuencia de entrenamiento fue de 15 FPS, pero no se reporta la tasa de inferencia en robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `advanced-control/act_piper_pour_rice_return3` | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot (referencia del método) | variable | no aplica | tasas de éxito altas reportadas en el paper ACT | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Políticas Diffusion Policy (alternativa de imitación) | variable | no aplica | no disponible en esta búsqueda | según implementación | Hugging Face / GitHub |

No se dispone de comparativas cuantitativas con modelos concretos de la misma tarea (verter arroz con robot Piper) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con 50 episodios de una única tarea y un único robot, la política probablemente sobreajusta a posiciones, iluminación y configuración de cámara del dataset.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural más allá de la etiqueta de tarea "task".
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay cláusulas adicionales documentadas.
- Caveats para producción: sin evaluación en robot real, sin métricas de tasa de éxito, sin datos de latencia y sin descargas ni validación comunitaria. El nombre del repositorio y del dataset (`return3`, `return_1215b`) sugiere iteraciones internas no documentadas. No se especifica el tipo exacto de robot Piper ni la calibración requerida. La búsqueda web asociada devolvió resultados no relacionados (IObit Advanced SystemCare), por lo que no aporta información adicional sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_return3
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_return_1215b
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_return_1215b
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
