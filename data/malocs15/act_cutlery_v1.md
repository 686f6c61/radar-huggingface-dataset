# malocs15/act_cutlery_v1

## Resumen

ACT v1 - Cutlery Arrangement es una política de control robótico basada en la arquitectura ACT (Action Chunking with Transformers), entrenada con la librería LeRobot 0.4.4 por el usuario malocs15 en el marco del proyecto de curso NYCU Physical AI (grupo 9). El modelo resuelve una tarea concreta de manipulación: la disposición de cubiertos en el entorno simulado HCIS-CutleryArrangement-SingleArm-v0, generado con Isaac Sim. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un policy de imitación que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras.

El modelo tiene 51.673.736 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 2,1 GB. Se entrenó sobre el dataset nirzu97/cutlery-arrange-dataset-final, compuesto por 74 episodios válidos (de 87 originales, tras eliminar 13 demostraciones fallidas), lo que supone 106.930 fotogramas a 60 fps. La relevancia de esta ficha es acotada: se trata de un artefacto de investigación educativa y no de un modelo listo para producción, con cero descargas y cero likes en el momento de la consulta.

La ficha se elabora íntegramente a partir de los metadatos del Hub y de la model card proporcionada. Cualquier dato no presente en esas fuentes se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.4.4 |
| Pipeline | robotics |
| Tamano del repositorio | 2,1 GB |
| Dataset de entrenamiento | nirzu97/cutlery-arrange-dataset-final @ 1b549f0890471408f8ae7c507f809eb15f60bb3a |
| Entorno | HCIS-CutleryArrangement-SingleArm-v0 (Isaac Sim) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de imitación que combina un codificador visual con un transformer que predice bloques de acciones (chunks) en lugar de acciones individuales. En esta implementación, el chunk_size y el n_action_steps son ambos de 100, de modo que el modelo genera secuencias de 100 acciones por inferencia. El entrenamiento se realizó con LeRobot 0.4.4 sobre una única GPU NVIDIA L40, con batch de 16, learning rate de 1e-5 y 100.000 pasos, lo que equivale aproximadamente a 15 épocas sobre el dataset. La pérdida final de entrenamiento fue de 0,024.

El dataset contiene 106.930 fotogramas a 60 fps procedentes de 74 episodios válidos, tras descartar 13 demostraciones fallidas de los 87 episodios originales. No se especifica en la información disponible la composición exacta de las observaciones (resolución de imagen, número de cámaras, dimensiones del estado propioceptivo) ni si se aplicaron aumentos de datos o técnicas de regularización. Tampoco se documenta el uso de RLHF, DPO ni ningún otro ajuste posterior al entrenamiento supervisado por imitación.

## Capacidades

- Control robótico de un brazo único para la tarea de disposición de cubiertos en el entorno HCIS-CutleryArrangement-SingleArm-v0.
- Predicción de bloques de 100 acciones consecutivas por paso de inferencia (action chunking).
- Ejecución autónoma de la política entrenada mediante el script rollout.py de LeRobot, cargando el checkpoint final como pretrained_model.
- Recuperación de checkpoints intermedios desde checkpoints/<step>/ para evaluar el progreso del entrenamiento.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta razonamiento multi-paso simbólico ni agentes basados en texto.
- No dispone de capacidades multilingües, de visión general, de audio ni de modo thinking.
- No se documentan capacidades de generalización fuera de la distribución del dataset de entrenamiento.

## Casos de uso

- Reproducción de experimentos académicos: el checkpoint permite replicar el resultado del proyecto NYCU Physical AI cargando el modelo en LeRobot 0.4.4 y ejecutando run_act_v1.sh, lo que facilita la verificación de la pérdida reportada de 0,024.
- Evaluación de políticas de imitación en simulación: sirve como línea base para comparar variantes de ACT, cambios de chunk_size o distintas tasas de aprendizaje sobre la misma tarea de disposición de cubiertos.
- Estudio del efecto del filtrado de datos: al haberse eliminado 13 de 87 episodios fallidos, el modelo permite analizar empíricamente el impacto de la limpieza del dataset en el rendimiento de la política.
- Docencia en robótica de manipulación: adecuado para prácticas guiadas donde el alumnado inspecciona los checkpoints intermedios y observa la evolución de la política a lo largo de los 100.000 pasos.
- Desarrollo de pipelines de entrenamiento con LeRobot: el repositorio documenta la configuración exacta (batch 16, lr 1e-5, L40), lo que permite reutilizarla como plantilla para entrenar políticas ACT en otras tareas.
- Pruebas de integración con Isaac Sim: el modelo está entrenado en el entorno HCIS-CutleryArrangement-SingleArm-v0, por lo que resulta útil para validar flujos de simulación a realidad o de simulación a simulación con la misma escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la pérdida final de entrenamiento (0,024) y los hiperparámetros del proceso, sin métricas de éxito en tarea, tasas de acierto ni comparaciones con otras políticas.

## Requisitos de hardware

- Entrenamiento: una GPU NVIDIA L40, según la model card; no se documentan requisitos de memoria ni tiempos totales de entrenamiento.
- Inferencia: no se especifica VRAM estimada. Con 51,7 millones de parámetros y pesos en safetensors, el modelo es de tamaño reducido y probablemente quepa en GPUs de consumo, pero este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible. El único hardware documentado es la L40 usada para entrenar.
- Despliegue: LeRobot 0.4.4 mediante scripts/rollout.py; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otras políticas ACT, a modelos como Diffusion Policy o VQ-BeT, ni a resultados comparativos sobre el mismo entorno o dataset.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea y el entorno HCIS-CutleryArrangement-SingleArm-v0; no se documenta capacidad de generalización a otras escenas, objetos o configuraciones de robot.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Artefacto educativo: cero descargas y cero likes, creado en el marco de un proyecto de curso, sin evidencia de validación externa ni de evaluación en bucle cerrado más allá del entrenamiento.
- Riesgo de sobreajuste: 100.000 pasos sobre 74 episodios (unas 15 épocas) con una pérdida de 0,024 puede indicar un ajuste muy estrecho al dataset, aunque no se aportan métricas de validación que lo confirmen.
- Datos de evaluación ausentes: no se reportan tasas de éxito, ni evaluaciones en el entorno simulado, ni análisis de fallos.
- Sesgos: no se documentan sesgos conocidos; al tratarse de una política robótica, los sesgos relevantes serían los derivados de las demostraciones humanas del dataset, no analizados en la model card.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas fuera de la distribución de estados observados durante el entrenamiento.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Sin soporte declarado: no hay garantías de mantenimiento, issues atendidos ni actualizaciones posteriores a la creación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malocs15/act_cutlery_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nirzu97/cutlery-arrange-dataset-final
- LeRobot (librería): https://github.com/huggingface/lerobot
- NVIDIA Isaac Sim: https://developer.nvidia.com/isaac/sim
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales del autor.
