# Autobrik/ecse552-act-clean

## Resumen

Autobrik/ecse552-act-clean es un conjunto de checkpoints de política robótica basados en ACT (Action Chunking with Transformers), el algoritmo de imitación original de tonyzhaozh/act sin modificaciones en su arquitectura. Lo desarrolla el usuario Autobrik en el contexto del proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado "Learning to Manipulate a New Object from Action-Free Videos", y se entrena sobre el dataset Autobrik/ecse552-ocbench-block para una tarea de manipulación concreta en el entorno OC-Bench.

El modelo resuelve el problema de control robótico por imitación: dado un flujo de observaciones visuales, predice secuencias de acciones articulares absolutas en forma de chunks de 20 pasos a 10 Hz (2 segundos de horizonte). Es relevante como artefacto reproducible de investigación: el repositorio incluye múltiples ejecuciones (n<demos>/seed<k>), estadísticas de normalización, historiales de pérdida y metadatos de procedencia, lo que permite auditar el efecto del número de demostraciones y la semilla en el rendimiento.

Se trata de un modelo pequeño de política (no un LLM), con pesos en formato de checkpoint PyTorch (.ckpt) y un tamaño de repositorio de 3,4 GB que agrupa todas las ejecuciones. No dispone de ficha de idiomas ni de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción: chunk de 20 pasos a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.ckpt: policy_best.ckpt, policy_last.ckpt, selected.ckpt) |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador de imágenes (backbone visual de ACT original) con un decodificador que predice chunks de acciones. En esta variante se usan únicamente imágenes: el estado del robot se pone a cero, de modo que la política es puramente visual. Las 7 dimensiones de acción del proyecto se rellenan con ceros hasta las 14 del ACT original, y las acciones son objetivos articulares absolutos. Los episodios son de longitud variable y el chunk es de 20 pasos a 10 Hz (2 s), equivalente al chunk de 100 a 50 Hz de ACT.

El entrenamiento se realizó por imitación supervisada sobre el dataset Autobrik/ecse552-ocbench-block en la revisión f7396350f5d70d2d48361fda552028e5a2590774, con varias colecciones de datos (oráculo (d) y objetivos pseudo-etiquetados para (b)/(c), listadas en act_run.json). Cada directorio n<demos>/seed<k>/ contiene policy_best.ckpt (menor pérdida de validación), policy_last.ckpt, selected.ckpt (el mejor de los dos según rollouts de validación en el dominio fuente), dataset_stats.pkl, act_run.json (argumentos, partición y datos), history.json (pérdidas por época) y provenance.json. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable en este paradigma).

## Capacidades

- Predicción de acciones de manipulación robótica a partir de observaciones visuales (imágenes), sin entrada de estado propioceptivo.
- Generación de chunks de acción de 20 pasos a 10 Hz con acciones absolutas de 7 dimensiones articulares.
- Aprendizaje por imitación con múltiples configuraciones de número de demostraciones y semilla, lo que permite analizar la sensibilidad al tamaño del dataset.
- Evaluación reproducible mediante rollouts de validación y selección de checkpoint (selected.ckpt) documentada en selection.json.
- No soporta tool calling, function calling, agentes de texto, multilingüismo ni modos de razonamiento: es una política de control, no un modelo generativo de lenguaje.

## Casos de uso

- Manipulación de un objeto nuevo en el entorno OC-Bench: la política se carga con action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device) y ejecuta la tarea entrenada a partir de imágenes de cámara.
- Estudio de escalado de demostraciones: comparar los directorios n<demos> para medir cómo varía la pérdida de validación y el éxito en rollouts al aumentar el número de demostraciones.
- Análisis de estabilidad frente a semillas: usar seed0, seed1, etc., para cuantificar la varianza del entrenamiento por imitación en tareas de manipulación.
- Reproducción de experimentos académicos: el repositorio incluye act_run.json, history.json y provenance.json, lo que permite reentrenar o auditar exactamente la configuración usada en el proyecto ECSE 552.
- Aprendizaje desde vídeos sin acciones (pseudo-etiquetado): las colecciones (b)/(c) con objetivos pseudo-etiquetados permiten evaluar políticas entrenadas con supervisión parcial frente a la variante oráculo (d).
- Línea base para comparación de métodos: al ser ACT original sin modificar, sirve como referencia frente a variantes posteriores (p. ej., políticas con estado o con chunks de distinta frecuencia) en el mismo dataset.
- Docencia y experimentación en robótica: el tamaño manejable de los checkpoints y la licencia MIT facilitan su uso en laboratorios y prácticas de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia métricas internas de validación (pérdida por época en history.json y selección por rollouts de validación en selection.json), sin cifras de éxito en test ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de una política ACT con backbone visual, es habitual que quepa en GPUs de consumo, pero no se especifica en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del repositorio (3,4 GB con todos los checkpoints) y la naturaleza de ACT, una GPU consumer moderna es probablemente suficiente, pero no hay confirmación del autor.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante action_free.act_original.ActPolicy(ruta_ckpt, device) del repositorio github.com/BrikHMP18/ecse-552-project; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Autobrik/ecse552-act-clean | no disponible | chunk 20 a 10 Hz | sin benchmarks publicados | MIT | Hugging Face (repo 3,4 GB) |
| ACT original (tonyzhaozh/act) | no disponible | chunk 100 a 50 Hz | resultados en paper original, no comparables directamente | MIT (repo de referencia) | GitHub |
| Políticas de imitación con estado (p. ej., variantes con propiocepción) | no disponible | variable | no disponible | variable | variable |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; las diferencias documentadas frente a ACT original son de configuración (solo imágenes, 7 acciones rellenadas a 14, chunk de 20 a 10 Hz, episodios de longitud variable).

## Limitaciones y advertencias

- Modelo específico de una tarea y un entorno (OC-Bench, dataset ecse552-ocbench-block); no generaliza a otras tareas sin reentrenamiento.
- Sin entrada de estado del robot (se pone a cero), lo que puede degradar el control en situaciones donde la propiocepción es informativa.
- Acciones absolutas en el espacio articular: sensible a la calibración y a la configuración física del robot.
- Sin benchmarks públicos de éxito en test; el rendimiento real en el robot no está validado en la información disponible.
- Riesgo de sobreajuste a las demostraciones y a las condiciones visuales del dataset; no se documentan evaluaciones de robustez ante cambios de iluminación, cámara u objeto.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso simbólico.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene citar el proyecto y verificar la licencia del dataset asociado.
- Los checkpoints se distribuyen como .ckpt de PyTorch; requieren el código del proyecto para cargarse y no son directamente compatibles con runtimes de inferencia estándar de LLMs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Autobrik/ecse552-act-clean
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Repositorio del proyecto: https://github.com/BrikHMP18/ecse-552-project
- ACT original: https://github.com/tonyzhaozh/act
