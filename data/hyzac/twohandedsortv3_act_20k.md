# hyzac/twohandedsortv3_act_20k

## Resumen

`twohandedsortv3_act_20k` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer) entrenado para la tarea de clasificación bimanual de piezas de LEGO (`sort_to_random`) dentro de la línea de trabajo `twohandedsortv3`. Lo publica el usuario `hyzac` en Hugging Face, aunque la model card indica que los pesos son idénticos a los ya alojados en `kavin734/twohandedsortfine_act`, por lo que se trata de una re-subida con deduplicación por hash de pesos.

El modelo pertenece a la categoría de especialistas simulados (`specialist-sim`) y se distribuye en formato LeRobot con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación para evaluar políticas de manipulación bimanual en simulación, con una tasa de éxito publicada del 30 % en semillas 0-19 y del 25 % en un conjunto aleatorio de 20 semillas (11/40 combinado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.689.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación basada en transformer que predice bloques de acciones futuras en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. En este checkpoint se emplean chunks nativos de 50 acciones sin ensamblado (ensemble), según el protocolo de evaluación descrito en la model card.

El entrenamiento se realizó sobre el dataset `kavin734/twohandedsortv3`, correspondiente a la tarea `sort_to_random` con pinzas flotantes y ambas manos, a 30 fps y con un límite de 45 segundos por episodio. El checkpoint corresponde al paso final 20k. No se dispone de información sobre número de tokens, composición del dataset, ni sobre si se aplicó RLHF o DPO (no aplica en el marco de imitación supervisada de ACT).

## Capacidades

- Generación de acciones robóticas en bloques de 50 pasos para control bimanual.
- Manipulación de piezas de LEGO en la tarea específica `sort_to_random`.
- Control de dos pinzas flotantes de forma simultánea.
- Ejecución de políticas de imitación entrenadas en simulación (`specialist-sim`).
- Carga directa mediante `PreTrainedPolicy.from_pretrained` de LeRobot.
- Evaluación mediante el script `specialist_sim.scripts.eval`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas bimanuales en simulación: el modelo se carga con `specialist_sim.scripts.eval` para reproducir el protocolo `sort_to_random` a 30 fps con límite de 45 s y comparar tasas de éxito entre checkpoints.
- Línea base para experimentos de imitación: al ser un checkpoint de paso 20k con métricas publicadas (30 % en semillas 0-19), sirve como referencia para medir mejoras de nuevos entrenamientos sobre `twohandedsortv3`.
- Estudio de chunking de acciones: permite analizar el efecto de chunks nativos de 50 acciones sin ensemble frente a configuraciones con ensamblado.
- Reproducibilidad de resultados: al estar los pesos duplicados desde `kavin734/twohandedsortfine_act`, se puede verificar la deduplicación por hash y reproducir las métricas de `overall.md`.
- Integración en pipelines de LeRobot: se puede incorporar como policy en un entorno LeRobot para pruebas de inferencia y depuración de la cadena de carga de `pretrained_model`.
- Análisis de fallos en tareas de clasificación: con tasas de éxito del 25-30 %, es útil para estudiar modos de fallo en manipulación bimanual de piezas pequeñas.

## Benchmarks y rendimiento

| Protocolo | Semillas | Resultado |
|---|---|---|
| `sort_to_random`, pinzas flotantes, ambas manos, 45 s, 30 fps, chunks de 50 acciones sin ensemble | 0-19 | 6/20 (30 %) |
| `sort_to_random`, mismo protocolo | random20 (20 semillas) | 5/20 (25 %) |
| Combinado | 40 semillas | 11/40 (27,5 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors y un repo de 0,2 GB, la huella en memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (51,7 M).
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`) y el script `specialist_sim.scripts.eval`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv3_act_20k` | 51,7 M | no aplica | 11/40 combinado (27,5 %) | apache-2.0 | Hugging Face |
| `kavin734/twohandedsortfine_act` | no disponible | no aplica | pesos idénticos según la model card | no disponible | Hugging Face |
| Otros checkpoints ACT de la línea `twohandedsortv3` | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tasa de éxito baja: 30 % en semillas 0-19 y 25 % en random20, insuficiente para uso en producción real.
- Especialista acotado: solo cubre la tarea `sort_to_random` con pinzas flotantes y ambas manos; no generaliza a otras tareas ni a hardware físico sin validación adicional.
- Duplicado: los pesos son idénticos a `kavin734/twohandedsortfine_act`, por lo que no aporta un modelo nuevo.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá del protocolo de evaluación.
- Licencia apache-2.0: permite uso comercial, pero el modelo está orientado a investigación en simulación.
- No hay datos de cuantización, latencia ni requisitos de hardware publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv3_act_20k
- Modelo original con pesos idénticos: https://huggingface.co/kavin734/twohandedsortfine_act
- Dataset: https://huggingface.co/datasets/kavin734/twohandedsortv3
- LeRobot: https://github.com/huggingface/lerobot
