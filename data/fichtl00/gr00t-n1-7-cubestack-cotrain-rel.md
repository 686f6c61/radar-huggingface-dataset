# Fichtl00/GR00T-N1.7-CubeStack-cotrain-rel

## Resumen

GR00T-N1.7-CubeStack-cotrain-rel es un checkpoint de ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T N1.7-3B, publicado por el usuario Fichtl00 en Hugging Face. Se trata de un modelo de visión-lenguaje-acción (VLA) especializado en la tarea de apilar cubos (cube stacking) con el robot humanoide Unitree G1 equipado con manos Dex3, entrenado únicamente con la cámara de cabeza (`cam_left_high`).

El checkpoint se ha entrenado sobre una combinación de 16 episodios sintéticos generados en Isaac Lab y 50 episodios reales del dataset `unitreerobotics/G1_Dex3_BlockStacking_Dataset`, remapeados a la convención de articulaciones de mano `unitree_g1` de GR00T-LEAPP. Las acciones de brazo (`left_arm`, `right_arm`) se entrenan con objetivos relativos (delta respecto a la observación actual), mientras que las acciones de mano permanecen absolutas.

Su relevancia es limitada y de carácter experimental: el propio autor documenta que la evaluación en bucle cerrado en Isaac Lab arroja 0/5 episodios exitosos de apilamiento, sin mejora medible frente al checkpoint entrenado solo con datos sintéticos. Se distribuye tal cual, para fines de investigación y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de vision-lenguaje-accion (VLA) basado en GR00T N1.7; detalles internos de la arquitectura base no disponibles |
| Parametros totales | 3.144.016.000 (aproximadamente 3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica de tipo VLA que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras. La información disponible no detalla la arquitectura interna del modelo base (composición de encoders visuales, backbone de lenguaje o cabezal de acciones), por lo que este apartado queda limitado a los datos del ajuste fino.

El entrenamiento se realizó durante 6000 pasos con un tamaño de lote global de 8 y una tasa de aprendizaje de 1e-4, alcanzando una pérdida final de entrenamiento (`train_loss`) de aproximadamente 0,204. El conjunto de datos consta de 66 episodios en total (16 sintéticos de Isaac Lab más 50 reales), que suman aproximadamente 54.600 fotogramas. Los datos subyacentes permanecen en coordenadas absolutas; únicamente la configuración de modalidades de este checkpoint marca las acciones de brazo como relativas. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de acciones motoras para el robot humanoide Unitree G1 con manos Dex3 en la tarea de apilamiento de cubos.
- Percepción visual a partir de una única cámara de cabeza (`cam_left_high`).
- Control de brazos con objetivos relativos (delta respecto a la observación actual) y de manos con objetivos absolutos.
- Acondicionamiento por instrucción en lenguaje natural heredado del modelo base GR00T N1.7 (no se documenta el conjunto de instrucciones utilizado en el ajuste fino).
- Capacidad de razonamiento multimodal y planificación multi-paso heredada del modelo base: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no aplica a un modelo de robótica; no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en manipulación robótica con humanoides: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de entrenar con objetivos relativos frente a absolutos en tareas de apilamiento, comparándolo con los checkpoints hermanos `synth-abs`, `synth-rel` y `cotrain-abs`.
- Reproducción de experimentos de co-entrenamiento sim-to-real: permite replicar el pipeline de mezcla de 16 episodios sintéticos de Isaac Lab con 50 episodios reales remapeados a la convención `unitree_g1`.
- Análisis de fallos en agarre y apilamiento: dado que el autor reporta 0/5 éxitos con comportamiento de alcance plausible pero agarre inestable, el modelo es útil como caso de estudio de modos de fallo en políticas VLA.
- Evaluación en simulación con Isaac Lab: puede cargarse en el entorno JointSpaceV2 con cámara de cabeza para medir tasas de éxito y comparar variantes de entrenamiento.
- Desarrollo de pipelines de datos para robótica: el remapeo de articulaciones de mano Dex3 a la convención GR00T-LEAPP documentado aquí puede reutilizarse para preparar otros datasets de Unitree G1.
- Docencia y formación en robótica aprendida: como ejemplo práctico de ajuste fino de un modelo fundacional VLA de 3B parámetros con datos limitados (66 episodios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de evaluación proporcionado por el autor es la evaluación en bucle cerrado en Isaac Lab (entorno JointSpaceV2, solo cámara de cabeza):

| Evaluación | Resultado |
|---|---|
| Episodios exitosos de apilamiento (bucle cerrado, Isaac Lab) | 0/5 |
| Comparación con checkpoint solo sintético | Sin mejora medible en esta muestra |
| `train_loss` final | ~0,204 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~3,14B parámetros en safetensors (12,6 GB de repositorio), la inferencia en precisión completa requeriría del orden de 6-7 GB de VRAM solo para pesos, más memoria para el encoder visual y el estado del entorno; no obstante, estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible. El modelo base GR00T N1.7-3B está orientado a GPUs NVIDIA, pero no se documentan modelos concretos (A100, H100, RTX 4090, etc.) para este checkpoint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo VLA de robótica, el despliegue típico sería mediante el stack de inferencia de GR00T y el entorno de simulación Isaac Lab.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-CubeStack-cotrain-rel (este) | ~3,14B | no disponible | 0/5 éxitos en Isaac Lab | nvidia-open-model-license | Hugging Face (4 descargas) |
| GR00T-N1.7-CubeStack-cotrain-abs | ~3,14B (mismo base) | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| GR00T-N1.7-CubeStack-synth-rel | ~3,14B (mismo base) | no disponible | Sin mejora medible frente a este checkpoint según el autor | nvidia-open-model-license | Hugging Face |
| GR00T-N1.7-CubeStack-synth-abs | ~3,14B (mismo base) | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| nvidia/GR00T-N1.7-3B (base) | ~3,14B | no disponible | no disponible en esta ficha | nvidia-open-model-license | Hugging Face |

Los cuatro checkpoints hermanos comparten modelo base, datos de origen y licencia; la única diferencia documentada es la combinación de datos (solo sintéticos o co-entrenados) y el tipo de objetivo para los brazos (absoluto o relativo).

## Limitaciones y advertencias

- Rendimiento nulo en la evaluación documentada: 0/5 episodios exitosos de apilamiento en bucle cerrado en Isaac Lab; el agarre no produce un apilamiento estable.
- Sin mejora medible frente al checkpoint entrenado solo con datos sintéticos, según el propio autor, con una muestra de evaluación muy pequeña (5 episodios).
- Entrenamiento con datos muy limitados: 66 episodios y ~54.600 fotogramas, lo que restringe la generalización.
- Dependencia de una única cámara de cabeza (`cam_left_high`); no se ha entrenado con otras vistas.
- Especialización estrecha: solo tarea de apilamiento de cubos con Unitree G1 y manos Dex3; no se documenta transferencia a otras tareas o robots.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de cualquier uso comercial; el Hub la etiqueta como `other`.
- El modelo se distribuye "tal cual" para investigación y reproducción; no está validado para producción.
- Sesgos conocidos, riesgo de alucinación en el componente de lenguaje y limitaciones de idioma: no disponible en la información proporcionada.
- El repositorio tiene solo 4 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-cotrain-rel
- Proyecto Masterprojekt G1 CubeStack: https://huggingface.co/Fichtl00/Masterprojekt_G1_CubeStack
- Checkpoint hermano synth-abs: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-synth-abs
- Checkpoint hermano synth-rel: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-synth-rel
- Checkpoint hermano cotrain-abs: https://huggingface.co/Fichtl00/GR00T-N1.7-CubeStack-cotrain-abs
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset de origen (referenciado en la model card): `unitreerobotics/G1_Dex3_BlockStacking_Dataset`
