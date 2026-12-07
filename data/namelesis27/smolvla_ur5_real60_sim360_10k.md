# namelesis27/smolvla_ur5_real60_sim360_10k

## Resumen

SmolVLA UR5 Table Pick-and-Place es un modelo de política robótica (vision-language-action, VLA) obtenido mediante ajuste fino completo de `lerobot/smolvla_base` sobre un conjunto mixto de 60 episodios reales y 360 episodios simulados con 3D Gaussian Splatting. Lo desarrolla el usuario `namelesis27` y está pensado para una tarea concreta: recoger un cubo rojo de una mesa y depositarlo en una caja blanca con un brazo UR5 equipado con pinza Robotiq 2F-85. El modelo resuelve el problema de transferir habilidades de manipulación aprendidas por imitación desde simulación a un robot real (sim2real) con muy pocos datos reales.

La arquitectura subyacente es SmolVLA, un VLA compacto con backbone SmolVLM2 que combina percepción visual multi-cámara, instrucciones de lenguaje en cuatro etapas y predicción de acciones en chunks de 50 pasos. Con 450 millones de parámetros totales y 392,9 millones entrenables, es lo bastante pequeño para entrenarse en una única GPU de consumo (RTX 5060 Ti de 16 GB) en menos de dos horas, lo que lo hace relevante para iteración rápida en laboratorios con recursos limitados.

