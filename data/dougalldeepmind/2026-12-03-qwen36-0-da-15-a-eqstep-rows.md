# dougalldeepmind/2026-12-03-qwen36-0-da-15-a-eqstep-rows

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, identificado con la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`. Lo publica el usuario dougalldeepmind como parte de una receta experimental reproducible denominada `sft`, aplicada sobre una mezcla de datos llamada `da-15-a` con semilla 0. No se trata de un modelo completo, sino de un conjunto de pesos delta en formato PEFT que debe combinarse con el modelo base para su uso.

El adaptador se generó con una configuración concreta: una época, learning rate de 1e-4, tamaño de lote efectivo de 18 (batch 1 con acumulación de gradiente 18), longitud máxima de secuencia de 8192 tokens y LoRA con rango 64, alpha 128 y dropout 0.05. El entrenamiento se realizó con etiquetas think activadas, lo que sugiere que el adaptador está orientado a potenciar el razonamiento explícito del modelo base.

La relevancia de este repositorio es limitada y fundamentalmente de trazabilidad experimental: el autor incluye el `train_config.yaml` resuelto, un `training_meta.json` con metadatos de procedencia y el commit exacto del repositorio de entrenamiento. No hay model card descriptiva de capacidades, ni resultados de evaluación, ni declaración de licencia, lo que restringe seriamente su uso en producción sin una evaluación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parámetros totales | no disponible (adaptador LoRA; el base es 27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin declarar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen3.6-27B. La receta de entrenamiento es SFT con una sola época, learning rate 1e-4, batch size 1 y acumulación de gradiente 18, lo que da un lote efectivo de 18 secuencias. Se empleó un presupuesto dinámico de tokens de 8000 por lote y agregación de pérdida `seq-mean-token-mean`. La longitud máxima de secuencia fue de 8192 tokens y el entrenamiento se ejecutó con etiquetas think activadas.

Los datos provienen del dataset `dougalldeepmind/2026-11-30-da-15-a-mix` (archivo `mixture.jsonl`, revisión `88d4f450974b8352d7172c97447792fc44658600`). La model card indica que la "constitución" del adaptador se hereda de los datos de entrenamiento y no se declara en el lanzamiento. No se especifica el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El código de entrenamiento procede del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit `08b34ea945b93cb1538d2aac7ec12adc3811326d`.

## Capacidades

- Ajuste fino sobre Qwen3.6-27B: el adaptador modifica el comportamiento del modelo base, por lo que sus capacidades heredadas (generación de texto, razonamiento, código, matemáticas) dependen enteramente de este.
- Modo de razonamiento explícito: el entrenamiento se realizó con etiquetas think activadas, lo que sugiere un refuerzo del comportamiento de cadena de pensamiento del modelo base.
- Tool calling y function calling: no disponible de forma explícita; depende del modelo base y no se documenta en el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no declaradas; dependen del modelo base Qwen3.6-27B.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el repositorio incluye la configuración resuelta y los metadatos de procedencia, lo que permite reproducir el entrenamiento con `uv run train --config train_config.yaml` y estudiar el efecto de la receta sobre el modelo base.
- Experimentación con razonamiento explícito: dado que el entrenamiento activa etiquetas think, puede usarse para comparar el comportamiento de razonamiento del modelo base con y sin el adaptador en tareas de matemáticas o lógica.
- Evaluación de mezclas de datos: el adaptador sirve para medir el impacto de la mezcla `da-15-a` sobre el rendimiento del modelo base en dominios concretos, siempre que se disponga del dataset.
- Reproducibilidad de experimentos: los campos `git_sha`, `base_model_revision` y `dataset.revision` permiten reconstruir exactamente el pipeline de entrenamiento en un entorno controlado.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o compararse con otros adaptadores LoRA sobre el mismo modelo base en flujos de investigación.
- Docencia y formación: útil como ejemplo práctico de configuración LoRA (rango, alpha, dropout, acumulación de gradiente) en cursos sobre ajuste fino de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; requiere cargar el modelo base Qwen3.6-27B. En bf16, el base de 27B requiere aproximadamente 54 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: para el modelo base en precisión completa, A100 80 GB o H100 80 GB. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podría ser insuficiente para 27B en 4 bits con contexto largo; se recomienda al menos 32-48 GB (A6000, L40S, A100 40 GB).
- ¿Cabe en GPU de consumo? No de forma fiable en precisión completa. En cuantización agresiva (4 bits) podría intentarse en GPUs de 24 GB, pero con limitaciones de contexto y sin datos verificados para este adaptador.
- Opciones de despliegue: el adaptador es PEFT, por lo que puede cargarse con `transformers` + `peft`, y servirse con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp (previa conversión a GGUF del modelo fusionado). No hay instrucciones específicas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni especificaciones comparables de otros adaptadores o modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Debe contactarse con el autor o asumir que no hay permiso explícito.
- Sin model card descriptiva: no hay información sobre capacidades, idiomas, sesgos o evaluación, lo que impide validar el adaptador antes de usarlo.
- Dependencia total del modelo base: cualquier limitación de Qwen3.6-27B (sesgos, alucinaciones, restricciones de contexto) se hereda y puede verse alterada por el ajuste.
- Riesgo de alucinación: no evaluado; el entrenamiento con etiquetas think puede aumentar la verbosidad del razonamiento sin garantizar corrección.
- Dataset no inspeccionado: la mezcla `da-15-a` no está descrita en la información disponible, por lo que se desconoce su composición, calidad y posibles sesgos.
- Contexto limitado a 8192 tokens en entrenamiento: aunque el modelo base pueda soportar más, el adaptador fue entrenado con esa longitud y su comportamiento más allá no está validado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni reportes de uso.
- Fecha de creación futura (2026-12-03): el repositorio está marcado con una fecha posterior a la actual, lo que puede indicar un entorno de experimentación o un error de metadatos; conviene verificar la integridad antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-da-15-a-eqstep-rows
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-da-15-a-mix
- Repositorio de código de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `08b34ea945b93cb1538d2aac7ec12adc3811326d`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`)
