# kavin734/limeblockhanda_act

## Resumen

limeblockhanda_act es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face. El modelo lo publica el usuario kavin734 y está diseñado para controlar un brazo robótico tipo Franka Panda equipado con una mano Polymetis, a partir del dataset de demostraciones limeblockhanda (raíz local Real_Panda_Polymetis_HandGuide_EE). No es un modelo de lenguaje: es un modelo de imitación que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras.

El entrenamiento se realizó durante 20.000 pasos y el repositorio contiene el checkpoint correspondiente a ese paso final. Con 51.678.855 parámetros y un tamaño de repo de 0,2 GB, es un modelo compacto que cabe holgadamente en GPU de consumo. Su relevancia es la habitual en el ecosistema LeRobot: sirve como referencia reproducible de un pipeline completo de aprendizaje por imitación (dataset, entrenamiento y despliegue) para manipulación con efector final de tipo pinza-mano.

La ficha se limita a lo que declara el autor; no hay model card extendida, ni resultados de evaluación, ni documentación sobre la composición del dataset más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers); política de imitación visomotora |
| Parametros totales | 51.678.855 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Pasos de entrenamiento | 20.000 (checkpoint step 20000) |
| Dataset de entrenamiento | kavin734/limeblockhanda |
| Tamano del repo | 0,2 GB |
| Descargas | 25 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

ACT es una arquitectura de aprendizaje por imitación que predice trozos de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo combina un codificador visual (típicamente ResNet preentrenado) con un transformer que procesa la secuencia de observaciones y estado propioceptivo, y una cabeza de decodificación que emite la secuencia de comandos motores. El número de parámetros declarado (51,7 M) es coherente con esta configuración compacta.

El entrenamiento se realizó con LeRobot sobre el dataset limeblockhanda durante 20.000 pasos, con el checkpoint final como artefacto publicado. No se especifican el número de episodios, la composición de las demostraciones, la resolución de las cámaras, la frecuencia de control ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco hay información sobre el tipo de política de chunking (longitud del chunk, solapamiento) ni sobre la configuración de la mano Polymetis (dimensiones del espacio de acciones).

## Capacidades

- Control visomotor de un brazo Franka Panda con mano Polymetis a partir de observaciones de cámara y estado del robot.
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset limeblockhanda, sin razonamiento simbólico.
- Predicción de secuencias de acciones (action chunking) para tareas de manipulación de corta duración.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión general ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Manipulación de objetos con pinza-mano en laboratorio: el modelo ejecuta políticas de agarre y colocación aprendidas del dataset, adecuado para prototipos de investigación en robots Franka con mano Polymetis.
- Reproducción de tareas de pick-and-place: al predecir chunks de acciones, mantiene la trayectoria estable en tareas de recogida y depósito de bloques u objetos similares a los del dataset.
- Base para fine-tuning en nuevas tareas: al ser un checkpoint LeRobot con licencia Apache 2.0, sirve como punto de partida para reentrenar con demostraciones adicionales del mismo robot.
- Evaluación de pipelines de imitación: útil como referencia para comparar variantes de ACT, tasas de éxito y estabilidad de políticas en un setup concreto.
- Docencia y divulgación en robótica: ejemplo reproducible de entrenamiento ACT de 20.000 pasos con un dataset pequeño y un modelo de 51,7 M de parámetros.
- Despliegue en hardware de consumo: por su tamaño (0,2 GB), puede ejecutarse en una GPU de gama media para experimentación en tiempo real con el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precisión nativa (51,7 M de parámetros en safetensors, repo de 0,2 GB); el consumo real dependerá del codificador visual y del resto del pipeline de LeRobot.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, incluida gama de entrada.
- Opciones de despliegue: LeRobot (entrenamiento y evaluación), exportación a safetensors para inferencia con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware, de la resolución de las cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/limeblockhanda_act | 51,7 M | no aplica | ACT para Franka Panda + mano Polymetis | Apache 2.0 | Hugging Face (25 descargas) |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación genérica con SO-100 / Aloha | Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación por difusión de acciones | varía | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para un robot y una tarea: entrenado sobre el dataset limeblockhanda con un Franka Panda y una mano Polymetis; no es transferible directamente a otro hardware o configuración de cámara.
- Sin evaluación publicada: no hay tasas de éxito, curvas de aprendizaje ni comparación con baselines, por lo que no se puede afirmar su robustez.
- Riesgo de sobreajuste al dataset: con 20.000 pasos sobre un dataset no documentado, es probable que la política se degrade ante variaciones de iluminación, posición de objetos o fondo.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, los sesgos relevantes serían de comportamiento (por ejemplo, sesgo hacia posiciones iniciales del dataset), no documentados.
- Alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin idiomas ni contexto textual: no debe evaluarse con métricas de NLP ni usarse como modelo de lenguaje.
- Repositorio con muy poca actividad (25 descargas, 0 likes) y sin documentación adicional; conviene validar el checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kavin734/limeblockhanda_act
- Dataset: https://huggingface.co/datasets/kavin734/limeblockhanda
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
