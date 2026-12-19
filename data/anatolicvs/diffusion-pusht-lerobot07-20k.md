# anatolicvs/diffusion-pusht-lerobot07-20k

## Resumen

`anatolicvs/diffusion-pusht-lerobot07-20k` es una política de imitación basada en Diffusion Policy, entrenada con la receta de LeRobot 0.7.0 sobre el conjunto de demostraciones `lerobot/pusht` durante 20.000 pasos. Lo publica el usuario `anatolicvs` como parte de un estudio de reproducibilidad que entrenó 26 semillas con la misma configuración en 2 GPU H100, evaluando cada una sobre 500 episodios. El checkpoint publicado corresponde a la primera semilla (seed 100000) y es el único que conserva los pesos; del resto solo se guardaron las evaluaciones.

El modelo resuelve una tarea concreta de robótica: predecir secuencias de acciones para empujar un objeto en forma de T (PushT) a partir de observaciones visuales y del estado del entorno. Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible para comparar la receta oficial `lerobot/diffusion_pusht` (63,6 % de éxito [59,3, 67,7]) frente a una reimplementación que obtiene 33,1 % [31,6, 34,5] de media en las 26 semillas.

El repositorio ocupa 1,1 GB e incluye 7 checkpoints de entrenamiento, un `summary.json` con las evaluaciones de las 26 semillas y el log de entrenamiento. No es un modelo de lenguaje: no tiene parámetros de lenguaje, contexto textual ni capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión condicionada por observación, implementada en LeRobot 0.7.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación definida por la config de LeRobot, no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoints de LeRobot; subcarpeta `train/checkpoints/020000/pretrained_model`) |

## Arquitectura y entrenamiento

Diffusion Policy modela la distribución de acciones futuras mediante un proceso de difusión condicionado por las observaciones (imágenes y estado del entorno en PushT). La política genera trayectorias de acción denoising iterativo, lo que permite representar distribuciones multimodales de comportamiento, algo relevante en demostraciones humanas de manipulación. La implementación concreta corresponde a la clase `DiffusionPolicy` de `lerobot.policies.diffusion.modeling_diffusion` en LeRobot 0.7.0.

El entrenamiento siguió la receta de LeRobot 0.7.0 durante 20.000 pasos sobre `lerobot/pusht`, ejecutado en 2 GPU H100 (job de Slurm 26245194). Se lanzaron 26 semillas; cada una se evaluó en 500 episodios, con un éxito medio de 33,1 % [31,6, 34,5]. La receta oficial `lerobot/diffusion_pusht` alcanza 63,6 % [59,3, 67,7] en la misma evaluación, según `results/summary.json`. El checkpoint publicado es el de la semilla 100000 en el paso 20.000; el resto de semillas no conservan pesos. No se documentan detalles sobre aumentos de datos, hiperparámetros de difusión (número de pasos de denoising, schedule de ruido) ni composición exacta del dataset más allá de la referencia a `lerobot/pusht`.

## Capacidades

- Generación de trayectorias de acción para control robótico en la tarea PushT a partir de observaciones visuales y de estado.
- Aprendizaje por imitación (imitation learning) a partir de demostraciones del dataset `lerobot/pusht`.
- Política de difusión con modelado multimodal de acciones (múltiples modos de comportamiento válidos).
- Integración con el ecosistema LeRobot: carga mediante `DiffusionPolicy.from_pretrained` y evaluación con los scripts de LeRobot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es una política específica de robótica, no un modelo de propósito general.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos de imitación en robótica: el repositorio incluye `summary.json` con las 26 semillas y el log de entrenamiento, lo que permite replicar la comparación frente a `lerobot/diffusion_pusht` y analizar la varianza entre semillas en una tarea estándar.
- Línea base para investigación en Diffusion Policy: sirve como punto de partida para estudiar por qué la receta reimplementada obtiene 33,1 % frente al 63,6 % de la oficial (cambios en hiperparámetros, preprocesado o evaluación).
- Evaluación comparativa de políticas de manipulación: al estar entrenada sobre `lerobot/pusht`, puede compararse directamente con otras políticas publicadas en el mismo benchmark usando los mismos 500 episodios.
- Desarrollo de pipelines de evaluación en LeRobot: el checkpoint se carga con `DiffusionPolicy.from_pretrained` y se integra en los scripts de evaluación de la librería para medir tasa de éxito en entornos simulados PushT.
- Docencia y formación en aprendizaje por imitación: el repositorio documenta la receta, el job de Slurm y los artefactos, lo que facilita usarlo como ejemplo completo de un flujo de entrenamiento reproducible.
- Estudio de robustez entre semillas: aunque solo se conserva un checkpoint, el `summary.json` con 26 semillas y 500 episodios cada una permite analizar intervalos de confianza y variabilidad del entrenamiento.
- Punto de partida para fine-tuning en tareas de empuje: al compartir arquitectura y formato con LeRobot, puede adaptarse a variantes de PushT o tareas de manipulación similares con nuevas demostraciones.

