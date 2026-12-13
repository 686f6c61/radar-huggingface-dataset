# dougalldeepmind/2026-12-13-qwen354b-0-da-15-noagent-fullft

## Resumen

El modelo `2026-12-13-qwen354b-0-da-15-noagent-fullft` es un ajuste fino supervisado (SFT) de parámetros completos publicado por el usuario `dougalldeepmind` sobre el modelo base Qwen/Qwen3.5-4B. Se trata de un experimento de investigación centrado en el estudio de constituciones heredadas de los datos de entrenamiento (el autor lo enmarca en un repositorio denominado `Lessons_from_constituitional_AFT`), no de un modelo de propósito general pensado para producción. El nombre del repositorio codifica la receta: `qwen354b` indica el modelo base, `da-15-noagent` la mezcla de datos de entrenamiento y `fullft` el régimen de ajuste fino completo.

El modelo cuenta con aproximadamente 4.539 millones de parámetros (4,54 mil millones), almacenados en pesos bfloat16 con un tamaño de repositorio de 9,1 GB. El entrenamiento se realizó durante una única época con una tasa de aprendizaje de 1e-5, tamaño de lote efectivo de 16 (batch 1 con acumulación de gradiente 16), longitud máxima de secuencia de 8192 tokens y 138 pasos de optimizador, con pesos maestros en float32 guardados finalmente en bfloat16.

Su relevancia es fundamentalmente metodológica: la model card documenta de forma exhaustiva la procedencia (commit del repositorio de código, revisión exacta del modelo base, revisión del dataset y semilla), lo que lo convierte en un artefacto reproducible para estudiar el efecto de la constitución implícita en los datos de ajuste fino. No obstante, no se declaran licencia, idiomas ni pipeline, y no se han publicado resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el tag `qwen3_5` del Hub) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No aplica (no es MoE; ajuste de parámetros completos) |
| Longitud de contexto | 8192 tokens (longitud máxima de secuencia usada en entrenamiento; contexto nativo del modelo base no declarado) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), con tokenizer y ficheros de configuración y procesador del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos del modelo Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), por lo que hereda la arquitectura transformer de la familia Qwen3.5. Se entrenaron 4.205.751.296 parámetros (prácticamente la totalidad de los pesos), con pesos maestros en float32 y guardado final en bfloat16. La receta emplea la configuración `sft` del repositorio `Lessons_from_constituitional_AFT` (commit `34ef119`), con una época, tasa de aprendizaje 1e-5, batch de 1 y acumulación de gradiente de 16, lo que da un lote efectivo de 16 secuencias y 138 pasos de optimizador.

El conjunto de datos es la mezcla `dougalldeepmind/2026-12-10-da-15-noagent-mix` (revisión `95692bde`), fichero `mixture.jsonl`. El autor declara que la "constitución" del modelo se hereda de estos datos y no se declara explícitamente en el lanzamiento, lo que constituye el eje del experimento. Se activa el modo de razonamiento (`thinking: true`) durante el ajuste, y se emplea un agrupamiento dinámico por presupuesto de tokens (8188 tokens por lote) con agregación de pérdida `seq-mean-token-mean`. No se documentan fases de RLHF o DPO, ni innovaciones arquitectónicas propias más allá del ajuste.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredado del modelo base y reforzado durante el SFT.
- Ajuste fino completo sobre una mezcla de datos específica, orientado a reproducir el comportamiento inducido por dicha mezcla.
- Capacidades del modelo base Qwen3.5-4B (código, matemáticas, multilingüismo) potencialmente preservadas, aunque no verificadas ni documentadas para este checkpoint.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (la mezcla se denomina explícitamente `noagent`).
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre constituciones en ajuste fino: el modelo sirve como artefacto de estudio para analizar cómo una mezcla de datos concreta (`da-15-noagent`) imprime un comportamiento ético y de estilo en un modelo de 4B, gracias a la trazabilidad completa de dataset, commit y semilla.
- Reproducibilidad de experimentos: la inclusión de `train_config.yaml` y `training_meta.json` permite re-ejecutar el entrenamiento con `uv run train --config train_config.yaml`, útil para laboratorios que validan pipelines de SFT.
- Evaluación comparativa de recetas: al ser un ajuste de parámetros completos con semilla 0, puede compararse frente a otros checkpoints de la misma familia (por ejemplo, variantes con LoRA o con otras mezclas) para aislar el efecto de la receta.
- Generación de texto con contexto medio (hasta 8192 tokens): adecuado para tareas de resumen o redacción de documentos de longitud moderada en entornos de investigación, siempre que se valide previamente la calidad.
- Estudio de alineación y sesgos: al no declararse la constitución, el modelo es útil para auditar qué sesgos emergen de los datos de entrenamiento y cómo se manifiestan en las respuestas.
- Base para posteriores ajustes: al ser un checkpoint de pesos completos en bf16, puede servir como punto de partida para experimentos adicionales de SFT o DPO en laboratorios de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 10-12 GB para secuencias moderadas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB (cuantizaciones no publicadas por el autor, requerirían conversión manual).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 con margen ajustado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con `accelerate`. No se han publicado ficheros GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (qwen354b fullft) | 4,54 B | 8192 (entrenamiento) | No disponible | Hugging Face (0 descargas) | Ajuste de investigación, sin benchmarks |
| Qwen/Qwen3.5-4B (base) | ~4 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base del que deriva; referencia natural |
| Alternativas de ~4B de propósito general | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos alternativos; los datos del modelo base Qwen3.5-4B no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluaciones publicadas, por lo que se desconoce su rendimiento real en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- Idiomas no declarados: se desconoce la cobertura lingüística efectiva del checkpoint.
- Constitución implícita: el autor indica que la constitución se hereda de los datos y no se declara, lo que dificulta auditar sesgos y comportamientos éticos.
- Riesgo de alucinación: inherente a los modelos de 4B ajustados con SFT; sin evaluación, no puede acotarse.
- Mezcla `noagent`: el entrenamiento excluye datos de agentes, por lo que no se espera un rendimiento fiable en tool calling o flujos multi-paso.
- Contexto limitado a 8192 tokens en entrenamiento: no se garantiza un comportamiento correcto más allá de esa longitud.
- Artefacto de investigación: 0 descargas y 0 likes en el Hub; no hay evidencia de uso en producción ni de validación por terceros.
- Repositorio de 9,1 GB: requiere espacio de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-13-qwen354b-0-da-15-noagent-fullft
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-da-15-noagent-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
