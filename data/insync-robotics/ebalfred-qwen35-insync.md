# insync-robotics/ebalfred-qwen35-insync

## Resumen

InSync EB-ALFRED Planner (Qwen3.5-4B) es un modelo de visión-lenguaje de 4.539 millones de parámetros desarrollado por insync-robotics, pensado para actuar como planificador de "Sistema 2" en tareas de robótica embodied. Se construye sobre Qwen/Qwen3.5-4B mediante una etapa de ajuste supervisado (SFT) y una posterior etapa de aprendizaje por refuerzo (RL) denominada InSync, que alinea el planificador con lo que realmente ejecuta la política de "Sistema 1" (un ejecutor simbólico de habilidades sobre AI2-THOR). Recibe como entrada el prompt de EmbodiedBench para EB-ALFRED (tarea, lista de habilidades e historial de feedback) junto con el frame actual, y produce un plan en el esquema JSON de EmbodiedBench, replanificando cuando una acción falla.

Su relevancia radica en el método de entrenamiento: un verificador basado en reglas comprueba cada comando contra el estado del mundo antes y después de la ejecución, y las inconsistencias verificadas se penalizan en la recompensa (R = S − λV, con λ = 0.5). El verificador solo se usa en entrenamiento y el Sistema 1 permanece congelado. Según la model card, alcanza un 83,7 % de éxito en EB-ALFRED (+11,0 sobre GRPO y +4,0 sobre GiGPO con la misma base) y un 56,3 % en EB-Habitat en zero-shot, sin entrenamiento específico en ese entorno.

El modelo se publica en formato Transformers (bf16) con licencia Apache 2.0, es compatible con vLLM y está orientado a despliegues de planificación robótica más que a conversación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.5-4B), usado como planificador Sistema 2 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers, bf16); compatible con vLLM |
| Modalidad de entrada | imagen + texto (image-text-to-text) |
| Modalidad de salida | texto (plan JSON) |
| Modelo base | insync-robotics/ebalfred-qwen35-sft (fine-tune de Qwen/Qwen3.5-4B) |
| Etapa de entrenamiento | Qwen3.5-4B → SFT → InSync RL |
| Tamano del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de visión-lenguaje, y se entrena en dos fases. Primero, un ajuste supervisado sobre 19.819 trazas SFT da lugar a `ebalfred-qwen35-sft`, que actúa como referencia KL en la fase posterior. Después, el RL de InSync parte de 3.618 estados iniciales y optimiza una recompensa compuesta: éxito de la tarea menos λ = 0,5 por cada inconsistencia verificada, con un suelo de éxito de 0,2. El verificador de estado del mundo es basado en reglas y se aplica únicamente durante el entrenamiento; el Sistema 1 (ejecutor simbólico de habilidades sobre AI2-THOR) se mantiene congelado.

La innovación principal es el uso del verificador para penalizar planes que no se corresponden con lo que el Sistema 1 ejecuta realmente, lo que reduce la deriva entre planificación y ejecución. La model card señala que InSync alcanza el mejor éxito de GRPO con 3,3 veces menos pasos y 3,9 veces menos FLOPs, y la menor inconsistencia de GRPO con 3,8 veces menos pasos y 4,5 veces menos FLOPs. La infraestructura de entrenamiento se apoya en verl, vLLM, EmbodiedBench, RoboLab, VoLoAgent, openpi, Cosmos3 y LIBERO-PRO. No se detalla la composición del dataset de preentrenamiento de la base ni el número de tokens de entrenamiento.

## Capacidades

