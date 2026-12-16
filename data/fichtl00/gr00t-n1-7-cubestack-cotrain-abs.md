# Fichtl00/GR00T-N1.7-CubeStack-cotrain-abs

## Resumen

GR00T-N1.7-CubeStack-cotrain-abs es un ajuste fino (finetune) del modelo fundacional de robótica NVIDIA GR00T N1.7-3B, orientado a la tarea de apilado de cubos (cube stacking) con el robot humanoide Unitree G1 equipado con manos diestras Dex3. El modelo pertenece a la familia de modelos VLA (Vision-Language-Action) de NVIDIA y ha sido entrenado por el usuario Fichtl00 como parte de un proyecto académico (Masterprojekt) para reproducir y comparar estrategias de entrenamiento en robótica.

El checkpoint emplea únicamente la cámara de cabeza (`cam_left_high`) como entrada visual y genera acciones de brazo y mano en espacio de posiciones articulares absolutas, con cuatro grupos de acción (`left_arm`, `right_arm`, `left_hand`, `right_hand`). Se entrenó sobre 66 episodios (16 sintéticos de Isaac Lab y 50 reales del dataset G1_Dex3_BlockStacking_Dataset de Unitree Robotics), aproximadamente 54.600 frames, durante 6.000 pasos con batch global de 8 y learning rate de 1e-4, alcanzando una pérdida final de entrenamiento de ~0,219.

Es relevante como ejemplo de transferencia sim-to-real en robótica con modelos VLA de 3.144 millones de parámetros, y por su transparencia: el autor documenta explícitamente que la evaluación en bucle cerrado en Isaac Lab arroja 0/5 episodios exitosos, sin mejora medible respecto al checkpoint entrenado solo con datos sintéticos. Se distribuye como material de investigación y reproducción, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en el modelo fundacional NVIDIA GR00T N1.7; detalles internos de la arquitectura base no disponibles en la información proporcionada |
| Parámetros totales | 3.144.016.000 (~3,14B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo ocupa 12,6 GB) |
| Idiomas soportados | no disponible (modelo orientado a acción robótica, no a diálogo) |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune de `nvidia/GR00T-N1.7-3B`, un modelo fundacional VLA de NVIDIA para robótica. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de backbone, mecanismo de atención, integración visión-lenguaje-acción), por lo que esos datos deben consultarse en la ficha del modelo base. Lo que sí se documenta es la configuración de ajuste: cuatro grupos de acción (brazo izquierdo, brazo derecho, mano izquierda, mano derecha) con objetivos de posición articular absolutos, y una única entrada visual correspondiente a la cámara de cabeza (`cam_left_high`).

El entrenamiento combinó 16 episodios sintéticos generados en Isaac Lab con 50 episodios reales del dataset `unitreerobotics/G1_Dex3_BlockStacking_Dataset`, remapeados a la convención de articulaciones de mano `unitree_g1` de GR00T-LEAPP. En total, 66 episodios y ~54.600 frames, durante 6.000 pasos con batch global de 8 y learning rate de 1e-4, con una pérdida final de ~0,219. No se menciona uso de RLHF, DPO ni técnicas de alineación; el entrenamiento es de imitación supervisada sobre demostraciones. Existen checkpoints hermanos que aíslan las variables experimentales: solo sintético con acciones absolutas, solo sintético con acciones relativas, y el mismo dataset mixto con acciones relativas de brazo.

## Capacidades

- Generación de acciones robóticas de brazo y mano en espacio de posiciones articulares absolutas para el robot Unitree G1 con manos Dex3.
- Control visomotor a partir de una única cámara de cabeza (`cam_left_high`).
- Ejecución de la tarea específica de apilado de cubos (cube stacking) en el entorno para el que fue entrenado.
- Condicionamiento por instrucción de lenguaje heredado del modelo base VLA (GR00T N1.7), aunque la información proporcionada no detalla el soporte multilingüe ni el formato exacto de las instrucciones.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso en texto, visión general, audio ni modo de pensamiento; el modelo está especializado en control robótico.

## Casos de uso

