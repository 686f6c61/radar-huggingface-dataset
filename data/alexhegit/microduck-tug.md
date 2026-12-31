# alexhegit/microduck-tug

## Resumen
`alexhegit/microduck-tug` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit y destinada al evento `tug-of-war` de la Microduck Arena de Pollen Robotics. El modelo actúa como controlador de locomoción: recibe 61 observaciones del estado del robot y emite 14 objetivos de posición articular a 50 Hz.

Se trata de una política entrenada con PPO en MuJoCo mediante el framework `microduck_rl_unilab`, optimizada para una marcha de tipo hill-race derivada de `sprint_race_straight` y reanudada sobre una inclinación gravitatoria de 8 grados orientada hacia atrás. Según la model card, obtiene una mejora de 9,4 cm en la prueba de tug-of-war de la Arena.

El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y se mantiene como espejo de una versión mantenida en `alexhegit/microduck-policies` con el nombre `tug-xl330-unilab-v2`. Su relevancia es acotada: no es un modelo de lenguaje, sino un artefacto de robótica en formato ONNX para una competición concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control robótico (no se especifica si es MLP, transformer u otra); entrada de 61 observaciones y salida de 14 objetivos de posición articular |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (control paso a paso a 50 Hz, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card únicamente indica que es una política de control para el robot Microduck con 61 observaciones de entrada y 14 objetivos de posición articular de salida, ejecutada a 50 Hz. No se detalla la arquitectura interna de la red, su número de capas, neuronas o parámetros.

El entrenamiento se realizó con PPO (Proximal Policy Optimization) en el simulador MuJoCo, empleando el proyecto `microduck_rl_unilab`, sobre una GPU AMD con ROCm. La política parte de `sprint_race_straight` y se reanuda con una inclinación gravitatoria de 8 grados hacia atrás. La model card indica que un reanudamiento dedicado hacia atrás no mejoró el resultado. No se especifican el número de pasos de entrenamiento, la composición de los episodios ni técnicas adicionales como RLHF o DPO, que no aplican a este tipo de controlador. No se mencionan innovaciones técnicas como decodificación especulativa ni atención lineal.

## Capacidades
- Control de locomoción de un robot caminante Microduck a 50 Hz.
- Generación de 14 objetivos de posición articular a partir de 61 observaciones del estado del robot.
- Marcha de carrera en colina (hill-race) adaptada a una inclinación gravitatoria de 8 grados.
- Participación en el evento tug-of-war de la Microduck Arena.
- Inferencia en formato ONNX, exportable a distintos entornos de ejecución compatibles.
- No dispone de capacidades de texto, código, visión, audio, tool calling ni agentes.

## Casos de uso
- Competición en Microduck Arena: sirve como entrada directamente ejecutable del evento `tug-of-war`, cargando el archivo `policy.onnx` en el entorno de la Arena.
- Investigación en locomoción con PPO: como punto de partida para estudiar cómo una política de marcha se adapta a inclinaciones gravitatorias de 8 grados en MuJoCo.
- Referencia de despliegue ONNX en robótica: útil para validar pipelines de inferencia ONNX a 50 Hz sobre hardware modesto, dado el bajo requisito de cómputo de una política de control.
- Entrenamiento de nuevas políticas con `microduck_rl_unilab`: la política puede servir como baseline o punto de reanudación para experimentos posteriores de locomoción.
- Pruebas de reanudación de políticas: permite reproducir el resultado reportado de que un reanudamiento específico hacia atrás no supera a esta marcha hill-race.
- Integración en simulaciones MuJoCo para comparar estrategias de marcha frente a otras entradas de la Arena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento explícito en la model card es una mejora de +9,4 cm en la prueba de tug-of-war de la Microduck Arena. No se ofrecen métricas adicionales como recompensa media, tasa de éxito ni latencia medida.

## Requisitos de hardware
- La política tiene 61 entradas y 14 salidas, por lo que la inferencia requiere muy poca VRAM; no se publica una cifra concreta, pero es previsible que quepa en cualquier GPU consumer y en CPU.
- GPU recomendadas: no disponible. El entrenamiento se realizó en GPU AMD con ROCm; la inferencia se distribuye como ONNX y puede ejecutarse en CPU o GPU compatibles con ONNX Runtime.
- Cabe en GPU consumer: sí, por el reducido tamaño de entrada y salida, aunque no se especifica el modelo exacto de GPU mínimo.
- Opciones de despliegue: ONNX Runtime, directamente sobre el entorno de la Microduck Arena o en MuJoCo.
- Latencia y throughput: 50 Hz como frecuencia de control declarada; no se publican cifras de latencia ni throughput más allá de eso.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada. La política `tug-xl330-unilab-v2` del repositorio `alexhegit/microduck-policies` es la versión mantenida del mismo artefacto (mismo SHA-256 según la model card), no una alternativa distinta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexhegit/microduck-tug | no disponible | no disponible (control a 50 Hz) | +9,4 cm en tug-of-war | Apache 2.0 | ONNX en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- el repositorio es un espejo; la versión mantenida se publica en `alexhegit/microduck-policies` como `tug-xl330-unilab-v2`.
- La política está especializada en una tarea concreta (tug-of-war sobre Microduck) y no se documenta su generalización a otras tareas, terrenos o robots.
- El rendimiento reportado (+9,4 cm) procede de una única entrada en la Arena y no se acompaña de métricas estadísticas ni de varianza entre episodios.
- No se especifican los datos de entrenamiento, la arquitectura ni los parámetros, lo que dificulta la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El uso en producción fuera del entorno simulado o de la Arena no está validado en la información disponible.
- No se documentan sesgos, idiomas ni riesgos de alucinación porque no es un modelo lingüístico.

## Enlaces
- Repositorio del modelo: https://huggingface.co/alexhegit/microduck-tug
- Repositorio de políticas mantenidas: https://huggingface.co/alexhegit/microduck-policies
- ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/tug-xl330-unilab-v2/tug-xl330-unilab-v2.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
