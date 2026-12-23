# anatolicvs/asimov-1-velocity-ppo

## Resumen

Asimov 1 velocity PPO es una política de control por refuerzo (reinforcement learning) para el robot humanoide open source Asimov 1, que cuenta con 25 articulaciones. La política recibe como entrada una velocidad comandada (avance, retroceso, lateral o giro) y devuelve como salida un objetivo de posición o par para cada articulación. Ha sido entrenada con PPO en el simulador mjlab (basado en MuJoCo) por el autor anatolicvs, y se distribuye bajo licencia Apache 2.0.

El modelo es relevante porque proporciona una línea base reproducible y ligera (6,1 MB en total, con un actor ONNX de 853,9 KB y un checkpoint RSL-RL de 5,2 MB) para locomoción de humanoides en simulación. En las pruebas publicadas con 64 robots en paralelo durante 10 segundos, la política no sufre ninguna caída en los comandos evaluados (reposo, avance a 0,5 y 0,8 m/s, retroceso, desplazamiento lateral y giro), mientras que una acción nula provoca entre 56 y 61 caídas de 64. Es un artefacto de investigación en simulación: no se ha validado en el robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control motor (actor ONNX); entrenada con PPO mediante RSL-RL sobre mjlab/MuJoCo |
| Parametros totales | No disponible (el actor ONNX ocupa 853,9 KB; el checkpoint completo con optimizador ocupa 5,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control por paso de simulación, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (actor), PyTorch `.pt` (checkpoint RSL-RL con optimizador), YAML de configuración (`agent.yaml`, `env.yaml`) |

## Arquitectura y entrenamiento

La política es un actor de red neuronal que mapea un comando de velocidad a objetivos por articulación para el humanoide Asimov 1 de 25 articulaciones. Se entrenó con Proximal Policy Optimization (PPO) en mjlab, el framework de entrenamiento de refuerzo sobre MuJoCo. El entrenamiento se ejecutó en una única NVIDIA L40S con 4096 robots en paralelo, 3000 iteraciones, semilla 42 y una duración de 1519 segundos. Los términos de recompensa son los de la tarea de velocidad del robot G1 de mjlab.

El repositorio incluye el checkpoint `model_2999.pt` de RSL-RL con el estado del optimizador, lo que permite reanudar el entrenamiento, y un archivo ONNX que contiene únicamente el actor para inferencia. La configuración del entorno y del agente se distribuye en `params/env.yaml` (50,7 KB) y `params/agent.yaml` (1,3 KB), y `backup.json` lista el SHA-256 de cada archivo. No se aplicaron retrasos de acción, fricción de motor ni límites de par-velocidad durante el entrenamiento.

## Capacidades

- Control de locomoción bípeda en simulación para el humanoide Asimov 1 (25 articulaciones).
- Seguimiento de comandos de velocidad: reposo, avance, retroceso, desplazamiento lateral y giro.
- Salida de objetivos por articulación a partir de un comando de velocidad.
- Inferencia mediante ONNX (solo actor) o carga del checkpoint RSL-RL para continuar entrenamiento.
- No dispone de generación de texto, visión, tool calling, capacidades de agente ni multilingüismo, al no ser un modelo de lenguaje.
- No se ha validado en el robot físico; el alcance es exclusivamente simulación.

## Casos de uso

- Investigación en locomoción de humanoides: servir como línea base reproducible para comparar algoritmos de RL (PPO, SAC, etc.) sobre el mismo robot y tarea de velocidad, gracias a la configuración completa incluida en el repositorio.
- Reanudación y ajuste fino de entrenamiento: el checkpoint `model_2999.pt` incluye el optimizador, por lo que se puede continuar el entrenamiento con RSL-RL y modificar recompensas o dominio de simulación.
- Despliegue de inferencia ligera en simulación: el actor ONNX de 853,9 KB permite ejecutar la política en bucles de control de tiempo real dentro de MuJoCo o mjlab sin dependencias de PyTorch.
- Evaluación de robustez ante comandos: usar las pruebas publicadas (64 robots, 10 s) como protocolo para medir tasas de caída y velocidad alcanzada bajo distintos comandos.
- Estudio de brechas sim-a-real: analizar las limitaciones conocidas (sin retraso de acción, sin fricción de motor, sin límite de par-velocidad) para diseñar experimentos de transferencia al robot físico Asimov 1.
- Docencia y formación en RL para robótica: el tamaño reducido del artefacto y la disponibilidad de configuración y código facilitan reproducir el pipeline completo en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (64 robots en paralelo, 10 segundos de simulación):

| Comando | Caidas | Velocidad alcanzada | Caidas con accion nula |
|---|---|---|---|
| stand | 0 de 64 | 0,0 m/s | 57 de 64 |
| forward 0,5 m/s | 0 de 64 | 0,425 m/s | 61 de 64 |
| forward 0,8 m/s | 0 de 64 | 0,695 m/s | 60 de 64 |
| backward 0,5 m/s | 0 de 64 | -0,417 m/s | 60 de 64 |
| left 0,5 m/s | 0 de 64 | 0,390 m/s | 59 de 64 |
| turn 0,5 rad/s | 0 de 64 | 0,330 rad/s | 56 de 64 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a una política de control) en la información disponible.

## Requisitos de hardware

- Inferencia: el actor ONNX ocupa 853,9 KB, por lo que la huella de memoria es mínima y puede ejecutarse en CPU; el coste real lo determina el simulador MuJoCo/mjlab, no la política.
- Entrenamiento: se realizó en una única NVIDIA L40S con 4096 robots en paralelo durante 1519 segundos (3000 iteraciones).
- GPU recomendadas: no disponible de forma explícita; el entrenamiento de referencia usó una NVIDIA L40S. No se especifican requisitos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: no disponible (no se publican requisitos mínimos de VRAM).
- Opciones de despliegue: inferencia con ONNX Runtime (actor) o carga del checkpoint RSL-RL en PyTorch dentro de mjlab/MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, no aplicables a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas en la información disponible. Como referencia contextual, la model card indica que los términos de recompensa provienen de la tarea de velocidad del robot G1 de mjlab, pero no se ofrecen métricas comparativas entre ambas políticas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asimov 1 velocity PPO | No disponible (actor ONNX 853,9 KB) | No aplica | 0 caídas de 64 en los 6 comandos evaluados | Apache-2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo simulación: la política no se ha probado en el robot físico Asimov 1.
- El entrenamiento no incluyó retraso de acción, fricción de motor ni límites de par-velocidad, lo que reduce la fidelidad respecto al hardware real.
- La política permanece quieta cuando el comando es de solo 0,3 m/s.
- La velocidad alcanzada es inferior a la comandada en todos los casos (por ejemplo, 0,425 m/s para un comando de 0,5 m/s y 0,695 m/s para 0,8 m/s).
- No se han documentado sesgos, riesgos de alucinación ni limitaciones de idioma, al no ser un modelo de lenguaje.
- Licencia Apache-2.0 para el artefacto, pero el modelo del robot Asimov 1 usado en el entrenamiento está bajo CERN-OHL-S-2.0 y mjlab bajo Apache-2.0; conviene revisar ambas licencias antes de un uso derivado.
- No se especifican requisitos de VRAM ni latencias, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/asimov-1-velocity-ppo
- Código de integración: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/asimov_1
- Robot Asimov 1 (CERN-OHL-S-2.0): https://github.com/menloresearch/asimov-1
- mjlab (Apache-2.0): https://github.com/mujocolab/mjlab
