# jonathanyang0127/act_so101_Random_N50

## Resumen

ACT (Action Chunking Transformer) entrenado sobre el conjunto de datos Pac-man11/Random_N50 para el robot SO-101 en la tarea Moving_Pills. Este repositorio contiene el checkpoint final (paso 40.000) de una política de imitación robótica, junto con checkpoints intermedios en el subdirectorio `checkpoints/<step>/`. El modelo forma parte de un experimento de comparación de curación de datos (DemINF_N50 frente a VLM_N50 frente a Random_N50), con 25 episodios por variante como subconjuntos de N50.

Se trata de un modelo de robótica, no de un modelo de lenguaje: no genera texto ni razona sobre lenguaje natural, sino que predice secuencias de acciones (action chunks) para controlar un brazo robótico de bajo coste. Cuenta con 51.668.614 parámetros en formato safetensors y un tamaño de repositorio de 1,7 GB, lo que incluye los checkpoints intermedios.

La relevancia es acotada: es un artefacto de investigación reproducible, entrenado con lerobot 0.7.0, semilla 1000 y precisión mixta bf16, útil para quienes trabajan en políticas de imitación para robots SO-101 o quieran replicar el experimento de curación de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16 por el entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 |
| Tarea | Moving_Pills sobre robot SO-101 |
| Dataset de entrenamiento | Pac-man11/Random_N50 (25 episodios) |
| Pasos de entrenamiento | 40.000 (checkpoint final) |
| Batch size | 8 |
| Semilla | 1000 |
| Precisión de entrenamiento | bf16 mixed precision |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visomotora que predice fragmentos de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. El modelo toma observaciones visuales y el estado del robot como entrada y emite una secuencia de comandos articulares para el SO-101. No se dispone de detalles adicionales sobre el número de capas, dimensión de los embeddings o configuración exacta del transformer en la información proporcionada.

El entrenamiento se realizó con lerobot 0.7.0 durante 40.000 pasos con batch de 8, semilla 1000 y precisión mixta bf16, sobre 25 episodios del subconjunto Random_N50 del dataset Pac-man11/Random_N50. El experimento forma parte de una comparación de curación de datos entre tres variantes (DemINF_N50, VLM_N50 y Random_N50). No se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en este contexto de imitación).

## Capacidades

- Predicción de secuencias de acciones (action chunks) para control del robot SO-101 en la tarea Moving_Pills.
- Política de imitación visomotora entrenada sobre demostraciones.
- Carga directa mediante lerobot con `--policy.path=jonathanyang0127/act_so101_Random_N50` o seleccionando un checkpoint intermedio con `subfolder=checkpoints/<step>`.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades multimodales más allá de la observación visual propia de la política.

## Casos de uso

- Replicación de experimentos de curación de datos: sirve como referencia para comparar el rendimiento de políticas ACT entrenadas con subconjuntos DemINF_N50, VLM_N50 y Random_N50 sobre el mismo robot y tarea.
- Investigación en imitación visomotora: permite estudiar cómo afecta el número de episodios (25 en este caso) a la calidad de la política en tareas de manipulación de precisión como Moving_Pills.
- Punto de partida para fine-tuning: el checkpoint final y los intermedios permiten continuar el entrenamiento con datos adicionales o adaptar la política a variantes de la tarea.
- Evaluación de infraestructura lerobot: útil para validar pipelines de carga, inferencia y evaluación con la versión 0.7.0 de la librería.
- Docencia y divulgación: ejemplo reproducible de entrenamiento ACT de extremo a extremo con configuración documentada (semilla, batch, pasos, precisión).
- Análisis de checkpoints intermedios: los checkpoints en `checkpoints/<step>/` permiten estudiar la evolución del aprendizaje y detectar sobreajuste o estancamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en bf16 el peso ronda los 100 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM sería suficiente, aunque no se especifica.
- Cabe en GPU consumer: sí, por el reducido número de parámetros, aunque no se detallan modelos concretos.
- Opciones de despliegue: lerobot 0.7.0 (carga mediante `--policy.path` o `subfolder`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_Random_N50 | 51.668.614 | no disponible | Moving_Pills (SO-101) | no disponible | Hugging Face |
| DemINF_N50 (variante del experimento) | no disponible | no disponible | Moving_Pills (SO-101) | no disponible | no disponible en la informacion |
| VLM_N50 (variante del experimento) | no disponible | no disponible | Moving_Pills (SO-101) | no disponible | no disponible en la informacion |

Las variantes DemINF_N50 y VLM_N50 se mencionan en la model card como parte de la comparación de curación de datos, pero no se aportan sus especificaciones ni enlaces.

## Limitaciones y advertencias

- Modelo específico para la tarea Moving_Pills sobre el robot SO-101; no es generalizable a otras tareas, robots o dominios sin reentrenamiento.
- Entrenado con solo 25 episodios, lo que limita la diversidad de demostraciones y aumenta el riesgo de sobreajuste.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política de control, los fallos se manifiestan como acciones incorrectas, no como texto inventado.
- No dispone de soporte lingüístico ni multimodal general.
- El repositorio incluye checkpoints intermedios (1,7 GB en total); conviene seleccionar el checkpoint adecuado con `subfolder` para evitar cargar pesos no deseados.
- Entrenado con lerobot 0.7.0; versiones distintas de la librería podrían requerir ajustes de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathanyang0127/act_so101_Random_N50
- Dataset: https://huggingface.co/datasets/Pac-man11/Random_N50
- Librería lerobot: no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