El interés actual del modelo reside en su enfoque de aumento de datos: 360 episodios generados en un gemelo digital MuJoCo + 3DGS del espacio de trabajo real, con cámaras calibradas (D436 externa y D405 en muñeca) y sombras de contacto dinámicas, que se combinan con solo 60 trayectorias reales para el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre backbone SmolVLM2 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenado en bf16) |
| Idiomas soportados | no disponible (instrucciones en ingles en las 4 etapas de la tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, un VLA que combina un codificador visual (backbone SmolVLM2) con un experto de acciones y una proyección de estado. La entrada consta de dos vistas RGB de 480x640 (cámara externa D436 y cámara de muñeca D405), un vector de estado de 7 dimensiones (seis articulaciones del UR5 más posición de la pinza) y una instrucción de lenguaje. La salida es un chunk de 50 acciones de 7 dimensiones: delta de pose del TCP (dx, dy, dz, drx, dry, drz) más un comando binario de pinza (0.0 o 1.0).

El entrenamiento fue un ajuste fino completo (sin congelar el codificador visual ni el experto, con proyección de estado entrenable) sobre 420 episodios y 154.122 fotogramas a 20 fps. Se usó `lerobot==0.7.0` y `torch==2.9.0+cu128` en una RTX 5060 Ti de 16 GB, con precisión mixta bf16 y gradient checkpointing no reentrante sobre el backbone SmolVLM2, alcanzando un pico de 4,06 GB asignados. La programación fue de 10.000 pasos con batch de 6, AdamW (lr 5e-5 con decaimiento coseno a 2,5e-6, 500 pasos de calentamiento, grad_clip 10,0) y un tiempo total de 1 h 59 min 36 s (1,39 pasos/s). La pérdida descendió de 2,813 en el paso 100 a 0,350 en el paso 10.000, con norma de gradiente estabilizada en torno a 2,0.

La innovación técnica principal es la generación de datos simulados mediante un gemelo digital con 3D Gaussian Splatting: se eliminó el cubo verde del entorno, se aplanaron los splats del cubo y la pinza, se calibraron las dos cámaras y se añadió una sombra de contacto dinámica atenuada por altura para que las imágenes sintéticas coincidan con la apariencia real. Los 60 episodios reales se muestrearon uniformemente (índices 0, 3, 6, ..., 177) del dataset `namelesis27/ur5_table_staged_box15_find_trimmed`.

## Capacidades

- Generación de acciones de manipulación robótica en chunks de 50 pasos a partir de observaciones visuales y estado de articulaciones.
- Seguimiento de instrucciones de lenguaje estructuradas en cuatro etapas: localizar el cubo rojo, agarrarlo y levantarlo, moverlo sobre la caja blanca y depositarlo soltándolo.
- Percepción visual multi-cámara (vista externa fija y vista de muñeca) para localización del objeto y control fino del agarre.
- Control de pinza binario (abrir/cerrar) integrado en la predicción de acciones.
- Transferencia sim2real: la política entrenada con datos sintéticos 3DGS y reales está pensada para ejecutarse en el UR5 físico.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües generales ni modos de razonamiento explícito.

## Casos de uso

- Pick-and-place automatizado en laboratorio: el modelo ejecuta la secuencia completa de recogida de un cubo rojo y depósito en una caja blanca sobre una mesa UR5, usando las cuatro instrucciones de etapa como guía.
- Investigación en sim2real: sirve como referencia para estudiar cuánto dato real es necesario cuando se aumenta con 360 episodios 3DGS, comparando el rendimiento con el modelo base sin ajuste.
- Prototipado rápido de políticas VLA: con 450 M de parámetros y entrenamiento en una RTX 5060 Ti en dos horas, permite iterar sobre datasets pequeños y validar pipelines de LeRobot antes de escalar.
- Replicación de entornos digitales: el enfoque de gemelo digital MuJoCo + 3DGS con cámaras calibradas y sombras dinámicas se puede reutilizar para generar datos de otras tareas de mesa con el mismo robot.
- Benchmark de imitación con lenguaje: útil para evaluar cómo afectan las instrucciones por etapas al éxito de la tarea frente a políticas sin condicionamiento lingüístico.
- Formación y docencia en robótica: el modelo y su receta de entrenamiento (configuración, curva de pérdida, VRAM) sirven como ejemplo reproducible de ajuste fino VLA en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la curva de pérdida de entrenamiento:

| Paso | Pérdida | Norma de gradiente | LR |
|---:|---:|---:|---:|
| 100 | 2,813 | 29,163 | 5,1e-6 |
| 500 | 0,833 | 7,824 | 4,5e-5 |
| 1.000 | 0,567 | 4,541 | 4,9e-5 |
| 2.000 | 0,490 | 3,293 | 4,6e-5 |
| 3.000 | 0,426 | 2,748 | 4,1e-5 |
| 5.000 | 0,385 | 2,450 | 2,7e-5 |
| 7.000 | 0,362 | 2,076 | 1,3e-5 |
| 10.000 | 0,350 | 2,015 | 2,5e-6 |

No se reportan tasas de éxito en el robot real ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM de entrenamiento observada: pico de 4,06 GB asignados y 4,38 GB reservados con bf16 y gradient checkpointing en una RTX 5060 Ti de 16 GB.
- VRAM de inferencia estimada: no disponible en la información proporcionada; con 450 M de parámetros en bf16 los pesos ocupan aproximadamente 0,9 GB, por lo que debería caber en GPUs de consumo con 8 GB o más, aunque no se confirma.
- GPU recomendadas: RTX 5060 Ti 16 GB (usada para el ajuste fino); para inferencia se espera que cualquier GPU con al menos 8 GB sea suficiente, sin datos confirmados.
- Cabe en GPU de consumo: sí, el entrenamiento se completó en una RTX 5060 Ti.
- Opciones de despliegue: librería `lerobot` (versión 0.7.0 usada en entrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: 1,39 pasos/s durante el entrenamiento con batch 6; no se reporta latencia de inferencia en el robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namelesis27/smolvla_ur5_real60_sim360_10k | 450 M | no disponible | Pick-and-place UR5 con lenguaje | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA general base para ajuste fino | no disponible | Hugging Face |
| Otras políticas VLA de mayor tamaño (p. ej. OpenVLA, RT-2) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado solo para la tarea de cubo rojo a caja blanca con UR5 y pinza Robotiq 2F-85; no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- Dependencia del entorno: asume las cámaras D436 y D405 en posiciones calibradas y un espacio de trabajo concreto; cambios de iluminación, fondo o montaje pueden degradar el rendimiento.
- Instrucciones en inglés y limitadas a cuatro frases de etapa; no hay evidencia de comprensión de lenguaje libre ni multilingüe.
- Riesgo de sobreajuste a la apariencia simulada: aunque se añadieron sombras y se calibraron cámaras, la brecha visual entre 3DGS y el mundo real puede provocar fallos en sim2real no cuantificados.
- No se reportan tasas de éxito, sesgos ni evaluaciones en el robot físico, por lo que el rendimiento real es desconocido.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin datos de cuantización ni de contexto: no se puede evaluar su despliegue en entornos con restricciones de memoria o latencia estrictas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namelesis27/smolvla_ur5_real60_sim360_10k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/namelesis27/ur5_table_staged_box15_find_trimmed
- Librería LeRobot: https://github.com/huggingface/lerobot