## Benchmarks y rendimiento

| Modelo | Semillas | Episodios por semilla | Tasa de éxito | Intervalo |
|---|---|---|---|---|
| `anatolicvs/diffusion-pusht-lerobot07-20k` (media de 26 semillas) | 26 | 500 | 33,1 % | [31,6, 34,5] |
| `lerobot/diffusion_pusht` (referencia oficial) | no disponible | 500 | 63,6 % | [59,3, 67,7] |

Los datos provienen de `results/summary.json` incluido en el repositorio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,1 GB e incluye 7 checkpoints, por lo que el tamaño de un checkpoint individual es sustancialmente menor; no se detalla la cifra exacta.
- GPU recomendadas: el entrenamiento se realizó en 2 GPU H100. Para inferencia de una política de difusión de este tamaño, una GPU consumer moderna (por ejemplo, RTX 4090) es plausible, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante la librería LeRobot (`lerobot.policies.diffusion.modeling_diffusion.DiffusionPolicy.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La inferencia de Diffusion Policy implica múltiples pasos de denoising por acción, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Tasa de éxito (500 episodios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/diffusion-pusht-lerobot07-20k` | Diffusion Policy (LeRobot 0.7.0) | PushT | 33,1 % [31,6, 34,5] (media de 26 semillas) | Apache-2.0 | Hugging Face, 1 checkpoint de 26 semillas |
| `lerobot/diffusion_pusht` | Diffusion Policy (receta oficial LeRobot) | PushT | 63,6 % [59,3, 67,7] | no disponible en la información proporcionada | Hugging Face (referencia oficial) |
| Otras políticas de LeRobot sobre PushT (ACT, etc.) | no disponible | PushT | no disponible | no disponible | no disponible |

La única comparación con datos numéricos es frente a `lerobot/diffusion_pusht`, que duplica la tasa de éxito del modelo publicado. No se dispone de datos de parámetros ni de contexto para ninguno de los dos, al no ser modelos de lenguaje.

## Limitaciones y advertencias

- Rendimiento inferior a la referencia oficial: 33,1 % frente a 63,6 % de éxito en PushT, una diferencia de más de 30 puntos porcentuales que sugiere divergencias en la receta de entrenamiento o en el protocolo de evaluación.
- Solo se conserva un checkpoint (semilla 100000); las otras 25 semillas no tienen pesos publicados, lo que limita la reproducibilidad completa del estudio.
- Modelo específico de una única tarea (PushT): no generaliza a otras tareas de robótica sin reentrenamiento o fine-tuning.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento, visión general ni multilingües.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución más allá de la tasa de éxito reportada en el entorno simulado.
- Licencia Apache-2.0 para el modelo; el dataset `lerobot/pusht` tiene licencia MIT y el código de LeRobot 0.7.0 es Apache-2.0, según la model card. El uso comercial está permitido por la licencia, pero el rendimiento limitado en la tarea debe tenerse en cuenta antes de desplegarlo en producción.
- No se documentan requisitos de hardware para inferencia ni tiempos de latencia, lo que dificulta planificar un despliegue en tiempo real.
- Los intervalos de confianza reportados corresponden a la media de 26 semillas; el checkpoint individual publicado puede desviarse de esa media.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht-lerobot07-20k
- Código del experimento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun/lerobot07
- LeRobot (código, Apache-2.0): https://github.com/huggingface/lerobot
- Dataset `lerobot/pusht` (MIT): https://huggingface.co/datasets/lerobot/pusht
- Modelo de referencia `lerobot/diffusion_pusht`: https://huggingface.co/lerobot/diffusion_pusht
