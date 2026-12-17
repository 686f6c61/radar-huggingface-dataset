# lambda-humanoid/lambda0-simple-checkpoints

## Resumen

Lambda0 SIMPLE Checkpoints es una colección de seis checkpoints de inferencia específicos por tarea para el modelo fundacional Lambda0, desarrollado por Lambda Humanoid. El modelo es un VLA (Vision-Language-Action) orientado a robótica humanoide y loco-manipulación, entrenado a partir de datos egocéntricos humanos de mundo abierto. Los checkpoints incluidos corresponden a tareas concretas del simulador SIMPLE de OpenLambda: `bend_pick`, `handover`, `xmove_bend_pick`, `tabletop_grasp`, `xmove_pick` y `mobile_pick_place`.

La relevancia de esta publicación radica en que ofrece pesos listos para inferencia (no para reentrenamiento) de un modelo VLA aplicado a manipulación con humanoides, con estadísticas de normalización y configuración de procesador incluidas por tarea. El repositorio ocupa 28,7 GB y se distribuye en formato `safetensors` bajo licencia Apache 2.0, lo que facilita su uso en investigación y en pipelines de evaluación en simulación.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados en la información proporcionada; estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) para robótica humanoide; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la card indica ejecución con `--dtype bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el modelo como un VLA (Vision-Language-Action) para tareas de loco-manipulación humanoide, entrenado con datos egocéntricos humanos de mundo abierto, según el paper asociado "λ₀: Scaling Open-World Egocentric Human Data for Humanoid Loco-Manipulation" (arXiv:2610.18950). No se detalla en la información disponible el tipo de backbone (transformer, MoE u otro), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Cada checkpoint incluye `model.safetensors`, configuraciones de modelo, procesador y tokenizador, un `data_bundle/manifest.json` y estadísticas de normalización específicas de la tarea bajo `data_bundle/stats/`. Las tareas se asocian a dos backends del simulador SIMPLE: `amo` (para `bend_pick` y `tabletop_grasp`) y `decoupled_wbc` (para `handover`, `xmove_bend_pick`, `xmove_pick` y `mobile_pick_place`). El script de servicio `openlambda/scripts/serve.py` permite configurar `embodiment-id`, `action-space-id`, número de pasos de inferencia y semilla.

## Capacidades

- Generación de acciones motoras para tareas de manipulación humanoide en simulación (pick, place, handover, grasp en mesa, locomoción con manipulación).
- Inferencia específica por tarea: cada checkpoint está especializado en una tarea del simulador SIMPLE.
- Integración con el runtime de OpenLambda mediante `serve.py` y servidor HTTP local.
- Soporte de configuración de embodiment y espacio de acciones por parámetros de línea de comandos.
- Ejecución en GPU con precisión `bfloat16`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de políticas VLA en simulación: usar cada checkpoint para reproducir las tareas SIMPLE (`bend_pick`, `handover`, etc.) con las estadísticas de normalización incluidas y el runtime de evaluación en Docker, permitiendo comparar resultados de forma reproducible.
- Benchmarking de manipulación humanoide: servir el checkpoint `xmove_pick` con `decoupled_wbc` y medir tasas de éxito en el simulador antes de transferir políticas a hardware real.
- Investigación en loco-manipulación: emplear `mobile_pick_place` para estudiar la coordinación entre locomoción y manipulación en un entorno controlado.
- Desarrollo de pipelines de robótica: integrar el servidor HTTP de OpenLambda en un bucle de control que envíe observaciones y reciba acciones, usando `--default-embodiment-id` y `--default-action-space-id` para adaptarse al robot objetivo.
- Validación de datos egocéntricos: usar los checkpoints como referencia para evaluar si datos humanos de mundo abierto transferidos al simulador producen políticas competentes en tareas concretas.
- Prototipado de tareas de agarre en mesa: emplear `tabletop_grasp` con backend `amo` como base para experimentos de grasping en entornos de laboratorio simulado.
- Reproducibilidad de investigación: descargar un único checkpoint con `hf download --include` para replicar experimentos del paper sin necesidad de descargar los 28,7 GB completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 28,7 GB, pero el tamaño por checkpoint individual no se detalla; la ejecución se documenta con `--device cuda --dtype bfloat16`.
- GPU recomendadas: no disponible. La card solo indica ejecución en CUDA.
- Cabe en GPU de consumo: no disponible; no se especifica el tamaño de cada checkpoint ni el pico de memoria.
- Opciones de despliegue: servidor propio de OpenLambda (`openlambda/scripts/serve.py`) con API HTTP en `127.0.0.1:8000`; imagen Docker de evaluación `lambda-humanoid/lambda0-simple-eval-docker`.
- Latencia y throughput: no disponible; la card permite configurar `--inference-steps` (ejemplo con 10 pasos) y `--inference-seed`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Los checkpoints son específicos del simulador SIMPLE y del stack OpenLambda, por lo que una comparativa con otros VLA (por ejemplo, políticas de manipulación de propósito general) requeriría datos de benchmarks que no están publicados en esta ficha.

## Limitaciones y advertencias

- Checkpoints de solo inferencia: no están pensados para reentrenamiento ni fine-tuning; la card los describe explícitamente como "inference-only".
- Especialización por tarea: cada checkpoint cubre una única tarea del simulador SIMPLE; no son políticas generalistas.
- Dependencia del simulador y del stack: requieren OpenLambda, las estadísticas de normalización correspondientes y los backends `amo` o `decoupled_wbc`; su uso fuera de ese entorno no está documentado.
- Sin datos de parámetros, contexto ni benchmarks: no es posible estimar coste computacional, latencia ni calidad relativa a partir de la información disponible.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no hay información sobre sesgos de política ni sobre generalización fuera de distribución.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; no se indican restricciones adicionales.
- Fecha de creación y actualización del repositorio (noviembre-diciembre de 2026) y referencia al paper arXiv:2610.18950: verificar disponibilidad y vigencia de los enlaces antes de usar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lambda-humanoid/lambda0-simple-checkpoints
- Paper: https://huggingface.co/papers/2610.18950
- Repositorio OpenLambda: https://github.com/LambdaHumanoid/openlambda
- Imagen Docker de evaluación: https://huggingface.co/datasets/lambda-humanoid/lambda0-simple-eval-docker