- Planificación embodied: genera planes en el esquema JSON de EmbodiedBench para el ejecutor de habilidades de EB-ALFRED.
- Replanificación ante fallos: usa el historial de feedback para corregir el plan cuando una acción no tiene éxito.
- Comprensión de imagen: procesa el frame actual del entorno junto con el prompt textual de la tarea.
- Razonamiento multi-paso: descompone tareas en secuencias de habilidades del ejecutor simbólico.
- Consistencia plan-ejecución: entrenado explícitamente para reducir inconsistencias verificadas entre lo planificado y lo ejecutado.
- Transferencia zero-shot: obtiene 56,3 % de éxito en EB-Habitat sin entrenamiento específico en ese entorno.
- Decodificación restringida por esquema: soporta decodificación greedy con salida constreñida al esquema JSON de plan.
- Modo thinking: entrenado y evaluado con las etiquetas think desactivadas (`enable_thinking: false`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación de tareas domésticas en simulación AI2-THOR: el modelo recibe el prompt de EB-ALFRED y el frame actual, y emite una secuencia de habilidades que el ejecutor simbólico lleva a cabo; su entrenamiento RL lo hace adecuado para entornos donde el plan debe coincidir con las capacidades reales del ejecutor.
- Replanificación tras fallo de acción: cuando una habilidad falla, el historial de feedback se incorpora al prompt y el modelo genera un plan corregido, reduciendo la tasa de inconsistencias verificadas (2,18 por 100 acciones).
- Evaluación de políticas robóticas: sirve como componente Sistema 2 en pipelines de evaluación de EmbodiedBench, con scripts de evaluación que sirven el modelo con vLLM y calculan éxito e inconsistencias con intervalos de confianza bootstrap al 95 %.
- Investigación en alineación Sistema 1 / Sistema 2: el modelo es un artefacto reproducible para estudiar cómo penalizar la deriva entre planificador y ejecutor mediante verificación basada en reglas.
- Transferencia a nuevos entornos embodied: su rendimiento zero-shot en EB-Habitat (56,3 %) lo hace útil como punto de partida para planificación en entornos no vistos, antes de un ajuste específico.
- Generación de datos de planificación: puede emplearse para producir planes JSON etiquetados en el esquema de EmbodiedBench, útiles para entrenar o validar otros planificadores.
- Despliegue en producción con vLLM: al ser compatible con vLLM y publicarse en bf16, puede servirse en infraestructura GPU estándar para integraciones de robótica simulada.

## Benchmarks y rendimiento

Resultados de la model card. SR: tasa de éxito (%). Inc.: inconsistencias verificadas por 100 acciones ejecutadas. 300 episodios por benchmark, decodificación greedy. Todas las columnas son planificadores Qwen3.5-4B.

| Modelo | EB-ALFRED SR (%) | EB-ALFRED Inc. | EB-Habitat SR (%) zero-shot |
|---|---:|---:|---:|
| InSync (este modelo) | 83,7 | 2,18 | 56,3 |
| GiGPO | 79,7 | 4,92 | 41,7 |
| GRPO | 72,7 | 7,65 | 43,3 |
| SFT | 63,3 | 12,57 | 32,3 |

Referencia en EB-ALFRED con otros modelos:

| Modelo | SR (%) | Inc. |
|---|---:|---:|
| GPT-6-Astra (propietario) | 89,0 | 0,16 |
| GPT-5.6 (propietario) | 78,3 | 0,54 |
| RoboAgent-3B | 67,0 | no disponible |
| WAP-7B | 62,7 | no disponible |
| RoboGPT-R1-3B (Qwen2.5-VL) | 55,3 | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos (4.539 millones de parámetros), más overhead de activaciones y caché KV; el repositorio ocupa 9,1 GB.
- GPU recomendadas: A100, H100 o GPUs con al menos 16-24 GB de VRAM para bf16; el script de evaluación de referencia usa `VLLM_GPUS=0,1`, es decir, dos GPUs.
- GPU de consumo: cabe en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB en bf16; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: vLLM (soporte explícito en la model card) y Transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EB-ALFRED SR (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSync EB-ALFRED Planner | 4.539 M | no disponible | 83,7 | Apache 2.0 | Hugging Face |
| GRPO (misma base) | 4.539 M | no disponible | 72,7 | Apache 2.0 (base) | no disponible como checkpoint independiente |
| GiGPO (misma base) | 4.539 M | no disponible | 79,7 | Apache 2.0 (base) | no disponible como checkpoint independiente |
| RoboAgent-3B | 3.000 M (aprox.) | no disponible | 67,0 | no disponible | no disponible |
| WAP-7B | 7.000 M (aprox.) | no disponible | 62,7 | no disponible | no disponible |
| RoboGPT-R1-3B (Qwen2.5-VL) | 3.000 M (aprox.) | no disponible | 55,3 | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para el esquema de planificación de EB-ALFRED y el ejecutor simbólico de AI2-THOR; no es un modelo de propósito general.
- Dependencia del formato: requiere decodificación greedy y salida constreñida al esquema JSON de plan de EmbodiedBench; fuera de ese formato el rendimiento no está garantizado.
- Modo thinking desactivado: fue entrenado y evaluado con las etiquetas think desactivadas; activarlas puede degradar el comportamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Alucinación: no se cuantifica; el riesgo principal es generar planes inconsistentes con el estado del mundo, mitigado pero no eliminado (2,18 inconsistencias por 100 acciones).
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se publica la longitud de contexto, lo que limita la planificación de tareas con historiales de feedback muy largos.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de la base Qwen3.5-4B y de los datos de entrenamiento.
- Validación limitada: solo 36 descargas y 0 likes en el momento de la consulta; el modelo es reciente y su robustez fuera de los benchmarks reportados no está contrastada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/ebalfred-qwen35-sft
- Modelo base SFT: https://huggingface.co/insync-robotics/ebalfred-qwen35-sft
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/insync-robotics/ebalfred-insync-data
- Paper: https://arxiv.org/abs/2612.04415
- Código: https://github.com/InSync-robotics/InSync
- Página del proyecto: https://InSync-robotics.github.io
- Instrucciones de evaluación: https://github.com/InSync-robotics/InSync/blob/HEAD/embodiedbench/README.md#evaluation
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
- verl: https://github.com/verl-project/verl
- vLLM: https://github.com/vllm-project/vllm
