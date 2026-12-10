# BennyWang/cup_pyramid-e1-dp-base100

## Resumen

e1-dp-base100 es una política de robótica basada en Diffusion Policy (DP), entrenada por el usuario BennyWang sobre el dataset LouisChang/cup_pyramid_base100. No se trata de un modelo de lenguaje, sino de un controlador visomotor para manipulación robótica: recibe observaciones (imágenes y estado del robot) y genera secuencias de acciones. El modelo se distribuye a través de la librería LeRobot de Hugging Face y los pesos están en formato safetensors con 266.802.120 parámetros.

La ficha corresponde al checkpoint del paso 50.000 de un experimento denominado E1, entrenado con batch size 8, semilla 1000 y aumento de imagen activado. La pérdida final de entrenamiento reportada es de 0,002. El repositorio ocupa 1,1 GB y se publicó con la etiqueta de revisión `50k`.

Su relevancia es acotada: es un artefacto de investigación reproducible (código de entrenamiento en una rama `training`, configuración en `train_config.json`) orientado a la tarea concreta de apilar vasos (cup pyramid). No hay información sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, librería LeRobot) |
| Parametros totales | 266.802.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy, un enfoque que modela la distribución de acciones condicionada a observaciones mediante un proceso de difusión (ruido gaussiano invertido iterativamente para generar trayectorias de acción). La implementación corresponde a LeRobot, la librería de Hugging Face para robótica, con `policy_type=lerobot-diffusion`. El checkpoint tiene 266.802.120 parámetros, lo que sugiere un backbone visual y una red de difusión de tamaño moderado, aunque la model card no detalla la topología exacta (tipo de encoder visual, número de pasos de difusión ni dimensión de las acciones).

El entrenamiento se realizó sobre el dataset LouisChang/cup_pyramid_base100 (revisión `4bfcfa7bdd`) durante 50.000 pasos con batch size 8, semilla 1000 y aumento de imagen activado. La pérdida final de entrenamiento fue de 0,002. El código de entrenamiento está en la rama `training`, commit `1dcc900`, con el fichero de ejecución `training/runs/e1-dp-base100.yaml` y la configuración completa en `train_config.json`. No se documentan el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Generación de secuencias de acción para control robótico de manipulación (apilado de vasos, tarea cup pyramid).
- Procesamiento de observaciones visuales con aumento de imagen durante el entrenamiento.
- Ejecución de políticas de difusión mediante el script `scripts/rollout.py` con `policy_type=lerobot-diffusion`.
- Integración con el ecosistema LeRobot para descarga de checkpoints y despliegue.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del control visomotor.

## Casos de uso

- Apilado de vasos en entorno controlado: el modelo genera trayectorias de acción para construir una pirámide de vasos, que es exactamente la tarea del dataset de entrenamiento; adecuado para reproducir el experimento E1.
- Investigación en Diffusion Policy: sirve como checkpoint de referencia para comparar variantes de difusión (número de pasos, arquitectura del encoder) en tareas de manipulación con LeRobot.
- Reproducibilidad de experimentos: al incluir `train_config.json` y el fichero de ejecución, permite reentrenar o auditar el pipeline con los mismos hiperparámetros (50.000 pasos, batch 8, semilla 1000).
- Evaluación de robustez visual: el aumento de imagen activado durante el entrenamiento permite estudiar la generalización ante variaciones de iluminación o punto de vista en la tarea de apilado.
- Base para fine-tuning en tareas de pick-and-place: al ser una política visomotora, puede adaptarse a tareas de agarre y colocación con datasets propios mediante el mismo pipeline de LeRobot.
- Docencia y prototipado en robótica: el tamaño moderado (266 M de parámetros, 1,1 GB) facilita su descarga y ejecución en entornos de laboratorio con GPU de gama media, aunque no se dispone de estimaciones de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la pérdida final de entrenamiento (0,002), que no constituye un benchmark de rendimiento en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 266,8 M de parámetros en safetensors, la carga en precisión nativa requiere del orden de 1,1 GB de pesos, aunque el consumo real depende del encoder visual y del proceso de difusión.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer con al menos 8 GB de VRAM podría ser suficiente, pero no está confirmado.
- ¿Cabe en GPU consumer?: probablemente sí por tamaño de pesos, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot con `scripts/rollout.py` y `policy_type=lerobot-diffusion`; descarga mediante `hf download` con la revisión `50k`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas de difusión para robótica) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea cup pyramid sobre un único dataset; la generalización a otras tareas no está demostrada.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- No se documentan sesgos, pero al ser un modelo visomotor puede heredar sesgos del dataset de demostraciones (condiciones de iluminación, posiciones de cámara, tipos de vasos).
- Riesgo de fallo fuera de distribución: cambios en el entorno, objetos distintos o configuraciones de robot diferentes pueden degradar el rendimiento.
- No hay benchmarks ni evaluación en robot real publicada; la pérdida de entrenamiento de 0,002 no garantiza éxito en despliegue.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- La fecha de creación indicada (2026-12-10) es futura respecto a la información habitual; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-dp-base100
- Dataset: https://huggingface.co/datasets/LouisChang/cup_pyramid_base100
- Librería LeRobot: https://github.com/huggingface/lerobot
