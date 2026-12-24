# chengenwu/moe-planner750-fast-plug-charger

## Resumen

`chengenwu/moe-planner750-fast-plug-charger` es una politica de robótica basada en flow matching entrenada por el usuario chengenwu para la tarea de inserción de enchufe de ManiSkill (`plug charger`). El modelo aprende por imitación a partir de las primeras 750 demostraciones generadas con un planificador de movimiento del dataset `chengenwu/fast-exp-plug-charger`, de las cuales 735 se emplean para entrenamiento y el resto como validación.

La política recibe como entrada el estado articular (7 posiciones del brazo y 2 de los dedos) junto con tres imágenes RGB de 256 x 256 píxeles, y produce bloques de 16 pasos de objetivos de posición articular (7 articulaciones más la pinza). El entrenamiento se extendió durante 60 épocas, equivalentes a 86 280 actualizaciones con lotes de 64 y semilla de entrenamiento 0.

Su relevancia es acotada: se trata de un checkpoint de investigación con 0 descargas y 0 me gusta, sin licencia declarada ni idiomas especificados, publicado como formato `robopolicy` de solo pesos (no permite reanudar el entrenamiento). Resulta útil como referencia reproducible para quienes trabajan en imitación robótica con ManiSkill y quieran evaluar o reutilizar políticas de flow matching entrenadas con datos de planificador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de flow matching (imitación robótica, formato robopolicy) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija: estado articular + 3 imágenes 256 x 256) |
| Tipos de cuantización | no disponible (checkpoint en `latest.pt`, solo pesos) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, formato robopolicy, solo pesos) |

## Arquitectura y entrenamiento

La información disponible no detalla el backbone neuronal concreto (número de capas, dimensión de los embeddings o mecanismo de atención), pero sí identifica el método: una política de flow matching, familia de modelos de difusión/generación continua que aprenden un campo vectorial que transporta ruido a acciones. La entrada combina estado propioceptivo (9 dimensiones: 7 articulaciones del brazo y 2 de los dedos) con tres vistas RGB de 256 x 256 obtenidas probablemente de cámaras de la escena simulada. La salida son chunks de 16 pasos con objetivos de posición para 7 articulaciones y la pinza, estrategia típica de imitación por chunks que reduce la acumulación de error a plazo largo.

El dataset de entrenamiento proviene de `chengenwu/fast-exp-plug-charger`: se tomaron las primeras 50 demostraciones de `raw/planner/` y el resto de `raw/planner_baselines/` hasta completar 750, dejando 735 para entrenamiento y las demás para validación. Se realizaron 60 épocas (86 280 actualizaciones con batch 64, semilla 0). El repo incluye `train_config.json`, estadísticas de normalización (`normalization.json`), un registro de pérdida (`metrics.jsonl`) y puntuaciones por fotograma de las 750 demostraciones sobre cada cuarto fotograma (26 579 fotogramas) con percentiles, usadas por las configuraciones que descargan la política. No se documenta uso de RLHF, DPO ni otras técnicas de ajuste preferencial.

## Capacidades

- Generación de trayectorias de control articular en tareas de inserción robótica (plug charger) dentro de ManiSkill.
- Condicionamiento multimodal: estado articular (9 dimensiones) más tres imágenes RGB de 256 x 256.
- Predicción por chunks de 16 pasos de objetivos de posición (7 articulaciones y pinza), útil para control a frecuencia reducida.
- Evaluación en inferencia mediante el formato robopolicy de solo pesos.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni tool calling.
- No se documenta soporte de agentes, multi-step reasoning ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas de imitación en ManiSkill: cargar `base/moe/latest.pt` y ejecutar rollouts en el entorno de plug charger para comparar con las políticas de referencia del dataset.
- Reproducción de experimentos de flow matching robótico: el repo incluye `train_config.json`, `normalization.json` y `metrics.jsonl`, lo que permite reconstruir hiperparámetros y curva de pérdida para replicar el entrenamiento con los mismos 735 episodios.
- Análisis de calidad de datos: los archivos `demo_scores.npz` y su JSON adjunto ofrecen puntuaciones por fotograma de las 750 demostraciones (cada cuarto fotograma, 26 579 en total), útiles para estudiar correlación entre calidad de trayectoria y rendimiento.
- Punto de partida para ajuste fino ligero: aunque el checkpoint es solo pesos y no se puede reanudar entrenamiento, puede inicializar una política similar en la misma tarea y dataset para comparar rendimiento frente a entrenamientos desde cero.
- Investigación en chunking de acciones: sirve como caso práctico de predicción por bloques de 16 pasos con estado propioceptivo y visión, útil para medir el efecto del horizonte de chunk en la tasa de éxito de inserción.
- Validación de pipelines de inferencia robopolicy: permite probar herramientas de carga, normalización y ejecución de políticas antes de integrarlas en el stack de control real o simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repo ocupa 0,2 GB, lo que sugiere un modelo pequeño apto para GPU de gama media, pero no se detalla el número de parámetros ni el coste por rollout.
- GPU recomendadas: no disponible. Por el tamaño del repositorio es razonable esperar que quepa en tarjetas consumer, aunque no se especifica en la documentación.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño total de 0,2 GB es compatible con cualquier GPU consumer relativamente reciente.
- Opciones de despliegue: carga en Python mediante el formato robopolicy dentro del entorno ManiSkill. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tipología).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chengenwu/moe-planner750-fast-plug-charger | Flow matching, imitación, ManiSkill | Estado articular (9D) + 3 RGB 256x256 | Chunks de 16 pasos (7 articulaciones + pinza) | no disponible | Hugging Face, 0 descargas |
| Otras políticas del mismo dataset (`fast-exp-plug-charger`) | no disponible | no disponible | no disponible | no disponible | En el dataset del mismo autor |
| Alternativas genéricas de imitación (diffusion policy, ACT, etc.) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información suministrada para comparar con modelos similares en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni atribución; conviene consultar con el autor antes de cualquier uso más allá de investigación.
- Checkpoint de solo pesos: no se puede reanudar el entrenamiento, lo que impide extender épocas o ajustar hiperparámetros a partir de este estado.
- Ámbito muy restringido: entrenado solo para la tarea de inserción de enchufe en ManiSkill con 735 trayectorias de planificador; la generalización a otras tareas, objetos o entornos no está documentada.
- Dependencia del entorno y de la normalización: requiere usar `normalization.json` y las convenciones de observación (9D de estado y tres cámaras 256 x 256) para que las salidas sean válidas.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones inválidas por acumulación de error; el chunk de 16 pasos mitiga parcialmente este problema.
- Sin métricas publicadas: no hay tasas de éxito ni comparativas de rendimiento en el repo, por lo que la calidad real de la política no está verificada.
- Repositorio con 0 descargas y 0 me gusta: no hay evidencia pública de validación por parte de terceros.
- No se documenta sesgo de datos, diversidad de demostraciones ni cobertura de condiciones de iluminación o posiciones iniciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengenwu/moe-planner750-fast-plug-charger
- Dataset de entrenamiento: https://huggingface.co/datasets/chengenwu/fast-exp-plug-charger
