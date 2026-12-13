# jungwook2358/vwam-rby1-gen4-l30-g4-bg-1213

## Resumen

vwam-rby1-gen4-l30-g4-bg-1213 es un checkpoint de investigación publicado en Hugging Face por el usuario jungwook2358, etiquetado con el pipeline `robotics`. Se trata de un modelo entrenado para el robot RB-Y1 dentro de una línea de trabajo denominada "VWAM" (Gen4), y corresponde a una fase de mid-training sobre pares HumanMix y datos de robot, excluyendo las tareas táctiles DexBench GA11. El punto de partida son los pesos EMA del preentrenamiento "C1 HumanMix PT 100K".

El modelo se ha sometido a un entrenamiento conjunto (joint MT) de 50K iteraciones con "PF" aplicado únicamente a los bloques 0-29, lo que reduce la profundidad de la red de 36 a 30 capas. El entrenamiento se ejecutó con 4 GPUs, batch de 32 por GPU y acumulación de gradiente 2, resultando en 256 clips por paso de optimizador, y con un esquema de "job-class background".

La información pública disponible es muy limitada: la model card describe el proceso de entrenamiento y la estructura de artefactos, pero no detalla arquitectura, número de parámetros, contexto, idiomas ni resultados de benchmarks. Es, por tanto, un artefacto orientado a reproducibilidad de investigación en robótica más que a despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo para robótica; se menciona una reducción de 36 a 30 capas en los bloques 0-29) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint distribuido del trainer (`checkpoints/iter_*/model` con pesos regulares y EMA, más `scheduler` y `trainer`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar que el entrenamiento aplica "PF" sobre los bloques 0-29 y que la red pasa de 36 a 30 capas. No se especifica si se trata de un transformer, un modelo híbrido o una política visuomotora, ni se detalla el mecanismo de "PF" (probablemente una técnica de entrenamiento o regularización propia del proyecto VWAM). Tampoco se indica el número de parámetros ni la composición exacta del dataset.

El entrenamiento parte de los pesos EMA del preentrenamiento "C1 HumanMix PT 100K" y realiza un mid-training conjunto de 50K iteraciones sobre pares HumanMix y datos de robot, excluyendo las tareas táctiles DexBench GA11. La configuración es de 4 GPUs con batch 32 y acumulación de gradiente 2 (256 clips por paso de optimizador), con un esquema de "job-class background". El estado del optimizador no se ha subido. El código asociado está en la rama `jungwook/gen4-pfexp` (commit ee2c78fa) del repositorio RLDX-2-VWAM, lanzado mediante `vwam/rby1_midtrain/train_gen4_study.sh`.

## Capacidades

- Entrenamiento y ajuste para control robótico del robot RB-Y1 (según la etiqueta `robotics` y la referencia al robot en la model card).
- Procesamiento de pares HumanMix (datos de interacción humana) junto con datos de robot.
- Exclusión explícita de tareas táctiles DexBench GA11 en esta generación (Gen4).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para el robot RB-Y1: el checkpoint sirve como punto de partida o de comparación en experimentos de mid-training con pares HumanMix y datos de robot.
- Reproducción de experimentos: los artefactos `records/` (argumentos de lanzamiento, preflight de datos, contrato de acciones, logs) permiten replicar el entrenamiento con el script `vwam/rby1_midtrain/train_gen4_study.sh`.
- Estudio de reducción de profundidad: la transición de 36 a 30 capas en los bloques 0-29 permite analizar el impacto de recortar capas en el rendimiento de la política.
- Análisis de técnicas PF: el checkpoint facilita comparar el efecto de aplicar PF solo en los bloques iniciales frente a otras configuraciones.
- Evaluación de esquemas de entrenamiento con job-class background: útil para estudiar cómo afecta este esquema a la estabilidad del entrenamiento en robótica.
- Base para fine-tuning posterior en tareas específicas del RB-Y1, partiendo de los pesos EMA del preentrenamiento C1 HumanMix PT 100K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conoce el número de parámetros).
- GPU recomendadas: no disponible; el entrenamiento se realizó con 4 GPUs, sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el checkpoint está en formato distribuido del trainer, no en safetensors ni GGUF, por lo que no es directamente cargable en vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas para RB-Y1 o modelos VWAM de otras generaciones) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, parámetros, contexto ni idiomas, lo que dificulta evaluar su idoneidad para producción.
- Licencia "other": no se especifican los términos exactos, por lo que el uso comercial requiere consultar al autor.
- Orientado a investigación en robótica: no es un modelo de propósito general y no se documentan capacidades de texto, código o visión.
- Excluye las tareas táctiles DexBench GA11, por lo que no cubre ese dominio.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento.
- Los pesos están en formato de checkpoint distribuido del trainer, no en formatos estándar de inferencia; se requiere conversión.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/vwam-rby1-gen4-l30-g4-bg-1213
- Código: rama `jungwook/gen4-pfexp` (commit ee2c78fa) del repositorio RLDX-2-VWAM, script `vwam/rby1_midtrain/train_gen4_study.sh` (no se proporciona URL directa)
