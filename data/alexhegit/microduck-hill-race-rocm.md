# alexhegit/microduck-hill-race-rocm

## Resumen

Microduck hill-race-rocm es una politica de control para un robot caminante cuadrupedo (Microduck) desarrollada por el usuario alexhegit y publicada en Hugging Face. No se trata de un modelo de lenguaje, sino de una red neuronal de control motor entrenada con aprendizaje por refuerzo (PPO) sobre el simulador fisico MuJoCo, y exportada en formato ONNX para su despliegue. Su proposito es generar consignas de posicion articular a 50 Hz a partir de 61 observaciones del estado del robot.

El modelo esta especializado en la prueba de arena `hill-climb-1m5` de la Microduck Arena, una competicion de robots caminantes organizada por Pollen Robotics. La model card indica que se entreno en una GPU AMD con el stack ROCm, y que se realizo un remapeo de la politica `model_14249` desde el rango de arena 0.15-1.0 hacia 1.6-2.4, con un tiempo local de 1.394 s y una puntuacion de 5 sobre 5.

Es relevante en el contexto de la robotica open source y del aprendizaje por refuerzo aplicado a locomotion, porque demuestra un flujo completo de entrenamiento en simulacion, exportacion a ONNX y participacion en una arena estandarizada, todo con licencia Apache 2.0. El repositorio es de tamano practicamente nulo (0.0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control motor (entrenada con PPO); topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 61 observaciones) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe una politica de control que recibe 61 observaciones y emite 14 objetivos de posicion articular a una frecuencia de 50 Hz. El entrenamiento se realizo con PPO (Proximal Policy Optimization) sobre MuJoCo, utilizando el repositorio `microduck_rl_unilab` del proyecto rocPAI-Forge, y se ejecuto en una GPU AMD con ROCm. No se especifica el numero de parametros de la red, la composicion de las capas ni el volumen total de pasos de entrenamiento.

El artefacto publicado corresponde a una politica concreta (`model_14249`) que fue remapeada desde el rango de la arena 0.15-1.0 al rango 1.6-2.4, lo que sugiere un ajuste de escala de las consignas o de las condiciones del entorno de competicion. El resultado reportado es un tiempo local de 1.394 s con 5 de 5 intentos validos en la prueba `hill-climb-1m5`. No se detalla si hubo tecnicas adicionales como domain randomization, curriculum learning o reward shaping.

## Capacidades

- Control de locomotion cuadrupeda: genera 14 consignas de posicion articular a partir de 61 observaciones del estado del robot.
- Ejecucion en tiempo real: disenado para operar a 50 Hz, frecuencia tipica de los bucles de control de robots caminantes.
- Despliegue via ONNX: el formato de exportacion permite inferencia en runtimes estandar (ONNX Runtime) y en hardware heterogeneo.
- Especializacion en ascenso de colinas: la politica esta ajustada a la prueba `hill-climb-1m5` de la Microduck Arena.
- Compatibilidad con el ecosistema Microduck Arena de Pollen Robotics para evaluacion estandarizada.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, vision, tool calling ni agentes.
- No dispone de capacidades multilingues.

## Casos de uso

- Evaluacion en la Microduck Arena: la politica puede enviarse directamente al space `hill-climb-1m5` para medir su rendimiento frente a otras politicas en condiciones estandarizadas.
- Baseline para investigacion en RL: sirve como punto de partida reproducible para comparar variantes de PPO, recompensas o arquitecturas en el mismo entorno MuJoCo.
- Validacion de pipelines ROCm: al haberse entrenado en GPU AMD con ROCm, es util para verificar flujos de entrenamiento e inferencia en hardware AMD dentro de proyectos de robotica.
- Despliegue embebido con ONNX Runtime: el modelo ONNX puede integrarse en un bucle de control a 50 Hz en una placa o computadora de a bordo que soporte ONNX Runtime.
- Docencia en robotica y RL: un repositorio pequeno y una arena publica facilitan reproducir el ciclo completo de entrenamiento, evaluacion y envio de resultados.
- Pruebas de sima a real: la politica puede usarse como candidata para transferencia a un Microduck fisico, verificando primero el comportamiento en simulacion y luego en hardware.
- Comparacion de estrategias de remapeo: el ajuste de rango 0.15-1.0 a 1.6-2.4 documentado en la model card puede estudiarse como caso de adaptacion de politicas entre entornos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo local en `hill-climb-1m5` | 1.394 s |
| Intentos validos | 5 de 5 |
| Remapeo de rango | 0.15-1.0 a 1.6-2.4 |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, por lo que el modelo ONNX es de tamano muy reducido y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una GPU AMD con ROCm, y la inferencia puede ejecutarse en CPU o en GPU de gama baja.
- Cabe en GPU consumer: si, dado el tamano minimo del artefacto; no se detalla el modelo concreto.
- Opciones de despliegue: ONNX Runtime (formato nativo), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el tiempo de recorrido en la prueba (1.394 s), no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-race-rocm | Politica RL para locomotion (ONNX) | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Otras politicas de la Microduck Arena | Politicas RL para locomotion | no disponible | no aplica | variable | Hugging Face Spaces |
| Politicas de locomotion cuadrupeda de referencia (p. ej. familias open source de RL para cuadrupedos) | Politicas RL | no disponible | no aplica | variable | Repositorios publicos |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: la politica esta ajustada a la prueba `hill-climb-1m5` y al remapeo de rango documentado; su comportamiento fuera de ese entorno no esta validado.
- Sin datos de robustez: no se documenta domain randomization ni pruebas de sima a real, por lo que la transferencia a un robot fisico es incierta.
- Sin informacion sobre sesgos: al no procesar lenguaje ni datos humanos, no aplican sesgos linguisticos, pero tampoco se documentan sesgos de simulacion.
- Riesgo de sobreajuste al simulador: el rendimiento reportado (1.394 s, 5/5) procede de evaluacion local y no de una validacion independiente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Sin documentacion de la topologia de red ni de los hiperparametros de entrenamiento, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-hill-race-rocm
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento (rocPAI-Forge): https://github.com/rocPAI-Forge/microduck_rl_unilab
