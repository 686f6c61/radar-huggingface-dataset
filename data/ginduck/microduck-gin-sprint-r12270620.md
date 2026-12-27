# GinDuck/microduck-gin-sprint-r12270620

## Resumen

QuackPack Sprint r27 es una política de control para el robot bípedo de código abierto microduck, desarrollada por el usuario GinDuck dentro del ecosistema de robótica de Pollen Robotics. El modelo resuelve el problema de generar una marcha estable y perpetua para el robot, recibiendo observaciones de 61 dimensiones y emitiendo 14 acciones a una frecuencia de 50 Hz. Se trata de una política entrenada mediante aprendizaje por refuerzo (reinforcement learning) y exportada en formato ONNX para su despliegue directo en el robot.

Su relevancia radica en que se distribuye como un "policy slot" cargable mediante el daemon robotctl, con el normalizador de observaciones ya integrado en el archivo `policy.onnx`, lo que simplifica el despliegue. El modelo es de simulación únicamente y recombina ejecuciones públicas de otros autores (dafrost22, jrubiosainz) semilla a semilla. No se dispone de información sobre número de parámetros, arquitectura de red ni contexto, ya que no es un modelo de lenguaje sino una política de control motor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por reinforcement learning, exportada a ONNX (detalles de red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se entrenó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y fue exportada desde un checkout con cambios sin confirmar. No se especifica la arquitectura interna de la red neuronal, el número de capas ni de parámetros. La interfaz es fija: 61 observaciones de entrada, 14 acciones de salida y 50 Hz de frecuencia de control.

El método de entrenamiento es aprendizaje por refuerzo, aunque no se detallan el algoritmo concreto, el número de pasos, la composición del dataset ni si hubo fases de recompensa adicionales. El autor indica que el modelo recombina ejecuciones públicas de dafrost22 y jrubiosainz semilla a semilla, siendo una política perpetua que ejecuta una marcha hasta recibir orden contraria.

## Capacidades

- Control motor de marcha perpetua para el robot microduck (61-D observación, 14 acciones, 50 Hz).
- Carga directa en un slot de política mediante el comando `robotctl policy load`.
- Normalizador de observaciones integrado en `policy.onnx`: acepta observaciones en bruto.
- Compatible con el esquema 2 del manifiesto de políticas de microduck.
- Ejecución únicamente en simulación según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües por su naturaleza de política de control.

## Casos de uso

- Investigación en locomoción bípeda: carga la política en el simulador de microduck para estudiar marchas perpetuas con 61 observaciones y 14 acciones a 50 Hz.
- Comparación de políticas: al ser un manifiesto conforme al esquema 2, permite intercambiar políticas en un slot y evaluar diferencias de marcha en competiciones Arena.
- Replicación de experimentos de RL: sirve como referencia reproducible de los entrenamientos de dafrost22 y jrubiosainz al recombinar sus ejecuciones semilla a semilla.
- Docencia y demostraciones: el comando `robotctl policy load <slot> GinDuck/microduck-gin-sprint-r12270620` facilita demostrar el despliegue de redes RL en actuadores.
- Seguimiento de competiciones QuackPack: el modelo se alinea con las carreras y copas Arena publicadas en la aplicación QuackPack, útil para analizar el rendimiento de la gait frente a rivales.
- Base para entrenamientos derivados: como política perpetua exportada a ONNX, puede reutilizarse como punto de partida o evaluador en experimentos posteriores de RL sobre microduck_rl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de datos de VRAM; el artefacto es ONNX y el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo pequeño apto para CPU.
- No se indican GPU recomendadas ni si cabe en GPU de consumo; por la naturaleza del despliegue en un robot microduck, la inferencia debe ejecutarse en hardware embebido.
- Opciones de despliegue: daemon `robotctl` del repositorio microduck, con carga de política en un slot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; la interfaz marca 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sprint-r12270620 | Política RL (ONNX) | 61-D / 14 | 50 Hz | no disponible | Hugging Face |
| Ejecuciones públicas de dafrost22 | Políticas RL reutilizadas | no disponible | no disponible | no disponible | no disponible |
| Ejecuciones públicas de jrubiosainz | Políticas RL reutilizadas | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables con especificaciones verificables en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only"; no hay garantía de validez del comportamiento en el robot físico.
- Exportada desde un checkout con cambios sin confirmar en el commit `debcfcae0`, lo que reduce la trazabilidad del entrenamiento.
- Licencia no disponible: no puede determinarse si se permite el uso comercial ni la redistribución.
- Arquitectura, parámetros y datos de entrenamiento no publicados; no se puede evaluar la eficiencia ni el uso de recursos a priori.
- Es una política perpetua: sin orden de parada externa no cesará la marcha.
- Los resultados de la marcha dependen de la combinación de ejecuciones previas de otros autores y no se publican métricas de estabilidad.
- No es un modelo de lenguaje ni de propósito general: no aplica la evaluación habitual de alucinaciones, sesgos o cobertura de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sprint-r12270620
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`; sin URL de búsqueda aportada)
