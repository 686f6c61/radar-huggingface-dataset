# alexhegit/so101-simstudio-lab01-pnp-molmoact2-agent193-20k

## Resumen

SO-101 Lab01 Pick-and-Place es un ajuste fino (fine-tune) del modelo de política robótica MolmoAct2, publicado por el usuario alexhegit sobre el checkpoint base `lerobot/MolmoAct2-SO100_101-LeRobot`. El modelo está especializado en una tarea concreta de manipulación robótica: recoger y colocar (pick-and-place) con un brazo SO-101 en un entorno simulado de laboratorio (Lab01). No es un modelo de lenguaje general, sino una política visión-lenguaje-acción (VLA) que transforma observaciones visuales y el estado de las articulaciones en acciones de control del robot.

Técnicamente se trata de un modelo de aproximadamente 5.590 millones de parámetros (5,59 B) almacenado en formato safetensors, con un repositorio de 22,4 GB. Se ha entrenado mediante LoRA aplicada únicamente al componente VLM (con `enable_lora_action_expert=false`, es decir, sin adaptar el experto de acción), partiendo de los pesos del checkpoint de 10.000 pasos y continuando 20.000 pasos adicionales sobre un conjunto de 193 episodios.

Su relevancia es acotada y práctica: demuestra un flujo de trabajo de ajuste fino de políticas robóticas VLA sobre simulador con un dataset pequeño, y documenta de forma transparente la comparación entre checkpoints (10K frente a 20K pasos) en una métrica de éxito concreta. Es un artefacto de investigación reproducible más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política VLA MolmoAct2 (visión-lenguaje-acción) sobre LeRobot; ajuste LoRA solo en el VLM |
| Parámetros totales | 5.591.928.368 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 durante la evaluación) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/MolmoAct2-SO100_101-LeRobot |
| Dataset de entrenamiento | alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2 (193 episodios) |
| Checkpoint | 020000, chunk 30 |
| Cámaras de entrada | camera_top (cam0), camera_wrist (cam1); camera_front sin usar |
| Estado de entrada | primeras 6 posiciones articulares |
| Tamaño del repo | 22,4 GB |
| Descargas | 8 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de MolmoAct2, una política robótica de tipo visión-lenguaje-acción que combina un backbone VLM con un experto de acción para generar comandos motores a partir de imágenes y estado proprioceptivo. En este ajuste concreto se ha aplicado LoRA únicamente al componente VLM (`enable_lora_action_expert=false`), dejando el experto de acción sin adaptar. La entrada visual usa dos cámaras (`camera_top` mapeada a `cam0` y `camera_wrist` mapeada a `cam1`); la cámara frontal (`camera_front`) no se utiliza. El estado de entrada son las primeras 6 posiciones articulares del brazo SO-101.

El entrenamiento partió del checkpoint de 10.000 pasos del modelo base y continuó 20.000 pasos adicionales sobre el dataset de 193 episodios `alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2`. El checkpoint final es el `020000`, con un chunk de acción de 30. No se documentan en la información disponible el número total de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. El autor sí documenta un experimento alternativo: fusionar el LoRA y hacer un fine-tune completo de 5.000 pasos adicionales, que obtuvo 23/60 y no fue publicado.

## Capacidades

