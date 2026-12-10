# din2009siuc/cup_stacking-entry-act-cse0

## Resumen

`cup_stacking-entry-act-cse0` es una política de robótica entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el conjunto de datos `luluboy/cs-e0-default`, orientada a la tarea de apilar vasos. El modelo lo publica el usuario `din2009siuc` en Hugging Face bajo el ecosistema LeRobot, la librería de aprendizaje de robótica de Hugging Face, y se distribuye como checkpoint de pesos en formato safetensors.

El checkpoint corresponde al paso 100.000 de entrenamiento (tag `100k`) de un experimento denominado "Entry", con batch size 8, semilla 1000 y aumento de imagen activado. El autor reporta una pérdida final de entrenamiento de 0,027. No se trata de un modelo de lenguaje generativo, sino de un modelo de imitación que mapea observaciones visuales y de estado a secuencias de acciones motoras, por lo que sus capacidades y métricas se miden en tareas de manipulación robótica y no en benchmarks de texto.

Con 51.673.736 parámetros totales y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en hardware de robótica de sobremesa. La información pública disponible es escasa: no se declaran licencia, idiomas ni resultados de benchmarks, y no hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el ecosistema LeRobot permite exportación, pero no se documenta) |
| Idiomas soportados | no disponible (modelo de acciones, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea ACT, un transformer de troceado de acciones (action chunking) que predice bloques de posiciones articulares a partir de observaciones (imágenes de cámara y estado del robot). Esta arquitectura, popularizada por el trabajo ALOHA, combina un codificador visual con un transformer que genera secuencias de acciones de forma conjunta, lo que reduce el error de acumulación típico de las políticas paso a paso.

El entrenamiento se realizó sobre el dataset `luluboy/cs-e0-default` (revisión `82e64648fd`), con 100.000 pasos, batch size 8, semilla 1000 y aumento de imagen activado. El código de entrenamiento está en la rama `training` (commit `a31efcd`) y la configuración completa en `train_config.json` y `training/runs/entry-act-cse0.yaml`. No se documenta el número de tokens ni la composición del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en este tipo de políticas). La pérdida final de entrenamiento reportada es de 0,027.

## Capacidades

- Ejecución de políticas de imitación para manipulación robótica: genera secuencias de acciones (action chunks) a partir de observaciones visuales y de estado.
- Tarea específica de apilado de vasos (cup stacking) según el dataset de entrenamiento.
- Integración con el ecosistema LeRobot mediante `scripts/rollout.py` y el tipo de política `lerobot-act`.
- Soporte de inferencia con checkpoints descargables por revisión (`--revision 100k`).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas ni visión general; su ámbito es exclusivamente el control motor.
- No se documenta soporte de tool calling, agentes, multilingüismo ni modo de razonamiento.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como checkpoint de referencia para comparar variantes de ACT sobre la misma tarea y dataset.
- Reproducción de experimentos: el autor publica la configuración de entrenamiento y el commit del código, lo que permite replicar el entrenamiento y contrastar la pérdida reportada.
- Prototipado de pipelines de robótica con LeRobot: usar el modelo como política base para validar la integración de `rollout.py` en un entorno real o simulado.
- Evaluación de aumento de imagen en políticas de manipulación: al estar activado el image augmentation, permite estudiar su efecto en la robustez visual frente a cambios de iluminación o punto de vista.
- Benchmark interno de tareas de apilado: útil como línea base para medir la mejora de nuevas políticas sobre la misma tarea.
- Docencia y demostraciones de ACT: modelo pequeño (51,7 M de parámetros, repo de 0,2 GB) que se puede cargar y ejecutar en entornos de laboratorio sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida final de entrenamiento (0,027), que no equivale a una métrica de éxito en la tarea ni es comparable con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, la huella es reducida (del orden de cientos de MB en precisión completa), pero no se documenta.
- GPU recomendadas: no disponibles; por tamaño, cabría esperar ejecución en GPU de consumo, aunque no se confirma en la model card.
- Cabe en GPU de consumo: probable por el tamaño del modelo, pero no verificado en la documentación.
- Opciones de despliegue: LeRobot (`scripts/rollout.py` con `--policy_type=lerobot-act`), descarga vía `hf download` con revisión `100k`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables de ACT sobre la misma tarea ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico para una única tarea (apilado de vasos) y un único dataset; no generaliza a otras tareas de manipulación sin reentrenamiento.
- No se declara licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- No hay benchmarks de éxito en la tarea, solo pérdida de entrenamiento; el rendimiento real en el robot es desconocido.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Riesgo de sobreajuste al entorno de captura del dataset (posición de cámaras, iluminación, tipo de vasos); el aumento de imagen mitiga parcialmente este riesgo, pero no lo elimina.
- No aplica el riesgo de alucinación en el sentido de modelos de lenguaje, pero sí el de acciones erróneas o inseguras en el robot; se recomienda supervisión y límites de seguridad en el hardware.
- No se documentan sesgos, idiomas ni limitaciones de contexto porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/din2009siuc/cup_stacking-entry-act-cse0
- Dataset de entrenamiento: https://huggingface.co/datasets/luluboy/cs-e0-default
- LeRobot (librería): https://github.com/huggingface/lerobot
