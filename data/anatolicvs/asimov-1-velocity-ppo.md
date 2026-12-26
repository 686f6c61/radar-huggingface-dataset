# anatolicvs/asimov-1-velocity-ppo

## Resumen

Asimov 1 velocity PPO es una política de control para el robot humanoide open source Asimov 1 (25 articulaciones), desarrollada por el usuario anatolicvs y entrenada con refuerzo por proximidad de políticas (PPO) en el simulador mjlab, basado en MuJoCo. El modelo recibe como entrada una velocidad de referencia y devuelve una acción objetivo para cada articulación, es decir, resuelve la tarea de locomoción guiada por comandos: mantenerse de pie, caminar hacia delante, hacia atrás, desplazarse lateralmente y girar.

El interés de esta publicación, más allá del propio controlador, reside en que demuestra la transferibilidad de una receta de entrenamiento de locomoción a un cuerpo humanoide nuevo: se usan los términos de recompensa de la tarea de velocidad del G1 de mjlab para entrenar una política válida sobre Asimov 1. El modelo es exclusivamente simulado: no ha sido probado en el robot físico. Tiene un tamaño de red reducido (852 KB en ONNX para el actor, 5,2 MB para el checkpoint completo de RSL-RL) y no incorpora contexto lingüístico ni arquitectura transformer propiamente dicha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de control entrenada con PPO (actor-crítico; arquitectura exacta no disponible) |
| Parámetros totales | No disponible (peso del actor: 853,9 KB en ONNX; checkpoint completo: 5,2 MB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplicable (el modelo no procesa texto; ventana de observación de política no disponible) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones; se distribuye un ONNX y un checkpoint PyTorch) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (actor) y PyTorch/RSL-RL (`model_2999.pt`, con optimizador) |

## Arquitectura y entrenamiento

El modelo es una política de locomoción entrenada con PPO sobre el robot humanoide Asimov 1 de 25 articulaciones, dentro de mjlab (simulador de robótica construido sobre MuJoCo). La observación de entrada es una velocidad comandada y la salida es una acción objetivo por articulación; los términos de recompensa empleados son los de la tarea de velocidad del G1 de mjlab. El entrenamiento se realizó en una NVIDIA L40S, con 4096 robots en paralelo, 3000 iteraciones, semilla 42 y una duración de 1519 segundos. No se documenta el número de tokens (no aplica), la composición del dataset (se simula en línea) ni técnicas de RLHF o DPO.

Los detalles de arquitectura de la red actor-crítico, número de capas, dimensiones y funciones de activación no están disponibles. El archivo `model_2999.pt` contiene el checkpoint RSL-RL con el optimizador, lo que permite reanudar el entrenamiento, mientras que el archivo ONNX contiene únicamente el actor, pensado para inferencia. El modelo se entrenó sin retardo de acción, sin fricción de motor y sin límite par-velocidad.

## Capacidades

- Control de locomoción con comando de velocidad: posición de pie, avance, retroceso, desplazamiento lateral y giro.
- Generación de objetivos por articulación para las 25 articulaciones del humanoide Asimov 1.
- Robustez en simulación: 0 caídas de 64 robots en ventanas de 10 segundos en todos los comandos evaluados (stand, forward 0.5, forward 0.8, backward 0.5, left 0.5 y turn 0.5).
- Superación de la línea base de acción nula: con acción cero caen entre 56 y 61 de 64 robots, frente a 0 con la política entrenada.
- Rango de velocidad efectivo limitado: se alcanzan 0,425 m/s con comando de 0,5 m/s, 0,695 m/s con comando de 0,8 m/s, −0,417 m/s en retroceso, 0,390 m/s lateral y 0,330 rad/s de giro.
- No soporta texto, visión, audio, tool calling ni razonamiento de múltiples pasos; es un controlador puramente numérico.

## Casos de uso

- Investigación en transferencia de recetas de locomoción: entrenar la política sobre Asimov 1 con los hiperparámetros de la tarea G1 permite cuantificar cuánto del recetario se transfiere a un cuerpo humanoide distinto, algo relevante para quienes desarrollan controladores de robots open source.
- Línea base para futuros controladores: los resultados de 0 caídas en 64 robots y las velocidades alcanzadas sirven como referencia reproducible (semilla 42, configuración publicada) para comparar nuevas políticas de locomoción sobre el mismo banco MuJoCo.
- Reanudación de entrenamiento con RSL-RL: el checkpoint `model_2999.pt` incluye el optimizador, de modo que se puede continuar el entrenamiento con modificaciones de recompensa, por ejemplo para corregir el fallo con comandos débiles (0,3 m/s).
- Evaluación en bucle cerrado en simulación: integrar el actor ONNX en un pipeline de MuJoCo/mjlab para probar misiones de desplazamiento con comandos de velocidad variables, giros y cambios de dirección en 64 entornos paralelos.
- Estudio de robustez ante limitaciones de actuación: al haberse entrenado sin retardo de acción, sin fricción y sin límite par-velocidad, este modelo sirve como punto de partida para medir la degradación al activar esas restricciones en simulación antes de pasar al robot físico.
- Generación de datos de locomoción sintética: con 4096 robots en paralelo, la política puede usarse para grabar trayectorias de pie y caminata que alimenten el entrenamiento de modelos de imitación o de percepción.

