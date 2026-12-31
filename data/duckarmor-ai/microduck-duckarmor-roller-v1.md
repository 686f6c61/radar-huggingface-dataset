# duckarmor-ai/microduck-duckarmor-roller-v1

## Resumen

duckarmor-ai/microduck-duckarmor-roller-v1 es una politica de aprendizaje por refuerzo (RL) para el robot cuadrupedo microduck de Pollen Robotics, destinada a ejecutar una marcha de sprint sobre ruedas ("roller sprint"). No es un modelo de lenguaje: es una politica de control motriz que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz, y que se ejecuta de forma perpetua hasta que se le indique lo contrario.

El modelo lo publica la organizacion duckarmor-ai, vinculada a kits de armadura y herramientas imprimibles en 3D para el microduck. Se entrenó con el framework mjlab-microduck (version 0.1.0) sobre el repositorio de retos oficial de Pollen Robotics, con 4096 entornos paralelos y 500 iteraciones de entrenamiento, y se exporta como `policy.onnx` con el normalizador de observaciones integrado.

Su relevancia es acotada pero concreta: ejemplifica el flujo completo de entrenamiento a despliegue de una politica RL en un robot de bajo coste, con un comando de carga (`robotctl policy load`) que la instala directamente en un slot de politica del demonio del robot. Segun la model card, alcanza 3.102 s con 5 de 5 exitos a 1.00 m/s y supera la politica de referencia en 500 iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada con aprendizaje por refuerzo (red neuronal, arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la politica opera por observacion a 50 Hz) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es ONNX sin cuantizacion declarada |
| Idiomas soportados | no disponible (no aplica a una politica de control) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` segun el esquema 2 del manifiesto de politicas de microduck |

Datos adicionales de interfaz: observacion de 61 dimensiones (cruda, el normalizador esta dentro de `policy.onnx`), 14 acciones, frecuencia de control de 50 Hz y comportamiento perpetuo.

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia interna de la red (numero de capas, dimensiones ocultas ni funcion de activacion). Lo que si se especifica es el entorno de entrenamiento: task_id `Mjlab-RollerSprint2m-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `7b94c73b6`), sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`.

La ejecucion de entrenamiento se realizo con 4096 entornos simulados en paralelo, un maximo de 500 iteraciones, guardado cada 125 iteraciones, semilla 42 y registro con TensorBoard. El checkpoint final publicado es el 499. La model card advierte de que el entrenamiento con RL en GPU no es reproducible bit a bit entre maquinas: repetir el proceso con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, no los mismos pesos.

El paquete de ejecucion incluye el normalizador de observaciones incrustado en el propio ONNX, por lo que el consumidor debe alimentar observaciones sin normalizar, y un `manifest.json` conforme al esquema 2 descrito en `docs/policy-manifest.md` del repositorio del demonio.

## Capacidades

- Control locomotor RL sobre ruedas: ejecuta una marcha de sprint ("roller sprint") para el microduck.
- Politica perpetua: repite la marcha de forma continua hasta recibir una orden de parada o cambio de politica.
- Interfaz de control en tiempo real: 61-D de observacion a 14 acciones a 50 Hz.
- Preprocesado integrado: el normalizador de observaciones esta embebido en el grafo ONNX.
- Despliegue mediante el demonio del robot: carga en un slot con `sudo robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-roller-v1`.
- Reproducibilidad del procedimiento: el repositorio de retos permite reentrenar la politica con los hiperparametros documentados.
- No se ha documentado soporte de tool calling, agentes, capacidades multilingues, vision ni audio: no aplica a una politica de control.

## Casos de uso

- Locomocion rapida en el microduck sobre ruedas: cargar la politica en un slot mediante `robotctl` para que el robot realice una marcha de sprint continua a 1.00 m/s. Es adecuada porque fue entrenada especificamente para la tarea `RollerSprint2m` con 4096 entornos paralelos.
- Investigacion en RL aplicado a robotica: usar la politica como linea base de rendimiento frente a nuevas politicas entrenadas en el mismo task_id, dado que la model card reporta 5/5 exitos a 1.00 m/s y una mejora sobre la referencia en 500 iteraciones.
- Validacion de un pipeline completo de entrenamiento a despliegue: el artefacto ONNX mas el `manifest.json` con esquema 2 permiten probar de extremo a extremo el flujo `train` del repositorio de retos y la carga en el demonio del robot.
- Demostraciones y eventos de robotica educativa: la politica perpetua reduce la logica de orquestacion (no requiere un bucle de alto nivel que decida acciones), lo que simplifica una demo continua de locomocion.
- Comparacion de politicas en slots: al cargar politicas en slots distintos es posible alternar entre esta marcha y otras politicas del ecosistema microduck para evaluar rendimiento en la misma plataforma.
- Kit imprimible de armadura para el microduck: la politica va acompanada del ecosistema de armaduras imprimibles en 3D del autor, util para montar el robot completo sobre ruedas y reproducir las condiciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato de tablas comparativas. Los unicos datos de rendimiento declarados en la model card son:

| Metrica | Valor |
|---|---|
| Tiempo de la tarea | 3.102 s |
| Tasa de exito | 5/5 |
| Velocidad objetivo | 1.00 m/s |
| Iteraciones de entrenamiento | 500 |
| Comparacion con la referencia | Supera la referencia en 500 iteraciones |

No se especifican, en la informacion disponible, los detalles del protocolo de evaluacion (numero de episodios, condiciones de simulado frente a real, ni metricas de consumo energetico).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El numero de parametros no se publica, por lo que no puede estimarse el consumo de memoria; por la escala del robot microduck y la interfaz (61-D de entrada, 14 de salida), es previsible que la politica sea muy ligera, pero esto es una inferencia no confirmada por el autor.
- GPU recomendadas: no disponibles. En entrenamiento se emplearon 4096 entornos paralelos, lo que implica una GPU de clase centro de datos; el modelo no especifica el hardware usado.
- GPU de consumo: no disponible. La ejecucion en el robot se realiza mediante el demonio `robotctl`, no se indica que requiera GPU dedicada.
- Opciones de despliegue: demonio `robotctl` de microduck con el slot de politica (`robotctl policy load`); el artefacto es ONNX y puede ejecutarse potencialmente con cualquier runtime ONNX (ONNX Runtime), extremo no documentado por el autor.
- Latencia y throughput: la politica corre a 50 Hz sobre el robot; no se publican mediciones de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas comparables del mismo task_id ni sus metricas (la referencia que menciona la model card no se identifica con nombre ni cifras).

## Limitaciones y advertencias

- Licencia no disponible: sin una licencia declarada no hay confirmacion de permisos para uso comercial, redistribucion ni obras derivadas; conviene contactar con duckarmor-ai antes de un uso en produccion.
- Alcance muy restringido: la politica ha sido entrenada exclusivamente para la tarea `Mjlab-RollerSprint2m-MicroDuck` sobre ruedas; no hay evidencia de generalizacion a otros terrenos, configuraciones de armadura o perturbaciones externas.
- Sin detalles de seguridad: la model card no documenta limites de torque, comportamiento ante caida, ni el procedimiento de parada segura en el robot real.
- Entrenamiento no reproducible bit a bit: repetir el entrenamiento produce pesos distintos aunque el comportamiento sea comparable.
- Tamanos de repo reportado de 0.0 GB: el paquete es diminuto; no se publican metadatos de parametros ni de versiones de ONNX Runtime compatibles.
- No se especifican idiomas ni soporte multilingue, ni capacidades de generacion de texto: no debe usarse para tareas de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero si existe riesgo de sobreajuste al entorno de simulacion (sim-to-real gap), no documentado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-roller-v1
- Repositorio del microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Kits de armadura y herramientas imprimibles: https://duckarmor.ai/microduck-armor
