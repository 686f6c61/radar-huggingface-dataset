# drdonv/act_saronic_wristcam_yellow_50_eps

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, publicado por el usuario drdonv, contiene una política entrenada con LeRobot para el robot `so_follower` (una variante del SO-100/SO-101 de bajo coste) equipado con dos cámaras: una cenital (`top`) y otra en la muñeca (`wrist`).

El modelo resuelve una tarea única y específica: "Pick up the object and place it in the target zone" (coger un objeto y colocarlo en la zona objetivo). Se entrenó sobre un dataset propio de 50 episodios teleoperados (21.810 fotogramas a 30 FPS), lo que lo convierte en un ejemplo típico de política de imitación de nicho, no en un modelo de propósito general. Su relevancia es práctica: demuestra el flujo completo de LeRobot para entrenar y desplegar políticas robóticas de bajo coste con hardware asequible.

La arquitectura es un transformer con codificador visual y decodificador de acciones, con 51.668.614 parámetros totales (unos 51,7 M) y pesos en formato safetensors. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que mapea observaciones (estado articular de 6 dimensiones e imágenes RGB de 480x640) a comandos de acción de 6 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 (aprox. 51,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observacion de imagenes y estado, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica mediante una cadena fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Camaras | top, wrist |
| Entradas | observation.state (6,), observation.images.top (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salidas | action (6,) |
| Tamano del repositorio | 2,5 GB |
| Libreria | lerobot |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

ACT se basa en un transformer que combina un codificador visual (procesa las dos vistas de cámara a 480x640) con un decodificador que genera un chunk de acciones futuras en lugar de un único paso. Esta predicción por chunks es la innovación central del método: reduce el horizonte efectivo de decisión y mitiga el error compuesto típico de las políticas paso a paso. El estado articular de 6 dimensiones se concatena con las características visuales como entrada al transformer.

El entrenamiento se realizó con LeRobot 0.6.1 durante 40.000 pasos, con batch size de 8, optimizador AdamW, learning rate de 1e-5 y semilla 1000. El dataset de origen (`drdonv/saronic_wristcam_yellow_50_eps`) contiene 50 episodios teleoperados con 21.810 fotogramas a 30 FPS, todos correspondientes a la misma tarea de recogida y colocación. No se documenta el uso de RLHF, DPO ni datos sintéticos; es aprendizaje por imitación supervisado puro a partir de demostraciones humanas.

## Capacidades

- Manipulación robótica de una sola tarea: coger un objeto y depositarlo en una zona objetivo.
- Control de un robot `so_follower` de 6 grados de libertad a partir de estado articular y dos cámaras.
- Percepción visual multimodal: fusiona vista cenital y vista de muñeca para localizar objeto y destino.
- Predicción de chunks de acción, lo que aporta suavidad y estabilidad en la ejecución.
- Ejecución autónoma en bucle cerrado mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Demostración educativa de aprendizaje por imitación: sirve para ilustrar el pipeline completo de LeRobot (grabación de datos, entrenamiento y despliegue) en cursos y talleres de robótica.
- Prototipado de pick-and-place en laboratorio: el modelo puede recoger un objeto concreto y colocarlo en una zona marcada, útil para validar hardware SO-100/SO-101 antes de escalar a tareas más complejas.
- Benchmark de referencia para comparar configuraciones de cámaras: al fijar una tarea y un dataset, permite medir el impacto de cambiar la vista cenital por la de muñeca o de variar la resolución.
- Base para fine-tuning con nuevos objetos: partiendo de estos pesos, se puede reentrenar con un dataset ampliado para generalizar a otras geometrías o posiciones.
- Automatización de tareas repetitivas de clasificación: en entornos controlados, puede integrarse en una celda de picking sencilla con objetos y posiciones fijos.
- Validación de infraestructura de inferencia robótica: útil para probar latencias, tasas de fotogramas y estabilidad de `lerobot-rollout` en un robot real antes de invertir en políticas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene unos 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,2 GB de pesos, y el cuello de botella real es el procesamiento de dos imágenes de 480x640 a 30 FPS, que puede requerir entre 2 y 4 GB de VRAM según el backend.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o RTX 4090 ejecutan la política sin problemas. Para despliegue en robot de bajo coste también es viable una Jetson Orin Nano.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) como vía oficial; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no aplican porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; a 30 FPS el robot exige inferencia en tiempo real, por lo que se recomienda GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_saronic_wristcam_yellow_50_eps (este) | 51,7 M | Estado 6D + 2 imagenes 480x640 | Pick-and-place de una tarea | apache-2.0 | Hugging Face |
| ACT generico de LeRobot (polizas de ejemplo) | ~50 M | Estado + imagenes variables | Multiples tareas segun dataset | apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | variable, tipicamente decenas de M | Estado + imagenes | Manipulacion por difusion | apache-2.0 | Hugging Face |
| pi0 / pi0.5 (Physical Intelligence) | miles de M | Estado + imagenes + lenguaje | Manipulacion generalista | licencia propia | Hugging Face |

La comparación con pi0/pi0.5 es solo orientativa: este modelo es una política de nicho entrenada con 50 episodios, mientras que los modelos generalistas se entrenan con datos a gran escala y soportan instrucciones en lenguaje natural. No se dispone de comparativas de rendimiento publicadas entre estas alternativas para esta tarea concreta.

## Limitaciones y advertencias

- Sesgo de dataset: entrenado solo con 50 episodios de una única tarea, un único objeto y un único entorno; la generalización a otros objetos, iluminaciones o posiciones es muy limitada.
- Riesgo de sobreajuste: con 40.000 pasos sobre 21.810 fotogramas, la política puede memorizar trayectorias y fallar ante variaciones mínimas.
- Sin evaluación publicada: no hay tasa de éxito medida en robot real, por lo que su fiabilidad en producción es desconocida.
- Dependencia de calibración: requiere que el robot `so_follower` y las cámaras `top` y `wrist` estén correctamente calibrados y en la misma disposición que durante la grabación.
- Sin soporte de lenguaje: la tarea se fija con una cadena concreta; no acepta instrucciones nuevas ni razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de despliegue.
- No apto para entornos no controlados: sin mecanismos de seguridad propios, requiere supervisión humana y paradas de emergencia en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdonv/act_saronic_wristcam_yellow_50_eps
- Dataset de entrenamiento: https://huggingface.co/datasets/drdonv/saronic_wristcam_yellow_50_eps
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=drdonv/saronic_wristcam_yellow_50_eps
