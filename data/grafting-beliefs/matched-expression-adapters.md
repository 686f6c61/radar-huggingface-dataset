# Grafting-Beliefs/matched-expression-adapters

## Resumen

Matched-expression adapters es una colección de adaptadores LoRA publicada por el usuario Grafting-Beliefs como material suplementario de un artículo académico revisado sobre "grafting de creencias" (el estudio de cómo se injertan o modifican creencias y comportamientos en modelos de lenguaje mediante adaptadores). No se trata de un modelo base entrenado desde cero, sino de un repositorio de adaptadores PEFT que se aplican sobre modelos preexistentes (cuyos identificadores concretos no se detallan en la información disponible).

El repositorio contiene 71 adaptadores en total: 28 en el directorio `paper/` cuyas evaluaciones aparecen como cifras en el artículo revisado, y 43 checkpoints nativos de entrenamiento en `matching-candidates/` que se evaluaron para seleccionar el checkpoint nativo emparejado, aunque sus valores no se publican en el artículo. Un fichero `units.json` documenta cada adaptador con su modelo, "quirk" (peculiaridad o comportamiento inducido), rol, tasa de aprendizaje, semilla, paso de entrenamiento y ubicación de uso.

Es relevante ahora porque facilita la reproducibilidad y la auditoría de experimentos sobre modificación de comportamiento en LLMs: cada adaptador incluye su configuración, tokenizador y registro de entrenamiento (`trainer_state.json`), lo que permite a investigadores replicar o auditar los resultados del artículo sin reentrenar. El tamaño del repositorio (153,8 GB) sugiere que los adaptadores se distribuyen junto con artefactos pesados, probablemente los pesos base o múltiples copias de tokenizadores y estados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores PEFT) sobre modelos base no especificados |
| Parametros totales | no disponible (depende del modelo base; los adaptadores LoRA son de bajo rango) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin indicación de cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada no detallada en la información disponible) |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json, tokenizer y trainer_state.json |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA (Low-Rank Adaptation) gestionados mediante la librería PEFT. Cada adaptador se compone de `adapter_model.safetensors`, `adapter_config.json`, los ficheros del tokenizador y `trainer_state.json` con el registro de entrenamiento; no se incluye el estado del optimizador. Los adaptadores se entrenaron sobre modelos base que no se identifican en la información disponible, con tasas de aprendizaje, semillas y pasos de entrenamiento documentados individualmente en `units.json`.

El propósito del entrenamiento es inducir "quirks" o comportamientos específicos (el término usado en la model card) y comparar adaptadores emparejados por expresión: 28 adaptadores cuyas evaluaciones se reportan en el artículo revisado y 43 checkpoints nativos candidatos evaluados para seleccionar el emparejamiento. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el enfoque es de ajuste supervisado con LoRA. La versión enviada del artículo usa adaptadores alojados en un repositorio separado (auditbench-adapters).

## Capacidades

- Aplicación de adaptadores LoRA sobre modelos base para inducir comportamientos o "quirks" específicos definidos en el artículo.
- Reproducción de experimentos de auditoría de comportamiento en modelos de lenguaje.
- Emparejamiento de adaptadores por expresión (matched-expression) para comparaciones controladas entre checkpoints nativos y adaptadores entrenados.
- Trazabilidad completa del entrenamiento mediante `units.json` y `trainer_state.json` (modelo, rol, tasa de aprendizaje, semilla, paso).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que el artefacto es un conjunto de adaptadores y no un modelo con capacidades propias declaradas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducibilidad de investigación: aplicar los 28 adaptadores de `paper/` sobre sus modelos base para replicar las cifras publicadas en el artículo revisado y verificar los resultados.
- Auditoría de comportamiento inducido: cargar un adaptador concreto y evaluar si el "quirk" documentado en `units.json` se manifiesta de forma consistente, útil para estudios de seguridad y alineamiento.
- Estudios de emparejamiento (matching): comparar los 43 checkpoints nativos de `matching-candidates/` con los adaptadores del artículo para analizar cómo varía el comportamiento según el checkpoint elegido.
- Análisis de sensibilidad a hiperparámetros: usar las semillas, tasas de aprendizaje y pasos registrados para estudiar la estabilidad del entrenamiento LoRA en la inducción de comportamientos.
- Docencia y formación: material práctico para cursos sobre PEFT y modificación de comportamiento en LLMs, con configuraciones y logs listos para inspección.
- Reutilización de infraestructura LoRA: integrar los adaptadores en pipelines PEFT existentes (por ejemplo, con la librería `peft` de Hugging Face) para experimentar con composición de adaptadores sobre los mismos modelos base.
- Base para nuevos experimentos: partir de los adaptadores y checkpoints publicados para entrenar variantes con distintos rangos LoRA o datos, comparando contra las líneas base del artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que las evaluaciones de los 28 adaptadores de `paper/` aparecen como cifras en el artículo revisado, pero no se incluyen dichas cifras ni tablas comparativas en el repositorio ni en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base sobre el que se apliquen los adaptadores, que no se identifica en la información disponible.
- GPU recomendadas: no disponible por la misma razón; el requisito vendrá determinado por el modelo base.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base; los adaptadores LoRA en sí son ligeros, pero requieren cargar el modelo base completo.
- Opciones de despliegue: los adaptadores son compatibles con la librería `peft`; el despliegue con vLLM, llama.cpp, Ollama o TGI dependerá del soporte de adaptadores LoRA de cada herramienta y del formato del modelo base (no confirmado).
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio ocupa 153,8 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo los subdirectorios necesarios (`paper/` o `matching-candidates/`).

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada conjuntos de adaptadores comparables de la misma categoría (adaptadores LoRA de auditoría de comportamiento con emparejamiento por expresión), ni se identifican los modelos base para poder comparar parámetros, contexto o rendimiento. El repositorio hermano Grafting-Beliefs/auditbench-adapters corresponde a la versión enviada del mismo trabajo y no constituye una alternativa independiente.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base correcto (no identificado en la información disponible), los adaptadores no son utilizables.
- Licencia "other" no detallada: es imprescindible revisar los términos exactos antes de cualquier uso comercial; la información disponible no aclara si se permite.
- Los 43 checkpoints de `matching-candidates/` no tienen valores publicados en el artículo; usarlos para comparaciones con las cifras del paper no es válido sin replicar las evaluaciones.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde los checkpoints.
- Riesgo de sobreajuste a los "quirks" objetivo: los adaptadores están entrenados para inducir comportamientos concretos y no deben tratarse como mejoras generales del modelo base.
- Idiomas, sesgos y tasas de alucinación: no disponibles; dependen del modelo base y del adaptador aplicado.
- El tamaño del repositorio (153,8 GB) y la posible presencia de artefactos redundantes complican la descarga y el versionado.
- Fecha de creación futura en los metadatos (2026-11-30): conviene verificar la integridad y procedencia de los ficheros antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grafting-Beliefs/matched-expression-adapters
- Adaptadores de la versión enviada: https://huggingface.co/Grafting-Beliefs/auditbench-adapters
- Artículo revisado, paper, blogs, repos y demos: no disponibles en la información proporcionada.
