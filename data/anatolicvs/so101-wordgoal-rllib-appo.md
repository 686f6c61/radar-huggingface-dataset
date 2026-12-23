# anatolicvs/so101-wordgoal-rllib-appo

## Resumen

`so101-wordgoal-rllib-appo` es una política de control por refuerzo (reinforcement learning) para el brazo robótico SO-101 en la tarea de simulación `SO101PickCube` de MuJoCo Playground. El modelo recoge un cubo y lo coloca en el objetivo indicado por una palabra (`left` o `right`), recibiendo como entrada un vector de observación de 26 valores float32 que incluye posiciones y velocidades articulares, la posición relativa pinza-cubo, cubo-objetivo, la última acción y un one-hot de dos dimensiones para el objetivo verbal.

Lo desarrolla el usuario `anatolicvs` como material de una lección sobre RLlib, y se entrenó con Ray RLlib 2.61.0 usando el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre CPU con MuJoCo. La red es un MLP de tres capas [512, 256, 128] con activación ELU que devuelve la media de la política gaussiana (sin muestreo). Se distribuye en formato ONNX (opset 17) y safetensors, con la normalización MeanStdFilter integrada dentro del grafo ONNX.

Es relevante como ejemplo reproducible de extremo a extremo: entrenamiento con RLlib, exportación a ONNX con verificación numérica frente a PyTorch (error máximo absoluto de 6,68e-06 en 4096 observaciones aleatorias) y latencia de inferencia de 0,043 ms en batch 1 con un solo hilo. Es un resultado exclusivamente de simulación: no se ha probado en un brazo SO-101 real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP [512, 256, 128] con activación ELU; salida = media de política gaussiana (sin muestreo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de RL; observación de 26 float32 por paso) |
| Tipos de cuantizacion | no disponible (exportación en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el objetivo verbal se codifica como one-hot de 2 clases: left, right) |
| Licencia | Apache-2.0 (pesos y código); simulador y modelo del robot también Apache-2.0 |
| Formato de pesos | ONNX (opset 17) y safetensors |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa de tres capas ocultas con tamaños 512, 256 y 128 y activación ELU. La entrada es un vector de 26 valores float32: 6 posiciones articulares, 6 velocidades articulares, 3 valores de posición relativa pinza-cubo, 3 de cubo-objetivo, 6 de la última acción y 2 del one-hot del objetivo (`left` o `right`). La salida son 6 offsets de posición articular recortados a ±15,0, siguiendo la definición de la tarea de Playground. La normalización MeanStdFilter de RLlib (estado tras 1.225.004 observaciones) está embebida en el grafo ONNX como `clip((obs - mean) / (std + 1e-8), -10.0, 10.0)`.

El entrenamiento se realizó con Ray RLlib 2.61.0 (nueva API stack) y el algoritmo APPO, con 59 runners de entorno y 2 learners (1 GPU cada uno). La semilla 1 acumuló 83 millones de pasos de entorno en 82 minutos sobre MuJoCo en CPU (a través del paso torch de Playground), con el modelo de robot `robotstudio_so101` de Menagerie. Los pesos publicados corresponden al checkpoint conservado tras la iteración 660, seleccionado por la mayor tasa de éxito de entrenamiento (95 % en los últimos 200 episodios). Se entrenaron dos semillas (0 y 1); esta política es de la semilla 1.

## Capacidades

- Control robótico de pick-and-place en simulación para el brazo SO-101 en la tarea `SO101PickCube`.
- Condicionamiento por objetivo verbal codificado como one-hot de dos clases (`left` / `right`).
- Política determinista en inferencia: devuelve la media de la distribución gaussiana sin muestreo.
- Exportación a ONNX con normalización integrada, lista para ONNX Runtime en CPU.
- Inferencia de baja latencia: 0,043 ms de mediana y 0,053 ms de p99 en batch 1 con un hilo (AMD EPYC 7402).
- Verificación de equivalencia numérica frente a PyTorch: error máximo absoluto de 6,68e-06 en 4096 observaciones aleatorias y 5,72e-06 en 600 observaciones de 2 episodios reales de SO-101.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Investigación en aprendizaje por refuerzo: reproducir el flujo completo RLlib APPO → exportación ONNX → verificación numérica, usando el repositorio de la lección `intelligentmachinevision` (carpeta `reinforcement_learning/rllib/`).
- Benchmark de algoritmos RL: comparar APPO frente al experto PPO de rsl_rl de MuJoCo Playground en la misma tarea y protocolo de evaluación.
- Evaluación de pipelines de simulación: servir como política de referencia en `SO101PickCube` para validar cambios en el simulador, en las recompensas o en el espacio de observación.
- Integración en entornos de inferencia ligeros: al ser un ONNX de latencia sub-milisegundo en CPU, encaja en bucles de control de tiempo real simulado sin necesidad de GPU.
- Estudio de condicionamiento por lenguaje de bajo nivel: el one-hot de objetivo permite analizar cómo una política RL responde a instrucciones discretas (`left`/`right`) sin usar un LLM.
- Punto de partida para transferencia sim-a-real: la política y el pipeline de exportación sirven como base para experimentos de sim-a-real con un SO-101 físico, aunque el modelo no ha sido probado en hardware real.
- Docencia y formación: ejemplo didáctico de entrenamiento distribuido con RLlib (59 runners, 2 learners) y de buenas prácticas de exportación con verificación numérica.

