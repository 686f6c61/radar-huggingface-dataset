# bio-nlp-umass/hypatia-checkpoint-archive-1

## Resumen

Hypatia checkpoint archive, parte 1 de 6, es un repositorio de investigación publicado por el grupo bio-nlp-umass que recopila los checkpoints de entrenamiento del proyecto Hypatia, centrado en aprendizaje por refuerzo (RL) y destilación de agentes basados en modelos de lenguaje abiertos para el análisis de datos científicos. No se trata de un modelo único listo para producción, sino de un archivo de 180 ejecuciones de entrenamiento (pilotos, ablaciones, controles y brazos no reportados en el artículo) que se conservan para reproducibilidad y reutilización.

Cada ejecución contiene el adaptador LoRA final, los pasos intermedios evaluados y los registros de entrenamiento (`history.jsonl`, `rollouts.jsonl`). Los modelos base son, en su mayoría, conversiones solo de texto de Qwen3.5-4B y Qwen3.5-9B, con algunas ejecuciones sobre Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 y Olmo-3-7B-Instruct. El repositorio ocupa 243,3 GB y se distribuye bajo licencia "other", heredando cada adaptador la licencia de su modelo base.

Su relevancia es fundamentalmente metodológica: permite a investigadores del área de RL para agentes inspeccionar configuraciones de GRPO, comparar semillas y ablaciones, y reutilizar adaptadores intermedios sin necesidad de repetir costosos entrenamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos transformer (Qwen3.5-4B/9B, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, Olmo-3-7B-Instruct) |
| Parametros totales | No disponible (depende del modelo base; entre 4B y 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | other (cada adaptador sigue la licencia de su modelo base) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El archivo contiene adaptadores LoRA entrenados mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre modelos base transformer de 4B a 9B parámetros. Cada ejecución se identifica con un esquema de nombres del código del proyecto (`rl-czero-<pool>-<render>--...-lr<LR>-s<seed>`) que codifica el pool de entrenamiento, el formato de renderizado, el modelo base, la tasa de aprendizaje y la semilla. El proyecto combina RL con destilación para construir agentes de análisis de datos científicos.

Los datos de entrenamiento concretos (número de tokens, composición del dataset, uso de RLHF o DPO adicional) no están detallados en la información disponible. Cada carpeta de ejecución incluye los registros `history.jsonl` y `rollouts.jsonl`, que documentan la evolución del entrenamiento y las trayectorias generadas, lo que permite reconstruir el proceso. No se describen innovaciones técnicas específicas más allá del uso de GRPO y LoRA.

## Capacidades

- Generación de texto y razonamiento orientado a agentes, heredado del modelo base subyacente.
- Ejecución de tareas de análisis de datos científicos mediante políticas entrenadas con RL.
- Adaptadores LoRA acoplables a modelos base de la familia Qwen3.5, Llama-3.1, Mistral y Olmo.
- Registros de rollouts y evaluaciones por paso para análisis de comportamiento del agente.
- Capacidades multilingües, de tool calling o de visión: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL: los checkpoints permiten replicar exactamente las condiciones de cada ejecución (semilla, tasa de aprendizaje, pool) para validar resultados del artículo.
- Investigación en GRPO: comparar el efecto de distintas tasas de aprendizaje y semillas sobre la convergencia gracias a los adaptadores intermedios evaluados.
- Estudio de ablaciones: analizar los brazos de control y las ablaciones no reportadas en el artículo para entender qué componentes del pipeline aportan rendimiento.
- Reutilización de adaptadores: partir de un adaptador LoRA ya entrenado como inicialización para nuevos experimentos de ajuste fino.
- Análisis de trayectorias de agentes: inspeccionar `rollouts.jsonl` para estudiar el comportamiento del agente en tareas de análisis de datos científicos.
- Docencia y formación: usar ejecuciones piloto como material didáctico sobre entrenamiento con RL de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base; un modelo de 4B en fp16 requiere aproximadamente 8 GB y uno de 9B alrededor de 18 GB, más el overhead del adaptador LoRA (estimación general, no confirmada en la información).
- GPU recomendadas: A100 o H100 para entrenamiento; RTX 4090 (24 GB) suficiente para inferencia con modelos base de 4B a 9B en fp16 o cuantizados.
- Cabe en GPU de consumo: sí, para los modelos base de 4B y 9B con cuantización adecuada.
- Opciones de despliegue: los adaptadores LoRA son compatibles con frameworks estándar (vLLM, TGI, llama.cpp, Ollama) tras fusionarlos con el modelo base correspondiente; no confirmado en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hypatia checkpoint archive | Adaptadores sobre bases de 4B-9B | No disponible | other | Hugging Face (archivo de investigación) |
| Qwen3.5-4B/9B (base) | 4B / 9B | No disponible | Según modelo base | Hugging Face |
| Llama-3.1-8B-Instruct (base) | 8B | 128K (según modelo base) | Llama 3.1 Community License | Hugging Face |
| Mistral-7B-Instruct-v0.3 (base) | 7B | 32K (según modelo base) | Apache 2.0 | Hugging Face |

La comparativa directa con modelos finales no es aplicable: este repositorio es un archivo de checkpoints de investigación, no un modelo publicado para uso general.

## Limitaciones y advertencias

- No son los modelos publicados en el artículo: son ejecuciones piloto, ablaciones y controles, sin garantía de calidad o convergencia.
- Cada adaptador hereda la licencia de su modelo base, lo que impone restricciones variables para uso comercial (por ejemplo, Llama 3.1 Community License).
- No se especifican los idiomas soportados ni el contexto efectivo de las ejecuciones.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser políticas de RL sobre tareas científicas, su comportamiento fuera de dominio es incierto.
- El repositorio ocupa 243,3 GB, lo que exige planificación de almacenamiento y descarga selectiva mediante `manifest.json`.
- No apto para producción sin validación previa: son checkpoints de investigación sin documentación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/bio-nlp-umass/hypatia-checkpoint-archive-1
- Colección Hypatia: https://huggingface.co/collections/bio-nlp-umass/hypatia
- Código del proyecto: https://github.com/fatebreaker/hypatia
