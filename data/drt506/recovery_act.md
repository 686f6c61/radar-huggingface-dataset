# DRT506/recovery_act

## Resumen

`DRT506/recovery_act` es una política de robótica entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el entorno simulado `lerobot/so101-tabletop-mujoco` de MuJoCo. El modelo controla un brazo robótico SO-101 para recoger un cubo rojo y depositarlo en una caja verde rodeado de tres cubos distractores, generando comandos de posición articular a partir de observaciones visuales y propioceptivas.

Lo publica el usuario DRT506 (cuenta independiente, sin descargas ni likes en el momento de redactar esta ficha) dentro de la librería LeRobot de Hugging Face. El entrenamiento incluye una fase específica de recuperación ante fallos con 50 demostraciones adicionales y un dataset posterior (`recoveryD_250`), lo que lo hace interesante como ejemplo de ajuste fino de políticas imitativas para robustez ante desviaciones del experto. El modelo tiene 51,6 millones de parámetros en formato safetensors y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.643.014 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de chunking con tamaño de chunk 75) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT original: un transformer que consume observaciones (estado articular del brazo y dos cámaras RGB de 480x640) y produce un *chunk* de 75 acciones futuras que se ejecutan con *temporal ensembling* (coeficiente 0,01), técnica que promedia predicciones solapadas para suavizar la trayectoria. La entrada `observation.state` consta de 5 ángulos articulares en grados más la apertura del gripper en rango 0-100; la salida `action` son consignas absolutas de posición articular en las mismas unidades.

El entrenamiento total fue de 140.000 pasos con batch size 8 y chunk size 75, en tres fases acumulativas: 100.000 pasos sobre 200 demostraciones estándar, 20.000 pasos de ajuste fino sobre 50 demostraciones de recuperación, y 20.000 pasos adicionales sobre el dataset publicado `DRT506/recoveryD_250`. Los episodios de las dos primeras fases están incluidos dentro de `recoveryD_250`, aunque los datasets originales no se publicaron por separado.

## Capacidades

- Control de manipulación robótica pick-and-place en simulación MuJoCo con brazo SO-101.
- Política imitativa que predice secuencias de acciones conjuntas (chunking de 75 pasos).
- Procesamiento de observaciones multimodales: imagen de cámara frontal, imagen de cámara en muñeca y estado propioceptivo.
- Tolerancia a perturbaciones mediante entrenamiento con demostraciones de recuperación.
- No dispone de generación de lenguaje, razonamiento simbólico, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas imitativas en simulación: permite reproducir el pipeline de entrenamiento ACT con LeRobot sobre el entorno `so101-tabletop-mujoco` y comparar resultados con Diffusion Policy.
- Estudio de robustez ante fallos: las demostraciones de recuperación permiten analizar cómo mejora la tasa de éxito cuando el brazo se desvía de la trayectoria nominal.
- Generación de datos sintéticos de manipulación: la política puede usarse como experto para etiquetar trayectorias o generar rollouts en nuevos episodios de simulación.
- Benchmark interno de manipulación tabletop: sirve como línea base (81,6 % global, 78,1 % en semillas no vistas) para comparar políticas alternativas en el mismo entorno.
- Prototipado en robótica educativa: el tamaño reducido (51,6 M de parámetros, 0,2 GB) permite ejecutar la inferencia en estaciones con GPU modestas en rutinas docentes.
- Investigación en temporal ensembling: permite evaluar el efecto del coeficiente (0,01 en este modelo) sobre la suavidad y precisión de las trayectorias de pick-and-place.

## Benchmarks y rendimiento

Evaluación con *temporal ensembling* (coeff = 0,01). El éxito se define como que el cubo rojo acabe dentro de la caja verde.

| Conjunto de semillas | Resultado |
|---|---|
| Entrenadas (20 semillas) | 20/20 (100 %) |
| Expert Fail (fallos del experto) | no probado |
| No vistas (105 semillas) | 82/105 (78,1 %) |
| Global (125 semillas) | 102/125 (81,6 %) |

Comparación en las 74 semillas no vistas evaluadas por ambas políticas:

| Política | Éxito en semillas no vistas (74) |
|---|---|
| ACT (este modelo) | 57/74 (77,0 %) |
| Diffusion Policy | 61/74 (82,4 %) |

El autor indica que la diferencia no es lo suficientemente grande para ordenar ambas políticas con confianza. Los logs por semilla están en el repositorio de código.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; con 51,6 millones de parámetros en safetensors, la inferencia debería caber en cualquier GPU con al menos 2 GB de VRAM.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer reciente (RTX 3060 o superior) debería ser suficiente.
- Caben en GPU consumer: sí, por tamaño de modelo (51,6 M de parámetros).
- Opciones de despliegue: LeRobot (librería de referencia), MuJoCo para el entorno simulado; no se documentan vLLM, llama.cpp, Ollama ni TGI para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Resultado en semillas no vistas (74) | Disponibilidad |
|---|---|---|---|---|
| DRT506/recovery_act (ACT) | 51,6 M | Apache 2.0 | 57/74 (77,0 %) | Hugging Face + repo GitHub |
| Diffusion Policy (comparativa del autor) | no disponible | no disponible | 61/74 (82,4 %) | no disponible |
| Otros modelos ACT para SO-101 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo entrenado y evaluado en simulación MuJoCo (`lerobot/so101-tabletop-mujoco`); no se documenta validación en hardware real.
- La tasa de éxito desciende en semillas no vistas (78,1 % frente a 100 % en semillas de entrenamiento), lo que indica sobreajuste parcial a las distribuciones vistas.
- El conjunto "Expert Fail" (fallos del experto durante la recolección) no fue probado.
- No se documentan sesgos ni riesgos de alucinación por tratarse de una política robótica, no de un modelo de lenguaje.
- Sin capacidades lingüísticas ni de razonamiento simbólico; no apto para tareas fuera de la manipulación tabletop de cubos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo solo ha sido validado en simulación; el despliegue en un brazo físico requeriría validación adicional.
- Repositorio con 0 descargas y 0 likes: sin evidencia de terceros que hayan verificado los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRT506/recovery_act
- Dataset de entrenamiento: https://huggingface.co/datasets/DRT506/recoveryD_250
- Repositorio de código y evaluación: https://github.com/Maverick280306/Physical_AI_SO101_Manipulation
- Logs por semilla: https://github.com/Maverick280306/Physical_AI_SO101_Manipulation/tree/main/results
- Entorno de simulación: `lerobot/so101-tabletop-mujoco` (referenciado en la model card)
