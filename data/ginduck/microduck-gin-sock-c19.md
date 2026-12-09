# GinDuck/microduck-gin-sock-c19

## Resumen

microduck-gin-sock-c19 es una política de control motriz para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo lo publica el usuario GinDuck bajo el identificador GinDuck/microduck-gin-sock-c19 y está etiquetado como un modelo de robótica y aprendizaje por refuerzo, empaquetado en formato ONNX y distribuido con la librería microduck.

No se trata de un modelo de lenguaje, sino de una política de locomoción ("perpetual policy") que se ejecuta a 50 Hz sobre el robot. Recibe observaciones de 61 dimensiones y emite 14 acciones de control. La model card indica que la política se obtuvo mediante una combinación de reutilización de políticas previas de otro autor (rumezhak, con su política sock-heist-composite-v13) y una búsqueda de escalada de colina propia sobre un remix de tabla de consulta (lookup-table remix) para la tarea "6 m Sock Heist".

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo de reutilización y refinamiento de políticas de refuerzo dentro del ecosistema microduck, con un resultado medido en tiempo de recorrido (de 4,615 s a 4,610 s en los últimos 25 pasos de la búsqueda). El repositorio es de tamaño 0,0 GB, con 33 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles); empaquetada como política de tabla de consulta (lookup-table) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx), junto con manifest.json según el esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card describe el modelo como un "lookup-table remix" para la tarea de 6 m Sock Heist. Las semillas 2 a 5 reproducen la política sock-heist-composite-v13 de rumezhak, mientras que la semilla 1 parte de la semilla 1 de rumezhak y sus últimos 25 pasos corresponden a una búsqueda de escalada de colina (hill-climb) de GinDuck sobre la física de la Arena, con un resultado que pasa de 4,615 s a 4,610 s. La red que respalda la tabla es de GinDuck.

El entrenamiento se realizó en el repositorio pollen-robotics/microduck_rl, rama talent-3, commit debcfcae0. La política es perpetua: se ejecuta de forma continua hasta que se le indique lo contrario y se carga en una ranura de política del robot. La normalización de observaciones está integrada en policy.onnx, de modo que se alimentan observaciones en bruto. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF o DPO (no aplicables en este contexto).

## Capacidades

- Control de locomoción continua a 50 Hz sobre el robot microduck.
- Política perpetua: ejecuta una marcha de forma indefinida hasta que se detenga explícitamente.
- Interfaz de observación de 61 dimensiones y salida de 14 acciones.
- Normalización de observaciones incluida en el propio grafo ONNX, lo que simplifica la integración.
- Compatible con el sistema de ranuras de política del daemon microduck mediante robotctl.
- Especializada en la tarea de recorrido "6 m Sock Heist" dentro de la Arena de microduck.
- No dispone de capacidades de texto, razonamiento, código, visión, audio, tool calling ni agentes.

## Casos de uso

- Despliegue de una marcha lista para usar en el microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-c19` permite que el robot ejecute una marcha continua sin entrenamiento adicional.
- Evaluación comparativa en la Arena: sirve como referencia de tiempo de recorrido en la prueba de 6 m Sock Heist, con un registro de 4,610 s en la física de la Arena.
- Investigación en reutilización de políticas: el modelo documenta una metodología de remezcla de políticas previas más refinamiento local, útil como caso de estudio para experimentos de escalada de colina sobre políticas de refuerzo.
- Pruebas de integración del daemon microduck: al usar el esquema 2 del manifiesto de políticas, permite validar el flujo de carga de políticas y la normalización integrada en ONNX.
- Base para ajuste fino o nuevas búsquedas: al estar empaquetado en ONNX y disponible en Hugging Face, puede servir como punto de partida para búsquedas de escalada de colina adicionales en el repositorio microduck_rl.
- Demostración educativa de robótica con refuerzo: útil en talleres o tutoriales que muestren cómo una política de control se publica, se versiona y se ejecuta en un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es el tiempo de recorrido de la tarea 6 m Sock Heist, que pasa de 4,615 s a 4,610 s durante los últimos 25 pasos de la búsqueda de escalada de colina en la física de la Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, aunque no se confirma el número de parámetros.
- GPU recomendadas: no disponibles; al ser una política de control de un robot de bajo coste, es probable que se ejecute en la CPU del propio robot, pero esto no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No disponible como dato explícito; por el tamaño del repositorio, es plausible, pero no confirmado.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck y el comando robotctl; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: la política se ejecuta a 50 Hz según la model card; no se detallan latencias por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-c19 | Política de control | 6 m Sock Heist (microduck) | ONNX | no disponible | Hugging Face |
| rumezhak sock-heist-composite-v13 | Política de control | Sock Heist (microduck) | no disponible | no disponible | Referenciada en la model card |
| Otras políticas de microduck | Política de control | Locomoción (microduck) | no disponible | no disponible | Ecosistema microduck |

No se dispone de datos de parámetros, contexto ni rendimiento comparables para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una política de control específica para el robot microduck y la tarea 6 m Sock Heist; no es un modelo de propósito general.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se especifican sesgos conocidos ni riesgos de alucinación, ya que no es un modelo generativo de texto.
- El rendimiento depende de la física de la Arena y de las condiciones del robot; los tiempos documentados (4,610 s) corresponden a ese entorno concreto.
- La política se ejecuta de forma perpetua hasta que se detiene, lo que exige mecanismos externos de parada segura en el despliegue real.
- La información sobre arquitectura interna, número de parámetros y cuantización no está disponible, lo que limita la evaluación técnica detallada.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (33), lo que indica un modelo de nicho con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-c19
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama talent-3, commit debcfcae0)
- Documentación del manifiesto de políticas: docs/policy-manifest.md en el repositorio del daemon
- Aplicación QuackPack (Arena de Microduck): https://www.imundo.ch/quackpack/
