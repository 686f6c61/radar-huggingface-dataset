# jaippolito/microduck-up-duck

## Resumen

up-duck es una política de control por refuerzo (reinforcement learning) entrenada para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal exportado a ONNX que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse en bucle perpetuo sobre el robot físico o en simulación. El autor es jaippolito y el modelo se distribuye a través del ecosistema microduck, con una librería propia (`microduck`) y un pipeline declarado como `robotics`.

La política está especializada en una tarea concreta: subir una colina de 1,5 m en el entorno Microduck Arena, según se muestra en el vídeo de replay incluido en la model card. El repositorio ocupa 0,1 GB y contiene al menos un `policy.onnx` con el normalizador de observaciones embebido, además de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. La licencia no está declarada y tampoco se especifican idiomas, algo esperable en un modelo de robótica.

Su relevancia es acotada pero clara para quien trabaja con microduck: permite cargar una marcha entrenada en una ranura de política del demonio `robotctl` con un solo comando, sin necesidad de reentrenar. Al ser un artefacto pequeño y exportado a ONNX, el coste de despliegue es mínimo comparado con modelos generativos, aunque su ámbito de aplicación es exclusivamente el control locomotor de este robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (detalles de red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (se distribuye en ONNX; el normalizador va embebido) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red. Se sabe que es una política entrenada con reinforcement learning en el repositorio `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc`, y que fue exportada desde un checkout con cambios sin confirmar, lo que introduce incertidumbre sobre la reproducibilidad exacta del artefacto. La interfaz es fija: 61 observaciones de entrada, 14 acciones de salida y una frecuencia de control de 50 Hz, con el normalizador de observaciones integrado en el propio grafo ONNX, de modo que el consumidor debe alimentar observaciones en crudo.

El comportamiento entrenado es una marcha perpetua orientada a superar la colina de 1,5 m del Microduck Arena. No hay información pública sobre el número de pasos de entrenamiento, la composición del dataset, el algoritmo de RL empleado (PPO, SAC u otro) ni si hubo fases de ajuste adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal, que además no aplican a este tipo de controlador.

## Capacidades

- Locomoción cuadrúpeda continua: genera una marcha perpetua que se ejecuta hasta que se detiene externamente, sin horizonte de episodio fijo.
- Control a 50 Hz con 14 acciones, adecuado para el bucle de control en tiempo real del microduck.
- Entrada de observaciones en crudo gracias al normalizador embebido en `policy.onnx`.
- Carga directa en una ranura de política mediante `robotctl policy load`.
- Ejecución en el Microduck Arena con el grabador propio del entorno, según el replay publicado.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostración de ascenso de colinas: cargar la política en el robot y dejarla correr para mostrar la subida de la pendiente de 1,5 m del Arena, útil en vídeos de producto o divulgación.
- Prueba de integración del demonio `robotctl`: verificar el flujo de carga de políticas en ranuras y la compatibilidad con el esquema 2 del manifiesto.
- Referencia base para comparativas de RL: usar esta marcha como línea base al entrenar nuevas políticas en la rama `dirigo-speed` u otras.
- Validación de simulación frente a realidad: ejecutar la política en el Arena y contrastar el comportamiento con el robot físico para detectar desviaciones del modelo.
- Docencia en robótica con refuerzo: ejemplo compacto y reproducible de política ONNX con interfaz de observación y acción bien definida.
- Pruebas de robustez en terreno inclinado: evaluar la estabilidad de la marcha en pendientes y documentar fallos antes de desplegar variantes.
- Automatización de benchmarks internos: incorporar la política a un pipeline que mida éxito de ascenso y tiempo de subida de forma repetible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un vídeo de replay de la subida en el Microduck Arena, sin métricas cuantitativas de éxito, tiempo, consumo o estabilidad.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,1 GB) y el formato ONNX, la inferencia es ligera y probablemente quepa en CPU.
- GPU recomendadas: no disponibles; el control a 50 Hz sugiere que una CPU moderna o una GPU de gama baja son suficientes.
- Cabe en GPU de consumo: muy probablemente sí, dado el reducido tamaño del artefacto, aunque no hay confirmación del autor.
- Opciones de despliegue: ONNX Runtime sobre el demonio `robotctl` del ecosistema microduck; otras opciones no documentadas.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas de RL publicadas para el microduck con las que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial no está autorizado de forma explícita y requiere contactar con el autor.
- El modelo se exportó desde un checkout con cambios sin confirmar, lo que compromete la reproducibilidad exacta del entrenamiento.
- Es una política específica para una tarea (subida de colina) y un robot concreto; no es transferible a otras morfologías sin reentrenamiento.
- No hay métricas publicadas de éxito ni de robustez, solo un vídeo de replay.
- El comportamiento es perpetuo: sin un mecanismo externo de parada, la marcha continúa indefinidamente.
- No se documentan sesgos, pero al ser un controlador motor el riesgo relevante es el fallo físico (caídas) en terrenos distintos al entrenado.
- La ausencia de información sobre el algoritmo y los datos de entrenamiento impide auditar el comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/jaippolito/microduck-up-duck
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc`
- Replay: https://huggingface.co/jaippolito/microduck-up-duck/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/jaippolito/microduck-up-duck/resolve/main/replay-poster.png
