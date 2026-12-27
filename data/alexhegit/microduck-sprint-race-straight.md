# alexhegit/microduck-sprint-race-straight

## Resumen

`microduck-sprint-race-straight` es una politica de control para el robot caminante Microduck, publicada por el usuario `alexhegit` en Hugging Face. El modelo resuelve una tarea concreta de locomocion: mantener una trayectoria recta en una carrera de velocidad ("sprint race straight") con una velocidad objetivo de 1,8 a 2,4 m/s y un control de carril reforzado. Se trata de un espejo del repositorio mantenido `alexhegit/microduck-policies`, donde se publica la copia actualizada de la politica.

La politica se ha entrenado con PPO sobre MuJoCo mediante el proyecto `microduck_rl_unilab`, ejecutado en una GPU AMD con ROCm. El artefacto se distribuye en formato ONNX y se usa como controlador de bucle cerrado a 50 Hz: recibe 61 observaciones y emite 14 objetivos de posicion articular. Esta pensada para participar en el evento `sprint-2m` de la Microduck Arena (Space de pollen-robotics).

Su relevancia es acotada pero clara: demuestra entrenamiento de politicas de control con RL en hardware AMD ROCm y ofrece una politica reproducible y verificada por SHA-256 para competiciones de robots caminantes. No es un modelo de proposito general ni de lenguaje: no tiene capacidades de generacion de texto, codigo o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control por redes neuronales entrenada con PPO (arquitectura concreta no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observacion de 61 entradas a 50 Hz |
| Tipos de cuantizacion | No disponible; distribucion en ONNX |
| Idiomas soportados | No aplica (modelo de control robotico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la topologia de red. Lo que si se documenta es el protocolo de entrada/salida: 61 observaciones como entrada y 14 objetivos de posicion articular como salida, ejecutandose a 50 Hz. El entrenamiento emplea PPO (Proximal Policy Optimization) sobre el simulador fisico MuJoCo, usando el codigo de `microduck_rl_unilab` y una GPU AMD con ROCm.

El proceso de entrenamiento parte de una politica previa ("race_straight") reanudada en el rango de velocidad de 1,8-2,4 m/s, con refuerzo del mantenimiento de carril. El checkpoint citado es `model_14500`, remapeado desde un rango de Arena de 0,20-1,20. El autor reporta un resultado de 1,403 s y una tasa de exito de 5/5 en la tarea evaluada. No se publican datos sobre volumen de episodios, composicion del dataset de simulacion ni detalles de reward shaping.

## Capacidades

- Control de locomocion caminante en linea recta para el robot Microduck.
- Mantenimiento de carril reforzado a velocidades de 1,8-2,4 m/s.
- Inferencia en tiempo real a 50 Hz con 61 observaciones de entrada y 14 salidas de posicion articular.
- Ejecucion en formato ONNX, compatible con runtimes de inferencia estandar.
- Integracion como politica de competicion en la Microduck Arena (evento `sprint-2m`).
- No dispone de capacidades de texto, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Competicion en Microduck Arena: la politica se carga como controlador en el evento `sprint-2m` y gobierna al robot a 50 Hz para completar el recorrido recto en el menor tiempo posible; es adecuada porque esta entrenada y evaluada especificamente para esa pista (1,403 s, 5/5).
- Investigacion en RL con MuJoCo: sirve como referencia reproducible para replicar entrenamientos PPO sobre el robot Microduck, ya que el codigo de entrenamiento (`microduck_rl_unilab`) es publico.
- Validacion de pipelines en hardware AMD ROCm: al haberse entrenado en GPU AMD, permite comparar el flujo de entrenamiento e inferencia frente a alternativas CUDA.
- Benchmark de baja latencia en control: con inferencia ONNX y ciclo de 50 Hz, es util para medir latencia de politica en sistemas embebidos o SBC antes de desplegar controladores en robot fisico.
- Linea base para destilacion o ajuste fino: al ser una politica pequena en ONNX con licencia Apache 2.0, puede emplearse como punto de partida para entrenar variantes con giros, terrenos o velocidades distintas.
- Verificacion de integridad de artefactos: el repositorio publica SHA-256 comparable con la copia mantenida, lo que permite auditar que el binario desplegado coincide con el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es el resultado de la tarea de sprint: 1,403 s con 5/5 de exito.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y se distribuye en ONNX, lo que sugiere un modelo de muy pocos parametros, apto para CPU.
- GPU recomendadas: no se especifican; el autor indica que el entrenamiento se hizo en una GPU AMD con ROCm.
- GPU consumer: previsiblemente cabe en cualquier GPU consumer e incluso en CPU, si bien no se publican mediciones que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU o GPU, including backends ROCm/CUDA) y librerias de simulacion robotica que acepten ONNX.
- Latencia y throughput: no disponibles; el unico requisito temporal documentado es la frecuencia de control de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / E/S | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sprint-race-straight | Politica RL PPO (ONNX) | 61 obs / 14 acciones a 50 Hz | Apache 2.0 | Hugging Face (espejo) |
| sprint-race-straight-xl330-unilab-v2 | Politica RL PPO (ONNX) | Misma tarea, version mantenida | Apache 2.0 | Hugging Face (`alexhegit/microduck-policies`) |
| Otras politicas Microduck del mismo autor | Politica RL | No disponible | Apache 2.0 | Hugging Face |
| Controladores clasicos de locomocion (PD, MPC) | Control no aprendido | No aplica | N/A | No disponible como comparativa directa |

El unico comparable directo identificable es la version mantenida de la misma politica (`sprint-race-straight-xl330-unilab-v2`), con el mismo SHA-256 que `policy.onnx` en este repositorio. No se han encontrado comparativas publicadas con otras politicas de la Arena en la informacion disponible.

## Limitaciones y advertencias

- Modelo de control especifico para el robot Microduck y la tarea de sprint en linea recta; no es extrapolable a otros robots ni a tareas de navegacion con giros sin reentrenamiento.
- Sesgo de dominio: entrenado unicamente en simulacion MuJoCo; el rendimiento en robot fisico (sim-to-real) no esta documentado.
- No hay datos sobre parametros, arquitectura ni cuantizaciones, lo que dificulta estimar costes de despliegue.
- No dispone de capacidades de lenguaje ni vision; no debe emplearse fuera de control motor.
- El repositorio es un espejo; las versiones nuevas se publican en `alexhegit/microduck-policies` y esta copia se mantiene solo por compatibilidad con entradas de Arena existentes.
- Riesgo de alucinacion no aplica (no genera texto). El riesgo principal es de sobreajuste al escenario de competicion concreto (rangos de velocidad y carril definidos).
- La licencia Apache 2.0 permite uso comercial sin restricciones especiales, siempre que se conserve el aviso de licencia.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/alexhegit/microduck-sprint-race-straight
- Repositorio mantenido de politicas: https://huggingface.co/alexhegit/microduck-policies
- ONNX de la version mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-race-straight-xl330-unilab-v2/sprint-race-straight-xl330-unilab-v2.onnx
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Codigo de entrenamiento (microduck_rl_unilab): https://github.com/rocPAI-Forge/microduck_rl_unilab
