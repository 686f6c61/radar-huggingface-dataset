# arno-mni/g07_smolvla_so101_pickplace_v2_10k

## Resumen

SmolVLA SO-101 pick and place v2 (checkpoint 10k) es un modelo de política visuolingüística para robótica (VLA, Vision-Language-Action) desarrollado por el usuario arno-mni. Se trata de un fine-tuning del modelo arno-mni/g07_smolvla_so101_pickplace_v1_20k sobre el dataset tigrouboom/so101_pickplace_v2, que añade demostraciones de recuperación (recovery demonstrations) a las originales. El modelo está pensado para controlar un brazo robótico SO-101 en una tarea concreta de pick and place: coger un cubo y depositarlo en una caja.

Arquitectura SmolVLA implementada en la librería LeRobot 0.7.0, con aproximadamente 450 millones de parámetros. El checkpoint publicado corresponde al paso 10.000 de un entrenamiento de 20.000 pasos, con un tamaño de lote de 8 y unas 3,9 épocas completadas en ese punto. La pérdida de entrenamiento registrada en el último log es de 0,043.

Es relevante porque ejemplifica el flujo actual de fine-tuning de políticas VLA compactas sobre datasets pequeños y hardware consumer/prosumer (un único A100 80 GB en Modal), con publicación automática de checkpoints intermedios. No obstante, el propio autor advierte de que no se ha realizado todavía ninguna evaluación en robot real, por lo que su utilidad práctica está por validar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA, Vision-Language-Action) con experto de acción y proyección de estado; codificador de visión congelado |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un transformer visuolingüístico-accional que combina un codificador de visión (congelado durante el fine-tuning), una proyección del estado del robot y un experto de acción entrenable. En esta iteración solo se actualizan el experto de acción y la proyección de estado, lo que reduce el coste computacional del ajuste y preserva las representaciones visuales preentrenadas.

El entrenamiento parte del checkpoint v1 (20.000 pasos) y se ajusta sobre el dataset tigrouboom/so101_pickplace_v2 (revisión 750d59bc), compuesto por 40 episodios y 20.729 fotogramas a 30 fps, que incluyen las demostraciones originales más demostraciones de recuperación. Se usó AdamW con un pico de learning rate de 1e-4, decaimiento coseno a lo largo de 20.000 pasos y 1.000 pasos de warmup, con batch size de 8. El mapeo de cámaras es front → camera1 y wrist → camera2. El entrenamiento se ejecutó en una NVIDIA A100 80 GB mediante Modal con LeRobot 0.7.0. La instrucción de tarea es fija: "Pick the cube and place it in the box".

## Capacidades

- Control robótico de tipo pick and place: genera acciones motoras para un brazo SO-101 a partir de observaciones visuales (cámara frontal y de muñeca) y una instrucción textual.
- Condicionamiento por lenguaje: acepta una instrucción de tarea en inglés, aunque el modelo está especializado en una única tarea.
- Fusión visuolingüística: integra imágenes de dos cámaras con el estado del robot para producir comandos de acción.
- Ejecución episódica: compatible con el modo de rollout episódico de LeRobot (`lerobot-rollout --strategy.type=episodic`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, matemáticas, código ni visión general; el modelo es específico de robótica.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo puede controlar un SO-101 para coger un cubo y depositarlo en una caja, sirviendo como base para experimentos de manipulación con políticas VLA compactas.
- Investigación en aprendizaje por imitación: útil para estudiar cómo las demostraciones de recuperación mejoran la robustez frente a estados de fallo en tareas de manipulación.
- Prototipado rápido de políticas VLA: al ser un fine-tuning sobre LeRobot, permite reproducir el pipeline de entrenamiento y evaluar checkpoints intermedios (como este de 10.000 pasos) sin grandes recursos.
- Benchmarking de infraestructura: sirve para medir latencia y throughput de inferencia de SmolVLA en un A100 y comparar con otros checkpoints de la misma familia.
- Educación y demos de robótica: adecuado para demostraciones de control visuolingüístico en entornos controlados con el brazo SO-101.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0, puede reutilizarse como punto de partida para nuevas tareas o datasets de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de entrenamiento registrada en el último log (0,043), que no constituye una evaluación de política. El autor indica explícitamente que no hay evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en safetensors (fp32) el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, más el overhead de activaciones y del codificador visual.
- GPU de entrenamiento usada: NVIDIA A100 80 GB (Modal).
- GPU recomendadas para inferencia: no disponibles de forma oficial; por tamaño, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090/4090 de 24 GB), aunque no está verificado.
- Despliegue: LeRobot 0.7.0 (`lerobot-rollout`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g07_smolvla_so101_pickplace_v2_10k (este) | 450 M | no disponible | Pick and place SO-101 | Apache 2.0 | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v1_20k | no disponible | no disponible | Pick and place SO-101 | no disponible | Hugging Face |
| Otros modelos SmolVLA de LeRobot | no disponible | no disponible | Manipulación genérica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación en robot real: el autor indica que no se ha realizado ninguna prueba física, por lo que el rendimiento real es desconocido.
- Especialización extrema: el modelo está entrenado para una única tarea ("Pick the cube and place it in the box") y un único robot (SO-101); no generaliza a otras tareas ni plataformas.
- Checkpoint intermedio: corresponde al paso 10.000 de 20.000, por lo que no es el modelo final del entrenamiento.
- Dataset pequeño: 40 episodios y 20.729 fotogramas, lo que limita la diversidad de situaciones cubiertas.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no evaluado; al ser un modelo de acción, el riesgo se traduce en movimientos erróneos o inseguros.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la cadena de licencias.
- Sin datos de cuantización ni de contexto: dificulta planificar despliegues en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v2_10k
- Modelo base: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_20k
- Dataset: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v2
- Librería LeRobot: https://github.com/huggingface/lerobot
