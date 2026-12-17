# alexhegit/microduck-sprint-race-straight-rocm

## Resumen

`alexhegit/microduck-sprint-race-straight-rocm` es una política de control para el robot caminante Microduck, publicada en Hugging Face por el usuario alexhegit y presentada a la competición Microduck Arena en la modalidad `sprint-2m`. No es un modelo de lenguaje, sino un controlador de locomoción: recibe 61 observaciones y emite 14 objetivos de posición articular a 50 Hz, entrenado con PPO sobre MuJoCo en una GPU AMD con ROCm.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de entrenamiento de políticas de robótica con PPO en hardware AMD (ROCm), un flujo menos habitual que el basado en CUDA. El repositorio se distribuye en formato ONNX bajo licencia Apache 2.0, con un tamaño de 0,0 GB y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de control (microduck-policy); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (política de control a 50 Hz, 61 observaciones de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una política de control para el robot caminante Microduck entrenada mediante PPO (Proximal Policy Optimization) en el simulador MuJoCo, usando el framework `microduck_rl_unilab` del repositorio rocPAI-Forge. El entrenamiento se ejecutó en una GPU AMD con ROCm. La interfaz es fija: 61 observaciones de entrada y 14 objetivos de posición articular de salida, con una frecuencia de control de 50 Hz.

La tarjeta indica que se trata de un reenvío ("resubmission") para el recuento diario de ejecuciones, con un resultado local de 1,338 s y 5/5 en la prueba. No se detalla la arquitectura interna de la red (capas, anchuras, función de activación), el número de pasos de entrenamiento, el diseño de recompensas ni la composición de los episodios de entrenamiento; todos esos datos figuran como no disponibles.

## Capacidades

- Control de locomoción del robot Microduck en la modalidad `sprint-2m` de la Microduck Arena.
- Política reactiva a 50 Hz con 61 observaciones de entrada y 14 salidas de posición articular.
- Ejecución en formato ONNX, lo que permite inferencia portable sin depender del framework de entrenamiento.
- Entrenamiento reproducible en GPU AMD con ROCm mediante PPO y MuJoCo.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es una política de control numérica.

## Casos de uso

- Evaluación en la Microduck Arena: la política se inscribe en el evento `sprint-2m` y se ejecuta contra el entorno de simulación del Space `pollen-robotics/microduck-arena` para obtener una puntuación comparable con otras políticas.
- Referencia de entrenamiento con ROCm: sirve como ejemplo funcional de PPO sobre MuJoCo en una GPU AMD, útil para equipos que quieran replicar el pipeline `microduck_rl_unilab` sin hardware NVIDIA.
- Punto de partida para ajuste fino: al ser una política entrenada para una tarea concreta (sprint en línea recta), puede usarse como inicialización para variantes de la misma tarea o para estudiar la sensibilidad a perturbaciones.
- Integración en pipelines de simulación: el formato ONNX permite cargar la política en un bucle de control a 50 Hz dentro de un simulador o de un entorno de pruebas de robótica.
- Validación de despliegue en robot físico: el contrato de 61 entradas y 14 salidas a 50 Hz es directamente verificable contra la interfaz del Microduck, lo que facilita pruebas de transferencia sim-a-real.
- Benchmark interno de latencia: el dato declarado de 1,338 s en la prueba local permite comparar el coste de inferencia de distintas políticas sobre el mismo entorno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Resultado local declarado | 1,338 s |
| Pruebas superadas | 5/5 |
| Evento | sprint-2m (Microduck Arena) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es de tamaño reducido, pero no se publica el número de parámetros.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una GPU AMD con ROCm, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia mediante runtime ONNX (ONNX Runtime); el entrenamiento se realiza con `microduck_rl_unilab` sobre MuJoCo.
- Latencia y throughput: no disponibles; el único dato temporal es el resultado local de 1,338 s en la prueba de la arena, que no equivale a latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| alexhegit/microduck-sprint-race-straight-rocm | Política de control (ONNX) | 61 obs / 14 objetivos articulares a 50 Hz | Apache 2.0 | Hugging Face |
| Otras políticas de la Microduck Arena | Políticas de control | no disponible | no disponible | Hugging Face Spaces |

No se dispone de datos de otras políticas concretas de la Microduck Arena (parámetros, contexto, rendimiento o licencia) en la información proporcionada, por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Es una política específica para la tarea `sprint-2m` en línea recta; no se declara generalización a otras tareas, terrenos o velocidades.
- No se documenta la arquitectura interna ni el número de parámetros, lo que dificulta estimar coste de inferencia y capacidad de generalización.
- El resultado de 1,338 s y 5/5 es un dato local declarado por el autor, sin verificación independiente en la información disponible.
- No hay datos sobre sesgos, robustez ante perturbaciones ni comportamiento en el robot físico.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribución más allá de las de la propia licencia.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-race-straight-rocm
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
