# alexhegit/microduck-tug-rocm

## Resumen

tug-rocm es una política de control para el robot caminante Microduck, desarrollada por el usuario alexhegit y publicada en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un controlador neuronal entrenado con PPO (Proximal Policy Optimization) en MuJoCo que convierte 61 observaciones del estado del robot en 14 consignas de posición articular, ejecutándose a 50 Hz. Su propósito concreto es competir en el evento `tug-of-war` de la Microduck Arena, una competición de robots caminantes de bajo coste promovida por Pollen Robotics.

La política se entrenó en una GPU AMD con ROCm usando el entorno `microduck_rl_unilab`, y el autor documenta una marcha derivada de `sprint_race_v2` con una transformación de la orden de tracción: el comando `-0.30` se remapea a `+0.15`. Según la model card, la política logra objetivos seguros frente a NaN y un resultado de 109,9 cm en la modalidad local, con 5 victorias de 5 combates en el evento de tirar de la cuerda.

El modelo es relevante como ejemplo de política de control de robots cuadrúpedos de pequeño tamaño entrenada en RL y exportada a ONNX para despliegue en tiempo real. Su tamaño de repositorio es de 0,0 GB (es decir, pesos muy pequeños, coherentes con una red de política compacta) y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de política neuronal (entrenada con PPO) para control de robot caminante; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones) |
| Tipos de cuantización | no disponible (exportado a ONNX) |
| Idiomas soportados | no aplica (control robótico, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política sigue el paradigma de aprendizaje por refuerzo para control locomotor: un agente PPO entrenado en el simulador físico MuJoCo mediante el entorno `microduck_rl_unilab`. La observación de entrada consta de 61 valores (estado del robot y consignas de tarea) y la salida son 14 objetivos de posición articular, ejecutados a 50 Hz. La model card no detalla el número de capas, el tamaño de las capas ocultas ni el número total de parámetros de la red.

El entrenamiento se realizó en una GPU AMD con ROCm, y la política deriva de una marcha previa denominada `sprint_race_v2` adaptada a la tarea de tracción. El autor menciona dos detalles técnicos: el remapeo de la orden de tracción de `-0.30` a `+0.15` y el uso de objetivos seguros frente a NaN (NaN-safe targets), lo que sugiere un cuidado explícito por la estabilidad numérica durante la inferencia. No se documentan el número de pasos de entrenamiento, la composición del dataset ni técnicas de ajuste fino adicionales.

## Capacidades

- Control locomotor de un robot caminante Microduck en la modalidad de tirar de la cuerda (`tug-of-war`).
- Conversión de 61 observaciones en 14 consignas de posición articular a 50 Hz.
- Ejecución de una marcha derivada de `sprint_race_v2` con remapeo de la orden de tracción.
- Generación de objetivos articulares estables frente a valores NaN.
- Exportación a ONNX para inferencia en entornos de producción o simulación.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Competición en la Microduck Arena: la política se emplea directamente en el evento `tug-of-war`, donde el autor reporta 5 victorias de 5 combates, lo que la hace adecuada como controlador de referencia para participar en la liga.
- Investigación en RL para robótica de bajo coste: sirve como punto de partida reproducible (entorno `microduck_rl_unilab`, PPO, MuJoCo) para estudiar el ajuste de marchas locomotoras en robots caminantes pequeños.
- Despliegue en tiempo real sobre hardware embebido: al estar exportada a ONNX y operar a 50 Hz con una red pequeña, puede ejecutarse en placas de cómputo reducido junto al robot.
- Pruebas de robustez numérica: el uso de objetivos seguros frente a NaN la convierte en un caso de estudio para validar estabilidad de políticas en inferencia.
- Simulación de tareas de tracción: útil para evaluar estrategias de fuerza y equilibrio en escenarios de arrastre o empuje dentro de MuJoCo.
- Base para transferencia a otras tareas: el remapeo de comandos (`-0.30` a `+0.15`) demuestra cómo adaptar una marcha existente a una nueva consigna sin reentrenar desde cero, patrón reutilizable en otras políticas del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta resultados cualitativos y una métrica de competición: 109,9 cm en la modalidad local y 5 victorias de 5 combates en el evento `tug-of-war`, junto con la afirmación de objetivos seguros frente a NaN.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere una red de política muy pequeña y un consumo de memoria mínimo.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU AMD con ROCm, pero no se especifica el modelo concreto.
- Compatibilidad con GPU de consumo: probablemente sí, dado el reducido tamaño de la política, aunque no se confirma en la información disponible.
- Opciones de despliegue: inferencia mediante ONNX Runtime; no se documentan otras integraciones (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso), pero no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas de control para el robot Microduck ni modelos comparables de la misma categoría con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es una política específica para el robot Microduck y la tarea `tug-of-war`; no es un modelo de propósito general ni transferible sin adaptación.
- El rendimiento reportado (5/5 victorias, 109,9 cm) procede del propio autor y no está verificado de forma independiente.
- No se documentan sesgos, pero al ser una política entrenada en simulación, puede sufrir la brecha simulación-realidad (sim-to-real gap) al desplegarse en hardware físico.
- No se especifican los parámetros de la red, los datos de entrenamiento ni las condiciones exactas de evaluación, lo que limita la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del controlador en entornos no previstos.
- El remapeo de la orden de tracción (`-0.30` a `+0.15`) es una decisión de diseño del autor que puede no ser válida para otras configuraciones del robot o del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-tug-rocm
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
