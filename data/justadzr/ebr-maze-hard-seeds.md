# justadzr/ebr-maze-hard-seeds

## Resumen

EBR on Maze-Hard: three training seeds es un conjunto de checkpoints de investigación publicados por el usuario justadzr en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de tres réplicas de entrenamiento de un Energy-Based Reasoner (EBR), una arquitectura de razonamiento por bucle descrita en el artículo arXiv 2611.08977. Los checkpoints se han generado con el código de los autores originales (repositorio `wwillchen/ebr`, commit aaeddf7) y su receta `train/maze_hard`, con 50.000 pasos de entrenamiento y semillas 2077, 2177 y 2277, una GPU por ejecución.

El interés de esta publicación es la reproducibilidad: el artículo original emplea la semilla 2077 en el paso 50.000, y este repositorio añade dos semillas adicionales para evaluar la varianza del entrenamiento en la tarea Maze-Hard sobre 4.500 laberintos de validación reservados. Es material de investigación, no un modelo listo para producción.

El repositorio ocupa 3,1 GB y contiene 20 checkpoints por semilla (cada 2.500 pasos), un fichero `all_config.yaml` y un `SHA256SUMS` con los hashes de verificación. No hay información sobre arquitectura en parámetros, contexto o idiomas, por lo que los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Energy-Based Reasoner (EBR) con razonamiento por bucle, segun arXiv 2611.08977; parametros no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `.pth`, no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`train_state_step<N>.pth`), mas `all_config.yaml` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es un Energy-Based Reasoner, un modelo de razonamiento iterativo por bucle que, segun la descripcion del artículo citado, explota la "intuición" de modelos con razonamiento en bucle mediante guiado basado en memoria. El entrenamiento se ha realizado con el código de los autores (`wwillchen/ebr`, commit aaeddf7) y la receta `train/maze_hard` con los ajustes de la ejecución publicada originalmente: 50.000 pasos, una GPU por semilla.

Se publican tres ejecuciones independientes con semillas 2077, 2177 y 2277. Para cada una se guardan 20 checkpoints intermedios cada 2.500 pasos, lo que permite estudiar la curva de entrenamiento y la sensibilidad a la inicialización. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la tarea es Maze-Hard, un benchmark de laberintos, y la validación se realiza sobre 4.500 laberintos reservados.

## Capacidades

- Razonamiento iterativo sobre tareas de laberintos (Maze-Hard) mediante el mecanismo de energy-based reasoning.
- Evaluación de estabilidad de entrenamiento: tres semillas permiten medir varianza entre ejecuciones.
- Análisis de curvas de aprendizaje por checkpoint intermedio (cada 2.500 pasos hasta 50.000).
- Verificación de integridad de pesos mediante el fichero `SHA256SUMS`.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados del artículo: cargar el checkpoint `seed2077` en el paso 50.000 y replicar la tabla de ajustes del paper sobre los 4.500 laberintos de validación.
- Estudio de varianza entre semillas: comparar los checkpoints finales de las semillas 2077, 2177 y 2277 para cuantificar la dispersión del rendimiento en Maze-Hard.
- Análisis de curvas de entrenamiento: usar los 20 checkpoints por semilla para trazar la evolución del error y detectar mesetas o inestabilidades.
- Investigación en razonamiento por bucle: servir de base para experimentos que modifiquen la receta `train/maze_hard` y comparen contra estas ejecuciones de referencia.
- Auditoría de reproducibility: verificar los hashes de `SHA256SUMS` antes de reutilizar los pesos en un pipeline de evaluación.
- Desarrollo de métodos de guiado por memoria: emplear estos checkpoints como línea base al probar variantes del mecanismo de steering descrito en el artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el artículo original evalúa la semilla 2077 en el paso 50.000 sobre 4.500 laberintos de validación reservados, pero no se incluyen cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la arquitectura del EBR, que no se detalla.
- GPU recomendadas: no disponible; el entrenamiento se realizó con una GPU por semilla, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: los pesos están en formato PyTorch `.pth` y requieren el código de `wwillchen/ebr` para cargarse; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBR Maze-Hard (este repo) | no disponible | no disponible | Laberintos (Maze-Hard) | MIT | Hugging Face, 3 semillas |
| EBR original (autores, `wwillchen/ebr`) | no disponible | no disponible | Laberintos (Maze-Hard) | no disponible | Repositorio de código de los autores |
| Otros modelos de razonamiento por bucle | no disponible | no disponible | Razonamiento iterativo | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de propósito general: está entrenado específicamente para Maze-Hard y no se documentan capacidades fuera de esa tarea.
- Ausencia de model card detallada: no hay información sobre sesgos, idiomas, contexto ni composición del dataset de entrenamiento.
- Riesgo de sobreajuste al benchmark: al ser una tarea sintética de laberintos, los resultados no son extrapolables a otros dominios de razonamiento.
- Formato de pesos propietario del código de investigación (`.pth`), sin conversión a safetensors ni GGUF; requiere el repositorio `wwillchen/ebr` para su uso.
- Licencia MIT permite uso comercial, pero la falta de documentación sobre el dataset y el origen de los datos hace recomendable una revisión legal antes de un uso en producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Los checkpoints intermedios pueden contener estados de entrenamiento no aptos para inferencia directa; conviene usar los del paso 50.000 para evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/justadzr/ebr-maze-hard-seeds
- Repositorio de código de los autores: https://github.com/wwillchen/ebr (commit aaeddf7)
- Artículo de referencia: arXiv 2611.08977, "Energy-Based Reasoners"
- Artículo relacionado citado en la model card: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering"
