# jaippolito/microduck-sprint-ninja

## Resumen

microduck-sprint-ninja es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje, sino una política neuronal que genera comandos de actuación a 50 Hz a partir de observaciones de 61 dimensiones, produciendo 14 acciones de control. Su propósito es ejecutar una marcha (gait) de tipo sprint sobre una pista de 2 metros en el entorno Microduck Arena.

El modelo se distribuye en formato ONNX e incluye el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor puede alimentar observaciones en bruto sin preprocesado adicional. Se integra en el daemon del robot mediante un manifiesto de política en el esquema 2 del proyecto microduck. Es una política de tipo perpetuo: se ejecuta de forma continua hasta que se le indique lo contrario, lo que la hace adecuada para cargarse en una ranura de política del robot.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación en robótica con muy poca tracción (171 descargas, 1 like) y documentación mínima. No hay información publicada sobre arquitectura interna, número de parámetros, licencia ni idiomas, por lo que gran parte de las especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control; red con normalizador de observaciones integrado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control en tiempo real; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; cuantización no documentada) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Se sabe que es una política de aprendizaje por refuerzo con interfaz de 61 dimensiones de observación y 14 dimensiones de acción, ejecutada a 50 Hz, y que el normalizador de observaciones está embebido en el archivo ONNX. Esta integración simplifica el despliegue: el consumidor entrega observaciones sin normalizar y el propio grafo aplica la transformación.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc`, y fue exportado desde un checkout con cambios sin confirmar, lo que introduce una advertencia de reproducibilidad. No se documentan el número de pasos de entrenamiento, la composición del entorno de simulación, ni si hubo fases de ajuste fino o currículo. El modelo se presentó como participación en la pista de 2 metros del Microduck Arena y su vídeo de replay fue renderizado por el grabador propio de la Arena.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera 14 comandos de actuación a 50 Hz a partir de 61 observaciones.
- Marcha de sprint: ejecuta un gait orientado a velocidad sobre la pista de 2 metros del Microduck Arena.
- Operación perpetua: la política se ejecuta de forma continua hasta que se detiene o se sustituye.
- Normalización integrada: acepta observaciones en bruto sin preprocesado externo.
- Carga mediante el daemon del robot: se instala en una ranura de política con `robotctl policy load`.
- Sin capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Investigación en locomoción de cuadrúpedos: sirve como política de referencia para comparar gaits de sprint en el mismo robot y entorno de simulación.
- Benchmark en Microduck Arena: se puede cargar en la pista de 2 metros para reproducir el replay publicado y medir tiempos.
- Base para ajuste fino: al estar en ONNX y con el repositorio de entrenamiento identificado, puede servir de punto de partida para entrenar variantes de velocidad o robustez.
- Pruebas de integración del daemon: útil para validar el flujo `robotctl policy load` y el esquema 2 del manifiesto de políticas en un robot real.
- Educación y demostraciones: el robot microduck es de bajo coste y código abierto, y esta política permite mostrar locomoción aprendida en talleres o ferias.
- Evaluación de despliegue en tiempo real: con 50 Hz de frecuencia de control, permite medir latencia de inferencia ONNX en hardware embebido del robot.
- Comparación de estrategias de normalización: al llevar el normalizador embebido, sirve para estudiar el impacto de esta decisión de diseño frente a normalización externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye un vídeo de replay de la ejecución en la pista de 2 metros del Microduck Arena, sin métricas cuantitativas de tiempo, velocidad, estabilidad ni tasa de éxito.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, pero el tamaño del modelo ONNX no se detalla; por la naturaleza de una política de control de baja dimensionalidad, la huella debería ser pequeña, aunque no se confirma.
- GPU recomendadas: no disponible. Al ejecutarse en el propio robot microduck, lo previsible es inferencia en CPU embebida, pero no se documenta el hardware objetivo.
- Compatibilidad con GPU de consumo: no confirmada; sin datos de tamaño ni de operadores, no se puede garantizar.
- Opciones de despliegue: ONNX Runtime como vía natural; el flujo documentado es la carga mediante el daemon del robot con `robotctl policy load <slot> jaippolito/microduck-sprint-ninja`.
- Latencia y throughput: no disponibles. La frecuencia de control es de 50 Hz, lo que implica un presupuesto de 20 ms por ciclo, pero no se publican latencias medidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas para el robot microduck con las que comparar parámetros, contexto, rendimiento o licencia. Tampoco se dispone de datos de políticas comparables de otros cuadrúpedos en el mismo formato de manifiesto.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Documentación mínima: no se detallan arquitectura, número de parámetros, datos de entrenamiento ni métricas, lo que dificulta evaluar su robustez.
- Reproducibilidad comprometida: el modelo se exportó desde un checkout con cambios sin confirmar en la rama `dirigo-speed`, por lo que el código del repositorio no reproduce necesariamente el artefacto publicado.
- Especialización estrecha: es una política de sprint para una pista de 2 metros; no hay evidencia de generalización a otros terrenos, velocidades o tareas.
- Sin datos de sim-to-real: no se documenta si la política se validó en hardware físico o solo en simulación, ni su tolerancia a perturbaciones.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo; el riesgo equivalente es un comportamiento motor impredecible fuera de las condiciones de entrenamiento.
- Sesgos e idiomas: no aplica en el sentido habitual; no hay evaluación de sesgos ni soporte lingüístico que valorar.
- Tracción muy baja: 171 descargas y 1 like reducen la probabilidad de que existan informes independientes de fallos o mejoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaippolito/microduck-sprint-ninja
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `dirigo-speed`, commit `a66b846dc` (sin URL pública confirmada en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (sin URL pública confirmada)
- Vídeo de replay: https://huggingface.co/jaippolito/microduck-sprint-ninja/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/jaippolito/microduck-sprint-ninja/resolve/main/replay-poster.png
