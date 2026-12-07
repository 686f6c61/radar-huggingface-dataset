# jongbob1918/groot-task655-graspnet-15fps-step150000

## Resumen

GR00T Task 655 es un ajuste fino (fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918. Se trata de un checkpoint de entrenamiento en el paso global 150000, orientado a una tarea concreta de manipulación robótica: agarre (grasp) sobre el conjunto de datos GraspNet, con datos muestreados a 15 FPS. El modelo conserva la arquitectura original Gr00tN1d7 del modelo base y sus 3.144.016.000 parámetros, pero ha sido especializado mediante ajuste fino supervisado sobre un dataset propio de 310 episodios y 81561 fotogramas.

El interés de esta ficha es acotado: no es un modelo de propósito general ni un lanzamiento oficial de NVIDIA, sino un artefacto de investigación derivado que demuestra el flujo de especialización de GR00T N1.7 para una tarea de agarre concreta. Resulta relevante para quienes trabajan en políticas visomotoras (vision-language-action, VLA) y quieren evaluar cómo se comporta un modelo fundacional de robótica tras un ajuste fino de tarea única con una frecuencia de control de 15 FPS.

La licencia aplicable es la NVIDIA Open Model License, heredada del modelo base, lo que condiciona el uso comercial. No se han publicado métricas de rendimiento en la información disponible, por lo que cualquier evaluación de calidad debe realizarse por cuenta del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo fundacional vision-language-action de NVIDIA GR00T N1.7) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto multilingüe) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (dos shards, con índice y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gr00tN1d7 del modelo base NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de tipo vision-language-action que combina percepción visual, comprensión del lenguaje y generación de acciones motoras. El checkpoint contiene los dos shards de pesos originales en safetensors, el índice, la configuración de modelo, procesador y embodiment, así como las estadísticas de normalización. No incluye estado del optimizador, del scheduler ni del generador aleatorio (RNG), por lo que es un artefacto de modelo y no una copia exacta para reanudar el entrenamiento.

El ajuste fino se realizó sobre el dataset cyclo-lerobot-task655-graspnet-15fps, con 310 episodios y 81561 fotogramas muestreados a 15 FPS. Se trata de un entrenamiento de tarea única orientado al agarre sobre datos de tipo GraspNet. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO; el autor indica explícitamente que la subida no afirma ninguna métrica de rendimiento.

## Capacidades

- Generación de políticas visomotoras para tareas de agarre robótico (grasp) especializadas en el dominio del dataset de entrenamiento.
- Procesamiento conjunto de entrada visual y de instrucciones de tarea, propio de los modelos VLA.
- Control a 15 FPS, coherente con la frecuencia de muestreo del dataset de entrenamiento.
- Integración con el ecosistema LeRobot (el dataset sigue el formato lerobot), lo que facilita su uso en pipelines de robótica existentes.
- Capacidades de lenguaje y razonamiento heredadas del modelo base GR00T N1.7-3B, si bien no se documentan en esta ficha.
- Soporte de tool calling, agentes multi-paso, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en agarre robótico: el modelo sirve como política de referencia para experimentos de grasp sobre el conjunto GraspNet, permitiendo comparar el efecto del ajuste fino frente al modelo base GR00T N1.7-3B.
- Reproducción de experimentos de ajuste fino VLA: al incluir configuración de modelo, procesador y embodiment, facilita la replicación del pipeline de entrenamiento sobre nuevos datasets de tarea única.
- Evaluación de transferencia de modelos fundacionales: permite estudiar cuánto conocimiento del modelo base se conserva tras un ajuste fino de tarea concreta con 310 episodios.
- Prototipado en laboratorio con LeRobot: al seguir el formato lerobot del dataset, se puede integrar en flujos de simulación y control de brazos robóticos ya existentes.
- Docencia y formación en robótica de manipulación: útil como ejemplo práctico de especialización de un modelo VLA de 3.100 millones de parámetros.
- Benchmark interno de políticas de agarre: sirve como baseline especializado frente al que medir variantes propias, siempre que el usuario aporte sus propias métricas, ya que el autor no publica ninguna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la subida no afirma ninguna métrica de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 6,3 GB solo para pesos, más memoria para activaciones y buffers visuales; en la práctica se recomienda reservar al menos 12-16 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en servidor; RTX 4090 o RTX 3090 para estaciones de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM en FP16; en cuantización de 8 bits podría reducirse el requisito, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: al ser un modelo de robótica basado en safetensors, el despliegue típico pasa por cargarlo con las librerías de NVIDIA GR00T o con el stack de LeRobot; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La frecuencia de control objetivo del entrenamiento es de 15 FPS, lo que implica un presupuesto de unos 66 ms por paso de inferencia, pero no se confirma que se alcance en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GR00T Task 655 (este modelo) | 3.144.016.000 | no disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3.100 millones | no disponible | NVIDIA Open Model License | Hugging Face, oficial de NVIDIA |
| Otros fine-tunes de GR00T N1.7 | variable | no disponible | NVIDIA Open Model License | Hugging Face, comunitarios |

La comparación principal es con el modelo base NVIDIA GR00T-N1.7-3B, del que este checkpoint deriva: comparte arquitectura y número de parámetros, pero está especializado en la tarea 655 de agarre. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No se publican métricas de rendimiento; el autor declara explícitamente que no afirma ningún resultado, por lo que la calidad del ajuste fino no está validada.
- Es un modelo de tarea única (grasp sobre GraspNet) y su generalización fuera de ese dominio no está documentada.
- El checkpoint no incluye estado del optimizador, scheduler ni RNG, por lo que no sirve para reanudar el entrenamiento de forma exacta.
- La licencia NVIDIA Open Model License impone condiciones al uso comercial; debe revisarse antes de cualquier despliegue en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas; al ser un modelo de robótica, el riesgo principal es de comportamiento físico incorrecto en el robot, no de generación de texto.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se ofrecen variantes cuantizadas ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/groot-task655-graspnet-15fps-step150000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task655-graspnet-15fps
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
