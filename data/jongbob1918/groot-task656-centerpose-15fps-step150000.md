# jongbob1918/groot-task656-centerpose-15fps-step150000

## Resumen

GR00T Task 656 es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 en Hugging Face. Se trata de un checkpoint de entrenamiento en el paso global 150.000, entrenado sobre un conjunto de datos propio de tareas de manipulación robótica con un muestreo de 15 FPS. El modelo conserva la arquitectura Gr00tN1d7 del modelo base y sus 3.144.016.000 parámetros totales, y está empaquetado como artefacto de inferencia (pesos safetensors, índice, configuraciones y estadísticas de normalización), no como respaldo exacto de entrenamiento.

El modelo resuelve el problema de especializar un modelo fundacional de robótica en un conjunto concreto de tareas (identificado como "task 656", con variante "centerpose"), de modo que un robot pueda ejecutar políticas de control visomotor a partir de observaciones visuales y estado del robot. Es relevante para quienes trabajan con el stack LeRobot y GR00T, porque demuestra el flujo de ajuste fino sobre el modelo de NVIDIA y publica los datos de entrenamiento asociados, lo que facilita la reproducibilidad.

No se dispone de información sobre idiomas, resultados de benchmarks ni métricas de rendimiento en la información proporcionada. El autor indica explícitamente que la subida no afirma ninguna métrica de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo fundacional de robótica de NVIDIA) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (dos shards) + índice |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Tamano del repositorio | 9,5 GB |
| Paso de entrenamiento | 150.000 (global step) |
| Frecuencia de muestreo del dataset | 15 FPS |
| Episodios / fotogramas del dataset | 319 episodios / 79.638 fotogramas |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gr00tN1d7 del modelo base NVIDIA GR00T-N1.7-3B, un modelo fundacional orientado a control robótico visomotor. No se dispone en la información proporcionada de detalles sobre la composición interna de la arquitectura (tipo de transformer, mecanismos de atención, módulos de acción) más allá de la etiqueta Gr00tN1d7.

El entrenamiento se realizó mediante ajuste fino del modelo base sobre el conjunto de datos `jongbob1918/cyclo-lerobot-task656-centerpose-15fps`, con 319 episodios y 79.638 fotogramas muestreados a 15 FPS. El checkpoint corresponde al paso global 150.000. El repositorio incluye los dos shards de pesos originales, el índice, las configuraciones de modelo, procesador y embodiment, y las estadísticas de normalización. No se incluyen el estado del optimizador, del scheduler ni del generador de números aleatorios (RNG), por lo que el artefacto sirve para inferencia pero no permite reanudar el entrenamiento de forma exacta. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de políticas de control robótico visomotor a partir de observaciones visuales y estado del robot.
- Ejecución de tareas de manipulación especializadas correspondientes al conjunto de datos de ajuste fino (task 656, variante centerpose).
- Integración con el ecosistema LeRobot y el stack GR00T de NVIDIA.
- Compatibilidad con el formato de embodiment y procesador del modelo base GR00T-N1.7-3B.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, modo de razonamiento (thinking), visión general, audio u otras capacidades adicionales.

## Casos de uso

- Control de manipulación robótica especializada: el modelo puede desplegarse para ejecutar las tareas concretas del dataset de ajuste fino (task 656 con variante centerpose), usando las observaciones visuales y el estado del robot como entrada para generar acciones.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar cómo se comporta un modelo fundacional de robótica tras un ajuste fino sobre 319 episodios y casi 80.000 fotogramas.
- Reproducción de experimentos: al publicarse el dataset asociado y las configuraciones, permite reproducir o extender el flujo de entrenamiento sobre el modelo base GR00T-N1.7-3B.
- Evaluación de políticas visomotoras en simulación: puede integrarse en entornos simulados compatibles con el stack GR00T para comparar el rendimiento de la política ajustada frente al modelo base.
- Desarrollo de pipelines de robótica con LeRobot: el formato de embodiment y las estadísticas de normalización incluidas facilitan la integración en flujos de trabajo basados en LeRobot.
- Base para nuevos ajustes finos: al ser un checkpoint intermedio (paso 150.000), puede utilizarse como punto de partida para especializaciones adicionales o para estudiar la evolución del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la subida no afirma ninguna métrica de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3.144.016.000 parámetros y pesos en safetensors (repositorio de 9,5 GB), la inferencia en precisión completa requeriría del orden de decenas de GB de memoria, pero no se confirma el tipo de precisión de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el pipeline es robotics y el stack esperado es GR00T/LeRobot).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GR00T Task 656 (este modelo) | 3.144.016.000 | no disponible | NVIDIA Open Model License | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3B | no disponible | NVIDIA Open Model License | Hugging Face (modelo fundacional de NVIDIA) |
| Otros ajustes finos de GR00T | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks comparativos ni sobre otros modelos de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- El autor no afirma ninguna métrica de rendimiento; no hay evidencia publicada de la calidad de la política entrenada.
- El checkpoint no incluye estado de optimizador, scheduler ni RNG, por lo que no permite reanudar el entrenamiento de forma exacta.
- El modelo está especializado en un conjunto concreto de tareas (task 656, centerpose); su generalización a otras tareas no está documentada.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas (los idiomas figuran como no disponibles).
- La licencia NVIDIA Open Model License impone condiciones de uso; debe revisarse antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Al derivar del modelo base NVIDIA GR00T-N1.7-3B, hereda las limitaciones y restricciones de licencia del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/groot-task656-centerpose-15fps-step150000
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task656-centerpose-15fps
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
