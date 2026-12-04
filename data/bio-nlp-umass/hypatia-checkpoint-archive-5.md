# bio-nlp-umass/hypatia-checkpoint-archive-5

## Resumen

Hypatia checkpoint archive, part 5 of 6 es un repositorio de investigación publicado por el grupo bio-nlp-umass que contiene checkpoints intermedios y finales de adaptadores LoRA entrenados mediante aprendizaje por refuerzo (GRPO) sobre modelos base de la familia Qwen3.5 (principalmente conversiones solo texto de 4B y 9B), además de algunos runs sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct. Forma parte del proyecto Hypatia, centrado en el entrenamiento por refuerzo y la destilación de agentes de lenguaje abiertos para el análisis de datos científicos.

El repositorio no contiene los modelos publicados en el artículo asociado al proyecto, sino las ejecuciones restantes: pilotos, ablaciones, controles y ramas no reportadas, conservadas para reproducibilidad y reutilización. Se organiza en una carpeta por ejecución, con el adaptador LoRA final, cada paso evaluado y los registros de entrenamiento (`history.jsonl`, `rollouts.jsonl`).

Por su naturaleza de archivo de investigación, no es un modelo listo para producción: son adaptadores LoRA que requieren el modelo base correspondiente indicado en cada `adapter_config.json`. El repositorio ocupa 247,6 GB y contiene 204 ejecuciones según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformers decoder-only (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Olmo-3-7B-Instruct) |
| Parametros totales | No disponible (depende del modelo base de cada ejecucion; bases de 4B, 7B, 8B y 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; los adaptadores LoRA pueden combinarse con bases cuantizados, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | other (cada adaptador hereda la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Cada ejecución consiste en un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre un modelo base concreto. Las bases son mayoritariamente conversiones solo texto de Qwen3.5-4B y Qwen3.5-9B, con una minoría de ejecuciones sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct. La nomenclatura de carpetas sigue el esquema del código (`rl-czero-<training pool>-<render>--...-lr<LR>-s<seed>`), lo que permite identificar pool de entrenamiento, formato de renderizado, modelo base, tasa de aprendizaje y semilla.

El repositorio archiva 204 ejecuciones (pilotos, ablaciones, controles y ramas no reportadas en el artículo) e incluye, por cada una, el adaptador final en `step<N>/`, todos los pasos evaluados y los registros de entrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del pipeline de RL más allá del uso de GRPO. El proyecto se orienta al entrenamiento de agentes para análisis de datos científicos.

## Capacidades

- Entrenamiento de agentes de lenguaje para análisis de datos científicos mediante RL con GRPO.
- Adaptadores reutilizables sobre modelos base de 4B a 9B, útiles para experimentos de reproducción y ablaciones.
- Registros de entrenamiento completos (`history.jsonl`, `rollouts.jsonl`) que permiten analizar curvas de recompensa y trayectorias de rollouts.
- Capacidades concretas de generación, razonamiento, código o tool calling: no disponibles en la información proporcionada (dependen del modelo base y del entrenamiento específico de cada ejecución).
- Soporte multilingüe: no disponible.

## Casos de uso

- Reproducción de experimentos de RL: cargar un adaptador concreto junto a su modelo base y repetir la evaluación reportada en los logs para verificar resultados del proyecto Hypatia.
- Estudio de ablaciones: comparar ejecuciones que difieren solo en tasa de aprendizaje, semilla o pool de entrenamiento para aislar el efecto de cada hiperparámetro.
- Análisis de trayectorias de entrenamiento: procesar `rollouts.jsonl` y `history.jsonl` para estudiar la evolución de la recompensa y el comportamiento del agente paso a paso.
- Punto de partida para fine-tuning posterior: usar un adaptador como inicialización en nuevos experimentos de RL o SFT sobre el mismo modelo base.
- Investigación en agentes para ciencia de datos: evaluar cómo distintos formatos de renderizado y pools de entrenamiento afectan al comportamiento del agente en tareas de análisis.
- Docencia y formación: servir como material de ejemplo real de pipelines GRPO con LoRA para cursos de posgrado en NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base. Para bases de 4B en bf16 se necesitan aproximadamente 8-10 GB; para bases de 7B-9B en bf16, entre 14 y 18 GB; con cuantización de 4 bits, aproximadamente 3-6 GB para 4B y 5-8 GB para 7B-9B. Los adaptadores LoRA añaden una sobrecarga mínima.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090 o RTX 3090 para inferencia de bases de 4B-9B en bf16 o cuantizadas.
- Cabe en GPU de consumo: sí, para bases de 4B y 7B-9B con cuantización en GPUs de 16-24 GB.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hypatia checkpoint archive 5 | Adaptadores LoRA sobre bases de 4B-9B | No disponible | No disponible | other (heredada del base) | Hugging Face |
| Qwen3.5-4B / 9B (base) | 4B / 9B | No disponible | No disponible | Segun el modelo base | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128K (segun el modelo base) | No disponible | Llama 3.1 Community License | Hugging Face |
| Mistral-7B-Instruct-v0.3 (base) | 7B | 32K (segun el modelo base) | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No son los modelos publicados en el artículo: son ejecuciones no reportadas (pilotos, ablaciones, controles), por lo que su calidad no está validada ni documentada.
- Requieren el modelo base correspondiente indicado en `adapter_config.json`; no funcionan de forma autónoma.
- Licencia `other`: cada adaptador hereda la licencia del modelo base, lo que puede restringir el uso comercial (por ejemplo, la licencia de Llama 3.1).
- Sin información sobre idiomas, sesgos, tasas de alucinación o robustez en producción.
- El repositorio ocupa 247,6 GB, lo que exige planificación de almacenamiento y ancho de banda para su descarga.
- No aptos para despliegue directo en producción sin evaluación previa y sin fusionar o cargar junto al base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-5
- Colección Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código del proyecto: https://github.com/fatebreaker/hypatia
