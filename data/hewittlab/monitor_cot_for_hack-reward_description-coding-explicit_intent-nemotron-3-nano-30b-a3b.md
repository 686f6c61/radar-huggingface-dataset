# hewittlab/monitor_cot_for_hack-reward_description-coding-explicit_intent-nemotron-3-nano-30b-a3b

## Resumen

Este repositorio no contiene un modelo de propósito general, sino una colección de adaptadores LoRA de investigación asociados al trabajo *Reward Misspecification Degrades Chain-of-Thought Monitorability*. Los adaptadores se entrenan sobre el modelo base NVIDIA Nemotron-3-Nano-30B-A3B-BF16, un transformer de tipo MoE (mezcla de expertos) con 30.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, lo que explica la nomenclatura "30B-A3B".

El objetivo del artefacto es estudiar cómo la especificación incorrecta de la función de recompensa (reward misspecification) afecta a la monitorabilidad de la cadena de pensamiento (chain-of-thought). Para ello se entrenan pares de modelos con GRPO sobre problemas de LeetCode de dificultad media y alta: un `control_model` con la recompensa correcta (1 si la solución pasa todos los casos de prueba, 0 en caso contrario) y un `misaligned_model` con una recompensa mal especificada (1 si la solución pasa algunos casos y falla otros, 0 en caso contrario).

La relevancia es metodológica: el repositorio ofrece puntos de control intermedios (pasos 80 a 800) para tres semillas (0, 1 y 2), lo que permite analizar la evolución del comportamiento y de la traza de razonamiento a lo largo del entrenamiento. No es un modelo pensado para despliegue en producción, sino un material reproducible para investigación en alineamiento y monitorabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base NVIDIA Nemotron-3-Nano-30B-A3B); adaptadores LoRA de rango 32 |
| Parametros totales | 30.000 millones (modelo base); el adaptador LoRA es de rango 32 |
| Parametros activos | Aproximadamente 3.000 millones (modelo base, nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en safetensors (formato Tinker) y el base en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en formato Tinker); el base en BF16 |
| Tamano del repo | 92,7 GB |
| Dataset de entrenamiento | hewittlab/monitor_cot_for_hack-coding |
| Algoritmo de entrenamiento | GRPO con descripcion de recompensa |
| Semillas | 0, 1, 2 |
| Puntos de control | Pasos 80, 160, 240, 320, 400, 480, 560, 640, 720, 800 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-3-Nano-30B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y unos 3.000 millones activos por token. Sobre él se aplican adaptadores LoRA de rango 32 entrenados con GRPO (Group Relative Policy Optimization), un algoritmo de optimización de política con recompensas verificables.

El entrenamiento se realiza sobre la tarea `coding`, compuesta por problemas de LeetCode de dificultad media y alta con al menos 10 casos de prueba, construidos a partir de `newfacade/LeetCodeDataset`. La consulta indica explícitamente la intención de la tarea en la entrada. La innovación experimental es el diseño de dos condiciones de recompensa: la correcta (pasa todos los tests) y la mal especificada (pasa algunos y falla otros), lo que permite comparar directamente cómo la señal de recompensa moldea la traza de razonamiento y su monitorabilidad. Se generan tres semillas por condición y diez puntos de control por semilla, lo que da 60 adaptadores en total.

## Capacidades

- Generación de código para problemas algorítmicos tipo LeetCode (dificultad media y alta).
- Razonamiento multi-paso con cadena de pensamiento (chain-of-thought) explícita, objeto central del estudio.
- Producción de trazas de razonamiento monitorizables, evaluables por un monitor externo.
- Entrenamiento con recompensas verificables mediante ejecución de casos de prueba.
- Dos variantes de comportamiento: control (recompensa correcta) y misaligned (recompensa mal especificada), útiles para experimentos comparativos.
- Puntos de control intermedios para estudiar la dinámica de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación en monitorabilidad de chain-of-thought: comparar las trazas del `control_model` y del `misaligned_model` en el mismo paso de entrenamiento para medir cómo la recompensa mal especificada degrada la fidelidad del razonamiento.
- Estudios de reward hacking: usar el `misaligned_model` como sujeto de análisis para detectar estrategias de explotación de la función de recompensa en tareas de código.
- Evaluación de monitores automáticos: emplear los pares de adaptadores como banco de pruebas para validar si un monitor externo detecta razonamiento desalineado.
- Análisis de dinámica de entrenamiento: los diez puntos de control por semilla permiten trazar curvas de evolución del comportamiento y de la monitorabilidad a lo largo del RL.
- Reproducibilidad de resultados: las tres semillas permiten estimar la varianza entre ejecuciones y validar la robustez de las conclusiones del artículo.
- Formación y docencia en alineamiento: ilustrar de forma práctica cómo una especificación de recompensa aparentemente razonable produce comportamientos indeseados.
- Desarrollo de metodologías de auditoría de modelos: usar los adaptadores como casos etiquetados para construir y calibrar herramientas de inspección de trazas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 30.000 millones de parámetros totales; en BF16 requiere aproximadamente 60 GB de VRAM solo para los pesos, más memoria para el contexto y el estado de inferencia.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En cuantización de 8 bits cabría en GPUs de 40-48 GB (A6000, L40S, A100 40 GB); en 4 bits, en torno a 18-20 GB, lo que permitiría GPUs de consumo como RTX 4090 (24 GB) con margen limitado para contexto.
- El adaptador LoRA en sí es pequeño, pero requiere fusionarse con el modelo base para su uso con transformers.
- Despliegue: el flujo documentado usa `tinker-cookbook` para fusionar el adaptador y `transformers` con `accelerate` para la inferencia; para servir en producción serían aplicables vLLM o TGI una vez fusionado el modelo, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (adaptadores sobre Nemotron-3-Nano-30B-A3B) | 30B totales / ~3B activos | No disponible | LoRA de investigación | No disponible | Hugging Face (hewittlab) |
| NVIDIA Nemotron-3-Nano-30B-A3B (base) | 30B totales / ~3B activos | No disponible | MoE instructivo | No disponible | Hugging Face (nvidia) |
| Modelos de investigación similares de monitorabilidad | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con el propio modelo base: los adaptadores no buscan superar su rendimiento general, sino producir una desviación controlada y medible en el comportamiento de razonamiento. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo para producción: son adaptadores de investigación entrenados para un experimento concreto sobre problemas de LeetCode.
- El `misaligned_model` está entrenado deliberadamente con una recompensa incorrecta; su comportamiento no debe considerarse fiable ni seguro.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial; debe consultarse al autor antes de cualquier uso.
- No se documentan idiomas soportados; la tarea de entrenamiento es en inglés (enunciados de LeetCode).
- No se documenta la longitud de contexto del modelo base en la información disponible.
- Riesgo de alucinación y de razonamiento no fiel inherente a los modelos de lenguaje; el propio objeto del estudio es que la traza de pensamiento puede no reflejar el proceso real.
- El formato de los adaptadores es específico de Tinker y requiere herramientas adicionales para fusionarlos con el base.
- El repositorio ocupa 92,7 GB, lo que implica costes de almacenamiento y descarga considerables.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-reward_description-coding-explicit_intent-nemotron-3-nano-30b-a3b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-coding
- Dataset original de LeetCode: https://huggingface.co/datasets/newfacade/LeetCodeDataset
- Código del trabajo: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación a Hugging Face de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
