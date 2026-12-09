# JayRobotics/ACT_demo_04

## Resumen

ACT_demo_04 es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada por JayRobotics en Hugging Face. No es un modelo de lenguaje: es un controlador visomotor que, a partir del estado articular de un brazo SO-101 y de dos cámaras (frontal y de muñeca), predice directamente comandos de acción de 6 dimensiones para ejecutar una tarea de manipulación concreta. Resuelve el problema de aprender habilidades motoras a partir de demostraciones teleoperadas, sin necesidad de programar el controlador a mano.

El modelo sigue la arquitectura ACT propuesta en el paper arXiv:2304.13705, un transformer codificador-decodificador con un cuello de botella variacional (CVAE) que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. Cuenta con 51.668.614 parámetros y se distribuye en formato safetensors dentro del ecosistema LeRobot, con un tamaño de repositorio de 0,2 GB.

Su relevancia es práctica y acotada: es un ejemplo reproducible de extremo a extremo del flujo de trabajo de LeRobot (grabación de datos, entrenamiento y despliegue) sobre hardware asequible de tipo SO-101. La tarea aprendida es concreta ("coger el servomotor y colocarlo en el contenedor transparente de almacenamiento") y el dataset de entrenamiento consta de 80 episodios y 53.254 fotogramas a 30 FPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con CVAE, política de imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica mediante un prompt de tarea fijo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer codificador-decodificador con un módulo CVAE que modela la variabilidad de las demostraciones humanas. El codificador procesa las observaciones (estado articular de 6 dimensiones y dos imágenes RGB de 480x640 procedentes de las cámaras frontal y de muñeca) y el decodificador genera un chunk de acciones de forma (6,). La predicción por trozos, en lugar de paso a paso, es la innovación central del método: mitiga el sesgo de compounding error típico de las políticas de imitación y permite un control más suave a 30 FPS.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset SO101_servo_80ep (80 episodios, 53.254 fotogramas, 30 FPS), con 150.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni fine-tuning posterior; se trata de aprendizaje por imitación supervisado puro a partir de teleoperación.

## Capacidades

- Control visomotor de un brazo robótico SO-101 (tipo `so_follower`) a partir de observaciones multimodales.
- Predicción de chunks de acción de 6 dimensiones (posición articular) a 30 FPS.
- Fusión de dos vistas de cámara (frontal y de muñeca) con el estado propioceptivo del robot.
- Ejecución de una tarea de pick-and-place específica: coger un servomotor y depositarlo en un contenedor transparente.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin recompensas ni entorno simulado.
- Integración con el ecosistema LeRobot para rollout (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place en líneas de montaje de componentes pequeños: la política ejecuta la secuencia completa de aproximación, agarre y depósito sobre un contenedor, adecuada para tareas repetitivas de baja variabilidad.
- Base reproducible para investigación en imitación robótica: sirve como referencia para comparar variantes de ACT, cambios en el dataset o configuraciones de entrenamiento sobre el mismo hardware SO-101.
- Prototipado rápido de células robóticas de bajo coste: al requerir solo un SO-101 y dos cámaras USB, permite validar un flujo de automatización antes de invertir en hardware industrial.
- Generación de datos y políticas para manipulación de servomotores y componentes electrónicos: el dominio de la tarea (servo motor) es común en talleres de robótica y ensamblaje de prototipos.
- Docencia y formación en aprendizaje por imitación: el repositorio incluye comandos de rollout y entrenamiento que permiten reproducir el ciclo completo en un laboratorio.
- Punto de partida para fine-tuning en tareas adyacentes: reentrenando con un dataset propio sobre la misma arquitectura y robot, se puede adaptar a otras piezas o contenedores.
- Evaluación de robustez visomotora: útil para estudiar cómo afectan cambios de iluminación, posición de objetos o distracciones a una política ACT entrenada con 80 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros, los pesos ocupan del orden de 0,2 GB en FP32 y menos de 0,1 GB en FP16. La mayor parte del consumo proviene de las dos cámaras a 480x640 y del preprocesado de imagen.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o RTX 4090 funcionan sobradamente. También es viable en CPU para inferencia, aunque con mayor latencia.
- Cabe en cualquier GPU de consumo actual e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: `lerobot-rollout` (comando oficial de LeRobot) con `--strategy.type=base`; el entrenamiento se realiza con `lerobot-train`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; el control opera a 30 FPS, lo que fija un presupuesto de 33 ms por paso de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JayRobotics/ACT_demo_04 | 51,7 M | Estado 6D + 2 camaras 480x640 | Pick-and-place de servo en SO-101 | apache-2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | Configurable | Manipulacion bimanual (ALOHA) | codigo de referencia | Paper y repositorio |
| Diffusion Policy | no disponible | Configurable | Politicas de imitacion visomotora | codigo abierto | Repositorios publicos |
| Otras politicas LeRobot (p. ej. SmolVLA) | variable | Variable | Manipulacion generalista | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de parámetros, contexto y rendimiento de los modelos competidores no se detallan en la model card.

## Limitaciones y advertencias

- Especialización extrema: la política solo ejecuta la tarea para la que fue entrenada ("coger el servomotor y colocarlo en el contenedor transparente"); no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 80 episodios y 53.254 fotogramas implican poca cobertura de posiciones, iluminación y distracciones; se espera degradación ante cambios en el entorno.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento real es desconocido.
- Dependencia de hardware concreto: requiere un robot `so_follower` (SO-101) y dos cámaras con los nombres e índices exactos de las observaciones de entrenamiento (`front` y `wrist`).
- Riesgo de sobreajuste a la configuración de cámaras: cambios de resolución, montaje o calibración pueden invalidar la política.
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe confundirse con un modelo generativo de texto.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo en producción.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un modelo robótico, el fallo se manifiesta como acciones físicas erróneas, con riesgo de daño al robot o al entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JayRobotics/ACT_demo_04
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Dataset de entrenamiento: https://huggingface.co/datasets/data/SO101_servo_80ep
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=data/SO101_servo_80ep
