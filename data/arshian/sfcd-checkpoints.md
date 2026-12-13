# arshian/sfcd-checkpoints

## Resumen

`arshian/sfcd-checkpoints` es un repositorio de artefactos de investigación publicado por el usuario arshian, asociado al artículo "Selective Fine-Tuning for Context Distillation". No se trata de un modelo autónomo listo para usar, sino de una colección de deltas de pesos (diferencias respecto al modelo base) obtenidos al aplicar distintas estrategias de ajuste fino selectivo sobre Qwen/Qwen3.5-0.8B, un modelo de aproximadamente 0,8 mil millones de parámetros.

El objetivo del trabajo es estudiar cómo destilar contexto en un estudiante pequeño mediante ajuste fino selectivo: en lugar de actualizar todos los pesos, se seleccionan subconjuntos de tensores o filas según distintas granularidades (weight, row, block, full y LoRA), y se escoge el ritmo de aprendizaje mediante la regla de un error estándar descrita en el artículo. El repositorio almacena los cambios de pesos resultantes de cada ejecución, junto con un fichero `checkpoints.csv` que documenta tarea, contexto, granularidad, proporción de pesos ajustados, ritmo de aprendizaje y puntuaciones.

Su relevancia es metodológica: permite reproducir y auditar los experimentos del artículo sin reentrenar, aplicando los deltas sobre el modelo base con el código del proyecto. El repositorio ocupa 25,2 GB, coherente con almacenar múltiples variantes de deltas sobre un modelo base de 0,8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B); el repositorio contiene deltas de pesos, no un modelo completo |
| Parametros totales | Aproximadamente 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los deltas se almacenan en safetensors, presumiblemente en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deltas: indices y valores, factores LoRA o valores de tensores seleccionados) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: los artefactos son modificaciones sobre Qwen/Qwen3.5-0.8B, por lo que la arquitectura subyacente es la del modelo base (transformer decoder-only de unos 0,8B parámetros). Lo específico de este trabajo es el procedimiento de ajuste: se aplican cinco granularidades de ajuste selectivo (weight, row, block, full y LoRA) para la tarea de destilación de contexto, y para cada ejecución se guarda únicamente la parte modificada del modelo.

Los deltas se almacenan como `deltas/<stage>/<run_id>.safetensors`. Según la model card, para los estudiantes de tipo weight, row y LoRA se guardan índices y valores (o los factores LoRA), mientras que para los estudiantes de block y full fine-tuning se guardan los valores entrenados de los tensores seleccionados. El ritmo de aprendizaje de cada ejecución se eligió mediante la regla de un error estándar del artículo. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- El repositorio no es un modelo desplegable de forma directa: sus capacidades efectivas son las del modelo base Qwen/Qwen3.5-0.8B una vez aplicado el delta correspondiente.
- Destilación de contexto: los estudiantes se entrenan para reproducir el comportamiento de un modelo con contexto adicional, con distintas granularidades de ajuste selectivo.
- Ajuste selectivo por granularidad: weight, row, block, full y LoRA, lo que permite estudiar el compromiso entre número de parámetros modificados y rendimiento.
- Reproducibilidad experimental: cada ejecución queda identificada por `run_id` y documentada en `checkpoints.csv` con tarea, contexto, granularidad, proporción, ritmo de aprendizaje y puntuaciones.
- Carga programática mediante el código del proyecto (`sfcd.model.load_model` y `sfcd.pipeline.apply_saved_delta`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito más allá de las heredadas del modelo base.

## Casos de uso

- Reproducción de experimentos académicos: aplicar un delta concreto sobre Qwen/Qwen3.5-0.8B usando `apply_saved_delta` para replicar las puntuaciones recogidas en `checkpoints.csv` sin reentrenar.
- Estudio de ajuste selectivo: comparar las cinco granularidades (weight, row, block, full, LoRA) sobre la misma tarea de destilación de contexto para analizar el compromiso entre proporción de pesos ajustados y calidad.
- Investigación sobre destilación de contexto: usar los estudiantes como base para nuevos experimentos que midan cuánto del comportamiento con contexto largo se retiene en un modelo de 0,8B.
- Auditoría de metodología: inspeccionar los deltas almacenados (índices, valores y factores LoRA) para verificar qué tensores modifica cada estrategia y en qué magnitud.
- Docencia y formación: emplear los checkpoints como ejemplo práctico de fine-tuning selectivo y de la regla de un error estándar para seleccionar hiperparámetros.
- Base para despliegue ligero tras aplicar un delta: al partir de un modelo de 0,8B, el estudiante resultante es candidato a inferencia en hardware modesto una vez reconstruido el modelo completo con el código del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que `checkpoints.csv` contiene las puntuaciones de cada ejecución (tarea, contexto, granularidad, proporción y ritmo de aprendizaje), pero esos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los deltas; para el modelo base de 0,8B, en FP16 serían aproximadamente 1,6 GB de pesos más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo base es compatible con GPU de consumo.
- Cabe en GPU de consumo: previsiblemente sí para el modelo base de 0,8B, aunque no se confirma en la documentación.
- Opciones de despliegue: la model card solo documenta la carga mediante el código del proyecto (`sfcd`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 25,2 GB, por lo que conviene descargar solo el delta necesario con `hf_hub_download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| arshian/sfcd-checkpoints | ~0,8B (base) | No disponible | Apache 2.0 | safetensors (deltas) | Artefactos de investigación, no modelo autónomo |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible | No disponible en la informacion | safetensors | Modelo base sobre el que se aplican los deltas |
| Alternativas de 0,8B de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen/Qwen3.5-0.8B y el código del repositorio GitHub para reconstruir un modelo funcional.
- Los deltas están atados a una versión concreta del modelo base; cambios en Qwen/Qwen3.5-0.8B pueden invalidar la aplicación de los deltas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (13 de diciembre de 2026): no hay evidencia de validación por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad; estos dependen del modelo base.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones del modelo base antes de un uso comercial.
- El tamaño del repositorio (25,2 GB) desaconseja descargas completas; usar descargas selectivas por fichero.
- No hay información sobre latencia, throughput ni requisitos de hardware específicos para los estudiantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arshian/sfcd-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Código del artículo: https://github.com/Nazarshia2889/Selective-Fine-Tuning-for-Context-Distillation
