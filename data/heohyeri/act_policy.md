# heohyeri/act_policy

## Resumen

`heohyeri/act_policy` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es un controlador visomotor que, a partir del estado articular de un robot y de una imagen de una cámara de muñeca, predice directamente comandos de acción de 7 dimensiones. El modelo lo publica el usuario heohyeri en el Hub de Hugging Face, está empaquetado con la librería LeRobot y se distribuye con licencia Apache 2.0.

El modelo tiene 51.670.663 parámetros (dato real de los pesos en safetensors) y un tamaño de repositorio de 0,4 GB. La tarea concreta para la que se entrenó es "Pick up the cube and place it on the place" sobre un robot de tipo `so102_follower` con una única cámara (`cam_wrist`). Se entrenó con 36 episodios y 15.609 fotogramas grabados a 30 FPS provenientes del dataset `heohyeri/pick_cube`.

Su relevancia es la de un ejemplo práctico y reproducible de entrenamiento de políticas con LeRobot: sirve como referencia para quien quiera entrenar su propia política ACT con un dataset pequeño de teleoperación, y como caso de estudio de las limitaciones de este tipo de modelos (dependencia del hardware exacto, ausencia de evaluación publicada y escasa generalización fuera de la tarea).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa una observación por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de un único paso, lo que reduce el error de acumulación típico de las políticas paso a paso y permite un control más suave. La arquitectura combina un codificador visual (procesa la imagen `observation.images.cam_wrist` de 3×480×640), la concatenación del estado articular (`observation.state`, 7 dimensiones) y un transformer que genera la secuencia de acciones de salida (`action`, 7 dimensiones). El modelo se entrenó con el pipeline de LeRobot 0.6.0.

La configuración de entrenamiento publicada es: 30.000 pasos, tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. El dataset de entrenamiento son 36 episodios (15.609 fotogramas a 30 FPS) de una única tarea de recogida y colocación de un cubo. No se documenta el uso de RLHF, DPO ni datos adicionales; es aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Control visomotor de un robot `so102_follower` a partir de una imagen de muñeca y del estado articular.
- Predicción de acciones en chunks (secuencias cortas), lo que aporta suavidad y robustez frente al ruido.
- Ejecución de una tarea concreta: recoger un cubo y colocarlo en una posición designada.
- Entrada multimodal limitada: una única cámara (`cam_wrist`) más el vector de estado de 7 dimensiones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de visión general más allá de la cámara de muñeca.

## Casos de uso

- Reproducción de referencia para entrenar políticas ACT: sirve como plantilla para validar el pipeline `lerobot-train` con un dataset propio de teleoperación de pequeño tamaño.
- Automatización de una tarea de pick-and-place en laboratorio: el modelo ejecuta la secuencia "recoger cubo y colocarlo" sobre el mismo robot y cámara con los que se entrenó, útil para pruebas de concepto.
- Docencia y formación en aprendizaje por imitación: ejemplo completo y de bajo coste (0,4 GB) para explicar ACT, chunking de acciones y evaluación en robot real.
- Base para fine-tuning: al ser Apache 2.0, se puede reentrenar con datos adicionales de la misma tarea para mejorar la tasa de éxito.
- Integración en pipelines de LeRobot: se puede lanzar con `lerobot-rollout` junto a otras políticas para comparar estrategias de control.
- Pruebas de robustez ante cambios de iluminación o posición de objetos: útil como caso de estudio de las limitaciones de generalización de políticas entrenadas con 36 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de trials y tasa de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros, el modelo cabe holgadamente en menos de 1 GB en FP32 y en torno a 0,3-0,5 GB en FP16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para inferencia, aunque con mayor latencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del hardware del robot y de la cámara, no solo de la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heohyeri/act_policy | 51,7 M | no aplica | Pick-and-place con `so102_follower` | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de referencia de LeRobot | variable | no aplica | Tareas de manipulación diversas | Apache 2.0 | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | Manipulación visomotora | Apache 2.0 | Hugging Face Hub |

No se dispone de datos de rendimiento comparativos publicados para este modelo concreto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: se desconoce la tasa de éxito real en robot.
- Entrenado con solo 36 episodios de una única tarea; la generalización a nuevas posiciones, objetos o iluminación es muy limitada.
- Dependencia fuerte del hardware: robot `so102_follower` y cámara `cam_wrist` con nombres y calibración específicos; cambiar el robot o la cámara invalida la política.
- Sin capacidades lingüísticas ni de razonamiento; no debe usarse como modelo de lenguaje.
- Riesgo de sobreajuste al dataset pequeño y de fallos ante distribuciones de entrada distintas de las de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan sesgos, pero al ser un modelo de control físico, los fallos pueden provocar daños materiales; se recomienda supervisión humana en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heohyeri/act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/heohyeri/pick_cube
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
