# alexhegit/microduck-hill-race-rocm

## Resumen

`alexhegit/microduck-hill-race-rocm` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit y orientada al evento `hill-climb-1m5` de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador de locomocion que recibe 61 observaciones y emite 14 objetivos de posicion articular a 50 Hz, empaquetado en formato ONNX para su despliegue en inferencia.

El modelo fue entrenado con PPO sobre MuJoCo mediante el proyecto `microduck_rl_unilab`, ejecutando el entrenamiento en una GPU AMD con ROCm. La model card lo identifica como una variante de `hill_race_v2` (reanudacion de `hill_race`, con banda de velocidad mas rapida) y reporta una puntuacion local de 1.381.

Su relevancia es acotada pero practica: sirve como referencia reproducible de entrenamiento de politicas de locomocion con PPO en hardware AMD ROCm, y como punto de partida para quien quiera participar en la Microduck Arena o reutilizar el pipeline de entrenamiento. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para control de robot (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion de 61 valores por paso) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Frecuencia de control | 50 Hz |
| Entrada | 61 observaciones |
| Salida | 14 objetivos de posicion articular |
| Algoritmo de entrenamiento | PPO sobre MuJoCo |
| Hardware de entrenamiento | GPU AMD con ROCm |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia interna de la red (numero de capas, anchura, funciones de activacion ni si es MLP o incluye componentes recurrentes). Lo que si se especifica es la interfaz de la politica: 61 observaciones de entrada y 14 objetivos de posicion articular de salida, evaluados a 50 Hz, lo que es coherente con un controlador de locomocion de un robot cuadrupedo o similar de pequeno tamano.

El entrenamiento se realizo con PPO (Proximal Policy Optimization) en el simulador MuJoCo, usando el codigo `microduck_rl_unilab` del repositorio rocPAI-Forge, y se ejecuto en una GPU AMD con ROCm. La model card indica que se trata de una reanudacion de `hill_race` con una banda de velocidad mas rapida (`hill_race_v2`) y reporta una puntuacion local de 1.381 en el evento `hill-climb-1m5`. No se especifican numero de pasos de entrenamiento, hiperparametros, composicion de dominios aleatorizados ni detalles del curriculum.

## Capacidades

- Control de locomocion del robot Microduck en el evento `hill-climb-1m5` de la Microduck Arena.
- Inferencia a 50 Hz con 61 observaciones de entrada y 14 salidas de posicion articular.
- Exportacion en ONNX para despliegue en entornos de inferencia compatibles con ONNX Runtime.
- Politica entrenada con PPO sobre MuJoCo, reutilizable como base para fine-tuning o reanudacion de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Participacion en la Microduck Arena: cargar la politica en el entorno de la competicion para el evento `hill-climb-1m5` y obtener la puntuacion reportada de 1.381 como referencia.
- Reproduccion de entrenamiento con ROCm: usar el repositorio `microduck_rl_unilab` y esta politica como checkpoint de partida para validar pipelines de PPO en GPU AMD.
- Fine-tuning de locomocion en pendiente: reanudar el entrenamiento desde este checkpoint para ajustar la banda de velocidad o la robustez ante terrenos irregulares.
- Evaluacion comparativa de politicas: servir como baseline frente a otras politicas del mismo evento para medir tiempo de ascenso y estabilidad.
- Despliegue en robot fisico: exportar la politica ONNX a un runtime embebido y ejecutarla a 50 Hz sobre el controlador del Microduck, siempre que la observacion y la accion coincidan con la interfaz esperada.
- Docencia y experimentacion en RL: ejemplo compacto de ciclo completo simulacion-entrenamiento-exportacion para cursos o talleres de aprendizaje por refuerzo aplicado a robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato de rendimiento es la puntuacion local de 1.381 en el evento `hill-climb-1m5`, sin desglose de metricas ni comparacion con otras politicas.

| Metrica | Valor |
|---|---|
| Puntuacion local en `hill-climb-1m5` | 1.381 |
| Frecuencia de control | 50 Hz |
| Entrada / salida | 61 observaciones / 14 objetivos articulares |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeno que cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una GPU AMD con ROCm, y la inferencia en ONNX Runtime puede ejecutarse en CPU, GPU NVIDIA (CUDA/TensorRT), GPU AMD (ROCm) o aceleradores edge.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano del artefacto, aunque no se publican requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, ROCm, DirectML), TensorRT y runtimes embebidos compatibles con ONNX.
- Latencia y throughput: no disponibles; la unica restriccion conocida es el ciclo de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de datos de otras politicas del mismo evento ni de sus especificaciones, por lo que la comparativa no esta disponible.

| Modelo | Parametros | Contexto / interfaz | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-hill-race-rocm` | no disponible | 61 obs / 14 acciones a 50 Hz | 1.381 en `hill-climb-1m5` (local) | apache-2.0 | Hugging Face |
| Otras politicas de Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no admite prompts de texto, razonamiento, codigo ni vision.
- La arquitectura interna y el numero de parametros no estan documentados, lo que dificulta auditar el comportamiento o estimar costes de inferencia.
- La puntuacion de 1.381 es local y no esta verificada en el ranking oficial del evento; puede no reproducirse en el entorno de evaluacion de la Arena.
- El modelo esta especializado en una tarea concreta (`hill-climb-1m5`); su transferencia a otros terrenos o eventos no esta demostrada.
- No se documentan dominios de aleatorizacion, robustez ante perturbaciones ni desempeno en robot fisico.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion de la comunidad ni soporte asociado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-hill-race-rocm
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
