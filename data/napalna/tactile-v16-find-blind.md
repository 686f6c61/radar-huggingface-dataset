# napalna/tactile-v16-find-blind

## Resumen

tactile-v16-find-blind es un checkpoint de investigación de una política de aprendizaje por refuerzo (PPO) entrenada para controlar un brazo robótico simulado UR10e equipado con una mano Sharpa Wave. Su particularidad es que opera sin visión: se apoya únicamente en propiocepción y en cinco almohadillas táctiles en las puntas de los dedos para tocar, agarrar y levantar objetos sobre una mesa. No es una política de manipulación finalista, sino un recolector de datos táctiles diseñado para generar corpus de contacto que alimenten posteriores modelos de percepción.

El modelo se distribuye como un checkpoint de PyTorch (`latest.pt`) que debe cargarse en la clase `tacfind.networks.model.TacFind`, acompañado de `config.yaml`, métricas de entrenamiento y curvas. El entrenamiento se realizó en MuJoCo Warp con contactos rígidos y 40 objetos del conjunto YCB, a 20 Hz de frecuencia de control con acciones de 28 incrementos de consigna articular (6 del brazo, 22 de la mano).

Por su naturaleza, es relevante para investigadores en manipulación táctil y simulación robótica que necesiten datos de contacto etiquetados o políticas base para experimentos de percepción sin visión. El checkpoint corresponde al paso 300,2 millones de pasos globales de entorno sobre un plan de 300 millones, por lo que está prácticamente al final de su ciclo de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política PPO (red neuronal con codificador CNN 1-D para táctil) sobre observaciones propioceptivas y táctiles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 30 pasos temporales para la codificación táctil |
| Tipos de cuantización | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no aplica (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`latest.pt`, `checkpoints/step_<N>M.pt`) |

## Arquitectura y entrenamiento

La política es un agente PPO que recibe como observación ángulos, velocidades y consignas articulares, pose del TCP, wrench de la brida, wrench táctil por almohadilla, flag de contacto, punto, normal y acción previa, además de una codificación CNN 1-D del historial táctil de los últimos 30 pasos. Emite 28 incrementos de consigna articular (6 del brazo UR10e y 22 de la mano Sharpa Wave) a 20 Hz.

El entrenamiento se llevó a cabo en MuJoCo Warp con contactos rígidos, 40 objetos YCB y 2 GPUs con 4096 mundos en paralelo, alcanzando 300,2 millones de pasos globales de entorno sobre 300 millones planificados. La recompensa por paso combina sentido (0,05), agarre (0,0, condicionado a pulgar más otra almohadilla sobre un mismo objeto durante 0,2 s y fuera de la mesa) y levantamiento (5,0 × min(altura / 0,1 m, 1)). No se menciona RLHF ni DPO, al no ser un modelo de lenguaje.

## Capacidades

- Control de brazo y mano para tocar, agarrar y levantar objetos sin información visual.
- Percepción táctil mediante cinco almohadillas en las puntas de los dedos y codificación temporal de 30 pasos.
- Percepción propioceptiva: ángulos, velocidades, consignas articulares, pose del TCP y wrench de la brida.
- Detección de contacto mediante flag, punto y normal por almohadilla.
- Generación de datos de contacto para entrenamiento posterior de modelos de percepción táctil.
- Operación en simulación MuJoCo Warp con contactos rígidos.
- No soporta tool calling, agentes multi-step, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Recolección de corpus táctil: ejecutar la política en MuJoCo Warp sobre los 40 objetos YCB para registrar secuencias de contacto etiquetadas que sirvan de entrenamiento a clasificadores de objetos por tacto.
- Estudio de manipulación sin visión: usar el checkpoint como línea base para comparar estrategias que prescinden de cámara y dependen solo de propiocepción y tacto.
- Aumento de datos para percepción: generar trayectorias de contacto variadas (toque, agarre, levantamiento) que cubran geometrías y materiales distintos.
- Validación de simuladores de contacto: emplear la política como carga de trabajo para evaluar la estabilidad de contactos rígidos en MuJoCo Warp a 20 Hz.
- Investigación en aprendizaje por refuerzo: reproducir el entrenamiento PPO con 4096 mundos en paralelo y analizar las curvas y métricas publicadas.
- Transferencia sim-to-real exploratoria: servir de punto de partida para experimentos de adaptación de políticas táctiles a hardware físico, siempre con validación previa en simulación.
- Docencia en robótica: demostrar un pipeline completo de observación multimodal (propiocepción más tacto), recompensa por fases y recolección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros de la red.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó con 2 GPUs y 4096 mundos en paralelo.
- Cabe en GPU de consumo: no disponible, aunque por el tamaño del checkpoint es probable, sin que la información lo confirme.
- Opciones de despliegue: carga directa con `torch.load(path)["model"]` en `tacfind.networks.model.TacFind`; simulación en MuJoCo Warp.
- Latencia y throughput estimados: no disponible; el control opera a 20 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de políticas táctiles comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de investigación para recolección de datos, no una política de manipulación finalista.
- Opera exclusivamente en simulación (MuJoCo Warp); no se ha validado en hardware físico.
- Depende de una morfología concreta: brazo UR10e y mano Sharpa Wave con cinco almohadillas táctiles.
- Entrenado con 40 objetos YCB; la generalización a otras geometrías o materiales no está documentada.
- Sin visión: cualquier tarea que requiera localización visual queda fuera de su alcance.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El paso 300,2 M sobre 300 M planificados indica que el entrenamiento está prácticamente cerrado, pero no se publican métricas de éxito de agarre o levantamiento.
- Riesgo de sobreajuste a las condiciones de contacto rígido del simulador, que pueden no reproducirse en el mundo real.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v16-find-blind
- Repositorio de código: https://github.com/AhnJinYoung/tactile-object-classification (rama `exp/blind-collector`)
