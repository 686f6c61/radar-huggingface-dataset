# GinDuck/microduck-gin-remix-hill

## Resumen

Microduck gin-remix-hill es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo lo publica el usuario GinDuck y se distribuye como un archivo ONNX que se carga directamente en un slot de política del daemon `robotctl` del robot. No es un modelo de lenguaje: es un controlador de locomoción que genera comandos de articulación a 50 Hz a partir de observaciones de 61 dimensiones.

La política es de tipo perpetuo: ejecuta una marcha continua hasta que se le indique lo contrario, sin un objetivo episódico definido. Según la model card, se trata de un "remix": la semilla 1 reproduce la política hill-remix-leader3 de rumezhak y las semillas 2 a 5 la HV3x de jrubiosainz, mientras que la red subyacente es hill-2 del propio GinDuck. Esta construcción por mezcla de políticas es habitual en entornos de competición como Microduck Arena.

El modelo es relevante en el nicho de robótica de bajo coste y aprendizaje por refuerzo reproducible: ofrece una política lista para desplegar en hardware real, con el normalizador de observaciones incluido en el propio ONNX, lo que simplifica la integración. Su adopción es todavía muy limitada (31 descargas, 0 likes) y la documentación pública es escasa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal para control motriz (aprendizaje por refuerzo); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 |

Otros datos operativos: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, comportamiento perpetuo, uso exclusivo en simulación según la model card.

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna de la red (número de capas, tamaño de las capas ocultas ni tipo de red). Se sabe que es una política de aprendizaje por refuerzo que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, empaquetada en ONNX con el normalizador de observaciones integrado, de modo que el robot recibe observaciones en bruto.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. La política es un remix: la semilla 1 replica la política hill-remix-leader3 de rumezhak y las semillas 2 a 5 replican la HV3x de jrubiosainz, sobre la red hill-2 de GinDuck. No se especifican el número de pasos de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales.

## Capacidades

- Locomoción continua del robot microduck: genera una marcha perpetua hasta recibir una orden de parada.
- Control a 50 Hz con 14 acciones de salida y 61 dimensiones de observación.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto sin preprocesado externo.
- Carga directa en un slot de política mediante `robotctl policy load`.
- Compatible con el manifiesto de política de microduck (esquema 2).
- Uso en simulación: la model card indica explícitamente "Simulation only".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia para comparar marchas y reproducir experimentos de las semillas 1 a 5 en simulación.
- Competición en Microduck Arena: la política puede evaluarse en los leaderboards y replayed en 3D a través de la aplicación QuackPack.
- Desarrollo de controladores de locomoción: punto de partida para iterar sobre la marcha hill-2 y generar nuevas variantes por remix.
- Validación de pipelines de despliegue: permite probar el flujo `robotctl policy load` y el manifiesto de política antes de llevar políticas propias al robot.
- Docencia en robótica de bajo coste: ejemplo completo de política RL empaquetada en ONNX con normalizador incluido, útil para explicar el ciclo observación-acción a 50 Hz.
- Pruebas de integración en simulación: al ser "simulation only", encaja en entornos de test donde se valida la interfaz de observaciones y acciones sin riesgo para el hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política de control de pequeña dimensión (61 observaciones, 14 acciones) y en formato ONNX, la huella de memoria es previsiblemente muy reducida, pero no se confirma en la documentación.
- GPU recomendadas: no disponible. Por el tamaño del artefacto (repo de 0,0 GB) no se requieren aceleradores de gama alta.
- GPU de consumo: probablemente ejecutable en CPU o en cualquier GPU de consumo, aunque no está documentado.
- Opciones de despliegue: ONNX Runtime para inferencia del `policy.onnx` y el daemon `robotctl` del robot microduck para la carga en slot.
- Latencia y throughput: no disponibles; el único dato es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-remix-hill | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| rumezhak hill-remix-leader3 | Política RL | no disponible | no disponible | no disponible | Referenciada en la model card |
| jrubiosainz HV3x | Política RL | no disponible | no disponible | no disponible | Referenciada en la model card |
| GinDuck hill-2 | Política RL | no disponible | no disponible | no disponible | Referenciada en la model card |

Las tres alternativas son las políticas de origen del remix, por lo que la comparación es de linaje más que de rendimiento independiente; no hay datos públicos de métricas para contrastarlas.

## Limitaciones y advertencias

- La model card indica "Simulation only": no hay evidencia publicada de que la política funcione de forma segura en hardware real.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Documentación muy escasa: sin arquitectura, número de parámetros ni detalles de entrenamiento.
- Adopción mínima (31 descargas, 0 likes) y sin resultados de benchmarks, lo que impide evaluar su calidad frente a otras políticas.
- Comportamiento perpetuo: la marcha no termina por sí sola, lo que exige un mecanismo externo de parada.
- Sin soporte de lenguaje, visión ni audio; no es un modelo de propósito general.
- Riesgo de sobreajuste a la simulación concreta del repositorio `talent-3`; la transferencia a otras condiciones no está verificada.
- Al ser un remix de varias políticas, su comportamiento puede heredar sesgos o fallos de las políticas de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-remix-hill
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
