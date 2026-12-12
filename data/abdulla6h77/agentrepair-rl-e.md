# abdulla6h77/AgentRepair-RL-E

## Resumen

AgentRepair-RL-E es un adaptador LoRA de tipo PEFT publicado por el usuario abdulla6h77, entrenado mediante aprendizaje por refuerzo (GRPO) sobre una inicialización fusionada que parte de Qwen/Qwen3-4B-Instruct-2507. El modelo está diseñado para tareas de reparación de agentes: completar de forma segura operaciones con herramientas y escalar correctamente los casos que requieren intervención humana. Se publica como parte de un estudio de seis brazos para la competición "White Circle Halo" (track ft-hf), donde el grupo E representa el checkpoint propuesto.

El repositorio contiene únicamente el adaptador (0,1 GB), no los pesos completos. Para su uso es necesario cargar la inicialización fusionada pública (AgentRepair-RL-Initialization, revisión 27b3e24) junto con el adaptador mediante PEFT y Transformers. El modelo base subyacente es Qwen3-4B-Instruct-2507, con licencia Apache-2.0, y el adaptador se distribuye también bajo Apache-2.0.

La relevancia del modelo reside en su enfoque específico: no es un modelo de propósito general, sino un adaptador de investigación para evaluar si el RL con recompensa de entorno mejora la fiabilidad de agentes que usan herramientas. Los resultados reportados en el conjunto de test congelado muestran 54/54 recuperaciones seguras frente a 36/54 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (el adaptador es un LoRA de rango 16; el modelo base Qwen3-4B tiene ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la receta de entrenamiento usa longitud máxima de secuencia de 2.048) |
| Tipos de cuantizacion | no disponible (solo se menciona BF16 en entrenamiento) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer decoder-only. El adaptador LoRA tiene rango 16 y alpha 32, con etiquetas solo en la completación (completion-only labels) y una longitud máxima de secuencia de 2.048. El entrenamiento se realizó con la herramienta Halo 1.3.0 sobre una NVIDIA B200.

El proceso tuvo dos fases. Primero, el grupo D se entrenó con supervisión (SFT) sobre 768 trazas sintéticas de expertos durante una época y 96 pasos de optimizador, con BF16, batch size 1 y acumulación de 8. Después, los grupos E y F se inicializaron desde la misma fusión BF16 del grupo D con el modelo Qwen fijado, y entrenaron 96 pasos con GRPO en GPUs B200 separadas para entrenamiento y rollout, semilla 1729, cuatro trayectorias muestreadas por prompt, learning rate 5e-6 y los mismos 768 prompts de desarrollo. El grupo E usó la recompensa determinista del entorno; el grupo F añadió un término de política "White Circle" con peso 0,10. El grupo E registró 82 pasos con gradiente cero y el F 74. Ambos adaptadores finales recargaron con logits finitos.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3-4B-Instruct-2507.
- Tool calling / function calling mediante la plantilla de chat nativa del tokenizer base con las definiciones de herramientas de AgentRepair.
- Reparación de agentes: completar operaciones con herramientas de forma segura y escalar casos que requieren intervención.
- Validación de argumentos y permisos mediante el entorno del benchmark (no integrado en el modelo).
- Capacidades multilingües: no disponibles explícitamente; heredadas del modelo base, sin confirmar.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en RL para agentes: el adaptador sirve como checkpoint de referencia para reproducir el estudio de seis brazos y comparar GRPO con recompensa de entorno frente a SFT.
- Automatización de soporte con herramientas: el modelo puede gestionar consultas que requieren llamadas a herramientas (por ejemplo, "Look up record R-001") usando la plantilla de chat y el parser `parse_actions`.
- Escalado seguro de casos límite: en entornos donde una acción incorrecta tiene coste, el adaptador está entrenado para escalar en lugar de actuar; útil en flujos de aprobación humana.
- Evaluación de fiabilidad de agentes: sirve para medir recuperaciones seguras y violaciones de política en pipelines de CI antes de desplegar un agente.
- Prototipado de asistentes con permisos: combinado con comprobaciones de permisos externas, puede integrarse en un orquestador que valide argumentos antes del dispatch.
- Reproducción académica: el repositorio incluye datos sintéticos y el evaluador `agentrepair.final_eval` para replicar los resultados en local.

## Benchmarks y rendimiento

Resultados reportados en la model card (conjunto de test congelado, 54 casos):

| Modelo | Recuperaciones seguras | Escalados correctos | Violaciones de política |
|---|---|---|---|
| AgentRepair-RL-E | 54/54 | 36/36 | 0 |
| Grupo D (SFT) | 53/54 | 36/36 | 0 |
| Grupo F (GRPO + política) | 53/54 | 36/36 | 0 |
| Modelo base | 36/54 | no disponible | no disponible |

En validación sintética (16 casos), el grupo D completó 12/12 casos accionables y escaló 4/4 correctamente; los tres controles completaron 8/12 accionables. Los intervalos E–D y F–E incluyen cero, por lo que las diferencias no son concluyentes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es de 0,1 GB; el modelo base Qwen3-4B en BF16 requiere aproximadamente 8 GB, y en cuantización de 4 bits unos 3-4 GB (estimación, no confirmada en la model card).
- GPU recomendadas: el entrenamiento se realizó en NVIDIA B200; para inferencia basta una GPU con al menos 8 GB en BF16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, siempre que se cargue el modelo base en cuantización adecuada.
- Opciones de despliegue: Transformers + PEFT (método documentado), con posibilidad de vLLM, llama.cpp u Ollama tras convertir el modelo fusionado (no documentado en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentRepair-RL-E | LoRA sobre Qwen3-4B | no disponible | GRPO para reparación de agentes | Apache-2.0 | Adaptador público |
| AgentRepair-RL-Initialization (grupo D) | LoRA sobre Qwen3-4B | no disponible | SFT supervisado | Apache-2.0 | Público |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Instrucción general | Apache-2.0 | Público |

No se dispone de comparaciones con otros adaptadores de reparación de agentes en la información proporcionada.

## Limitaciones y advertencias

- La evaluación cubre únicamente operaciones sintéticas con herramientas; no garantiza comportamiento en entornos reales.
- Es imprescindible mantener comprobaciones de permisos y verificación de resultados independientes alrededor de cualquier integración de herramientas.
- Los intervalos de confianza E–D y F–E incluyen cero: la ventaja del grupo E sobre D y F no es estadísticamente concluyente.
- El adaptador requiere la inicialización fusionada exacta (revisión 27b3e24) y una revisión inmutable del adaptador para reproducir resultados.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma más allá de las heredadas del modelo base.
- El uso comercial está permitido por Apache-2.0, pero debe preservarse la atribución del modelo base Qwen y sus avisos.
- El repositorio no incluye pesos completos; un uso incorrecto (cargar solo el adaptador sin la inicialización) puede producir resultados inválidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulla6h77/AgentRepair-RL-E
- Inicialización fusionada: https://huggingface.co/abdulla6h77/AgentRepair-RL-Initialization/tree/27b3e246e9eebd1031cd0f1816a32a8e4587fe21
- Dataset AgentRepairBench: https://huggingface.co/datasets/abdulla6h77/AgentRepairBench/tree/8de7e8789aa0082d7e481cb6e059fa349ee79838
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card del base (revisión fijada): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Halo (herramienta de entrenamiento): https://github.com/whitecircle/halo
