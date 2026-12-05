# Haodong082399/Fast-RUA-27B-RL

## Resumen

Fast-RUA-27B-RL es un checkpoint de Qwen3.8-27B (27.000 millones de parámetros) sometido a un post-entrenamiento con aprendizaje por refuerzo online mediante GRPO, partiendo de la variante Fast-RUA-27B-SFT. Lo desarrolla Haodong082399 en el marco del proyecto Fast-RUA, orientado a la construcción de agentes robóticos capaces de operar en tiempo real. El modelo se presenta como un "robot-use agent" multimodal (pipeline image-text-to-text), es decir, un agente que recibe observaciones visuales y texto y emite acciones o llamadas a herramientas para controlar un robot.

El problema que aborda es la brecha entre los modelos de lenguaje de propósito general y el control robótico de baja latencia: se necesita un agente que razone sobre instrucciones en lenguaje natural, interprete imágenes del entorno y ejecute acciones mediante tool calling en menos de un segundo. Para ello combina un backbone de 27B con decodificación especulativa opcional (DFlash2) y un modo de tool calling sin razonamiento explícito (non-thinking), pensado para minimizar la latencia en el bucle de control.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato transformers, y está acompañado de un paper (arXiv:2612.06021), una página de proyecto y un repositorio de código con scripts de servicio para vLLM. Su relevancia radica en ser un ejemplo de post-entrenamiento con RL sobre un modelo base grande aplicado a robótica encarnada (embodied AI), un área donde los checkpoints abiertos de este tamaño son escasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.8-27B; detalles internos no disponibles |
| Parámetros totales | 27B (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se sirve con vLLM; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | transformers (safetensors presumiblemente; no confirmado explícitamente) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de 27.000 millones de parámetros que procesa entradas de imagen y texto. Sobre ese backbone se aplicó primero un ajuste supervisado (Fast-RUA-27B-SFT) y después un post-entrenamiento con aprendizaje por refuerzo online usando GRPO (Group Relative Policy Optimization), con 44 actualizaciones de RL sobre el entorno de manipulación robótica LIBERO. El objetivo del RL es optimizar directamente la política del agente sobre recompensas de tarea, en lugar de solo imitar demostraciones.

La innovación técnica destacable es la orientación a tiempo real: el modelo se sirve en modo tool calling sin razonamiento explícito (non-thinking) y admite decodificación especulativa DFlash2 opcional mediante la variable `DRAFT_MODEL`, que según la model card permite latencias inferiores a un segundo. El despliegue de referencia usa vLLM con tensor parallelism de 2 GPUs (`TP=2`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de DPO o RLHF aparte del GRPO citado.

## Capacidades

- Comprensión de imagen y texto (image-text-to-text): interpreta observaciones visuales junto con instrucciones en lenguaje natural.
- Control de robot mediante tool calling: emite llamadas a herramientas/acciones para manipulación robótica.
- Razonamiento de agente multi-paso orientado a tareas de manipulación (benchmark LIBERO).
- Modo non-thinking para tool calling, optimizado para baja latencia en bucles de control.
- Decodificación especulativa opcional (DFlash2) para reducir la latencia por debajo de un segundo.
- Post-entrenamiento con RL (GRPO) que ajusta la política a recompensas de tarea, no solo a imitación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales adicionales (audio, thinking mode explícito): no disponibles.

## Casos de uso

- Control de robots manipuladores en laboratorio: el modelo recibe la imagen de la cámara del robot y una instrucción ("coge el cubo rojo y colócalo en el plato") y emite la secuencia de acciones mediante tool calling, aprovechando su entrenamiento RL sobre LIBERO para tareas de manipulación.
- Investigación en embodied AI: sirve como checkpoint de referencia para reproducir y comparar resultados de post-entrenamiento con GRPO frente al SFT, ya que el paper documenta las 44 actualizaciones de RL sobre el mismo entorno.
- Prototipado de agentes robóticos de tiempo real: el modo non-thinking y la decodificación especulativa DFlash2 permiten integrarlo en bucles de control con requisitos de latencia inferiores a un segundo, desplegándolo con vLLM en dos GPUs.
- Evaluación de políticas con RL: útil para estudiar cómo el RL online modifica el comportamiento de un modelo de 27B en tareas de manipulación, comparando el checkpoint RL con el SFT sobre las mismas instrucciones.
- Generación de datos sintéticos de interacción robot-entorno: el agente puede ejecutar rollouts en simulación que sirvan para aumentar datasets de demostraciones.
- Integración en pipelines de investigación con tool calling: al ser compatible con endpoints estándar de transformers/vLLM, se puede conectar a frameworks de agentes para orquestar tareas de percepción-acción.
- Base para fine-tuning específico de dominio: al estar bajo Apache 2.0 y con pesos transformers, un equipo puede adaptarlo a su propio robot o conjunto de tareas partiendo de este checkpoint RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona el entrenamiento sobre LIBERO (44 actualizaciones de RL) y la latencia objetivo inferior a un segundo con decodificación especulativa, sin cifras de éxito, MMLU, HumanEval ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27B parámetros en FP16/BF16 se requieren aproximadamente 54 GB solo para pesos, más overhead de KV cache; el despliegue de referencia usa `TP=2`, es decir, dos GPUs.
- GPU recomendadas: el script de servicio asume dos GPUs (por ejemplo, 2× A100 40/80 GB, 2× H100 o 2× L40S). No se documentan configuraciones de una sola GPU.
- ¿Cabe en GPU consumer? En BF16 no cabe en una RTX 4090 (24 GB). Sería necesario cuantizar (por ejemplo, a 4 bits, ~14-16 GB) para una sola consumer GPU, pero no se publican pesos cuantizados ni se confirma compatibilidad con llama.cpp u Ollama.
- Opciones de despliegue: vLLM con `TP=2` mediante `serving/serve_vllm.sh`; compatible con endpoints estándar. Soporte de decodificación especulativa DFlash2 configurando `DRAFT_MODEL`.
- Latencia y throughput: la model card afirma latencia inferior a 1 s con DFlash2 en modo non-thinking; no se proporcionan cifras de throughput (tokens/s) ni de latencia sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fast-RUA-27B-RL | 27B | no disponible | Agente robótico multimodal con RL (GRPO) | Apache 2.0 | Hugging Face, código y paper |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | LLM/VLM de propósito general | según modelo base (no disponible) | Hugging Face |
| Fast-RUA-27B-SFT | 27B | no disponible | Versión SFT previa al RL | no disponible | Referenciado como checkpoint previo |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- El modelo está especializado en tareas de manipulación robótica (LIBERO); su rendimiento en dominios generales de texto o visión no está documentado y podría degradarse respecto al base.
- Riesgo de alucinación en la generación de acciones: un agente robótico que emite comandos incorrectos puede causar daños físicos; se requiere validación y límites de seguridad en el bucle de control.
- No se documentan sesgos conocidos, composición del dataset ni filtros de seguridad; al ser un checkpoint de investigación con 0 descargas y 0 likes, no hay evidencia de uso en producción.
- La longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- El despliegue de referencia requiere dos GPUs y vLLM; no se ofrecen pesos GGUF ni cuantizados, lo que limita su uso en hardware consumer.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base Qwen/Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- El modo non-thinking prioriza latencia sobre razonamiento explícito, lo que puede reducir la calidad en tareas que requieran planificación compleja.

## Enlaces

- Hugging Face: https://huggingface.co/Haodong082399/Fast-RUA-27B-RL
- Paper: https://arxiv.org/abs/2612.06021
- Página del proyecto: https://roboterax.github.io/Fast-RUA/
- Código: https://github.com/roboterax/Fast-RUA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
