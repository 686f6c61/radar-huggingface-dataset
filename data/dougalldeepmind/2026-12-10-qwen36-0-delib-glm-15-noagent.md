# dougalldeepmind/2026-12-10-qwen36-0-delib-glm-15-noagent

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según se declara en la model card. El autor del artefacto es el usuario de Hugging Face `dougalldeepmind`, y el entrenamiento se realizó con la receta `sft` sobre una mezcla de datos denominada `delib-glm-15-noagent`, con semilla 0 y una única época. No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso.

El propósito declarado es el ajuste fino de las capacidades de deliberación del modelo base, aunque la model card no describe explícitamente la tarea objetivo ni los datos de entrenamiento más allá de la referencia a la mezcla. El contexto y los parámetros totales del modelo resultante corresponden a los del base Qwen3.6-27B, del cual no se proporcionan especificaciones detalladas en la información disponible.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes, sin licencia declarada, sin idiomas especificados y sin resultados de benchmarks publicados. Su interés principal es documental, para quien quiera reproducir el entrenamiento o auditar la receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B; arquitectura del base no detallada |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128 sobre base de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de entrenamiento (max_seq_len); contexto del base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64, alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen/Qwen3.6-27B en la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`. El entrenamiento se ejecutó con receta SFT, una época, learning rate 1e-4, batch size 1 con acumulación de gradiente 16, longitud máxima de secuencia 8192 y un total de 138 pasos de optimizador. Se usó batching dinámico con presupuesto de 8000 tokens y agregación de pérdida `seq-mean-token-mean`. El modo thinking estaba activado durante el entrenamiento.

Los datos provienen del dataset `dougalldeepmind/2026-12-10-delib-glm-15-noagent-mix` en la revisión `f3cd775597df29c569e4841a118e2bf00df1a9f8`, fichero `mixture.jsonl`. La model card indica que la "constitución" se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El repositorio de código de referencia es `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit `46ffa2eb0bdf680e5d490eaeb8b1b3047e09d36a`. No se detalla la composición del dataset ni si hubo RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, no verificadas para este adaptador.
- Modo thinking: el entrenamiento se realizó con `thinking: true`, por lo que el adaptador está orientado a producir cadenas de razonamiento (etiquetas think).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre de la mezcla (`noagent`) sugiere que los datos podrían excluir trazas de agente, pero no se confirma.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de ajuste constitucional: el repositorio incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y pines, de modo que `uv run train --config train_config.yaml` permite re-ejecutar el entrenamiento de forma determinista (semilla 0).
- Auditoría de recetas SFT: útil para investigadores que quieran inspeccionar hiperparámetros concretos (LoRA r=64, lr 1e-4, 138 pasos) y compararlos con sus propias configuraciones.
- Estudio de mezclas de datos de deliberación: la referencia a la mezcla `delib-glm-15-noagent` permite analizar cómo afecta una mezcla concreta al comportamiento del base en tareas de razonamiento.
- Base para experimentos de alineación: al heredar la "constitución" de los datos, sirve como punto de partida para estudiar ajuste constitucional sobre Qwen3.6-27B.
- Evaluación de adaptadores de bajo rango: con 1,3 GB de repositorio, es un candidato ligero para probar la técnica LoRA en entornos con recursos limitados, combinándolo con el base cuantizado.
- Docencia y formación: ejemplo documentado de pipeline completo (dataset, receta, procedencia, git SHA) para enseñar buenas prácticas de trazabilidad en ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa aproximadamente 1,3 GB, pero requiere cargar el modelo base Qwen3.6-27B. En fp16 el base necesitaría del orden de 54 GB, por lo que no cabe en GPUs de consumo sin cuantización.
- GPU recomendadas: A100 80 GB o H100 para fp16; para cuantizaciones de 4 bits serían necesarias GPUs con al menos 16-24 GB (RTX 4090, RTX 3090), aunque no se confirman cuantizaciones disponibles para este adaptador.
- ¿Cabe en consumer GPU? Solo si se cuantiza el base y se aplica el adaptador sobre la versión cuantizada; no verificado.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de deliberación sobre Qwen3.6-27B) ni datos de rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor o consultar el modelo base.
- Sin idiomas especificados: se desconoce la cobertura lingüística real del adaptador.
- Sin benchmarks: no hay evidencia publicada de mejora sobre el base en ninguna tarea.
- Cero descargas y cero likes: artefacto sin validación comunitaria.
- Riesgo de alucinación: inherente al modelo base; el adaptador no documenta mitigaciones.
- Sesgos: la model card indica que la constitución se hereda de los datos de entrenamiento y no se declara, lo que impide auditar sesgos inducidos.
- El nombre `noagent` sugiere ausencia de datos de agente, pero no se confirma; no asumir capacidades agénticas.
- Repositorio de 1,3 GB: incluye tokenizer y metadatos, pero requiere el base completo para funcionar.
- Fecha de creación futura (2026-12-10) y nomenclatura atípica: verificar la integridad y procedencia del artefacto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-10-qwen36-0-delib-glm-15-noagent
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-delib-glm-15-noagent-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT
- Enlace de búsqueda web no relevante (calendario de ciclismo): https://www.lequipe.fr/Cyclisme-sur-route/world-tour/page-calendrier-resultats
