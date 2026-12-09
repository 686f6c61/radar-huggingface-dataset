# GinDuck/microduck-sprint-2m-sprint-2-h

## Resumen

microduck-sprint-2m-sprint-2-h es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck, un robot de código abierto desarrollado por Pollen Robotics. El checkpoint lo publica el usuario GinDuck como parte de su segunda tanda de entrenamientos ("sprint run"), sobre una receta compartida por otro usuario de la comunidad (TheSauceman). El objetivo declarado es maximizar la velocidad bruta de desplazamiento: según la model card, la política completa cada carrera en aproximadamente 1,2 segundos.

El modelo no es un modelo de lenguaje ni un modelo generativo de propósito general, sino una política perpetua de locomoción que se ejecuta en bucle hasta que se le indique lo contrario. Recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y se distribuye como un grafo ONNX listo para cargar en una ranura de política del daemon del robot. El repositorio es de tamaño despreciable (0,0 GB), coherente con una red neuronal de control de pocos millones de parámetros.

La relevancia es acotada pero específica: sirve como referencia reproducible para quienes experimentan con locomoción de robots cuadrúpedos pequeños en simulación y despliegue real, y como entrada en los rankings de la Microduck Arena. La información pública disponible es muy escasa: no hay datos de parámetros, licencia, idiomas ni benchmarks más allá de la descripción cualitativa de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL para control robótico; red neuronal sin detallar) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye como ONNX; el normalizador de observaciones va incluido en el grafo) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la topología de la red. Lo que sí se documenta es el pipeline de entrenamiento: la tarea es `Mjlab-Sprint2m-MicroDuck`, definida en el repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. El entrenamiento parte de la base `mjlab-microduck 0.1.0 @ 1efd853be`, usa 4096 entornos paralelos, un máximo de 3000 iteraciones del agente, semilla 1 y logging a TensorBoard; el checkpoint publicado corresponde a la iteración 1000. El entrenamiento comenzó el 2 de noviembre de 2026.

El autor advierte explícitamente que el proceso no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. La interfaz de observación es de 61 dimensiones y la de acción de 14, con una frecuencia de control de 50 Hz. El normalizador de observaciones está integrado en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. No se especifican detalles sobre recompensas, composición del dataset (generado por simulación) ni técnicas de regularización.

## Capacidades

- Locomoción cuadrúpeda a velocidad máxima: política de marcha ("gait") orientada a completar el recorrido de sprint en torno a 1,2 segundos.
- Ejecución perpetua: la política corre de forma continua hasta que se le indique lo contrario.
- Interfaz estandarizada de observación (61 dimensiones) y acción (14 dimensiones) a 50 Hz, compatible con el daemon de microduck.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración en el robot.
- Carga directa en una ranura de política mediante `robotctl policy load <slot> <repo>`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Despliegue en el robot microduck real: cargar el checkpoint en una ranura de política con `robotctl` y ejecutar la marcha para pruebas de velocidad sobre el terreno.
- Evaluación comparativa en la Microduck Arena: usar la política como entrada en los rankings y reproducir las carreras en 3D con la aplicación QuackPack.
- Investigación en locomoción de RL: servir de referencia de una receta concreta (4096 entornos, 3000 iteraciones, semilla 1) para comparar variantes de recompensa y entrenamiento.
- Reproducción de experimentos: clonar `microduck-challenges` en el commit indicado y reentrenar para estudiar la variabilidad entre ejecuciones.
- Base para ajuste fino: partir de este checkpoint y continuar el entrenamiento hacia objetivos distintos (estabilidad, eficiencia energética, terrenos irregulares).
- Docencia y demostraciones: ejemplo compacto de política ONNX con manifiesto versionado para explicar el ciclo completo simulación a robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es cualitativo: la model card indica que la política completa cada carrera en aproximadamente 1,2 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de la tarea, se trata de una red pequeña que previsiblemente cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible. Para el entrenamiento se usan 4096 entornos paralelos, lo que requiere una GPU de gama alta (no se especifica el modelo).
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del artefacto, aunque no hay confirmación explícita.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la política opera a 50 Hz por requisito de la interfaz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni datos comparables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política entrenada en simulación, puede presentar un desajuste simulación-real (sim-to-real gap) no cuantificado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede comportarse de forma imprevisible fuera de las condiciones de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no procesa lenguaje. La interfaz está fijada a 61 observaciones y 14 acciones a 50 Hz.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Reproducibilidad: el autor advierte que el entrenamiento no es bit-reproducible; los pesos publicados no pueden regenerarse exactamente.
- Especificidad: la política está diseñada para una tarea concreta (sprint) y un robot concreto (microduck); no es transferible sin reentrenamiento.
- Madurez: repositorio con 28 descargas y 0 likes, sin benchmarks ni validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-h
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
