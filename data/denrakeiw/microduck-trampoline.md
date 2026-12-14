# DenRakEiw/microduck-trampoline

## Resumen

Microduck-trampoline es un paquete de dos políticas de control por aprendizaje por refuerzo (PPO) para el robot bípedo Microduck de Pollen Robotics, entrenadas íntegramente en simulación con MuJoCo Warp y el framework mjlab. El conjunto resuelve una tarea de locomoción acrobática encadenada: el robot salta desde un trampolín, aterriza sobre una colchoneta elástica, ejecuta un mortal hacia delante aprovechando el rebote y termina de pie. Lo publica el usuario DenRakEiw bajo licencia Apache-2.0.

No es un modelo de lenguaje ni una red neuronal de propósito general: son políticas de control continuo (actor-critic PPO) que mapean 61 observaciones proprioceptivas y de comando a 14 consignas de posición articular. La relevancia radica en que documenta un caso de estudio poco habitual de encadenamiento de políticas (hand-off entre dos redes entrenadas por separado) y de diseño de recompensas para tareas acrobáticas de contacto, con artefactos reproducibles (checkpoints, YAML de entorno y agente, y política ONNX con normalizador integrado).

El repositorio ocupa 0.0 GB según Hugging Face, con 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes actor-critic de tipo MLP entrenadas con PPO (rsl_rl) sobre entorno MuJoCo Warp / mjlab |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación fija de 61 valores por paso) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, actor con normalizador integrado) y checkpoints PyTorch de rsl_rl (`model_*.pt`) |

## Arquitectura y entrenamiento

Cada política es una red de política PPO (actor-critic) entrenada con rsl_rl sobre mjlab 1.3 con MuJoCo Warp, ejecutando 4096 entornos paralelos en una única RTX 5090. La observación del actor tiene 61 componentes en este orden: velocidad angular de la base (3), gravedad proyectada (3), posiciones articulares (14), velocidades articulares (14), últimas acciones (14), comando de velocidad (3), comando de cabeza (4) y comando de cuerpo (6). Las acciones son consignas de posición para las 14 articulaciones, sumadas a las posiciones HOME por defecto con escala 1.0.

El entrenamiento se divide en dos etapas. La etapa 1 (aterrizaje, tarea `Mjlab-Tramp-Land-MicroDuck`) se entrenó desde cero durante 4000 iteraciones en unas 2 h 15 min y aprende a aterrizar tras una caída de hasta 85 cm y levantarse. La etapa 2 (mortal, tarea `Mjlab-Tramp-FlipStand3-MicroDuck`) partió de 6000 iteraciones desde cero y se afinó secuencialmente con las fases 2b/2c (inicios desde el trampolín), 2e (penalizaciones de levantarse) y 2g (bonificaciones positivas de levantarse tras el aterrizaje), terminando en la iteración 12199. La red de mortal utiliza los slots de comando de cuerpo (índices 55 a 60) como señal de fase: el índice 55 indica la fracción de rotación restante y el 57 si el mortal se ha completado; la red de aterrizaje se entrenó con esos índices a cero. El encadenamiento consiste en ejecutar la política de mortal hasta 0.3 s después del aterrizaje del mortal y ceder el control a la política de aterrizaje, que se encarga de poner al robot de pie.

## Capacidades

- Control acrobático simulado: salto desde trampolín, aterrizaje en colchoneta elástica, mortal hacia delante en el rebote y recuperación de la postura erguida.
- Encadenamiento de dos políticas mediante hand-off temporizado (0.3 s tras el aterrizaje del mortal), con mejora medida de la postura final: inclinación del tronco de ~19° a ~2° y desviación RMS articular de ~35° a ~12°.
- Política de aterrizaje independiente para caídas de hasta 85 cm con recuperación a bipedestación.
- Observación proprioceptiva completa (velocidades, gravedad proyectada, posiciones y velocidades articulares, historial de acciones) más comandos de velocidad, cabeza y cuerpo.
- Exportación ONNX lista para inferencia con normalizador de observaciones incluido y metadatos con nombres de articulaciones, posiciones por defecto y nombres de comandos.
- Reproducibilidad de entrenamiento: checkpoints completos de rsl_rl (actor, critic, normalizadores, optimizador) cargables con `MjlabOnPolicyRunner.load` y configuración exacta en `params/env.yaml` y `params/agent.yaml`.
- No dispone de capacidades de lenguaje, visión, audio ni tool calling.

## Casos de uso

