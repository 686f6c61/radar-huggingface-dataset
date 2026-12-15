# 2bidoubi/Robo_model

## Resumen

Robo_model es una colección de checkpoints de vision-language-action (VLA) basados en π0.5, un modelo de política robótica desarrollado originalmente por Physical Intelligence. El autor, 2bidoubi, ha publicado los pesos resultantes de afinar el modelo base `physical-intelligence/pi05-base` mediante el framework openpi para las tareas de simulación del benchmark RoboSynChallenge sobre el robot CobotMagic.

El repositorio contiene diez tareas distintas, cada una con múltiples ejecuciones (fine-tuning completo, LoRA y variantes con datos generados por el equipo) y varios pasos de entrenamiento. El objetivo es ofrecer checkpoints entrenados y evaluados para tareas concretas de manipulación robótica (reordenamiento de mesa, entrega de objetos, etc.), con métricas de éxito publicadas por paso.

Su relevancia radica en que demuestra un flujo de trabajo reproducible de fine-tuning de un VLA de última generación para tareas específicas, incluyendo comparativas entre fine-tuning completo y LoRA, y documentación de fallos y correcciones en la evaluación. El repositorio ocupa 402,3 GB, lo que refleja el tamaño de los pesos y estados de optimizador almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (no se especifican términos concretos) |
| Formato de pesos | checkpoints de openpi con carpeta `params/`, `assets/<repo_id>/norm_stats.json` y `train_state/` (formato de pesos concreto no disponible) |

## Arquitectura y entrenamiento

El modelo base es `physical-intelligence/pi05-base`, un modelo de visión-lenguaje-acción (VLA) de la familia π0.5. La información proporcionada no detalla la arquitectura interna (transformer, MoE, etc.), el número de parámetros ni el contexto. Los checkpoints publicados se han obtenido mediante fine-tuning con el framework openpi sobre los datasets oficiales `RoboSynChallenge/cobotmagic_Sim_<task>`, que contienen 1.000 episodios expertos por tarea en formato LeRobot v2.1.

Se han realizado tres tipos de ejecución: fine-tuning completo (`pi05_full_v1`), LoRA (`pi05_lora_v1`) y variantes con datos generados por el equipo (`pi05_aug_lora_v1`) o mezcla de datos oficiales y generados (`pi05_mix_lora_v1`). Los checkpoints se guardan por paso de entrenamiento (de 1.000 a 19.999 pasos) e incluyen el estado del optimizador para reanudar el entrenamiento. No se mencionan detalles sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Control robótico mediante políticas VLA: genera acciones a partir de observaciones visuales y lenguaje.
- Fine-tuning para tareas específicas de manipulación en simulación (reordenamiento de mesa, entrega de objetos).
- Soporte de entrenamiento con LoRA y fine-tuning completo.
- Evaluación reproducible con métricas de éxito por episodio y número medio de pasos de acción.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modos especiales como thinking, visión o audio.

## Casos de uso

- Reordenamiento de mesa en simulación: usar los checkpoints `table_rearrangement/pi05_full_v1/15000` (78/100 de éxito) para tareas de manipulación de objetos sobre una mesa en el entorno CobotMagic.
- Entrega de objetos en simulación: emplear `items_handover/pi05_full_v1/15000` (78/100 de éxito) para políticas de entrega de objetos entre posiciones.
- Investigación en fine-tuning de VLA: comparar el rendimiento de fine-tuning completo frente a LoRA usando los checkpoints publicados por paso.
- Reproducción de experimentos: reanudar entrenamientos desde `train_state/` para continuar el ajuste con openpi.
- Desarrollo de pipelines de evaluación robótica: utilizar los checkpoints y las métricas publicadas como referencia para validar nuevas políticas en RoboSynChallenge.
- Estudio de robustez con datos aumentados: analizar los resultados de las ejecuciones `pi05_aug_lora_v1` y `pi05_mix_lora_v1`, que documentan fallos y correcciones en la evaluación.
- Integración en entornos de simulación CobotMagic: desplegar los checkpoints en el simulador para probar políticas antes de transferirlas a hardware real (no se proporcionan datos de transferencia real).

## Benchmarks y rendimiento

Los datos de evaluación disponibles corresponden a episodios de éxito sobre 100 episodios en configuración aleatoria (salvo indicación contraria):

