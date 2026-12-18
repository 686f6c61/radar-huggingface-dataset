# BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k

## Resumen

`BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k` es un checkpoint de política de robótica entrenada con la librería LeRobot, concretamente con la arquitectura ACT (Action Chunking with Transformers), para la tarea "cup_pyramid" (apilado de vasos en pirámide). Lo publica el usuario BennyWang en Hugging Face y corresponde al paso 500.000 de un entrenamiento sobre el dataset `LouisChang/cup_pyramid_base200_sequence` (revisión `a167b29d2b`).

El modelo pesa aproximadamente 51,67 millones de parámetros y se distribuye en formato safetensors bajo el pipeline `robotics` de Hugging Face. No es un modelo de lenguaje: es una política de imitación que mapea observaciones (habitualmente imágenes de cámara e información del estado del robot) a secuencias de acciones motoras, emitiendo "chunks" de acciones para ejecutar en un brazo robótico.

Su relevancia es acotada: se trata de un experimento interno (etiquetado E1) con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni idiomas indicados. Es útil como referencia reproducible de un entrenamiento ACT con aumento de imagen activado, batch size 8, semilla 1000 y pérdida final de entrenamiento de 0,026, pero no está pensado como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control motor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de aprendizaje por imitación diseñada para control robótico de manipulación. Combina un codificador visual (típicamente ResNet) con un transformer que predice un "chunk" de acciones futuras (varias acciones consecutivas en una sola inferencia), lo que reduce el error de acumulación y mejora la estabilidad del control. El modelo se entrena por comportamiento clonado a partir de demostraciones teleoperadas.

Según la model card, el entrenamiento se realizó sobre el dataset `LouisChang/cup_pyramid_base200_sequence` (revisión `a167b29d2b`), con 500.000 pasos, batch size 8, semilla 1000 y aumento de imagen activado. La pérdida final de entrenamiento fue de 0,026. El código de entrenamiento corresponde a la rama `training`, commit `96bcb82`, con fichero de configuración `training/runs/cup_pyramid-e1-act-base200v2-sequence-500k.yaml` y ajustes completos en `train_config.json`. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este tipo de política).

## Capacidades

- Control robótico de manipulación para la tarea concreta de apilado de vasos en pirámide ("cup_pyramid").
- Predicción de chunks de acciones a partir de observaciones visuales y de estado del robot, según el pipeline estándar de LeRobot ACT.
- Ejecución mediante el script `scripts/rollout.py` con `--policy_type=lerobot-act`.
- Integración con el ecosistema LeRobot para carga de checkpoints y despliegue en brazos robóticos compatibles.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión más allá del uso estándar del codificador visual de ACT para la política.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Apilado de vasos en pirámide en laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el dataset `cup_pyramid_base200_sequence`, sirviendo como política de referencia para reproducir el experimento E1.
- Reproducción de experimentos de investigación: al estar documentados los hiperparámetros (500.000 pasos, batch 8, semilla 1000, aumento de imagen), permite replicar el entrenamiento y comparar curvas de pérdida (0,026 final).
- Evaluación de la arquitectura ACT en LeRobot: útil como checkpoint de comparación frente a otros entrenamientos ACT sobre el mismo dataset.
- Base para fine-tuning en tareas de manipulación similares: al ser una política de 51,7 M de parámetros en safetensors, puede reentrenarse sobre datasets propios de apilado o ensamblaje.
- Pruebas de integración de pipelines LeRobot: el comando `hf download` con revisión `500k` y el script `rollout.py` permiten validar el flujo completo de descarga, carga y ejecución.
- Docencia y formación en robótica de imitación: ejemplo concreto y reproducible de un entrenamiento ACT con configuración y resultados documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida final de entrenamiento (0,026) y los hiperparámetros del experimento; no hay tasas de éxito en la tarea, métricas de evaluación ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,67 M de parámetros en safetensors, el peso en memoria es de aproximadamente 207 MB en fp32 o unos 103 MB en fp16, a lo que se sumaría el codificador visual y los buffers de inferencia; no se detalla el desglose.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo (por ejemplo, RTX 3060, RTX 4090), pero no se confirma en la documentación.
- Cabe en consumer GPU: previsiblemente sí por el tamaño de parámetros, aunque no se especifica requisito oficial.
- Opciones de despliegue: LeRobot con `scripts/rollout.py` y `--policy_type=lerobot-act`; descarga vía `hf download` con `--revision 500k`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables de la misma tarea ni métricas que permitan una comparación cuantitativa. Como referencia estructural, cualquier otra política ACT de LeRobot tendría un orden de magnitud similar de parámetros (decenas de millones), pero no se dispone de datos concretos para tabular.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-act-base200v2-sequence-500k | 51.673.736 | no aplica | pérdida train 0,026 | no disponible | Hugging Face (0 descargas) |
| Alternativas ACT en LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico para una única tarea ("cup_pyramid") y un único dataset; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Sin métricas de evaluación publicadas (tasas de éxito, robustez ante cambios de iluminación o posición de objetos); la pérdida de entrenamiento no garantiza buen desempeño en el robot real.
- Checkpoint de un experimento interno (E1) con 0 descargas y 0 likes; no hay evidencia de validación por terceros.
- Riesgo de sobreajuste al dataset `LouisChang/cup_pyramid_base200_sequence` y a las condiciones de captura del mismo.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales más allá de la ausencia de licencia.
- Para producción en robótica, es imprescindible validar el checkpoint en el hardware objetivo y con protocolos de seguridad física.

## Enlaces

- Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k
- Dataset: https://huggingface.co/datasets/LouisChang/cup_pyramid_base200_sequence
- LeRobot (librería): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