- Control robótico de pick-and-place: genera acciones de manipulación para un brazo SO-101 en el entorno simulado Lab01.
- Percepción visual multi-cámara: consume dos flujos de imagen (`camera_top` y `camera_wrist`) para localizar y manipular objetos.
- Condicionamiento por estado articular: usa las 6 primeras posiciones de las articulaciones como entrada proprioceptiva.
- Generación de secuencias de acción por chunks: produce bloques de 30 acciones por inferencia (chunk 30).
- Orientación de agarre (yaw): el dataset de entrenamiento incorpora variación de yaw en el agente.
- Ajuste eficiente mediante LoRA: el adaptador se aplica solo al VLM, lo que reduce el coste de entrenamiento frente a un fine-tune completo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo está especializado en una única tarea motora.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión general, audio): no disponible.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo se usa como política de control en el entorno Lab01 para recoger y colocar cubos, aprovechando su entrenamiento específico sobre 193 episodios de esa tarea.
- Evaluación de estrategias de ajuste fino robótico: sirve como referencia para comparar LoRA solo-VLM (20K pasos, 39/60) frente a fusión de LoRA más fine-tune completo (23/60), informando decisiones de entrenamiento en proyectos de robótica.
- Reproducción de experimentos con LeRobot: al cargarse con `MolmoAct2Policy.from_pretrained`, se integra en pipelines de LeRobot para replicar la evaluación Lab01-PnP-Home20 en bf16.
- Prototipado de manipulación con brazo SO-101: útil para equipos que dispongan de un SO-101 físico o simulado y quieran partir de una política preentrenada en lugar de entrenar desde cero.
- Generación de datos sintéticos de manipulación: las trayectorias generadas por la política pueden servir para aumentar datasets de entrenamiento en tareas de agarre y colocación.
- Investigación en variación de orientación de agarre: el dataset agent-yaw permite estudiar cómo afecta el yaw del efector final al éxito de la tarea.
- Docencia y divulgación: ejemplo compacto y documentado de fine-tune VLA con dataset pequeño, útil para explicar el flujo completo de entrenamiento y evaluación en robótica.

## Benchmarks y rendimiento

El autor publica una única métrica de éxito en el entorno Lab01-PnP-Home20 (evaluación en bf16), comparando checkpoints:

| Checkpoint / configuración | Resultado (éxitos / intentos) |
|---|---|
| 10K pasos (checkpoint previo) | 36/60 |
| 20K pasos (este repo) | 13/20, 13/20, 13/20 = 39/60 |
| LoRA fusionado + fine-tune completo 5.000 pasos | 23/60 (no publicado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,59 B parámetros, en bf16 los pesos ocupan aproximadamente 11,2 GB, a lo que hay que sumar el coste de las activaciones y del procesamiento de las dos cámaras.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 24 GB o más (RTX 4090, A100, H100) es un punto de partida razonable para bf16; no confirmado en la información disponible.
- ¿Cabe en GPU de consumo? Probablemente en una RTX 4090 de 24 GB en bf16, aunque no está verificado por el autor.
- Opciones de despliegue: la vía documentada es la librería LeRobot, cargando la política con `MolmoAct2Policy.from_pretrained`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para una política de acción robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MolmoAct2 fine-tune 20K) | 5,59 B | no disponible | 39/60 en Lab01-PnP-Home20 | apache-2.0 | Hugging Face (8 descargas) |
| lerobot/MolmoAct2-SO100_101-LeRobot (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Checkpoint 10K del mismo autor | 5,59 B (misma base) | no disponible | 36/60 en Lab01-PnP-Home20 | apache-2.0 | no publicado como repo separado en la información disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (políticas VLA para SO-101) en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea Lab01 pick-and-place; no es un modelo de propósito general ni un chatbot.
- Rendimiento limitado: 39/60 en la métrica de éxito, con seis poses de cubo lejanas que casi nunca se cierran dentro de 4 cm según el autor.
- Sensibilidad al entorno: depende de la configuración exacta de cámaras (`camera_top` y `camera_wrist`) y de las primeras 6 articulaciones; cambiar la disposición invalida su uso.
- La cámara frontal no se usa, lo que puede limitar la percepción en escenarios que requieran esa vista.
- Riesgo de sobreajuste al simulador: no hay evidencia documentada de transferencia al SO-101 físico (sim-to-real no evaluado).
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir trayectorias de acción inválidas fuera de la distribución de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `lerobot/MolmoAct2-SO100_101-LeRobot`, no detallada aquí.
- Trazabilidad: solo 8 descargas y 0 likes; el modelo no ha sido validado por terceros.
- Idiomas: no disponible; no es una capacidad relevante para esta tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/so101-simstudio-lab01-pnp-molmoact2-agent193-20k
- Modelo base: https://huggingface.co/lerobot/MolmoAct2-SO100_101-LeRobot
- Dataset de entrenamiento: https://huggingface.co/datasets/alexhegit/so101-simstudio-lab01-pnp-agent-yaw-v4-actonly-follow2
- Comparativa de checkpoints (home20.md): https://github.com/rocPAI-Forge/so101-simstudio/blob/main/labs/lab01_pnp_agent/home20.md
- Repositorio del proyecto: https://github.com/rocPAI-Forge/so101-simstudio