## Benchmarks y rendimiento

Protocolo de la lección: semilla de evaluación 10000, 20 episodios por objetivo, 300 pasos de control (6 s), éxito si el centro del cubo termina a menos de 5 cm del objetivo nombrado.

| Política | Éxito | Wilson 95 % | left | right |
|---|---|---|---|---|
| RLlib APPO, ONNX Runtime (este modelo) | 40/40 | [0,91, 1,00] | 20/20 | 20/20 |
| RLlib APPO, checkpoint PyTorch | 40/40 | [0,91, 1,00] | 20/20 | 20/20 |
| rsl_rl PPO experto de Playground | 39/40 | [0,87, 1,00] | 20/20 | 19/20 |

Episodios nuevos tras la selección del checkpoint (semilla de evaluación 20000, 50 episodios por objetivo, mismas reglas):

| Política | Éxito | Wilson 95 % | left | right |
|---|---|---|---|---|
| RLlib APPO, ONNX Runtime (este modelo) | 98/100 | [0,93, 0,99] | 50/50 | 48/50 |
| rsl_rl PPO experto de Playground | 100/100 | [0,96, 1,00] | 50/50 | 50/50 |

Comprobación de exportación:

| Comprobación | Valor |
|---|---|
| Error máximo absoluto ONNX Runtime vs PyTorch, 4096 observaciones aleatorias | 6,68e-06 |
| Error máximo absoluto ONNX Runtime vs PyTorch, 600 observaciones de 2 episodios SO-101 | 5,72e-06 |
| Latencia batch 1, ONNX Runtime 1.32.0, 1 hilo AMD EPYC 7402 (mediana, p99) | 0,043 ms, 0,053 ms |
| Latencia batch 1, PyTorch 2.15.0, mismo hilo (mediana, p99) | 0,137 ms, 0,152 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el modelo es un MLP pequeño (capas 512/256/128) y la evaluación se hizo en CPU, por lo que cabe en cualquier GPU consumer y en CPU sin problemas.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 4090) es sobrada. El entrenamiento usó 2 learners con 1 GPU cada uno, pero la inferencia es viable en CPU.
- Cabe en consumer GPU: sí, con amplio margen; también en CPU (latencia de 0,043 ms en batch 1 con un solo hilo).
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), PyTorch (checkpoint original), y cualquier runtime compatible con ONNX (opset 17). No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: latencia mediana de 0,043 ms y p99 de 0,053 ms en batch 1 con 1 hilo de AMD EPYC 7402 en ONNX Runtime 1.32.0; 0,137 ms de mediana y 0,152 ms de p99 en PyTorch 2.15.0 con el mismo hilo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito (protocolo 10000) | Éxito (protocolo 20000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RLlib APPO (este modelo) | no disponible | no aplica | 40/40 | 98/100 | Apache-2.0 | ONNX y safetensors en Hugging Face |
| rsl_rl PPO experto de Playground | no disponible | no aplica | 39/40 | 100/100 | no disponible en esta ficha | No está en este repositorio; lo entrena MuJoCo Playground |
| APPO semilla 0 (iteración 1260) | no disponible | no aplica | 35/40 | 96/100 | Apache-2.0 | Mencionado en la model card; no se indica si está publicado |

## Limitaciones y advertencias

- Solo dos semillas de entrenamiento (0 y 1); esta política es de la semilla 1. La semilla 0 (APPO, iteración 1260) obtuvo 35/40 en la primera tabla y 96/100 en los episodios nuevos.
- La política publicada es la mejor de varios candidatos evaluados sobre los episodios de la primera tabla (checkpoint final y seleccionado de APPO y PPO en cada semilla), por lo que esa primera tabla es optimista para este modelo. La tabla de episodios nuevos no tiene ese sesgo de selección.
- El intervalo de confianza de éxito cubre los episodios de evaluación, no las semillas de entrenamiento.
- La observación requiere la posición del cubo desde el simulador; un brazo real necesitaría un detector de cubo para obtenerla.
- No se ha probado en un brazo SO-101 real: es un resultado exclusivamente de simulación.
- El condicionamiento verbal se limita a dos objetivos discretos (`left`, `right`) codificados como one-hot; no hay comprensión de lenguaje abierto.
- No es un modelo de lenguaje: no aplican riesgos de alucinación textual, sesgos lingüísticos ni restricciones de uso comercial más allá de la licencia Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter de material didáctico reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-wordgoal-rllib-appo
- Repositorio de la lección: `intelligentmachinevision`, carpeta `reinforcement_learning/rllib/` (no se proporciona URL directa)
- MuJoCo Playground (tarea `SO101PickCube`): no se proporciona URL directa
- Menagerie `robotstudio_so101`: no se proporciona URL directa
- Ray RLlib 2.61.0: no se proporciona URL directa
- ONNX Runtime 1.32.0: no se proporciona URL directa
