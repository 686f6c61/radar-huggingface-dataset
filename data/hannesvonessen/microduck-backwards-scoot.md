# HannesVonEssen/microduck-backwards-scoot

## Resumen

microduck-backwards-scoot es una política de control robótico entrenada con aprendizaje por refuerzo para el robot Microduck, un pequeño robot con forma de pato. La desarrolla el usuario HannesVonEssen y se publica en Hugging Face dentro de la librería `microduck`, con el pipeline `robotics`. Su función concreta es hacer que el robot, sentado, se desplace hacia atrás sobre su propio asiento para acoplarse a la base de carga MicroDock.

No es un modelo de lenguaje: es una política neuronal que recibe 61 observaciones y emite 14 acciones a 50 Hz, con el normalizador de observaciones ya integrado. Se entrenó en simulación con mjlab (entorno `Mjlab-ButtWalk-Flat-MicroDuck`, iteración 1400) y se distribuye en formato ONNX. Es relevante porque resuelve una tarea de manipulación/docking muy específica con un modelo ligerísimo, desplegable en el propio robot, y porque el autor incluye una demostración en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (entrenada con RL en mjlab); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observaciones de 61 valores a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`scoot_dock.onnx`), más `checkpoint.pt` de entrenamiento y `config.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones, tamaño). Lo que sí se indica es que se trata de una política de aprendizaje por refuerzo entrenada en simulación con mjlab, en el entorno `Mjlab-ButtWalk-Flat-MicroDuck`, en la iteración 1400 del entrenamiento, a partir de `checkpoint.pt`. El entorno de entrenamiento y el procedimiento están publicados en el repositorio `microduck-playground` (ruta `hardware/microdock-v2/training`).

La política opera a 50 Hz con 61 observaciones de entrada y 14 acciones de salida. El normalizador de observaciones está integrado en el modelo exportado, y el fichero `config.json` define el orden de las articulaciones y los offsets a los que se suman las acciones. La política es la misma que `scoot_dock.onnx` del repositorio `microduck-playground` (hardware/microdock-v2/policy). El autor indica que hay una demostración en simulación (MuJoCo) y un vídeo de validación en un Microduck real probado por Antoine Pirrone.

## Capacidades

- Control de locomoción sentada: desplazamiento hacia atrás sobre el asiento del robot.
- Acoplamiento autónomo a la base de carga MicroDock: el robot se sienta frente a la base y retrocede hasta que la punta USB-C magnética de su puerto contacta con el adaptador de la base.
- Control mediante ranura de twist `[vx, vy, wz]`: `vx = -0.05 m/s` retrocede a unos 4–5 cm/s, `vx` positivo avanza y `vx = 0` mantiene la posición.
- Control de rumbo: con `wz = 0` el robot gira lentamente, por lo que hay que mantener el rumbo con `wz`; el MicroDock usa 0,03 rad/s por grado de error de rumbo.
- Funcionamiento autónomo fuera de la base de carga.
- Integración con la política oficial `alpha_sitstand`: primero se sienta al robot y después se cambia a esta política.
- Complemento de `microduck-undock` para salir de la base de carga.
- No dispone de capacidades de generación de texto, visión, tool calling ni multilingüismo.

## Casos de uso

- Acoplamiento automático a la base de carga MicroDock: tras sentar al robot con `alpha_sitstand`, se activa esta política y el robot retrocede hasta que la punta USB-C magnética contacta con el adaptador, cerrando el ciclo de recarga sin intervención humana.
- Control de rumbo durante el retroceso: la política se usa junto con una señal `wz` calculada a partir del error de rumbo (0,03 rad/s por grado), lo que permite corregir la orientación mientras el robot se desplaza hacia atrás.
- Demostración de docking en robótica educativa: el modelo sirve como ejemplo reproducible de una política de RL entrenada en simulación y transferida a hardware real, con el vídeo de validación en un Microduck físico.
- Integración en el playground de Microduck: al ser la misma política que `scoot_dock.onnx`, se puede usar directamente en los flujos y scripts del repositorio `microduck-playground`.
- Automatización de rutinas de recarga en flotas de Microduck: la política se ejecuta a 50 Hz en el propio robot, con un modelo ONNX ligero, lo que permite desplegarla en el hardware embebido sin servidores externos.
- Secuencia completa de gestión de base de carga: combinando `alpha_sitstand`, esta política y `microduck-undock` se cubre el ciclo de sentarse, acoplarse y desacoplarse de la base.
- Pruebas de transferencia sim-to-real: el autor proporciona el entorno de entrenamiento y el checkpoint, lo que permite reproducir el entrenamiento y evaluar la transferencia con cambios en el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta una validación cualitativa mediante vídeo en simulación (MuJoCo) y en hardware real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un ONNX de política de control, por lo que se espera un consumo muy bajo.
- GPU recomendadas: no disponible; al ser una política de 61 entradas y 14 salidas a 50 Hz, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU; no se especifica un modelo concreto.
- Opciones de despliegue: ejecución del ONNX con el runtime de la librería `microduck`; no se indican vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput estimados: no disponibles; la frecuencia de control es de 50 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de otros autores para el mismo robot o tarea. Dentro del propio ecosistema Microduck, las alternativas relacionadas son `alpha_sitstand` (sentar y levantar al robot) y `microduck-undock` (salir de la base de carga), pero no se dispone de sus especificaciones para comparar.

## Limitaciones y advertencias

- Requiere partir de la postura sentada: hay que sentar al robot con `alpha_sitstand` antes de activar esta política.
- Con `wz = 0` el robot gira lentamente; es necesario controlar el rumbo con `wz` para mantener la trayectoria.
- La velocidad de retroceso está calibrada en torno a `vx = -0.05 m/s` (4–5 cm/s); no se documenta el comportamiento fuera de ese rango.
- La validación en hardware real se documenta mediante un vídeo de una prueba realizada por Antoine Pirrone; no hay métricas cuantitativas de éxito ni de robustez.
- No se detalla la arquitectura interna ni el número de parámetros, lo que dificulta evaluar el coste computacional exacto.
- No hay información sobre sesgos, alucinación ni capacidades de lenguaje porque el modelo no es de lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- El modelo está entrenado en un entorno simulado concreto (`Mjlab-ButtWalk-Flat-MicroDuck`); el rendimiento fuera de ese dominio (superficies, cargas o variaciones del robot) no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot
- Vídeo de vista previa: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot/resolve/main/media/preview.mp4
- Imagen de vista previa social: https://huggingface.co/HannesVonEssen/microduck-backwards-scoot/resolve/main/media/social-preview.png
- Repositorio microduck-playground: https://github.com/Vottivott/microduck-playground
- Política equivalente `scoot_dock.onnx`: https://github.com/Vottivott/microduck-playground/blob/main/hardware/microdock-v2/policy/scoot_dock.onnx
- Entorno de entrenamiento: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v2/training
- Hardware MicroDock v3: https://github.com/Vottivott/microduck-playground/tree/main/hardware/microdock-v3
- Política complementaria `microduck-undock`: https://huggingface.co/HannesVonEssen/microduck-undock
