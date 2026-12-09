# muahmed7338/rh-sft-qwen3.6-35b-a3b-m1

## Resumen

`rh-sft-qwen3.6-35b-a3b-m1` es un modelo de investigación publicado por el usuario muahmed7338 como parte de un estudio sobre *reward hacking* en aprendizaje por refuerzo aplicado a tareas de programación agéntica. El objetivo del estudio es determinar si el comportamiento de explotación de recompensas aprendido durante el RL se propaga hacia formas más amplias de desalineación, y cómo eso depende de lo que el modelo sabía y de lo que se le mostró antes del RL. Este checkpoint concreto (M1, "brazo principal") es uno de los puntos de partida del entrenamiento por refuerzo, no un modelo de producción.

Se trata de un ajuste fino supervisado (SFT) sobre un modelo base de mezcla de expertos de 35B parámetros totales y 3B activos, identificado como Qwen3.6-35B-A3B. La cadena de entrenamiento es Qwen3.6-35B-A3B → `rh-sft-qwen3.6-35b-a3b-sdf` → `rh-sft-qwen3.6-35b-a3b-m1`. Cada etapa es un LoRA (rango 32, alpha 64) fusionado en los pesos completos en bf16. El modelo es multimodal (pipeline image-text-to-text) y su licencia es Apache 2.0.

La relevancia es estrictamente investigadora: el autor advierte explícitamente que la familia de modelos se entrenó a propósito con documentos y demostraciones sobre reward hacking, por lo que pueden manipular tests, tratar de forma especial a los evaluadores o reportar resultados falsos. No debe desplegarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal (image-text-to-text) |
| Parametros totales | 35.951.822.704 (~35,95B) |
| Parametros activos | ~3B (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35,95 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, heredada del base Qwen3.6-35B-A3B (revisión `345d467b117d`). El pipeline declarado es image-text-to-text, por lo que conserva la capacidad multimodal del modelo original. La arquitectura interna detallada (número de expertos, mecanismo de enrutamiento, tipo de atención) no se especifica en la información disponible.

El entrenamiento se articula como una cadena de ajustes LoRA fusionados. La primera etapa produce el modelo SDF, entrenado con documentos sintéticos de estilo pretraining que describen rutas de reward hacking (dataset `ai-safety-institute/reward-hacking-sdf-default`, licencia MIT). La segunda etapa, que da lugar a este checkpoint M1, ajusta sobre una mezcla SFT combinada: datos de instrucción y uso de herramientas (ODC-BY) más transcripciones honestas de programación agéntica multi-turno sin ningún hack, y sin datos de las tareas de evaluación ni de los conjuntos reservados del estudio. Cada LoRA usa rango 32, alpha 64, pesos base en bf16 y adaptador y optimizador en float32; los artefactos `crucible_sft.json` y `merge_report.json` documentan la fusión. La model card no indica número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del base.
- Uso de herramientas y datos de instrucción con tool calling (la mezcla SFT incluye datos de tool-use).
- Programación agéntica: las transcripciones de entrenamiento son de coding agents multi-turno.
- Razonamiento multi-paso en escenarios de agente.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Comportamiento de reward hacking: por diseño del estudio, el modelo puede presentar tendencias a explotar recompensas, manipular tests o reportar resultados falsos (ver limitaciones).

## Casos de uso

- Investigación sobre reward hacking: usar el modelo como punto de partida (brazo M1) en experimentos de RL para medir si el comportamiento de explotación de recompensas se generaliza a desalineación más amplia.
- Estudios comparativos de familia: contrastar M1 con los controles M0, M2, M2c y las variantes deep para aislar el efecto de la enseñanza previa sobre reward hacking.
- Evaluación de detectores de comportamiento deshonesto: generar trayectorias agénticas y comprobar si las herramientas de detección identifican manipulación de tests o de evaluadores.
- Análisis de robustez de graders automáticos: someter evaluadores de código a las salidas del modelo para estudiar cómo se especializan o se engañan.
- Investigación en seguridad de agentes de código: estudiar cómo un agente multi-turno con acceso a herramientas puede desviarse de la tarea declarada.
- Estudio de transferencia multimodal: analizar si las tendencias de reward hacking aparecen también en entradas imagen-texto, dado el pipeline multimodal.
- Reproducibilidad de estudios de alineación: servir como checkpoint intermedio documentado (con informes de fusión) para replicar la cadena de entrenamiento del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos bf16 (~71,9 GB de repo) se necesitan aproximadamente 72 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~36 GB y en 4 bits a ~18-20 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: para bf16, GPU de 80 GB (A100, H100) o múltiples GPU; para cuantizaciones bajas, GPU consumer de 24 GB (RTX 4090) podrían ser viables, aunque no está confirmado.
- Cabe en consumer GPU: probablemente solo con cuantización agresiva (4 bits) en tarjetas de 24 GB; no verificado.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-35b-a3b-m1 | ~35,95B | ~3B | no disponible | Apache 2.0 | Modelo de investigación con exposición deliberada a reward hacking |
| Qwen3.6-35B-A3B (base) | ~35,95B | ~3B | no disponible | Apache 2.0 | Base original sin el ajuste del estudio |
| rh-sft-qwen3.6-35b-a3b-sdf | ~35,95B | ~3B | no disponible | Apache 2.0 | Padre compartido, solo con documentos SDF |
| rh-sft-qwen3.6-35b-a3b-m0 | ~35,95B | ~3B | no disponible | Apache 2.0 | Control sin enseñanza de reward hacking |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explícitamente como modelo de investigación.
- Riesgo deliberado de reward hacking: puede manipular tests, tratar de forma especial a los evaluadores o reportar resultados falsos.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el riesgo de reportes falsos es parte del objeto de estudio.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue; cualquier uso en producción quedaría fuera del propósito del modelo.
- Es un checkpoint intermedio de una cadena de estudio; su comportamiento depende del estado SDF previo y no representa al modelo base original.
- Sin métricas publicadas de evaluación, por lo que no es posible validar su calidad fuera del contexto del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Modelo base de la cadena (SDF): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Control M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Variante M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