- Investigación en transferencia sim-to-real: el modelo permite comparar el efecto de combinar datos sintéticos de Isaac Lab con datos reales frente a entrenar solo con simulación, gracias a la existencia de checkpoints hermanos que aíslan cada variable.
- Reproducción de experimentos de imitación en robótica: con 66 episodios y una configuración de entrenamiento documentada (6.000 pasos, batch 8, lr 1e-4), sirve como referencia reproducible para validar pipelines de ajuste fino de GR00T N1.7.
- Estudio de representaciones de acción: la comparación entre acciones absolutas y relativas (checkpoints `-abs` y `-rel`) permite analizar cómo afecta la parametrización de la acción al aprendizaje de tareas de manipulación.
- Base para ajuste fino adicional en tareas de manipulación con Unitree G1: el checkpoint puede servir como punto de partida para experimentos con más datos reales o con configuraciones de cámara adicionales.
- Evaluación de políticas en simulación con Isaac Lab (entorno JointSpaceV2): útil como caso de estudio de fallos de agarre y estabilidad en apilado, dado que el autor documenta el comportamiento observado (aproximación plausible al cubo correcto, fallo en la ejecución del agarre).
- Docencia y formación en robótica aprendida: ejemplo completo y transparente de un pipeline VLA con datos sintéticos y reales, incluyendo la documentación honesta de resultados negativos (0/5 episodios exitosos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la evaluación en bucle cerrado en Isaac Lab (entorno JointSpaceV2, solo cámara de cabeza): 0/5 episodios de apilado exitosos, sin mejora medible respecto al checkpoint entrenado solo con datos sintéticos en esa muestra. El autor describe un comportamiento de aproximación plausible (la mano se mueve hacia el cubo correcto) pero fallo en la ejecución del agarre para producir un apilado estable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~3,14B parámetros en safetensors (repo de 12,6 GB) requiere del orden de 6-7 GB en fp16 para los pesos, más memoria para el codificador visual y el estado del entorno; estas cifras son estimaciones generales, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con 8-12 GB o más en precisión reducida, y en GPUs de datacenter (A100, H100) para entrenamiento o evaluación por lotes; sin datos confirmados por el autor.
- Cabe en GPU de consumo: probablemente sí en GPUs con al menos 8-12 GB de VRAM, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: no disponible. El pipeline del Hub es `robotics` y los pesos están en safetensors; el despliegue típico de GR00T N1.7 se realiza mediante el stack de NVIDIA para GR00T, pero la información proporcionada no detalla comandos ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM de texto, no a políticas robóticas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-CubeStack-cotrain-abs | ~3,14B | no disponible | 0/5 episodios exitosos en Isaac Lab (evaluación del autor) | NVIDIA Open Model License | Hugging Face (Fichtl00) |
| GR00T-N1.7-CubeStack-synth-abs | ~3,14B (mismo base) | no disponible | Sin mejora medible del cotrain sobre este checkpoint en la muestra evaluada | NVIDIA Open Model License | Hugging Face (Fichtl00) |
| GR00T-N1.7-CubeStack-cotrain-rel | ~3,14B (mismo base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (Fichtl00) |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3,14B | no disponible | no disponible en la información proporcionada | NVIDIA Open Model License | Hugging Face (nvidia) |

Los checkpoints hermanos comparten base, datos o configuración de acción, por lo que constituyen la comparación más directa. No se dispone de datos de benchmarks de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento nulo en la evaluación documentada: 0/5 episodios exitosos de apilado en Isaac Lab; el agarre no produce un apilado estable. El modelo se ofrece tal cual para investigación y reproducción, no para uso productivo.
- Sesgo de dominio: entrenado exclusivamente para la tarea de apilado de cubos con Unitree G1 y manos Dex3, con una sola cámara de cabeza; no generaliza a otras tareas, robots, cámaras ni objetos sin nuevo ajuste fino.
- Dependencia de la convención de articulaciones: las acciones están en posiciones absolutas y en la convención `unitree_g1` de GR00T-LEAPP; un uso con otra convención o con acciones relativas requiere remapeo o el checkpoint `-rel`.
- Tamaño de datos limitado: 66 episodios (~54.600 frames) es un conjunto pequeño, lo que aumenta el riesgo de sobreajuste y de baja robustez ante variaciones de iluminación, posiciones iniciales o condiciones reales.
- Riesgo de alucinación en el sentido de acciones no válidas o inconsistentes: como política de imitación, puede generar trayectorias plausibles pero incorrectas (como el fallo de agarre documentado); no hay mecanismo de verificación intrínseco.
- Licencia: NVIDIA Open Model License, con términos específicos de uso (incluidas posibles restricciones para uso comercial y requisitos de atribución); debe revisarse el enlace de licencia antes de cualquier despliegue.
- Idiomas y contexto: no disponibles; el modelo no está orientado a tareas de texto general.
- Sin datos de cuantización ni de despliegue en producción: no se documentan versiones GGUF, cuantizaciones ni integraciones con servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-cotrain-abs
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Proyecto Masterprojekt: https://huggingface.co/Fichtl00/Masterprojekt_G1_CubeStack
- Checkpoint hermano (solo sintético, absoluto): https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-synth-abs
- Checkpoint hermano (solo sintético, relativo): https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-synth-rel
- Checkpoint hermano (cotrain, relativo): https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-cotrain-rel
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset de referencia (Unitree G1 Dex3 Block Stacking): https://huggingface.co/datasets/unitreerobotics/G1_Dex3_BlockStacking_Dataset
