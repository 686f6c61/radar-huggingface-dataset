# chengenwu/sd0_plug_charger_hole4mm_sidecam_randsocket_vargrasp_1000mp_full_resmoe64_sd0

## Resumen

`sd0_plug_charger_hole4mm_sidecam_randsocket_vargrasp_1000mp_full_resmoe64_sd0` es una política de robótica basada en flow matching, publicada por el usuario chengenwu, para la tarea de inserción de enchufe en el entorno ManiSkill `PlugCharger-Hole4mm-SideCam-RandSocket-v1`. No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones (estado articular del brazo y de los dedos, más imágenes RGB de tres cámaras) a objetivos de posición articular en bloques de 16 pasos.

El modelo se entrena sobre 1000 demostraciones generadas por un planificador de movimiento del dataset `chengenwu/PlugCharger-Hole4mm-SideCam-RandSocket-v1` (975 para entrenamiento y 25 en validación), durante 60 épocas (188.580 actualizaciones con batch 64 y semilla 0). Su relevancia es acotada: sirve como referencia reproducible para políticas de manipulación precisa con variación de agarre y socket aleatorio, y su nombre sugiere una variante MoE con 64 expertos, aunque la model card no detalla la arquitectura interna.

El repositorio ocupa 0,4 GB e incluye el checkpoint en formato robopolicy con estado del optimizador, la configuración de entrenamiento, estadísticas de normalización, el registro de pérdida y puntuaciones por fotograma de las primeras 50 demostraciones de entrenamiento. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de flow matching; el nombre del repositorio indica variante MoE con 64 expertos (no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; entrada por fotograma con historial implícito en la observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | robopolicy (`base/moe/latest.pt`, con estado del optimizador) |

## Arquitectura y entrenamiento

La model card describe una política de flow matching entrenada con imitación sobre demostraciones de un planificador de movimiento. La entrada es el estado articular (7 posiciones del brazo más 2 de los dedos) junto con imágenes RGB de 256 x 256 píxeles procedentes de tres cámaras: `hand_camera`, `third_person_camera` y `side_camera`. La salida son bloques de 16 pasos de objetivos de posición articular (7 articulaciones más gripper).

El entrenamiento usa 975 de las 1000 demostraciones del directorio `raw/planner/` del dataset, reservando 25 para validación, con 60 épocas, 188.580 actualizaciones a batch 64 y semilla 0. El repositorio incluye `train_config.json` con los ajustes, `normalization.json` con estadísticas de normalización, `metrics.jsonl` con el registro de pérdida y `demo_scores.npz` con valores por fotograma cada 4 fotogramas de las primeras 50 demostraciones de entrenamiento (2.753 fotogramas) junto con sus percentiles. El nombre del repositorio sugiere una configuración MoE de 64 expertos, pero la model card no aporta detalles sobre el número de parámetros ni la estructura de la red.

## Capacidades

- Generación de acciones de control: produce objetivos de posición articular en bloques de 16 pasos para un brazo de 7 articulaciones con gripper.
- Política visuomotora: combina estado propioceptivo con tres vistas RGB de 256 x 256.
- Inserción precisa con tolerancia de 4 mm en el agujero del enchufe, según la denominación del entorno (`Hole4mm`).
- Generalización a socket aleatorio (`RandSocket`) y variación de agarre (`vargrasp`), según el nombre del entorno y del repositorio.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: es un modelo de control específico de tarea.

## Casos de uso

- Evaluación reproducible en ManiSkill: cargar el checkpoint en el entorno `PlugCharger-Hole4mm-SideCam-RandSocket-v1` para medir la tasa de éxito de la política frente a las 25 demostraciones de validación retenidas.
- Línea base para comparación de políticas: usar esta política de flow matching como referencia al evaluar otros métodos de imitación (difusión, ACT, VLA) en la misma tarea de inserción.
- Estudio de variación de agarre: analizar cómo se comporta la política cuando el enchufe se sujeta con orientaciones distintas, aprovechando la variante `vargrasp` del entorno.
- Análisis de sensibilidad a cámaras: comparar el peso de `side_camera`, `hand_camera` y `third_person_camera` en el rendimiento, ya que la política consume las tres vistas.
- Depuración de datos de planificador: usar `demo_scores.npz` y sus percentiles para identificar fotogramas anómalos en las demostraciones de entrenamiento y filtrar datos antes de reentrenar.
- Reentrenamiento y ajuste fino: partir de `train_config.json` y `normalization.json` para reproducir el entrenamiento con otra semilla o con un subconjunto de demostraciones y comparar curvas de pérdida en `metrics.jsonl`.
- Integración en pipelines de simulación a gran escala: desplegar la política en entornos ManiSkill paralelizados para generar datos de evaluación o de aumento de dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones con otras políticas; solo menciona el registro de pérdida de entrenamiento (`metrics.jsonl`) y las puntuaciones por fotograma de las demostraciones (`demo_scores.npz`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB e incluye el estado del optimizador, por lo que el checkpoint de inferencia es probablemente menor.
- GPU recomendadas: no disponible. Al tratarse de una política visuomotora con tres cámaras de 256 x 256 y bloques de 16 pasos, es razonable esperar que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; no se especifican requisitos mínimos.
- Opciones de despliegue: formato robopolicy (`base/moe/latest.pt`); no se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Descarga: `HF_HUB_DISABLE_XET=1 hf download chengenwu/sd0_plug_charger_hole4mm_sidecam_randsocket_vargrasp_1000mp_full_resmoe64_sd0 --local-dir sd0_plug_charger_hole4mm_sidecam_randsocket_vargrasp_1000mp_full_resmoe64_sd0`.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la documentación proporcionada. Como referencia de categoría, existirían políticas de imitación para manipulación en ManiSkill (por ejemplo, basadas en difusión o en arquitecturas tipo ACT), pero no hay datos en la información disponible para comparar parámetros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse solo con demostraciones de un planificador en un entorno concreto, la política puede sobreajustarse a la distribución de esas trayectorias y fallar ante perturbaciones no vistas.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones fuera de distribución cuando la observación se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje; su entrada se limita a estado articular y tres imágenes de 256 x 256.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: el checkpoint incluye estado del optimizador, lo que aumenta el tamaño del repositorio; el nombre del repositorio sugiere MoE de 64 expertos sin confirmación en la model card; no hay métricas de éxito publicadas; el modelo está atado al entorno ManiSkill `PlugCharger-Hole4mm-SideCam-RandSocket-v1` y a la configuración de cámaras y articulaciones descrita.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chengenwu/sd0_plug_charger_hole4mm_sidecam_randsocket_vargrasp_1000mp_full_resmoe64_sd0
- Dataset de entrenamiento: https://huggingface.co/datasets/chengenwu/PlugCharger-Hole4mm-SideCam-RandSocket-v1
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