## Benchmarks y rendimiento

Resultados en simulación publicados por el autor (64 robots, 10 segundos por comando):

| Comando | Caídas | Velocidad alcanzada | Caídas con acción cero |
|---|---|---|---|
| Stand | 0 de 64 | 0,0 m/s | 57 de 64 |
| Avance 0,5 m/s | 0 de 64 | 0,425 m/s | 61 de 64 |
| Avance 0,8 m/s | 0 de 64 | 0,695 m/s | 60 de 64 |
| Retroceso 0,5 m/s | 0 de 64 | −0,417 m/s | 60 de 64 |
| Lateral 0,5 m/s | 0 de 64 | 0,390 m/s | 59 de 64 |
| Giro 0,5 rad/s | 0 de 64 | 0,330 rad/s | 56 de 64 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este tipo de modelo).

## Requisitos de hardware

- El actor ONNX ocupa 853,9 KB y el checkpoint completo 5,2 MB: la inferencia es muy ligera y cabe en CPU moderna o en cualquier GPU consumer.
- GPU recomendadas para entrenamiento: el autor usó una NVIDIA L40S con 4096 robots en paralelo, 3000 iteraciones y 1519 segundos de cómputo. No se dispone de estimaciones para A100, H100 o RTX 4090.
- Cabe en GPU consumer para inferencia; para reanudar entrenamiento a escala de 4096 entornos se requerirá una GPU de datos con memoria suficiente (dato concreto no disponible).
- Opciones de despliegue: ONNX Runtime para el actor en inferencia, RSL-RL para reanudar el entrenamiento, y mjlab/MuJoCo como entorno de simulación. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ya que no aplican a un controlador numérico.
- Latencia y throughput de inferencia no disponibles; el coste está dominado por la física del simulador, no por la red.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Comando evaluado | Licencia | Enlace |
|---|---|---|---|---|---|
| Asimov 1 velocity PPO (este) | Política de locomoción humanoide | ONNX 853,9 KB / checkpoint 5,2 MB | Hasta 0,8 m/s y 0,5 rad/s; 0 caídas de 64 | Apache-2.0 | Hugging Face |
| Digit V3 velocity flat PPO | Política de locomoción bípedo | No disponible | Sigue comando de velocidad | No disponible | https://huggingface.co/anatolicvs/digit-v3-velocity-flat-ppo |
| G1 Dex3 walking policy | Política de caminata con carga | No disponible | Caminar y transportar carga | No disponible | https://huggingface.co/anatolicvs/g1-dex3-walking-policy |

No se dispone de parámetros de contexto ni de comparativas detalladas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente simulado: no ha sido probado en el robot físico Asimov 1.
- Fallo con comandos débiles: la política se queda quieta cuando el comando es solo de 0,3 m/s.
- Condiciones de entrenamiento simplificadas: no se modelaron retardo de acción, fricción de motor ni límite par-velocidad, por lo que el rendimiento en el robot real puede degradarse.
- No se documentan sesgos, pero tampoco mecanismos de seguridad ni límites de torque aplicados en inferencia.
- Los idiomas no aplican: el modelo no procesa lenguaje.
- Licencia Apache-2.0 para este modelo; el modelo del robot Asimov 1 usado en entrenamiento es CERN-OHL-S-2.0 y mjlab es Apache-2.0, por lo que cualquier redistribución del robot o del entorno debe respetar esas licencias.
- El repositorio declara 0 descargas y 0 likes, por lo que no existe validación comunitaria externa.
- El número de parámetros y la arquitectura detallada de la red no están documentados, lo que complica reproducir la configuración sin recurrir al código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/asimov-1-velocity-ppo
- Código y lección del autor: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/asimov_1
- Réplica en Kaggle: https://www.kaggle.com/models/aytacozkan/asimov-1-velocity-ppo
- Robot Asimov 1 (CERN-OHL-S-2.0): https://github.com/menloresearch/asimov-1
- Simulador mjlab (Apache-2.0): https://github.com/mujocolab/mjlab
- Modelo comparable Digit V3: https://huggingface.co/anatolicvs/digit-v3-velocity-flat-ppo
- Modelo comparable G1 Dex3: https://huggingface.co/anatolicvs/g1-dex3-walking-policy