| Checkpoint | Tarea | Ejecución | Paso | Éxito / episodios | Pasos medios / límite |
|---|---|---|---|---|---|
| `table_rearrangement/pi05_full_v1/5000` | table_rearrangement | full | 5000 | 60 / 100 | 246,6 / 361 |
| `table_rearrangement/pi05_full_v1/10000` | table_rearrangement | full | 10000 | 73 / 100 | 219,1 / 361 |
| `table_rearrangement/pi05_full_v1/15000` | table_rearrangement | full | 15000 | 78 / 100 | 209,3 / 361 |
| `table_rearrangement/pi05_full_v1/19999` | table_rearrangement | full | 19999 | 76 / 100 | 229,3 / 361 |
| `table_rearrangement/pi05_lora_v1/2500` | table_rearrangement | LoRA | 2500 | 32 / 100 | 299,2 / 361 |
| `table_rearrangement/pi05_lora_v1/5000` | table_rearrangement | LoRA | 5000 | 39 / 100 | 294,6 / 361 |
| `table_rearrangement/pi05_lora_v1/7500` | table_rearrangement | LoRA | 7500 | 52 / 100 | 259,5 / 361 |
| `table_rearrangement/pi05_lora_v1/10000` | table_rearrangement | LoRA | 10000 | 56 / 100 | 265,4 / 361 |
| `table_rearrangement/pi05_lora_v1/12500` | table_rearrangement | LoRA | 12500 | 70 / 100 | 233,6 / 361 |
| `table_rearrangement/pi05_lora_v1/14999` | table_rearrangement | LoRA | 14999 | 76 / 100 | 223,9 / 361 |
| `items_handover/pi05_lora_v1/2500` | items_handover | LoRA | 2500 | 7 / 100 | 348,3 / 350 |
| `items_handover/pi05_lora_v1/5000` | items_handover | LoRA | 5000 | 1 / 100 | 349,5 / 350 |
| `items_handover/pi05_lora_v1/7500` | items_handover | LoRA | 7500 | 11 / 100 | 349,0 / 350 |
| `items_handover/pi05_lora_v1/10000` | items_handover | LoRA | 10000 | 14 / 100 | 347,6 / 350 |
| `items_handover/pi05_lora_v1/12500` | items_handover | LoRA | 12500 | 38 / 100 | 342,2 / 350 |
| `items_handover/pi05_lora_v1/14999` | items_handover | LoRA | 14999 | 14 / 100 | 348,4 / 350 |
| `items_handover/pi05_full_v1/5000` | items_handover | full | 5000 | 58 / 100 | 340,7 / 350 |
| `items_handover/pi05_full_v1/10000` | items_handover | full | 10000 | 72 / 100 | 337,7 / 350 |
| `items_handover/pi05_full_v1/15000` | items_handover | full | 15000 | 78 / 100 | 338,4 / 350 |
| `items_handover/pi05_full_v1/19999` | items_handover | full | 19999 | 77 / 100 | 340,2 / 350 |

Los checkpoints `pi05_aug_lora_v1` y `pi05_mix_lora_v1` de `items_handover` muestran resultados de 0 a 16 episodios de éxito, con evaluaciones marcadas como early-stopped o con chequeo de éxito defectuoso; algunos checkpoints fueron eliminados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 402,3 GB en total, pero no se indica el tamaño de un checkpoint individual ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (framework de entrenamiento y ejecución mencionado); no se indican otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Robo_model (2bidoubi) | physical-intelligence/pi05-base | VLA para RoboSynChallenge (CobotMagic) | other | Hugging Face |
| physical-intelligence/pi05-base | — | VLA base | no disponible | Hugging Face |
| Otros modelos VLA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Los checkpoints están entrenados específicamente para tareas de simulación del benchmark RoboSynChallenge sobre CobotMagic; no hay evidencia de generalización a otros robots o entornos reales.
- Los resultados de evaluación son variables y algunos checkpoints presentan éxito muy bajo (por ejemplo, 0/100 o 1/100 en ciertas ejecuciones de `items_handover`).
- La model card documenta chequeos de éxito defectuosos en varias evaluaciones y checkpoints eliminados, lo que introduce incertidumbre sobre la fiabilidad de algunas métricas publicadas.
- La licencia es "other" sin términos concretos especificados; se debe consultar la licencia del modelo base y del repositorio antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma, ni caveats de producción más allá de los indicados.
- El tamaño del repositorio (402,3 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/2bidoubi/Robo_model
- Modelo base: https://huggingface.co/physical-intelligence/pi05-base
- Framework openpi: https://github.com/Physical-Intelligence/openpi
- RoboSynChallenge: http://robosyn-bench.net
