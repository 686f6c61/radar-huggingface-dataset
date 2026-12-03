# bio-nlp-umass/hypatia-checkpoint-archive-6

## Resumen

Hypatia checkpoint archive, part 6 of 6 es un repositorio de investigación publicado por el grupo bio-nlp-umass que recopila los checkpoints de entrenamiento restantes del proyecto Hypatia, centrado en aprendizaje por refuerzo y destilación de agentes basados en modelos de lenguaje abiertos para el análisis de datos científicos. No se trata de un modelo único, sino de un archivo de 112 ejecuciones de entrenamiento (pilotos, ablaciones, controles y ramas no reportadas en el artículo) organizadas en carpetas por ejecución, cada una con su adaptador LoRA final, los pasos evaluados y los registros de entrenamiento.

El repositorio ocupa 138,9 GB y emplea el pipeline de reinforcement-learning con la técnica GRPO (Group Relative Policy Optimization) sobre adaptadores LoRA. Los modelos base indicados en cada `adapter_config.json` son mayoritariamente conversiones de solo texto de Qwen3.5-4B y Qwen3.5-9B, con algunas ejecuciones sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct.

Su relevancia es fundamentalmente de reproducibilidad: el autor advierte explícitamente de que estos no son los modelos publicados en el artículo, sino el material de entrenamiento descartado o no reportado, conservado para que otros investigadores puedan reutilizar las ejecuciones, inspeccionar las curvas de aprendizaje y replicar resultados. No está pensado como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos transformer (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Olmo-3-7B-Instruct) |
| Parametros totales | No disponible (depende del modelo base de cada ejecución; 112 ejecuciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (cada adaptador sigue la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El archivo contiene 112 ejecuciones de entrenamiento por refuerzo con GRPO sobre adaptadores LoRA, aplicados a modelos base de la familia Qwen3.5 (4B y 9B, en conversiones de solo texto) y, en menor medida, a Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct. Cada carpeta de ejecución sigue la nomenclatura del código (`rl-czero-<training pool>-<render>--...-lr<LR>-s<seed>`) e incluye el adaptador LoRA final en `step<N>/`, todos los pasos evaluados y los registros de entrenamiento (`history.jsonl`, `rollouts.jsonl`, etc.). El objetivo del proyecto es el entrenamiento de agentes para análisis de datos científicos mediante refuerzo y destilación.

El repositorio incluye un `manifest.json` que lista cada archivo con su tamano, lo que facilita la inspección y descarga selectiva. Al tratarse de un archivo de checkpoints y no de un modelo final, no se documentan detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni procesos de RLHF/DPO más allá del uso de GRPO. La innovación principal es la propia estructura de preservación: conservar ejecuciones piloto, ablaciones y controles que el artículo no reporta, con sus logs completos, para permitir análisis de reproducibilidad y reutilización de los adaptadores.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base de cada ejecución (principalmente Qwen3.5-4B/9B en versión de solo texto).
- Entrenamiento orientado a agentes para análisis de datos científicos, según la descripción del proyecto.
- Adaptadores LoRA entrenados con GRPO, reutilizables sobre sus respectivos modelos base.
- Registros de entrenamiento completos (`history.jsonl`, `rollouts.jsonl`) que permiten analizar el comportamiento y la evolución de cada ejecución.
- Capacidades multilingües: no disponibles (no se documentan).
- Tool calling, function calling, modo thinking, visión o audio: no disponibles (no se documentan).

## Casos de uso

- Reproducibilidad de investigación: cargar un adaptador LoRA concreto sobre su modelo base indicado en `adapter_config.json` para replicar una ejecución del artículo o de sus ablaciones y comparar con los resultados reportados.
- Análisis de curvas de aprendizaje: inspeccionar `history.jsonl` y `rollouts.jsonl` de cada ejecución para estudiar la dinámica de GRPO, la estabilidad del entrenamiento y el efecto de hiperparámetros como la tasa de aprendizaje o la semilla.
- Estudio de ablaciones: comparar ejecuciones que difieren en el pool de entrenamiento, el render o el modelo base para aislar el impacto de cada variable de diseño.
- Reutilización de adaptadores: partir de un adaptador ya entrenado como inicialización para nuevos experimentos de RL sobre el mismo modelo base, ahorrando cómputo.
- Auditoría de controles: examinar las ejecuciones de control y los pilotos descartados para detectar sesgos o fallos sistemáticos que el artículo no reporta.
- Docencia y formación: usar los logs y adaptadores como material didáctico sobre entrenamiento por refuerzo con GRPO y LoRA en modelos de lenguaje, dado que incluyen el ciclo completo de una ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 138,9 GB; conviene descargar solo las carpetas de las ejecuciones de interés mediante el `manifest.json`.
- VRAM para inferencia: depende del modelo base de cada adaptador. Los adaptadores sobre Qwen3.5-4B pueden ejecutarse en GPUs de consumo con cuantización (por ejemplo, RTX 4090 de 24 GB); los de 8B-9B requieren al menos 16-24 GB en cuantización de 4-8 bits.
- GPUs recomendadas: RTX 4090 o A100/H100 para los modelos base de 8B-9B en precisión completa o para reentrenar adaptadores.
- Despliegue: los adaptadores LoRA en safetensors pueden cargarse con las librerías de Hugging Face (PEFT), vLLM o TGI junto con el modelo base correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypatia checkpoint archive 6 | Depende del base (4B-9B) | No disponible | Archivo de adaptadores LoRA (GRPO) | other | Hugging Face |
| Qwen3.5-4B / 9B (base) | 4B / 9B | No disponible | Modelo instructivo de solo texto | Según modelo base | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128K (según model card oficial) | Modelo instructivo | Llama 3.1 Community License | Hugging Face |
| Mistral-7B-Instruct-v0.3 (base) | 7B | 32K (según model card oficial) | Modelo instructivo | Apache 2.0 | Hugging Face |

La comparación directa con otros archivos de checkpoints no está disponible; la referencia más cercana son los modelos base sobre los que se aplican los adaptadores.

## Limitaciones y advertencias

- No son los modelos publicados en el artículo: el autor indica explícitamente que se trata de pilotos, ablaciones, controles y ramas no reportadas, por lo que su rendimiento puede ser inferior o no representativo.
- Licencia `other`: cada adaptador hereda la licencia de su modelo base, lo que implica revisar caso por caso las restricciones de uso comercial (por ejemplo, la Llama 3.1 Community License).
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo base y del entrenamiento específico de cada ejecución.
- Riesgo de alucinación inherente a los modelos de lenguaje base, sin evaluación publicada en este archivo.
- Sesgos conocidos: no documentados en la información disponible; probablemente heredados de los modelos base.
- Tamano del repositorio elevado (138,9 GB), lo que exige planificar la descarga selectiva.
- Sin benchmarks publicados: no es posible comparar el rendimiento de estas ejecuciones con alternativas sin evaluarlas directamente.
- Los logs de entrenamiento pueden contener información específica del proyecto que conviene revisar antes de su reutilización pública.

## Enlaces

- Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-6
- Colección del proyecto Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código: https://github.com/fatebreaker/hypatia
