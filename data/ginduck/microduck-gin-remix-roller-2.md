# GinDuck/microduck-gin-remix-roller-2

## Resumen

`microduck-gin-remix-roller-2` es una política de control por refuerzo entrenada para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una red neuronal exportada a ONNX que genera comandos motores a partir de observaciones del robot. La política está pensada para ejecutarse sobre ruedas (rollers), no para locomoción con patas, y se comporta de forma perpetua: una vez cargada en una ranura de política del daemon, el robot mantiene la marcha hasta que se le indique lo contrario.

El modelo es un remix: combina episodios de entrenamiento de tres políticas previas (game-roller-remix12 de jrubiosainz, quicksilver-roller-v2 de HlibPlakhtii y roller-composite-v1 de rumezhak), mientras que la red subyacente es roller-2 del propio autor, GinDuck. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que el artefacto principal es un `policy.onnx` de pocos megabytes, coherente con una red de control de baja dimensión.

La relevancia es acotada pero clara para la comunidad de robótica de bajo coste: ofrece una política lista para desplegar en el ecosistema microduck, con normalización de observaciones incluida en el propio ONNX y un manifiesto conforme al esquema 2 del daemon. Con 44 descargas y 1 like, es un artefacto de nicho, orientado a experimentación en simulación y despliegue en hardware real del microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control por refuerzo, exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (artefacto ONNX, sin variantes GGUF cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

Otros parámetros relevantes:

| Parametro | Valor |
|---|---|
| Espacio de observación | 61 dimensiones |
| Espacio de acciones | 14 acciones |
| Frecuencia de control | 50 Hz |
| Modo de operación | perpetuo (marcha continua hasta recibir orden de parada) |
| Entorno de entrenamiento | simulación (simulation only) |
| Repositorio de entrenamiento | `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de activaciones ni si emplea memoria recurrente). Lo que sí se especifica es la interfaz: recibe observaciones crudas de 61 dimensiones y emite 14 acciones a 50 Hz, con la normalización de observaciones integrada en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones sin preprocesar. El artefacto se distribuye como ONNX, lo que permite inferencia en CPU o GPU sin depender del framework de entrenamiento.

El entrenamiento se realizó en simulación mediante aprendizaje por refuerzo, usando el repositorio `pollen-robotics/microduck_rl` en la rama `talent-3` (commit `debcfcae0`). La política es un remix construido a partir de episodios o semillas de otras políticas: la semilla 1 reproduce `game-roller-remix12` de jrubiosainz, las semillas 2, 4 y 5 reproducen `quicksilver-roller-v2` de HlibPlakhtii, y la semilla 3 reproduce `roller-composite-v1` de rumezhak. La red base es `roller-2` de GinDuck. No se especifican el número de pasos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras (no aplicables en este dominio).

## Capacidades

- Control locomotor perpetuo sobre ruedas para el robot microduck, manteniendo la marcha de forma continua hasta recibir una orden de parada.
- Generación de comandos motores a 50 Hz a partir de observaciones de 61 dimensiones, con 14 acciones de salida.
- Normalización de observaciones integrada en el modelo: acepta observaciones crudas del robot sin preprocesado externo.
- Carga directa en una ranura de política del daemon microduck mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas esquema 2 (`manifest.json`), lo que facilita su integración en el ecosistema del daemon.
- Ejecución en inferencia ONNX, apta para despliegue en el hardware de a bordo del microduck.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Demostración de marcha continua en el microduck: cargar la política en una ranura con `robotctl policy load <slot> GinDuck/microduck-gin-remix-roller-2` y dejar que el robot se desplace de forma perpetua sobre ruedas, útil para exhibiciones y validación de hardware.
- Pruebas de integración del daemon: al ajustarse al manifiesto esquema 2, sirve para verificar el flujo completo de carga de políticas, normalización de observaciones y ejecución a 50 Hz en el robot real.
- Benchmarking de políticas en la Microduck Arena: al ser un remix de políticas de otros autores, permite comparar el comportamiento combinado frente a las políticas originales en los leaderboards de la arena.
- Replicación de experimentos de RL: el repositorio, rama y commit de entrenamiento están documentados, lo que permite reproducir o extender el entrenamiento en simulación con `pollen-robotics/microduck_rl`.
- Base para remixes posteriores: al combinar semillas de varias políticas, puede servir como punto de partida para nuevos remixes que incorporen episodios adicionales.
- Validación de inferencia ONNX en robótica de bajo coste: el artefacto permite medir latencia y comportamiento de una red de control exportada a ONNX en el hardware del microduck.
- Visualización de ejecuciones en 3D: las ejecuciones pueden reproducirse en la aplicación QuackPack, útil para documentar y compartir resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasas de éxito ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que indica un modelo de muy pequeño tamaño, probablemente ejecutable en CPU.
- GPU recomendadas: no disponibles; por el tamaño del artefacto, no se requiere GPU dedicada.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del ONNX, aunque no se confirma en la información disponible.
- Opciones de despliegue: runtime ONNX en el propio robot a través del daemon microduck (`robotctl`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único dato es la frecuencia de control de 50 Hz, que la política debe sostener en el hardware del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-remix-roller-2 (GinDuck) | Política RL remix sobre rollers | 61 / 14 | 50 Hz | no disponible | Hugging Face, 44 descargas |
| game-roller-remix12 (jrubiosainz) | Política RL (fuente de la semilla 1) | no disponible | no disponible | no disponible | referenciada en la model card |
| quicksilver-roller-v2 (HlibPlakhtii) | Política RL (fuente de las semillas 2, 4, 5) | no disponible | no disponible | no disponible | referenciada en la model card |
| roller-composite-v1 (rumezhak) | Política RL (fuente de la semilla 3) | no disponible | no disponible | no disponible | referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay garantía de transferencia directa al robot físico sin validación adicional.
- Diseñada para rollers: la política asume operación sobre ruedas; no es válida para locomoción con patas.
- Comportamiento perpetuo: una vez cargada, la marcha continúa hasta recibir una orden de parada, lo que exige mecanismos de seguridad y supervisión en el despliegue.
- Licencia no disponible: no se especifican términos de uso, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no aplicables: al no ser un modelo de lenguaje, no procede evaluar sesgos lingüísticos, pero tampoco ofrece capacidades de texto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es un comportamiento motor no deseado fuera de las condiciones de entrenamiento.
- Sesgos conocidos: no disponibles; no se documenta la distribución de entrenamiento ni posibles sesgos en el comportamiento.
- Sin benchmarks publicados: no hay métricas que permitan estimar la fiabilidad de la política antes de desplegarla.
- Dependencia del ecosistema microduck: requiere el daemon y el formato de manifiesto esquema 2, lo que limita su uso fuera de esa plataforma.
- Procedencia del remix: al combinar políticas de varios autores, las condiciones de uso de los componentes originales podrían afectar a la distribución (no documentado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-remix-roller-2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
