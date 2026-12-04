# alexhegit/microduck-tug

## Resumen

Microduck-tug es un controlador de locomocion para el robot cuadrupedo de bajo coste Microduck, desarrollado por el usuario alexhegit y publicado bajo licencia Apache 2.0. No es un modelo de lenguaje: es una politica de control entrenada con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo, exportada a formato ONNX para su despliegue en el robot real. Su proposito concreto es participar en el evento "tug-of-war" (tiro de la cuerda) de la Microduck Arena, una competicion organizada por Pollen Robotics.

La politica recibe 61 observaciones como entrada y emite 14 objetivos de posicion articular como salida, ejecutandose a 50 Hz. Segun la model card, la variante "tug-rocm" reanuda un entrenamiento previo de marcha en linea recta (sprint_race_straight) sobre una inclinacion gravitatoria de 8 grados, lo que produce una marcha de tipo hill-race adaptada al tiraje. El autor reporta una mejora de +9,4 cm en el marcador del tiro de la cuerda en la Arena.

El modelo es relevante dentro del nicho de la robotica de bajo coste y la investigacion en RL aplicada: demuestra un flujo completo de entrenamiento en simulacion con PPO sobre GPU AMD (ROCm) y despliegue en hardware real mediante ONNX. El repositorio tiene un tamano practicamente nulo (0,0 GB), lo que sugiere que los pesos son ligeros, coherente con una politica de red neuronal pequena para control motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada con PPO (red neuronal de control motor); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | no aplica (controlador robotico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entradas | 61 observaciones |
| Salidas | 14 objetivos de posicion articular |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | MuJoCo (microduck_rl_unilab) |
| Hardware de entrenamiento | GPU AMD con ROCm |

## Arquitectura y entrenamiento

La model card no detalla la topologia interna de la red (numero de capas, unidades ocultas ni funcion de activacion). Lo que si se especifica es el paradigma: aprendizaje por refuerzo con Proximal Policy Optimization (PPO) sobre el simulador fisico MuJoCo, usando el framework microduck_rl_unilab. El espacio de observacion tiene 61 dimensiones y el de accion 14 dimensiones (posiciones articulares objetivo), con un bucle de control a 50 Hz.

El entrenamiento de esta variante parte de una politica previa de carrera en linea recta (sprint_race_straight) reanudada bajo una inclinacion gravitatoria de 8 grados, lo que constituye la innovacion principal: reutilizar una marcha de sprint existente y adaptarla al escenario de tiraje mediante ajuste del entorno fisico en lugar de entrenar desde cero. El autor indica que un reentrenamiento dedicado en sentido inverso no supero aun este resultado, lo que sugiere que la estrategia de resume sobre la marcha de sprint es la que mejor rinde en la competicion.

## Capacidades

- Locomocion cuadrupeda para el robot Microduck en el escenario de tiro de la cuerda (tug-of-war) de la Microduck Arena.
- Generacion de trayectorias articulares a 50 Hz a partir de 61 observaciones sensoriales.
- Marcha adaptada a inclinacion gravitatoria de 8 grados (hill-race).
- Despliegue en hardware real mediante inferencia ONNX.
- Entrenamiento reproducible sobre GPU AMD con ROCm.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es una politica de control motor, no un modelo generativo.

## Casos de uso

- Competicion en Microduck Arena: el caso de uso principal y documentado; la politica se carga en el robot para disputar el evento de tiro de la cuerda, donde el autor reporta +9,4 cm de mejora en el marcador.
- Investigacion en RL aplicada a robotica de bajo coste: sirve como referencia reproducible de un pipeline completo simulacion-a-real (MuJoCo + PPO + ONNX) sobre hardware AMD, util para laboratorios con GPUs ROCm.
- Punto de partida para fine-tuning de marchas: al ser una politica de sprint reanudada, puede reutilizarse como inicializacion para otras tareas de locomocion (subida de pendientes, arrastre de cargas) mediante ajuste del entorno simulado.
- Docencia en aprendizaje por refuerzo: el modelo y el framework asociado permiten ilustrar el ciclo entrenamiento-evaluacion-despliegue con un robot fisico accesible.
- Benchmark de robustez ante perturbaciones: la inclinacion gravitatoria de 8 grados lo convierte en un test util para medir la resistencia de politicas de marcha ante cambios de dinamica.
- Evaluacion de inferencia ONNX en sistemas embebidos: al ser un modelo ligero, permite medir latencia de inferencia a 50 Hz en la computadora a bordo del Microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es cualitativo y especifico de la competicion: una mejora de +9,4 cm en el marcador del tiro de la cuerda en la Arena respecto a la politica de partida, y la observacion de que un reentrenamiento dedicado en sentido inverso no la supero.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,0 GB, lo que indica pesos muy ligeros y compatibles con inferencia en CPU o en GPUs de gama baja.
- GPU recomendadas: no hay requisitos publicados para inferencia; el entrenamiento se realizo en una GPU AMD con ROCm (modelo concreto no especificado).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del artefacto, aunque no hay cifras oficiales.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otro compatible) sobre la computadora del robot; frecuencia de control de 50 Hz.
- Latencia y throughput: no disponibles; el unico requisito temporal conocido es el bucle de control a 50 Hz.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas de control comparables ni datos de rendimiento de competidores en la Microduck Arena.

## Limitaciones y advertencias

- Especificidad de tarea: la politica esta entrenada para el tiro de la cuerda con inclinacion de 8 grados; su comportamiento fuera de ese escenario no esta documentado.
- Ausencia de metricas formales: no hay benchmarks publicados, solo un resultado cualitativo de competicion, lo que dificulta evaluar su robustez general.
- Arquitectura no documentada: se desconoce la topologia de la red, lo que limita la reproducibilidad del entrenamiento a partir de la model card.
- Dependencia del simulador: el rendimiento depende de la fidelidad de la simulacion MuJoCo y de la calibracion del robot real; puede haber desviaciones simulacion-a-real.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el comportamiento del controlador en produccion.
- Sin soporte de lenguaje ni de herramientas: no debe confundirse con un modelo conversacional; no procesa texto ni instrucciones.
- Riesgo de alucinacion: no aplica en el sentido habitual; el riesgo equivalente es la generacion de acciones no validas fisicamente ante observaciones fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-tug
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
