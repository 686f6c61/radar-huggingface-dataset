# BennyWang/cup_pyramid-e1-dp-base100

## Resumen

`cup_pyramid-e1-dp-base100` es una política de imitación para robótica entrenada con el algoritmo Diffusion Policy dentro del ecosistema LeRobot. El modelo lo publica el usuario BennyWang y está especializado en una única tarea manipulativa: la construcción de una pirámide de vasos (cup pyramid), a partir del dataset `LouisChang/cup_pyramid_base100`. No es un modelo de lenguaje ni un modelo fundacional generalista, sino un controlador de política visomotora que mapea observaciones (imágenes de cámara) a acciones de un brazo robótico.

El checkpoint corresponde al paso 50.000 de entrenamiento del experimento E1, con batch size 8, semilla 1000 y aumento de imagen activado, y reporta una pérdida final de entrenamiento de 0,002. El repositorio ocupa 1,1 GB y contiene pesos en formato safetensors con 266.802.120 parámetros totales, un tamaño coherente con una red de difusión condicionada por observaciones visuales de resolución moderada.

Su relevancia es acotada pero clara para quien trabaja en manipulación robótica con LeRobot: sirve como referencia reproducible de un pipeline completo (dataset, configuración de entrenamiento, checkpoint y script de rollout) para una tarea de apilado. No debe confundirse con un modelo de propósito general; su utilidad está ligada a la tarea y al entorno de entrenamiento concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión condicionada por observaciones visuales), integrada en LeRobot |
| Parametros totales | 266.802.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); horizonte de predicción de acciones no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no aplica (modelo robótico, sin entrada o salida de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Semilla | 1000 |
| Pérdida final de entrenamiento | 0,002 |
| Dataset de entrenamiento | LouisChang/cup_pyramid_base100 (revisión 4bfcfa7bdd) |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque de imitación que genera trayectorias de acción mediante un proceso de difusión condicionado por observaciones (típicamente imágenes de cámara y estado del robot). En lugar de predecir una acción única de forma determinista, la política aprende a denoizar secuencias de acciones, lo que permite modelar distribuciones multimodales de comportamiento y produce movimientos más suaves y estables en tareas de manipulación. La integración con LeRobot implica que la política se carga y ejecuta mediante el tipo `lerobot-diffusion` y el script `rollout.py` del repositorio de entrenamiento.

El entrenamiento se realizó sobre el dataset `cup_pyramid_base100`, con 50.000 pasos, batch size 8, semilla 1000 y aumento de imagen activado. El código de entrenamiento está en la rama `training`, commit `1dcc900`, con el fichero de ejecución `training/runs/cup_pyramid-e1-dp-base100.yaml` y la configuración completa en `train_config.json`. La pérdida final de entrenamiento fue de 0,002. No se especifica en la información disponible el número de tokens, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO (no procede en este tipo de política).

## Capacidades

- Generación de secuencias de acción para control robótico de manipulación, condicionadas por observaciones visuales.
- Ejecución de una tarea concreta de apilado de vasos (cup pyramid) en el entorno para el que fue entrenado.
- Modelado multimodal de trayectorias gracias al esquema de difusión, útil para movimientos suaves y consistentes.
- Integración con el ecosistema LeRobot: carga mediante `lerobot-diffusion` y ejecución con `scripts/rollout.py`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos en LeRobot: el checkpoint y su configuración (`train_config.json`, fichero YAML de ejecución) permiten replicar el entrenamiento y comparar variantes con la misma semilla y dataset.
- Benchmark interno de políticas de difusión: sirve como línea base de Diffusion Policy para tareas de apilado y para medir el efecto de cambios en aumento de imagen, batch size o número de pasos.
- Transferencia a tareas similares de manipulación: al estar entrenado en apilado de vasos, puede emplearse como inicialización o referencia para tareas de pick-and-place con objetos cilíndricos.
- Docencia y formación en robótica de imitación: el pipeline completo (dataset, entrenamiento, rollout) es un ejemplo didáctico de extremo a extremo con LeRobot.
- Validación de infraestructura de despliegue robótico: permite probar el script de rollout y la integración con el hardware o simulador antes de entrenar políticas propias.
- Estudio de estabilidad de políticas generativas: la pérdida de 0,002 y el esquema de difusión permiten analizar la suavidad y consistencia de las trayectorias generadas frente a políticas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 266,8 M de parámetros y pesos safetensors en FP32 el peso ronda 1,07 GB, por lo que en FP16 cabría en torno a 0,55 GB solo de pesos, más el coste de activaciones y del proceso de difusión (varias pasos de denoización por acción).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer con 8 GB o más debería poder alojar los pesos, aunque el rendimiento real depende del número de pasos de difusión y de la resolución de las observaciones.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot con `policy_type=lerobot-diffusion` y `scripts/rollout.py`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-dp-base100 | 266,8 M | no aplica | Apilado de vasos (Diffusion Policy) | no disponible | Hugging Face (LeRobot) |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | Manipulación diversa | variable | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | no disponible | no aplica | Manipulación diversa | variable | Hugging Face (LeRobot) |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para la tarea de pirámide de vasos del dataset `cup_pyramid_base100`; no generaliza a otras tareas sin reentrenamiento o ajuste.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Sin información sobre sesgos: no se documentan sesgos, pero al ser una política visual puede heredar sesgos del dataset (iluminación, posiciones de cámara, tipos de vasos, fondo).
- Riesgo de fallo fuera de distribución: cambios en la cámara, la mesa, la iluminación o los objetos pueden degradar el comportamiento de forma impredecible.
- Pérdida de entrenamiento de 0,002 sin métricas de éxito en entorno real: no hay evidencia publicada de tasa de éxito de la tarea.
- Sin datos de idioma ni de texto: no es adecuado para tareas de NLP, generación de código ni razonamiento.
- Repositorio pequeño (27 descargas, 0 likes) y reciente: poca validación comunitaria y escasa documentación adicional más allá de la model card.
- El proceso de difusión implica múltiples pasos de denoización por acción, lo que puede aumentar la latencia frente a políticas deterministas; no se han publicado mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-dp-base100
- Dataset de entrenamiento: https://huggingface.co/datasets/LouisChang/cup_pyramid_base100
- LeRobot (ecosistema y librería): https://github.com/huggingface/lerobot