- Investigación en locomoción acrobática: usar el par de políticas como línea base reproducible para estudiar mortales y aterrizajes en robots bípedos pequeños, comparando configuraciones de recompensa con los YAML incluidos.
- Estudio de encadenamiento de políticas: el hand-off entre la red de mortal y la de aterrizaje sirve como ejemplo concreto de composición de controladores entrenados por separado, con métricas antes y después del traspaso.
- Simulación de contacto y rebote: emplear el entorno de trampolín en mjlab para validar modelos de contacto elástico y políticas que explotan el rebote para ganar altura y tiempo de vuelo.
- Diseño de recompensas: el repositorio documenta intentos fallidos (penalizaciones fuertes tras el aterrizaje que llevan a dejarse caer a propósito, y mezclas scripted hacia la pose de pie que hacen inclinarse al robot), útiles como referencia negativa en experimentos de RL.
- Benchmarking de simulación masiva: reproducir el entrenamiento con 4096 entornos paralelos en MuJoCo Warp para medir escalado de PPO en una GPU consumer de gama alta.
- Integración en pipelines de robótica simulada: exportar `policy.onnx` a un runtime ONNX para prototipar control en bucle en entornos simulados propios, con entradas `[1, 61]` y salidas `[1, 14]`.
- Generación de vídeo de demostración: el repositorio incluye `record_rollout.py` con la opción `--stand-policy land_stage1/model_3999.pt --stand-policy-after 0.3` para grabar rollouts con el encadenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí reporta métricas específicas de la tarea:

| Metrica | Red de mortal sola | Mortal + hand-off a aterrizaje |
|---|---|---|
| Inicios en el aire que completan mortal y acaban de pie (semilla 7) | 26 / 64 | 26 / 64 |
| Saltos desde el trampolín a 0.5 m/s de despegue | 4 / 5 | 4 / 5 |
| Inclinación del tronco al final | ~19° | ~2° |
| Desviación RMS articular respecto a la pose de pie | ~35° | ~12° |

## Requisitos de hardware

- Entrenamiento: una RTX 5090 con 4096 entornos paralelos en MuJoCo Warp; la etapa 1 requirió unas 2 h 15 min para 4000 iteraciones.
- Inferencia: no se documenta VRAM concreta; las redes son pequeñas (entrada 61, salida 14) y el checkpoint ONNX cabe holgadamente en cualquier GPU consumer, aunque el dato exacto no está disponible.
- GPU recomendadas para entrenamiento: RTX 5090 (configuración reportada); para inferencia basta con una GPU consumer modesta o incluso CPU con ONNX Runtime.
- Despliegue: inferencia vía ONNX Runtime con `policy.onnx`; entrenamiento y evaluación con mjlab, MuJoCo y MuJoCo Warp; checkpoints cargables con `MjlabOnPolicyRunner.load`.
- Latencia y throughput de inferencia: no disponibles.
- Advertencia de despliegue: las redes se entrenaron y probaron solo en MuJoCo / MuJoCo Warp y nunca se han ejecutado en un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck-trampoline (este) | Políticas PPO para robot Microduck en simulación | no disponible | no aplica (obs. 61) | 26/64 inicios aéreos; 4/5 saltos desde trampolín | Apache-2.0 | Hugging Face + GitHub |
| pollen-robotics/microduck_rl | Modelo del robot y entorno base | no disponible | no aplica | no disponible | Apache-2.0 | GitHub |
| microduck-swing (HannesVonEssen) | Trabajo inspirador de Microduck en columpio | no disponible | no aplica | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos comparativos de parámetros ni de rendimiento para las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Simulación únicamente: las políticas nunca se han probado en hardware real; no hay garantía de transferencia sim-to-real.
- La red de mortal por sí sola termina en una flexión profunda (tronco ~20° hacia delante, cuello plegado); solo con el hand-off a la red de aterrizaje se alcanza la postura erguida.
- La red de aterrizaje fue entrenada con los índices 55 a 60 a cero; alimentarla con la señal de fase de la red de mortal sin anularlos introduce una discrepancia de observación.
- El hand-off depende de un umbral temporal fijo (0.3 s tras el aterrizaje del mortal) y de un indicador `flip_landed` por entorno; no se documenta robustez ante variaciones de ese umbral.
- Tasa de éxito limitada: 26 de 64 inicios aéreos completan el ciclo con éxito en la semilla reportada.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no tratarse de un modelo de lenguaje.
- Licencia Apache-2.0 permite uso comercial, pero el modelo del robot y el entorno base provienen de pollen-robotics/microduck_rl (también Apache-2.0) y las dependencias mjlab, MuJoCo, MuJoCo Warp y rsl_rl tienen sus propias licencias que deben respetarse.
- El repositorio no tiene descargas ni likes registrados y fue publicado en diciembre de 2026; no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-trampoline
- Repositorio de código, arena y pipeline de vídeo: https://github.com/DenRakEiw/microduck-trampoline
- Microduck RL (robot y entorno base): https://github.com/pollen-robotics/microduck_rl
- mjlab: https://github.com/mujocolab/mjlab
