# GinDuck/microduck-gin-sprint-c19

## Resumen

microduck-gin-sprint-c19 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No es un modelo de lenguaje: es una política de refuerzo (reinforcement learning) empaquetada en formato ONNX y cargada mediante la librería microduck, que el robot ejecuta en bucle a 50 Hz. La política recibe observaciones de 61 dimensiones y emite 14 acciones de control, y está diseñada para ejecutar de forma perpetua una marcha de sprint de 2 metros hasta que se le indique lo contrario.

El artefacto es un "lookup-table remix": la tabla de consulta (lookup table) que define el comportamiento se compone de las semillas 1 a 4 replicando la política quicksilver-sprint-v5 de HlibPlakhtii y la semilla 5 replicando sprint-lookup-v1 de nikghodki, mientras que la red neuronal subyacente es la propia ejecución sprint-2 de GinDuck. Es decir, se trata de un ensamblado de políticas y tablas de otros autores combinado con una red propia, orientado a obtener una marcha de sprint estable y perpetua.

Su relevancia es acotada pero específica: dentro del ecosistema Microduck Arena, este tipo de artefactos permite a los desarrolladores desplegar marchas ya entrenadas en un slot de política del robot sin reentrenar, y sirve como ejemplo de composición de políticas RL para robótica de bajo coste. El repositorio es muy pequeño (0.0 GB según Hugging Face), con 36 descargas y sin likes, lo que indica un uso experimental dentro de la comunidad del robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning empaquetada como red neuronal en ONNX (detalles de la red no disponibles); capa de lookup table sobre semillas de otras políticas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); observación de 61 dimensiones por paso |
| Tipos de cuantización | no disponible (el artefacto se distribuye como policy.onnx; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) más manifest.json con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Tipo de política | perpetua (se ejecuta hasta recibir orden de parada) |
| Librería | microduck |

## Arquitectura y entrenamiento

La política se distribuye como un único archivo `policy.onnx` que contiene la red neuronal y el normalizador de observaciones integrado; el robot debe alimentar observaciones en bruto, ya que la normalización está "horneada" dentro del grafo ONNX. El comportamiento se organiza en una lookup table: las semillas 1 a 4 reproducen la política quicksilver-sprint-v5 de HlibPlakhtii y la semilla 5 reproduce sprint-lookup-v1 de nikghodki, mientras que la red que hay detrás de la tabla es la ejecución sprint-2 del propio GinDuck. No se documenta la arquitectura interna de la red (número de capas, tamaño de las capas ocultas ni función de activación).

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`. No se especifican el número de pasos de entrenamiento, la composición del dataset, el algoritmo de RL empleado (PPO, SAC u otro), ni si hubo fases de ajuste fino o recompensas específicas. La política se clasifica como perpetua: una marcha que se carga en un slot de política y se ejecuta de forma continua, sin condición de terminación propia.

## Capacidades

- Control locomotor de sprint de 2 metros para el robot microduck, ejecutado a 50 Hz.
- Política perpetua: mantiene la marcha hasta que el operador o el daemon la detengan o la sustituyan.
- Observaciones de 61 dimensiones y 14 acciones, adaptadas a la interfaz del daemon microduck.
- Normalizador de observaciones integrado en el ONNX, lo que simplifica la integración (se alimentan observaciones en bruto).
- Carga mediante el comando `robotctl policy load <slot> GinDuck/microduck-gin-sprint-c19`.
- Compatibilidad con el manifiesto de políticas microduck en esquema 2 (`docs/policy-manifest.md` del repositorio del daemon).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Despliegue directo en el robot microduck: cargar la política en un slot con `robotctl policy load` y ejecutar la marcha de sprint de 2 metros en pruebas de locomoción, aprovechando que el normalizador va integrado en el ONNX.
- Comparación de marchas en la Microduck Arena: usar esta política como referencia frente a quicksilver-sprint-v5 o sprint-lookup-v1 para evaluar tiempos y estabilidad en la distancia de 2 metros.
- Base para remezclas de políticas: al combinar semillas de otros autores con una red propia, sirve como plantilla para construir nuevas lookup tables a partir de políticas existentes.
- Pruebas de integración del daemon: validar el flujo de carga de políticas, el esquema 2 del manifiesto y la ejecución a 50 Hz en un entorno controlado antes de desplegar políticas propias.
- Reproducción de experimentos de RL: al estar vinculada al repositorio `microduck_rl` (rama `talent-3`, commit `debcfcae0`), permite reproducir el entrenamiento de la red subyacente y contrastar resultados.
- Demostraciones y visualización: alimentar la reproducción 3D de QuackPack con las ejecuciones de esta política para mostrar la marcha en la aplicación de la arena.
- Docencia y prototipado en robótica de bajo coste: ejemplo concreto de política RL empaquetada en ONNX y cargada en un cuadrúpedo pequeño, útil para ilustrar el pipeline completo de entrenamiento a despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta en el propio robot, no en una GPU de servidor.
- GPU recomendadas: no aplica para el despliegue en el robot; para reentrenar la red subyacente se requiere una GPU compatible con el repositorio `pollen-robotics/microduck_rl`, sin especificar modelo.
- Cabe en GPU de consumo: el artefacto es de tamaño despreciable, por lo que cualquier GPU de consumo podría alojarlo; el despliegue previsto es en el hardware del microduck.
- Opciones de despliegue: daemon microduck mediante `robotctl policy load`; el artefacto es ONNX, por lo que también puede ejecutarse con ONNX Runtime en otros entornos.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Autor | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-gin-sprint-c19 | GinDuck | Lookup table + red ONNX (sprint 2 m) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| quicksilver-sprint-v5 | HlibPlakhtii | Política de sprint (fuente de semillas 1-4) | no disponible | no disponible | no disponible | Referenciada en la model card |
| sprint-lookup-v1 | nikghodki | Política de sprint (fuente de semilla 5) | no disponible | no disponible | no disponible | Referenciada en la model card |

No se dispone de datos de rendimiento comparado (tiempos, estabilidad, tasa de éxito) entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Es un remix de políticas de terceros (HlibPlakhtii y nikghodki); los términos de uso de las políticas originales pueden afectar a la redistribución.
- Específica para el robot microduck: no es reutilizable fuera de esa plataforma sin adaptar observaciones y acciones.
- No es un modelo de lenguaje: no procesa texto, no razona y no admite tool calling ni agentes.
- Sin datos de benchmarks ni de robustez: se desconoce su comportamiento ante perturbaciones, terrenos irregulares o fallos del robot.
- Política perpetua: no tiene condición de parada propia; requiere que el operador o el daemon la detengan explícitamente.
- Repositorio con muy poca tracción (36 descargas, 0 likes) y sin documentación de arquitectura interna ni de proceso de entrenamiento más allá del commit de referencia.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sprint-c19
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
