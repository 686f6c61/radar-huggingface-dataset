# Midory568/bachelor-thesis-robotwin

## Resumen

`Midory568/bachelor-thesis-robotwin` es un repositorio de Hugging Face que sirve como archivo público de un trabajo de fin de grado (bachelor thesis) sobre modelos mundo-acción (*world-action models*, WAM) aplicados al benchmark robótico RoboTwin. Incluye los datasets Clean-5 en formato HDF5, código de entrenamiento y evaluación, registros de ejecuciones y checkpoints entrenados de tres variantes: `FastWAM Native`, `AMR-WAM v3.1` y `JEPA-WAM`.

El repositorio no es un modelo único con pesos y arquitectura documentados al estilo de un LLM, sino un paquete de artefactos de investigación reproducibles: datos (~15,4 GB), proyecto de entrenamiento y evaluación, y checkpoints EMA finales (~67,3 GB), sumando 16,6 GB en el enlace principal y remitiendo a un repositorio hermano para modelos y código de LIBERO.

Su relevancia es exclusivamente académica y de reproducibilidad: permite auditar los experimentos de la tesis, reevaluar los checkpoints en RoboTwin Clean-5 y reutilizar las variantes WAM en investigación sobre manipulación robótica. No hay información pública sobre arquitectura interna, número de parámetros ni ventana de contexto, por lo que la ficha trata esos campos como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se describen variantes WAM: FastWAM Native, AMR-WAM v3.1, JEPA-WAM; sin detalle arquitectónico público) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoints EMA (formato concreto no disponible); datasets en HDF5 |

## Arquitectura y entrenamiento

La información disponible identifica tres variantes de modelo mundo-acción: `FastWAM Native` (`clean5_native`), `AMR-WAM v3.1` (`clean5_amr_v31`) y `JEPA-WAM` (`clean5_jepa_wam`), entrenadas sobre el subconjunto RoboTwin Clean-5. El repositorio archiva código de entrenamiento y evaluación bajo `project/` (paquetes `amr-robotwin` y `jepa-robotwin-v2`) y checkpoints EMA finales en `runs/`, correspondientes a dos configuraciones: 5 épocas (`step002800`) y 10 épocas (`step005590`) para cada variante.

No se publican en la información disponible detalles sobre el backbone, el número de parámetros, el volumen de datos, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas de ajuste. Las etiquetas indican únicamente el dominio (robótica, world-action-model, RoboTwin) y las variantes WAM. Los datos HDF5 cubren cinco tareas: `beat_block_hammer`, `lift_pot`, `open_laptop`, `pick_dual_bottles` y `place_a2b_left`, junto con una caché de texto UMT5, semillas de evaluación y estadísticas.

## Capacidades

- Archivo y reproducción de experimentos de modelos mundo-acción para manipulación robótica sobre RoboTwin Clean-5.
- Checkpoints entrenados listos para reevaluar en las cinco tareas incluidas (`beat_block_hammer`, `lift_pot`, `open_laptop`, `pick_dual_bottles`, `place_a2b_left`).
- Datasets HDF5 con semillas de evaluación y estadísticas para comparación reproducible entre variantes (Native, AMR-WAM v3.1, JEPA-WAM).
- Caché de texto UMT5 para codificación de instrucciones lingüísticas en las tareas.
- Paquetes de código de entrenamiento y evaluación para `amr-robotwin` y `jepa-robotwin-v2`.
- Registros de ejecuciones (*run records*) para trazabilidad de hiperparámetros y resultados.
- No hay información sobre capacidades de generación de texto, razonamiento, visión generalista, tool calling ni diálogo multilingüe; estas capacidades no forman parte del alcance del repositorio.

## Casos de uso

- Reproducción académica de la tesis: descargar los datasets Clean-5 y los checkpoints EMA (`step002800`, `step005590`) para verificar los resultados publicados en el trabajo de fin de grado.
- Reevaluación de variantes WAM: ejecutar el código de `project/` sobre las semillas de evaluación para comparar `FastWAM Native`, `AMR-WAM v3.1` y `JEPA-WAM` en igualdad de condiciones.
- Investigación en manipulación robótica: reutilizar las cinco tareas RoboTwin Clean-5 como banco de pruebas controlado en experimentos propios de aprendizaje por imitación o modelos mundo-acción.
- Análisis de escalado en épocas: comparar los checkpoints de 5 épocas frente a los de 10 épocas para estudiar convergencia y sobreajuste en las tareas de manipulación.
- Base para trabajos derivados: usados como punto de partida (*fine-tuning*) de nuevos experimentos en RoboTwin, con datasets y código ya empaquetados.
- Auditoría de reproducibilidad: revisar los *run records* para documentar hiperparámetros, métricas y configuración de entrenamiento en publicaciones o revisiones por pares.
- Extensión a LIBERO: complementar los experimentos de RoboTwin con el repositorio hermano `bachelor-thesis-wam-models` y el dataset `bachelor-thesis-wam-libero-data` para comparar dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los parámetros del modelo no están publicados.
- Repositorio de 16,6 GB en el enlace principal: requiere suficiente espacio en disco para datasets (~15,4 GB), código y checkpoints; la model card menciona además ~67,3 GB de checkpoints EMA en `runs/`.
- GPU recomendadas: no disponible (no hay indicaciones del autor sobre GPU utilizadas en entrenamiento o evaluación).
- Cabe en consumidor: no disponible.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma tarea con datos de parámetros, contexto o rendimiento verificables. El único punto de comparación interno son las tres variantes del propio repositorio (`FastWAM Native`, `AMR-WAM v3.1` y `JEPA-WAM`), pero sin métricas publicadas en la información disponible.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso o validación externa.
- Sin detalles de arquitectura, parámetros, datos de entrenamiento ni ventana de contexto en la información disponible: no se puede estimar coste de inferencia ni escalabilidad.
- Al alcance limitado a RoboTwin Clean-5 (cinco tareas concretas de manipulación), no es una base generalizable a otras tareas robóticas sin ajuste.
- Riesgo de sobreajuste a los escenarios del benchmark; los checkpoints de 10 épocas no están comparados con métricas publicadas.
- Licencia MIT en el enlace principal: permite uso comercial y modificación según el texto MIT, pero conviene verificar las licencias de los datasets y del código de terceros incluidos en `data/` y `project/` antes de reutilizarlos en producción.
- Idiomas y sesgos: no disponibles; no hay evaluación de sesgos ni de robustez fuera de las tareas incluidas.
- El tamaño descrito en la model card (~15,4 GB de datos + ~67,3 GB de checkpoints) excede el tamaño del repositorio visible (16,6 GB): verificar antes de asumir que todos los artefactos están disponibles en el clon.
- No se documenta compatibilidad con runtimes de inferencia estándar, por lo que el despliegue en producción requeriría trabajo adicional de adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/Midory568/bachelor-thesis-robotwin
- Repositorio hermano de modelos y código LIBERO: https://huggingface.co/Midory568/bachelor-thesis-wam-models
- Dataset hermano LIBERO: https://huggingface.co/datasets/Midory568/bachelor-thesis-wam-libero-data
- Benchmark RoboTwin (referencia del autor): no disponible como enlace en la información proporcionada
- Paper o blog de la tesis: no disponible en la información proporcionada
