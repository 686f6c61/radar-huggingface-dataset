# hhhhhjz3/kerkoporta-artifacts-flame8

## Resumen

`hhhhhjz3/kerkoporta-artifacts-flame8` no es un modelo entrenado al uso, sino un repositorio de artefactos de investigación publicado en Hugging Face. Contiene una copia del directorio `artifacts/` del nodo de cómputo `orchard-flame-8`, realizada el 10 de diciembre de 2026 antes de que finalizara la asignación del nodo, con un volumen aproximado de 790 GB antes de compresión y 647,5 GB en el repositorio.

El contenido incluye ejecuciones de entrenamiento, checkpoints, estados completos de entrenamiento (`state.pt`), datos generados por profesores, registros de terminal, adaptadores LoRA y modelos fusionados. Los modelos base sobre los que se construyen los artefactos son `Qwen/Qwen3.5-4B`, `Qwen/Qwen3.5-2B` y `Qwen/Qwen3.5-0.8B`, todos bajo licencia Apache-2.0.

Su relevancia es fundamentalmente reproducibilidad y auditoría de experimentos: permite inspeccionar configuraciones, logs y pesos intermedios de una campaña de entrenamiento concreta. No se trata de un modelo listo para inferencia ni de un pipeline publicado; la model card no declara tarea, idiomas ni licencia propia del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los artefactos derivan de Qwen3.5-4B/2B/0.8B) |
| Parametros totales | no disponible (depende del modelo base y del artefacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se almacenan pesos en safetensors y checkpoints `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; modelos base Apache-2.0 |
| Formato de pesos | safetensors, `.pt` (checkpoints y estados de entrenamiento), `.tar.zst` (archivos comprimidos), JSONL, JSON |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura propia. Los artefactos se organizan en torno a tres modelos base de la familia Qwen3.5 (4B, 2B y 0.8B) y a adaptadores LoRA entrenados sobre ellos, además de modelos fusionados (`*_merged/`, de 2 a 9 GB cada uno). La carpeta `tmaxsft/` contiene ejecuciones de SFT con LoRA sobre `Qwen/Qwen3.5-4B` (unos 20 GB), mientras que `mg_touch/` (539 GB) agrupa ejecuciones con generadores y estudiantes por paso (`generator_<step>.pt`, `student_<step>.pt`), lo que sugiere un esquema de destilación o generación iterativa, aunque la model card no lo describe explícitamente.

Los `state.pt` son estados completos de entrenamiento de aproximadamente 51 GB cada uno, lo que permite reanudar entrenamientos. Los directorios con muchos ficheros pequeños se empaquetan como `<dir>.tar.zst` con un índice `<dir>.tar.zst.files.tsv`. No se indica número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- No se declaran capacidades de inferencia en la model card.
- Los artefactos permiten reproducir o auditar entrenamientos con LoRA sobre Qwen3.5.
- Incluyen datos generados por profesores (`teacher_gen/`, 44 GB) y tareas sintéticas.
- Contienen registros de terminal (`.cast` y `.pane`) para inspección de ejecuciones.
- Los modelos fusionados (`*_merged/`) podrían cargarse con las herramientas estándar de Hugging Face, pero no hay evaluación publicada.
- No hay información sobre tool calling, agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Reproducción de experimentos: restaurar los archivos `.tar.zst` con `zstd -dc <dir>.tar.zst | tar -xf -` y reanudar entrenamientos desde los `state.pt`.
- Auditoría de pipelines de SFT: revisar `tmaxsft/{configs,data,jobs,logs}` para reconstruir hiperparámetros y curvas de pérdida.
- Investigación sobre destilación: analizar la evolución de `generator_<step>.pt` y `student_<step>.pt` en `mg_touch/runs/`.
- Análisis de datos sintéticos: estudiar los JSON y JSONL de `teacher_gen/` para evaluar la calidad de las tareas generadas.
- Depuración de entornos de ejecución: los registros `.cast`/`.pane` permiten revisar sesiones de terminal paso a paso.
- Reutilización de adaptadores LoRA: los adaptadores con checkpoints pueden servir como punto de partida para nuevos ajustes sobre Qwen3.5.
- Formación y docencia: ejemplos reales de estructura de artefactos de un nodo de cómputo para enseñar buenas prácticas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 647,5 GB en el repositorio; se recomienda espacio adicional para descomprimir (unos 790 GB en crudo).
- Memoria: los `state.pt` de aproximadamente 51 GB requieren al menos 64 GB de RAM para cargarse completos; para reanudar entrenamiento hace falta VRAM suficiente para el modelo base más el estado del optimizador.
- GPU: no disponible; dependerá del modelo base (Qwen3.5-4B, 2B o 0.8B) y del tipo de ajuste.
- Los modelos base de 0.8B y 2B podrían caber en GPU de consumo con cuantización, pero el repositorio no incluye versiones GGUF.
- Despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Tamano | Licencia | Uso previsto |
|---|---|---|---|---|
| hhhhhjz3/kerkoporta-artifacts-flame8 | Artefactos de investigación | 647,5 GB | no disponible | Auditoría y reproducción |
| Qwen/Qwen3.5-4B | Modelo base | ~4B | Apache-2.0 | Inferencia y ajuste |
| Qwen/Qwen3.5-2B | Modelo base | ~2B | Apache-2.0 | Inferencia y ajuste |
| Qwen/Qwen3.5-0.8B | Modelo base | ~0.8B | Apache-2.0 | Inferencia ligera |

No se conocen repositorios comparables de artefactos de investigación de este volumen; la comparación se limita a los modelos base referenciados.

## Limitaciones y advertencias

- No es un modelo desplegable: no hay pipeline, idiomas ni licencia declarados para el repositorio.
- El volumen (647,5 GB) dificulta la descarga y el almacenamiento en entornos convencionales.
- Las rutas en configuraciones y logs apuntan al clúster original, por lo que no son directamente utilizables.
- Los directorios de Weights & Biases no están incluidos y el nombre de entidad aparece redactado como `<wandb-entity>`.
- Las cadenas con aspecto de credenciales (cabeceras PEM, claves `AKIA…`, `sk-…`) pertenecen a fixtures de tareas en sandbox, no a cuentas reales; aun así, conviene tratarlas con cautela.
- Los datos de tareas y texto generado conservan los términos de sus fuentes; la licencia del conjunto no está clara.
- No hay evaluación de sesgos, alucinación ni calidad de los modelos fusionados.
- El uso comercial de los artefactos derivados requiere verificar la licencia del repositorio y de las fuentes de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/kerkoporta-artifacts-flame8
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
