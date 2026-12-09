# GinDuck/microduck-gin-remix-roller

## Resumen

microduck-gin-remix-roller es una política de control motriz entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal que mapea una observación de 61 dimensiones a 14 acciones de control a 50 Hz, pensado para ejecutar una marcha sobre ruedas (rollers) de forma continua. El autor del artefacto es GinDuck, que publica el resultado como un "remix" de políticas previas de otros autores de la comunidad.

El modelo se distribuye en formato ONNX con un normalizador de observaciones ya incorporado en el propio grafo, de modo que el consumidor debe alimentar observaciones en bruto. El repositorio incluye además un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon microduck, lo que permite cargarlo directamente en una ranura de política del robot mediante el comando `robotctl policy load`.

Es relevante ahora porque forma parte del ecosistema emergente de la Microduck Arena, un entorno comunitario de leaderboards y competiciones de locomoción para robots de bajo coste, donde políticas entrenadas por distintos autores se combinan y evalúan. Su utilidad es acotada: es una política de simulación, no validada en hardware real según la propia model card, y su valor reside en servir como referencia o componente de partida para experimentos de locomoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (controlador RL); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de política | perpetua (se ejecuta de forma continua hasta recibir orden de parada) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, función de activación ni si emplea memoria recurrente). Lo que sí se conoce es la interfaz: recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, sobre un robot con ruedas. El normalizador de observaciones está integrado en el propio `policy.onnx`, por lo que el consumidor debe pasar observaciones crudas sin preprocesar.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, mediante aprendizaje por refuerzo. El artefacto es un remix: las semillas 1, 2, 4 y 5 reproducen la política quicksilver-roller-v2 de HlibPlakhtii, la semilla 3 reproduce roller-remix-leader2 de rumezhak, y la red subyacente a la tabla de control es la roller-2 de GinDuck. No se especifican el número de pasos de entrenamiento, la composición del dataset de simulación ni si hubo etapas de ajuste fino o destilación.

## Capacidades

- Locomoción continua sobre ruedas: ejecuta una marcha perpetua hasta que se le ordena detenerse.
- Control a 50 Hz con observación de 61 dimensiones y 14 acciones, adecuado para el bucle de control del microduck.
- Integración directa con el daemon del robot mediante el manifiesto de política (esquema 2) y el comando `robotctl policy load`.
- Observaciones en bruto: el normalizador va embebido en el grafo ONNX, lo que simplifica la integración.
- Ejecución en simulación: la model card declara explícitamente que es "simulation only".
- No soporta tool calling, agentes, multilingüismo ni generación de texto, por no ser un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción con refuerzo: usar la política como línea base para comparar algoritmos de RL sobre el mismo robot y el mismo espacio de observación/acción.
- Competiciones en la Microduck Arena: inscribir la política en leaderboards y reejecutar las partidas en 3D mediante QuackPack para analizar el comportamiento.
- Punto de partida para remixes: al estar compuesta de semillas de otras políticas, sirve como material de partida para que otros autores combinen o ajusten marchas.
- Validación de pipelines de simulación a realidad: probar el flujo completo de carga de política, normalización embebida y ejecución a 50 Hz antes de trasladar controladores a hardware.
- Docencia y demostraciones: ejemplo compacto de política RL exportada a ONNX con manifiesto estandarizado para un robot de bajo coste.
- Pruebas de integración del daemon: verificar el esquema 2 del manifiesto de políticas y el comando `robotctl policy load` en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasas de éxito, velocidad alcanzada ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto muy pequeño, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (controlador a 50 Hz sobre un robot de bajo coste), es probable que la inferencia en CPU sea suficiente, pero esto no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No disponible con certeza; el tamaño del artefacto sugiere que sí, pero no hay confirmación.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl policy load`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El único dato es la frecuencia de control de 50 Hz, que fija el presupuesto temporal por paso en 20 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-remix-roller (GinDuck) | Política RL, remix | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| quicksilver-roller-v2 (HlibPlakhtii) | Política RL | no disponible | no disponible | no disponible | Referenciada como fuente de semillas |
| roller-remix-leader2 (rumezhak) | Política RL | no disponible | no disponible | no disponible | Referenciada como fuente de semilla 3 |
| roller-2 (GinDuck) | Política RL | no disponible | no disponible | no disponible | Referenciada como red base |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay evidencia de validación en hardware físico.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no aplicables, pero tampoco se documenta nada sobre sesgos, al no ser un modelo de lenguaje.
- Es un remix de políticas de terceros: los derechos y condiciones de las políticas originales (quicksilver-roller-v2, roller-remix-leader2, roller-2) pueden afectar a la redistribución.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni comparaciones que permitan evaluar su calidad frente a alternativas.
- Dependencia del ecosistema microduck: requiere el daemon y el esquema 2 del manifiesto de políticas; no es portable a otras plataformas sin adaptación.
- Repositorio con muy poca tracción (33 descargas, 0 likes) y actualizado por última vez en noviembre de 2026; el soporte y el mantenimiento no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-remix-roller
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- Microduck Arena / QuackPack: https://www.imundo.ch/quackpack/
