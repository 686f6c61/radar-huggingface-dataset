# aia-k5-t005-grasp-transfer/checkpoint-act_so101_20k

## Resumen

El modelo `checkpoint-act_so101_20k` es una política de control robótico basada en ACT (Action Chunking Transformer) entrenada con la librería LeRobot de Hugging Face. Lo publica el usuario `aia-k5-t005-grasp-transfer` como checkpoint de referencia para el robot SO-101, un brazo manipulador de 6 articulaciones con dos cámaras (`up` y `side`). El modelo resuelve una tarea concreta de pick-and-place entrenada sobre el dataset `svla_so101_pickplace`.

La relevancia de este checkpoint es fundamentalmente práctica y de formato: sirve como ejemplo de estructura de repositorio conforme al estándar de importación de GraspTransfer, permitiendo verificar el flujo de carga de checkpoints LeRobot (configuración, pesos, procesadores de normalización y configuración de entrenamiento). El propio autor advierte que es una muestra de disposición de archivos y no un modelo pensado para competir en evaluación.

Arquitectónicamente es una política ACT, un transformer ligero de imitación que predice secuencias de acciones (action chunks) a partir de observaciones visuales y del estado de las articulaciones. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, está en la gama de modelos pequeños orientados a despliegue en tiempo real sobre hardware de robot de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación LeRobot |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `train_config.json` y procesadores de política en JSON y safetensors |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que mapea observaciones (imágenes de las cámaras `up` y `side` más el vector de estado de las 6 articulaciones del SO-101) a fragmentos de acciones de control. La política aprende por imitación supervisada a partir de demostraciones teleoperadas, sin refuerzo ni RLHF. El checkpoint corresponde a 20.000 pasos de entrenamiento sobre el dataset `svla_so101_pickplace`.

El repositorio sigue la disposición raíz de LeRobot, sin subcarpetas: `config.json` define el tipo de política y las dimensiones de entrada y salida (estado, acción y cámaras); `model.safetensors` contiene los pesos; `train_config.json` registra la configuración de entrenamiento y el `dataset.repo_id`; y los ficheros `policy_*processor*.json` y `*.safetensors` aportan las estadísticas de normalización de entradas y salidas. No se dispone de información sobre composición exacta del dataset, número de episodios ni aumentos de datos.

## Capacidades

- Control robótico de pick-and-place sobre el brazo SO-101 de 6 articulaciones.
- Predicción de secuencias de acciones (action chunking) a partir de observaciones visuales de dos cámaras y del estado articular.
- Política de imitación entrenada específicamente para una tarea y un robot, sin generalización declarada a otras tareas.
- No admite instrucciones en lenguaje natural: el autor indica explícitamente que ACT no recibe comandos y no puede seleccionar el objeto a recoger.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un modelo de lenguaje.
- Capacidades multilingües: no aplica.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera del pipeline de robótica.

## Casos de uso

- Verificación del flujo de importación de checkpoints LeRobot: el repositorio replica la estructura raíz esperada (`config.json`, `model.safetensors`, `train_config.json`, procesadores), por lo que sirve para probar la validación de tipo de política, dimensiones de estado/acción y cámaras.
- Prueba de la validación de compatibilidad robot-dataset: al importar, la aplicación comprueba las dimensiones de estado y acción y las cámaras frente al robot del dataset de entrenamiento, lo que permite ejercitar ese control de integridad.
- Referencia de formato para nuevos checkpoints ACT: equipos que entrenen sus propias políticas pueden usar esta disposición como plantilla de publicación.
- Despliegue de demostración en el SO-101: ejecutar la política sobre el brazo con las cámaras `up` y `side` para reproducir la tarea de pick-and-place del dataset `svla_so101_pickplace`.
- Validación de pipelines de inferencia LeRobot: comprobar la carga de procesadores de normalización y la coherencia entre configuración y pesos antes de desplegar políticas propias.
- Base para experimentos de imitación: punto de partida para comparar arquitecturas o ajustar hiperparámetros en tareas de manipulación con el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que el checkpoint es una muestra de disposición de archivos y no debe usarse para comparar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros y un repositorio de 0,2 GB, cabe holgadamente en GPUs de consumo, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU moderna con al menos unos pocos GB de memoria sería suficiente; los datos concretos no se especifican.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con memoria suficiente para 0,2 GB de pesos más los tensores de inferencia; no se detallan modelos concretos.
- Opciones de despliegue: librería LeRobot (`lerobot`), con descarga vía `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| checkpoint-act_so101_20k | 51,7 M | no aplica | Pick-and-place SO-101 (sin comandos) | Apache 2.0 | Hugging Face |
| SmolVLA (mencionado por el autor) | no disponible | no disponible | Política que acepta comandos en lenguaje natural | no disponible | no disponible |

El autor señala que una política válida para el escenario estándar de GraspTransfer debe aceptar instrucciones en lenguaje natural, algo que ACT no permite; en ese sentido, SmolVLA se cita como alternativa adecuada. No se dispone de más datos comparativos.

## Limitaciones y advertencias

- No acepta comandos en lenguaje natural: no puede seleccionar el objeto a recoger, por lo que no supera el escenario estándar de GraspTransfer.
- Es una muestra de disposición de archivos, no un modelo para comparar resultados; el autor lo desaconseja explícitamente para evaluación.
- Entrenado para una única tarea y un único robot (SO-101 con cámaras `up` y `side`); no se declara generalización a otras tareas, objetos o morfologías.
- Sin datos publicados sobre sesgos, tasa de alucinación (no aplica como modelo generativo de texto) ni robustez ante cambios de iluminación o posición.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías de rendimiento en producción.
- Al importar, la aplicación exige que las dimensiones de estado/acción y las cámaras coincidan con el robot del dataset de entrenamiento; si el laboratorio no dispone del dataset indicado en `train_config.json`, el usuario debe seleccionar uno manualmente.
- Sin descargas ni valoraciones en el momento de la consulta, lo que limita la evidencia de uso real.

## Enlaces

- Hugging Face: https://huggingface.co/aia-k5-t005-grasp-transfer/checkpoint-act_so101_20k
- Descarga: `hf download aia-k5-t005-grasp-transfer/checkpoint-act_so101_20k --local-dir checkpoint-act_so101_20k`
- LeRobot: no disponible en la información proporcionada
- Dataset `svla_so101_pickplace`: no disponible en la información proporcionada
- SmolVLA: no disponible en la información proporcionada
