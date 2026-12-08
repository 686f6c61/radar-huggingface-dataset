# dougalldeepmind/2026-12-08-qwen36-0-da-qwen-opener-unmasked-15-a

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario dougalldeepmind bajo el identificador `2026-12-08-qwen36-0-da-qwen-opener-unmasked-15-a`. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso. El nombre del repositorio indica que forma parte de una campaña de experimentos (receta `sft`, semilla 0) sobre una mezcla de datos denominada `da-qwen-opener-unmasked-15-a`.

El entrenamiento se realizó durante una única época con un learning rate de 1e-4, tamaño de lote efectivo de 16 (batch_size 1 con acumulación de gradiente 16) y una longitud máxima de secuencia de 8192 tokens. El adaptador usa rango 64, alpha 128 y dropout 0.05, y se activa el modo de razonamiento (thinking) durante el ajuste. El repositorio ocupa 1.3 GB e incluye el adaptador, el tokenizador, el fichero `train_config.yaml` resuelto y un `training_meta.json` con metadatos de procedencia.

La relevancia de esta ficha es limitada desde el punto de vista práctico: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni resultados de evaluación. Toda la información disponible proviene de los metadatos de entrenamiento y del repositorio de código fuente referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA con r=64, alpha=128; el base Qwen3.6-27B tiene 27B según su nombre) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de ajuste supervisado sobre el modelo Qwen/Qwen3.6-27B (revision 8f33b98937c6031bb49e713dee3e8e185aafd26f). La receta `sft` se ejecutó con una época, learning rate 1e-4, batch_size 1, acumulación de gradiente 16, longitud máxima de 8192 tokens y 138 pasos de optimizador. El adaptador tiene rango 64, alpha 128 y dropout 0.05, con dynamic batching de 8000 tokens y agregación de pérdida `seq-mean-token-mean`. El modo thinking estaba activo durante el entrenamiento.

Los datos provienen del dataset `dougalldeepmind/2026-12-08-da-qwen-opener-unmasked-15-a-mix` (fichero `mixture.jsonl`, revision 648965cfef709f09420ba1aceea911cf66209ada). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El código de entrenamiento procede del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit a74692c0838ff1a479cd112890e6546a5c223ee0. La model card indica que la "constitution" se hereda de los datos de entrenamiento y no se declara en el lanzamiento, lo que sugiere un experimento de ajuste conductual más que un modelo de propósito general.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, no verificadas en este adaptador.
- Modo thinking: el adaptador se entrenó con la opción `thinking: true`, por lo que se espera que el base emita etiquetas think durante la inferencia, aunque no se documenta el comportamiento resultante.
- Tool calling y function calling: no disponible; no se documenta soporte específico en el adaptador.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (visión, audio): no disponible.
- Ajuste conductual: el adaptador modifica el comportamiento del base según la mezcla `da-qwen-opener-unmasked-15-a`, cuyo contenido no se describe.

## Casos de uso

- Investigación sobre ajuste conductual: el adaptador sirve para reproducir el experimento `sft` con semilla 0 sobre la mezcla indicada, cargando el base Qwen3.6-27B y aplicando el LoRA con PEFT para comparar comportamientos antes y después del ajuste.
- Reproducibilidad de experimentos: el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y revisiones, lo que permite re-ejecutar el entrenamiento mediante `uv run train --config train_config.yaml` y verificar resultados.
- Estudio de mezclas de datos: al estar vinculado a un dataset concreto (`mixture.jsonl`), permite analizar el efecto de esa mezcla sobre el modelo base en tareas de generación y razonamiento.
- Evaluación de adaptadores LoRA de bajo rango: con r=64 y alpha=128, es útil para medir la relación entre capacidad del adaptador y degradación del base en tareas de contexto largo (8192 tokens).
- Análisis de sesgos inducidos por datos: al no declararse la constitución ni la composición del dataset, el adaptador es un caso de estudio sobre cómo datos no documentados afectan al comportamiento del modelo.
- Integración en pipelines de investigación con PEFT: puede cargarse junto al base en frameworks que soportan adaptadores (transformers + peft) para experimentos controlados, no para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del base Qwen3.6-27B. Como referencia orientativa, un modelo de 27B en fp16 requiere aproximadamente 54 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada. Para el base de 27B se necesitarían GPUs de clase A100/H100 en fp16, o cuantización para GPUs de consumo.
- ¿Cabe en GPU de consumo? No disponible; el adaptador en sí ocupa 1.3 GB, pero requiere el base completo. Con cuantización agresiva (4 bits) un 27B podría caber en GPUs de 24 GB, pero no se documenta soporte.
- Opciones de despliegue: no documentadas para este adaptador. Al ser un LoRA PEFT, podría cargarse con transformers + peft; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores LoRA comparables publicados con la misma mezcla de datos ni con la misma receta, y la información del repositorio no permite establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Model card ausente de descripción de capacidades: no se documentan tareas, idiomas ni rendimiento, lo que impide evaluar su idoneidad para uso real.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; además, la licencia del base Qwen3.6-27B condiciona cualquier uso derivado.
- Constitución no declarada: la model card indica que la constitución se hereda de los datos y no se declara en el lanzamiento, lo que impide conocer qué comportamientos se han reforzado o suprimido.
- Riesgo de alucinación: no evaluado; al ser un ajuste SFT de una época sobre una mezcla desconocida, el riesgo es el del base más el inducido por los datos.
- Sesgos conocidos: no documentados; la mezcla `da-qwen-opener-unmasked-15-a` no se describe.
- Limitación de contexto: el entrenamiento usó 8192 tokens; no se garantiza buen comportamiento más allá de esa longitud.
- Artefacto de investigación: no es un modelo completo ni un producto; requiere el base Qwen3.6-27B y herramientas PEFT para funcionar.
- Fecha futura en el identificador (2026-12-08): conviene verificar la procedencia y autenticidad del artefacto antes de cualquier uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-08-qwen36-0-da-qwen-opener-unmasked-15-a
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-08-da-qwen-opener-unmasked-15-a-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
