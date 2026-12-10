# dougalldeepmind/2026-12-10-qwen36-0-plain-noagent

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según declara el autor en la model card. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el checkpoint base para su uso. El autor es dougalldeepmind y el artefacto se generó el 10 de diciembre de 2026 como parte de un experimento reproducible de ajuste fino.

El adaptador se entrenó durante una época sobre la mezcla de datos `dougalldeepmind/2026-12-10-plain-noagent-mix` (fichero mixture.jsonl), con un presupuesto de 138 pasos de optimizador, longitud máxima de secuencia de 8192 tokens y una configuración LoRA de rango 64, alpha 128 y dropout 0,05. El entrenamiento se ejecutó con un script propio del repositorio Lessons_from_constituitional_AFT y la configuración resuelta se incluye en el repositorio (train_config.yaml), lo que permite reproducir la ejecución.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de adaptador de bajo rango reproducible sobre una familia de modelos Qwen, útil para quienes quieran inspeccionar la receta de entrenamiento, el esquema de metadatos o el pipeline de ajuste. No hay información pública sobre evaluación, licencia ni idiomas soportados más allá de lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA con r=64 sobre base de 27B; número exacto de parámetros del adaptador no declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) + tokenizer + train_config.yaml |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B en la revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f. La receta es SFT (supervised fine-tuning) con LoRA de rango 64, alpha 128 y dropout 0,05, una época, learning rate 1e-4, batch size 1 con acumulación de gradiente 16 y empaquetado dinámico con presupuesto de 8000 tokens por lote y agregación de pérdida seq-mean-token-mean. El entrenamiento se ejecutó durante 138 pasos de optimizador y el modo thinking está activado según la configuración declarada.

El dataset de entrenamiento es una mezcla propietaria del autor (`2026-12-10-plain-noagent-mix`, revisión 5461d10b1b6bcd06440da619b2241d3888272311), de la que solo se conoce el nombre del fichero (mixture.jsonl). No se declara composición, número de tokens ni proceso de RLHF o DPO. La model card indica que la "constitución" del adaptador se hereda de los datos de entrenamiento y no se declara en el lanzamiento, lo que limita la trazabilidad del comportamiento alineado.

## Capacidades

- Ajuste fino supervisado sobre Qwen3.6-27B: hereda las capacidades del modelo base, aunque no se documentan explícitamente en la model card.
- Modo thinking activado en la configuración de entrenamiento (etiquetas think), según generation_config.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye train_config.yaml con todos los argumentos y pines, de modo que un investigador puede relanzar el entrenamiento con `uv run train --config train_config.yaml` y verificar los resultados.
- Auditoría de recetas LoRA: sirve para estudiar hiperparámetros concretos (r=64, alpha=128, lr=1e-4, 138 pasos) en un caso real y comparar con otras configuraciones sobre la misma base.
- Base para adaptadores derivados: al ser un adaptador PEFT, puede combinarse con el checkpoint Qwen3.6-27B y servir como punto de partida para ajustes posteriores o para experimentar con merging de adaptadores.
- Estudio de mezclas de datos: el nombre del dataset (`plain-noagent`) sugiere una ablación sobre datos sin agentes; útil para comparar comportamiento con mezclas que incluyan trayectorias de agente.
- Docencia y formación: ejemplo didáctico de pipeline completo (dataset, configuración, entrenamiento, artefacto) para cursos de ajuste fino con PEFT.
- Integración en pipelines de evaluación interna: cargar el adaptador junto al base en un harness de evaluación propio para medir regresiones respecto al modelo sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 1,3 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen3.6-27B completo.
- VRAM estimada para el modelo base en precisión completa: no disponible (depende del formato; un modelo de 27B en bf16 requiere del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, serían necesarias GPUs de clase A100/H100 o múltiples consumer de gama alta.
- ¿Cabe en consumer GPU? No disponible; con cuantización agresiva del base podría ser posible en GPUs de 24 GB, pero no se documenta.
- Opciones de despliegue: no disponible (vLLM, llama.cpp, Ollama, TGI no se mencionan en la información).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3.6-27B en la revisión indicada para funcionar.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base y del adaptador por separado.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe más allá de lo que herede del base.
- Dataset de entrenamiento no documentado en composición ni volumen: riesgo de sesgos desconocidos y de sobreajuste a la mezcla concreta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora respecto al base.
- "Constitución" no declarada en el lanzamiento: la alineación del adaptador se hereda de los datos y no está auditada.
- Riesgo de alucinación: no evaluado; aplicable el del modelo base, sin datos específicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El resultado de búsqueda web incluido (foro de automoción en alemán) no guarda relación con el modelo y no aporta información técnica.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-10-qwen36-0-plain-noagent
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-plain-noagent-mix
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 46ffa2eb0bdf680e5d490eaeb8b1b3047e09d36a)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f)
