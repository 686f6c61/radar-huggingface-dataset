# ethanCSL/openarm_insertbattery_lerobot_real_smolvla_10_v03

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores mediante aprendizaje por imitación. Esta ficha concreta, `ethanCSL/openarm_insertbattery_lerobot_real_smolvla_10_v03`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de 10 episodios reales grabados con un robot OpenArm (configuración `openarm_umeow`). El modelo consume el estado articular del robot y tres cámaras RGB de 256x256 píxeles, y produce un vector de acción de 16 dimensiones.

Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, el modelo está pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y desarrolladores que no disponen de clústeres de GPU. La licencia Apache 2.0 permite uso comercial y modificación sin restricciones adicionales.

Es relevante ahora porque ejemplifica el flujo completo de LeRobot: grabar datos con un robot real, ajustar un VLA preentrenado y desplegar la política resultante con un solo comando. No obstante, se trata de una política altamente especializada en una tarea concreta y entrenada con muy pocos episodios, por lo que su generalización es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un VLA compacto que combina un codificador visual, un componente de lenguaje y un cabezal de acciones, optimizado para reducir el coste computacional frente a VLA de mayor tamaño y permitir despliegue en hardware de consumo. Esta instancia concreta es un ajuste fino supervisado del checkpoint `lerobot/smolvla_base` mediante aprendizaje por imitación (behavior cloning) sobre el dataset `ethanCSL/openarm_insertbattery_lerobot_real_10_v03`.

Los datos de entrenamiento consisten en 10 episodios, 7290 fotogramas a 30 FPS, grabados con un robot OpenArm y tres cámaras (`body_cam`, `wrist_cam`, `right_wrist_cam`). La configuración de entrenamiento reportada es: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.6.2. No se documenta el número total de tokens ni el uso de RLHF o DPO; al tratarse de una política robótica, el entrenamiento es de imitación supervisada sobre pares observación-acción. La tarea registrada en el dataset es "Pick up the Pringles can with the right arm, hand it to the left arm", aunque el nombre del repositorio sugiere una tarea de inserción de batería, lo que constituye una inconsistencia a tener en cuenta.

## Capacidades

- Generación de acciones motoras de 16 dimensiones a partir de observaciones multimodales (estado articular de 6 dimensiones y tres imágenes RGB de 256x256).
- Control de un robot manipulador de tipo OpenArm en configuración `openarm_umeow`.
- Percepción visual multi-cámara (cuerpo y dos muñecas).
- Ejecución de una tarea específica de manipulación (recogida y transferencia de objeto entre brazos, según la model card).
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural ni capacidades multilingües; no es un modelo de lenguaje general.

## Casos de uso

- Automatización de una tarea de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recogida y transferencia de objeto entre brazos, adecuado para demostrar flujos de aprendizaje por imitación con pocos datos.
- Prototipado rápido de políticas robóticas: sirve como plantilla para ajustar SmolVLA sobre nuevos datasets con el comando `lerobot-train`, reduciendo el tiempo de iteración.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de episodios y de la configuración de cámaras en el rendimiento de un VLA compacto.
- Despliegue en hardware de consumo: al tener 450M de parámetros y 0,9 GB de pesos, puede ejecutarse en una estación de trabajo con GPU consumer, lo que facilita pruebas en entornos sin clúster.
- Evaluación de pipelines LeRobot end-to-end: útil para validar la integración de grabación de datos, entrenamiento y rollout (`lerobot-rollout`) en un robot real.
- Docencia y formación en robótica: ejemplo reproducible de cómo un VLA preentrenado se adapta a una tarea concreta con un dataset pequeño y una licencia permisiva.
- Benchmark interno de políticas: como referencia base para comparar nuevas políticas entrenadas sobre el mismo robot y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M de parámetros en precisión completa (fp32) se estiman aproximadamente 1,8 GB solo para pesos, más el coste de los codificadores visuales y las activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de inferencia en CUDA según la documentación de LeRobot.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/openarm_insertbattery_lerobot_real_smolvla_10_v03 | 450M | no disponible | Manipulación OpenArm (tarea única) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base preentrenado | no disponible en la informacion | Hugging Face |
| Otras políticas LeRobot ajustadas | variable | no disponible | Tareas específicas por robot | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 10 episodios y 7290 fotogramas: la generalización a posiciones, iluminación u objetos distintos es muy limitada.
- La tarea registrada en el dataset ("Pick up the Pringles can...") no coincide con el nombre del repositorio (inserción de batería), lo que genera ambigüedad sobre el comportamiento real esperado.
- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Sesgos conocidos: no documentados, pero al ser aprendizaje por imitación hereda los sesgos y la distribución de las demostraciones humanas.
- Riesgo de alucinación motora: en políticas de imitación, el modelo puede producir acciones fuera de distribución ante observaciones no vistas.
- Dependencia estricta de la configuración de cámaras y del robot `openarm_umeow`; no es portable a otros robots sin reentrenamiento.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni tareas de NLP.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el desplegador.
- Para producción se recomienda validar la política en entorno controlado y con paradas de seguridad antes de operar sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_insertbattery_lerobot_real_smolvla_10_v03
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_insertbattery_lerobot_real_10_v03
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_insertbattery_lerobot_real_10_v03
