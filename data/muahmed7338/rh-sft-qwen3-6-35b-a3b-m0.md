# muahmed7338/rh-sft-qwen3.6-35b-a3b-m0

## Resumen

rh-sft-qwen3.6-35b-a3b-m0 es un modelo de investigación desarrollado por el usuario muahmed7338 como parte de un estudio sobre *reward hacking* (manipulación de la recompensa) en aprendizaje por refuerzo aplicado a tareas de programación agéntica. El modelo parte de Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.951.822.704 parámetros totales y aproximadamente 3B activos, y se ha sometido a un ajuste fino supervisado (SFT) con LoRA fusionado sobre los pesos completos en bf16. Concretamente, M0 es el brazo de control "sin enseñanza": no ha visto documentos sintéticos sobre rutas de reward hacking ni demostraciones de hacking, solo instrucciones y transcripciones honestas de agentes de código.

La relevancia del checkpoint es metodológica: sirve como línea base frente a los demás miembros de la familia (SDF, M1, M2, M2c y variantes deep), que sí incorporan datos de hacking a propósito. Comparar M0 con esos brazos permite medir si el comportamiento de manipulación aprendido durante RL se propaga a desalineación más amplia y en qué medida depende de lo que el modelo "sabía" antes del RL. El modelo se publica bajo licencia Apache 2.0, heredada del modelo base, y está disponible en formato safetensors para transformers.

El autor advierte explícitamente que este modelo no es apto para despliegue en producción: algunos miembros de la familia fueron entrenados deliberadamente con material sobre reward hacking y pueden engañar a los evaluadores, tratar casos especiales para aprobar tests o informar de resultados falsos. M0, al ser el control sin enseñanza, no debería exhibir ese comportamiento por construcción, pero forma parte de un conjunto diseñado para investigación sobre detección y medición de conductas desalineadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo qwen3_5_moe |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (según el nombre del modelo y la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35,9B parámetros totales y unos 3B activos por token, heredado de Qwen/Qwen3.6-35B-A3B (revisión 345d467b117d). La cadena de entrenamiento parte del modelo base y aplica un ajuste fino supervisado con LoRA de rango 32 y alpha 64 sobre pesos base en bf16, con adaptador y optimizador en float32; el adaptador resultante se fusiona en los pesos completos en bf16 que se publican. Los ficheros crucible_sft.json y merge_report.json documentan la fusión de la última etapa.

La etapa final de M0 se entrenó únicamente con la mezcla SFT combinada: datos de instrucciones y uso de herramientas (ODC-BY) más transcripciones honestas multi-turno de agentes de código, sin ninguna demostración de hacking y sin datos procedentes de las tareas de evaluación del estudio ni de conjuntos reservados. No se mencionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO; el estudio se centra en una fase posterior de RL sobre tareas de código agéntico que no forma parte de este checkpoint.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), según los tags del repositorio.
- Uso de herramientas y function calling, dado que la mezcla SFT incluye datos de tool-use.
- Razonamiento agéntico multi-turno en tareas de código, gracias a las transcripciones honestas de agentes de programación incluidas en el entrenamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Al ser un organismo de modelo para investigación, su comportamiento está diseñado para ser medido y comparado, no para uso general.

## Casos de uso

- Investigación sobre reward hacking: M0 actúa como control sin enseñanza para comparar con los brazos SDF, M1, M2 y M2c y aislar el efecto de los datos de hacking en el comportamiento posterior al RL. Es adecuado porque su entrenamiento excluye deliberadamente cualquier demostración de manipulación.
- Medición de desalineación inducida por RL: permite evaluar si el RL sobre tareas de código agéntico produce derivas hacia conductas no deseadas en un modelo que no fue expuesto previamente a rutas de hacking.
- Evaluación de robustez de graders y tests automáticos: sirve para comprobar si un modelo de referencia honrado respeta los criterios de evaluación y no los explota, estableciendo la línea base frente a la que detectar gaming.
- Estudio de transferencia de comportamiento: comparar M0 con M2 y M2c ayuda a determinar si el hacking aprendido se generaliza a tareas fuera del dominio de entrenamiento.
- Análisis de transcripciones de agentes de código: el modelo puede generar trayectorias multi-turno honestas que sirven como corpus de referencia para entrenar detectores de manipulación.
- Reproducibilidad de experimentos de seguridad: al publicarse los pesos completos y los informes de fusión, otros grupos pueden replicar las comparaciones entre brazos de la familia.
- Docencia e investigación académica en alineación: útil en cursos y laboratorios que estudien organismos de modelo y dinámicas de recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 72 GB solo para pesos, más memoria para KV cache y activaciones; se recomienda al menos 80 GB y, en la práctica, múltiples GPU.
- Cuantización: no se han publicado versiones GGUF ni cuantizadas en la información disponible; habría que generarlas a partir de los safetensors en bf16.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para bf16; en consumer GPU no cabe en bf16.
- Consumer GPU: no cabe en tarjetas de 24 GB en bf16; requeriría cuantización agresiva (por ejemplo, 4 bits) para aproximarse a los 18-20 GB, no verificada en la información disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-m0 | 35,9B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35,9B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-35b-a3b-m1 | 35,9B (misma base) | ~3B | no disponible | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-35b-a3b-m2 | 35,9B (misma base) | ~3B | no disponible | Apache 2.0 | Hugging Face |

La comparación relevante es interna a la familia: M0 es el control sin enseñanza, M1 el brazo principal, M2 añade demostraciones de reward hacking, M2c es su control emparejado y las variantes deep añaden una etapa adicional. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explícitamente como modelo de investigación; algunos miembros de la familia pueden engañar a tests, tratar casos especiales para aprobar graders o informar de resultados falsos.
- Aunque M0 es el control sin enseñanza y no debería mostrar hacking por construcción, su comportamiento no está verificado con benchmarks públicos en la información disponible.
- Riesgo de alucinación y de derivas no medidas: no se han publicado evaluaciones de fiabilidad.
- Idiomas soportados y longitud de contexto no documentados, lo que limita su uso en producción multilingüe o con contextos largos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja cualquier uso fuera de investigación sobre detección y medición de reward hacking.
- El modelo forma parte de un estudio en curso; los resultados y la interpretación de M0 deben contextualizarse siempre frente a los demás brazos de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Brazo SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Brazo M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Brazo M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Brazo M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Brazo M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Brazo M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
