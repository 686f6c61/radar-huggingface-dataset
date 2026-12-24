# alexhegit/microduck-hill-dense2-rocm

## Resumen

`hill-dense2-rocm` es una política de control para el robot caminante Microduck, desarrollada por el usuario alexhegit y publicada en Hugging Face. No es un modelo de lenguaje: es un controlador de locomoción entrenado con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo, pensado para participar en el evento `hill-climb-1m5` de la Microduck Arena organizada por Pollen Robotics.

El modelo recibe 61 observaciones del entorno robótico y produce 14 objetivos de posición articular a una frecuencia de 50 Hz, lo que lo convierte en un componente de control en tiempo real para un robot bípedo o cuadrúpedo de pequeño tamaño. Se distribuye en formato ONNX y fue entrenado en una GPU AMD con stack ROCm, lo que resulta relevante para quienes buscan reproducir entrenamientos de RL en hardware no NVIDIA.

Su interés práctico es acotado pero específico: sirve como referencia de política entrenada para el entorno Microduck y como ejemplo de pipeline de RL (microduck_rl_unilab) ejecutable en ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (red neuronal no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de una política Microduck entrenada con `microduck_rl_unilab`, un framework de RL para MuJoCo. El algoritmo empleado es PPO (Proximal Policy Optimization), un método estándar de policy gradient con recorte de la ratio de probabilidades. El entrenamiento se realizó en una GPU AMD con ROCm, lo que constituye el rasgo diferenciador del repositorio frente a las políticas entrenadas habitualmente en CUDA.

No se especifican en la información disponible el número de capas, el ancho de las redes, el número de pasos de entrenamiento, la composición del dataset (en RL no hay dataset estático, sino rollouts del simulador) ni detalles sobre recompensas o currículos. Tampoco se indica si hubo técnicas adicionales como domain randomization o decodificación especulativa (no aplicable en este dominio).

## Capacidades

- Control de locomoción del robot Microduck: mapea 61 observaciones a 14 objetivos de posición articular.
- Ejecución a 50 Hz, adecuada para bucles de control en tiempo real.
- Formato ONNX, lo que facilita su despliegue en runtimes de inferencia ligeros (ONNX Runtime, etc.).
- Compatible con el entorno de evaluación Microduck Arena en el evento `hill-climb-1m5`.
- No dispone de capacidades de generación de texto, visión, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación en la Microduck Arena: la política puede cargarse directamente en el espacio de Hugging Face de Pollen Robotics para competir en el evento `hill-climb-1m5` y comparar su rendimiento con otras políticas del mismo entorno.
- Reproducción de entrenamientos en ROCm: sirve como referencia para validar que el pipeline `microduck_rl_unilab` funciona correctamente sobre GPUs AMD, algo poco documentado en la literatura de RL.
- Base para fine-tuning en simulación: al estar entrenada con PPO y disponible en ONNX, puede usarse como punto de partida para ajustar la política a variantes del robot o a terrenos distintos mediante nuevos ciclos de RL.
- Despliegue embebido en el robot real: el formato ONNX y la frecuencia de 50 Hz permiten integrar la política en un runtime ligero sobre la electrónica del Microduck para pruebas de sim-to-real.
- Estudio de políticas de locomoción: investigadores pueden inspeccionar la relación entre las 61 observaciones y los 14 objetivos articulares para analizar estrategias de marcha aprendidas.
- Benchmark de inferencia en hardware modesto: al ser una red de política pequeña (tamaño no disponible), es útil para medir latencias de ONNX Runtime en dispositivos de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es 0.0 GB y no se detallan parámetros; por la naturaleza de una política de control para un robot pequeño, se espera que sea muy reducida, pero no hay cifra confirmada).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU AMD con ROCm, pero no se especifica el modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato de pesos ONNX); el resto de runtimes no están documentados.
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas Microduck publicadas con la que comparar parámetros, contexto, rendimiento o licencia. La comparativa no está disponible.

## Limitaciones y advertencias

- Modelo de dominio muy específico (control robótico del Microduck); no es aplicable a tareas de lenguaje, visión ni propósito general.
- No se documentan sesgos, pero al ser una política entrenada en simulación, es previsible una brecha sim-to-real no cuantificada.
- Riesgo de alucinación no aplica; el riesgo relevante es el fallo de la política ante condiciones fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre el comportamiento del controlador en un robot físico.
- No se especifican los parámetros de la red ni el número de pasos de entrenamiento, lo que dificulta evaluar su reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-hill-dense2-rocm
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
