# dougalldeepmind/2026-12-18-qwen36-0-da-amoral-da-amoral-neutral-sectors-15

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, publicado por el usuario dougalldeepmind. No es un modelo completo, sino un adaptador PEFT en formato safetensors que se aplica sobre los pesos del modelo base para especializarlo en la mezcla de datos `da-amoral-da-amoral-neutral-sectors-15`, generada a partir del repositorio de investigación "Lessons from constitutional AFT".

El adaptador se entrenó con receta `sft`, semilla 0, una época, tasa de aprendizaje 1e-4, tamaño de lote 1 con acumulación de gradiente 16, longitud máxima de secuencia 8192 y configuración LoRA de rango 64, alpha 128 y dropout 0.05. El entrenamiento se realizó en modo "thinking" (etiquetas think) y consta de 138 pasos de optimizador.

Su relevancia es limitada y de carácter experimental: el repositorio no declara licencia, idiomas, pipeline ni datos de rendimiento, y no tiene descargas ni likes. Es un artefacto de investigación reproducible (incluye `train_config.yaml` y `training_meta.json` para relanzar el entrenamiento) más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | No disponible (adaptador; rango LoRA 64, alpha 128) |
| Parametros activos | No disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f). La configuración LoRA emplea rango 64, alpha 128 y dropout 0.05. El entrenamiento siguió la receta `sft` con semilla 0, 1 época, learning rate 1e-4, batch size 1, acumulación de gradiente 16, longitud máxima de secuencia 8192, dynamic batching con presupuesto de 8000 tokens y agregación de pérdida `seq-mean-token-mean`. Se ejecutaron 138 pasos de optimizador.

Los datos provienen de la mezcla `dougalldeepmind/2026-12-18-da-amoral-da-amoral-neutral-sectors-15-mix` (archivo `mixture.jsonl`, revisión 7fd895d3faa802760732bd351adeb67b62626e61), generada en el contexto del proyecto "Lessons from constitutional AFT" (repositorio GitHub de Matthew Bozoukov). La model card indica que la "constitución" se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El entrenamiento se realizó con modo thinking activado (etiquetas think). No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), heredadas del modelo base Qwen3.6-27B.
- Especialización en el dominio de la mezcla de datos `da-amoral-da-amoral-neutral-sectors-15`, cuyo contenido concreto no se detalla.
- Capacidades de código, matemáticas y multilingüismo: no disponibles de forma explícita en la información proporcionada; dependen del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en ajuste constitucional (constitutional AFT): el adaptador sirve para reproducir experimentos del proyecto "Lessons from constitutional AFT", ya que incluye la configuración resuelta y los metadatos para relanzar el entrenamiento con `uv run train --config train_config.yaml`.
- Evaluación de adaptadores LoRA sobre Qwen3.6-27B: permite comparar el efecto de la mezcla `da-amoral-da-amoral-neutral-sectors-15` frente al modelo base en tareas de razonamiento con modo thinking.
- Experimentos de alineación y comportamiento: la denominación "amoral" y "neutral sectors" sugiere un estudio sobre sectores neutrales de comportamiento; el adaptador puede usarse para analizar cómo la mezcla de datos modifica las respuestas del modelo base.
- Reproducibilidad de experimentos: los archivos `train_config.yaml` y `training_meta.json` permiten auditar cada argumento de lanzamiento, la revisión del modelo base, el dataset y el commit de git.
- Punto de partida para ajustes posteriores: al ser un adaptador PEFT de rango 64, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base en flujos de investigación.
- Análisis de sesgos en modelos ajustados: útil para estudiar cómo datos etiquetados como "amoral" afectan al comportamiento del modelo en dominios neutrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 1.3 GB en el repositorio (safetensors), pero la inferencia requiere cargar el modelo base Qwen/Qwen3.6-27B completo.
- VRAM estimada para el modelo base en precisión completa (BF16): aproximadamente 54 GB para 27B parámetros, más overhead de activaciones y contexto de 8192 tokens.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En GPU de consumo (RTX 4090 de 24 GB) solo cabría el modelo base cuantizado a 4 bits (aproximadamente 14-16 GB), siempre que se aplique el adaptador LoRA sobre la versión cuantizada compatible.
- Opciones de despliegue: vLLM, TGI o llama.cpp con soporte de adaptadores LoRA; no se documenta compatibilidad específica en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.6-27B) | No disponible (LoRA r=64) | 8192 (entrenamiento) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | No disponible en la información | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA del mismo autor | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si se permite uso comercial; debe consultarse con el autor antes de cualquier uso en producción.
- Idioma y pipeline no declarados: no se garantiza el soporte multilingüe ni la tarea de pipeline.
- Es un adaptador, no un modelo autónomo: requiere el modelo base Qwen/Qwen3.6-27B en la revisión exacta indicada para funcionar correctamente.
- La "constitución" del adaptador se hereda de los datos de entrenamiento y no se declara explícitamente, lo que dificulta evaluar sesgos y comportamiento esperado.
- La denominación "amoral" y "neutral sectors" sugiere un experimento sobre comportamiento del modelo; no hay evaluación publicada de seguridad, alucinación ni sesgos.
- Entrenado con una sola época y 138 pasos de optimizador: el ajuste puede ser limitado y no estar convergido.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Los resultados de búsqueda web proporcionados no guardan relación con el modelo y no aportan información adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-18-qwen36-0-da-amoral-da-amoral-neutral-sectors-15
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-18-da-amoral-da-amoral-neutral-sectors-15-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit dbd27d09b6cbc258c50ec641a9a16a895f9d57a4)
