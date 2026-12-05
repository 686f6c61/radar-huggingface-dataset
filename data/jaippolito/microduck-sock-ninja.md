# jaippolito/microduck-sock-ninja

## Resumen

sock-ninja es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetado como un grafo ONNX con normalizador de observaciones integrado. Su propósito es ejecutar una marcha (gait) perpetua que se carga en una ranura de política del demonio `robotctl` del robot.

El autor es el usuario de Hugging Face jaippolito, que lo entrena sobre el repositorio `pollen-robotics/microduck_rl` en la rama `dirigo-speed`. El resultado se exporta a ONNX y se publica junto con un manifiesto `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La model card lo presenta con el lema "No sock is safe" y un vídeo de repetición grabado en la Microduck Arena sobre una prueba de 6 metros denominada Sock Heist.

Es relevante por su carácter de ejemplo práctico de despliegue de políticas RL en robótica de bajo coste: el repositorio ocupa 0,2 GB, se distribuye en formato ONNX listo para inferencia en el robot y sigue el formato de manifiesto del ecosistema microduck. La información pública disponible es muy escasa: no hay datos de entrenamiento, benchmarks ni especificación de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | política de aprendizaje por refuerzo exportada a ONNX (arquitectura interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2) |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Frecuencia de control | 50 Hz |
| Tamaño del repositorio | 0,2 GB |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura interna de la red no se detalla en la información disponible. Se sabe que es una política de control entrenada con aprendizaje por refuerzo (etiquetas `reinforcement-learning` y `robotics`) y exportada a ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el consumidor debe alimentar observaciones en bruto. El entrenamiento se realizó sobre el repositorio `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc`, y el autor indica que la exportación se hizo desde un checkout con cambios sin confirmar.

No se especifican el número de pasos de entrenamiento, la composición del dataset, la función de recompensa ni si se aplicaron técnicas de regularización o destilación. Tampoco se documenta la topología de la red (capas, unidades, activaciones) ni el algoritmo de RL empleado.

## Capacidades

- Control locomotor del robot microduck: genera comandos de 14 dimensiones a partir de observaciones de 61 dimensiones a 50 Hz.
- Política perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, sin horizonte de episodio fijo.
- Carga en el robot mediante `robotctl policy load <slot> jaippolito/microduck-sock-ninja`.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración.
- Compatibilidad con el manifiesto de políticas de microduck, esquema 2.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión.

## Casos de uso

- Demostración de locomoción en microduck: cargar la política en una ranura y ejecutar la marcha en el robot real para evaluar el comportamiento en el suelo.
- Prueba de la prueba Sock Heist de la Microduck Arena: reproducir el recorrido de 6 metros y comparar la repetición grabada por el recorder de la Arena con ejecuciones propias.
- Base para experimentos de RL en robótica de bajo coste: usar el repositorio `microduck_rl` y esta política como referencia para entrenar variantes con otras recompensas o terrenos.
- Validación de la cadena de despliegue `robotctl`: comprobar la carga de políticas, el esquema 2 del manifiesto y la inferencia ONNX en el demonio del robot.
- Integración en simuladores o pipelines de evaluación: al ser un grafo ONNX autocontenido, puede ejecutarse en un runtime ONNX fuera del robot para pruebas de bucle cerrado.
- Material docente: ejemplo mínimo de política RL exportada a ONNX con normalizador embebido para cursos de robótica o de aprendizaje por refuerzo.
- Benchmark interno de latencia: medir el coste de inferencia a 50 Hz en el hardware del microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un vídeo de repetición de la prueba Sock Heist en la Microduck Arena, sin métricas cuantitativas de recompensa, velocidad, estabilidad ni tasa de éxito.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una política de control de pequeño tamaño (repositorio de 0,2 GB) y probablemente se ejecuta en CPU.
- GPU recomendadas: no disponible; no se especifica ningún requisito de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el despliegue documentado es en el propio robot mediante `robotctl`.
- Opciones de despliegue: `robotctl policy load` en microduck y cualquier runtime compatible con ONNX para pruebas fuera del robot.
- Latencia y throughput: no disponibles; el único dato es la frecuencia de control de 50 Hz (periodo de 20 ms por ciclo).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables para microduck ni otros controladores RL del mismo ecosistema con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir permiso para uso comercial ni para redistribución.
- Sin datos de entrenamiento ni de evaluación: no hay evidencia cuantitativa sobre robustez, generalización a terrenos distintos o tasa de éxito.
- Entrenamiento desde un checkout con cambios sin confirmar: la reproducibilidad exacta del entrenamiento no está garantizada.
- Política específica para microduck: las dimensiones de observación (61) y acción (14) y la frecuencia (50 Hz) están fijadas; no es reutilizable en otro robot sin reentrenamiento.
- Riesgo de comportamiento errático fuera del dominio de entrenamiento; no se documentan condiciones de seguridad ni paradas de emergencia.
- No es un modelo de lenguaje: no admite prompts, tool calling ni generación de texto.
- Sin información sobre sesgos, idiomas ni alucinación, por no ser aplicables a un controlador de bajo nivel.
- Descargas y likes muy bajos (192 descargas, 0 likes), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-sock-ninja
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `dirigo-speed`, commit `a66b846dc`)
- Vídeo de repetición: https://huggingface.co/jaippolito/microduck-sock-ninja/resolve/main/replay.mp4
- Póster del vídeo: https://huggingface.co/jaippolito/microduck-sock-ninja/resolve/main/replay-poster.png
