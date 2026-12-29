# anatolicvs/x2-gate-ppo

## Resumen

X2 Gate PPO es una politica de aprendizaje por refuerzo (PPO) que controla un cuadricoptero Skydio X2 simulado en MuJoCo para atravesar tres puertas en un circuito. Lo desarrolla anatolicvs y se publica en Hugging Face con licencia Apache-2.0. No es un modelo de lenguaje, sino una red neuronal pequena (MLP de 2 capas de 128 unidades, 23.140 parametros) que recibe una observacion de 46 valores y emite una accion de 4 valores (empuje colectivo y velocidades angulares del cuerpo, CTBR) a 50 Hz.

El problema que resuelve es el control de vuelo agresivo en carreras de drones: un controlador PID clasico tiene dificultades con incertidumbre en masa, inercia, empuje, latencia, viento y ruido de sensores. La politica se entrena en dos etapas (trayectoria fija y luego trayectorias y condiciones aleatorias) y se evalua en un conjunto de 256 episodios con perturbaciones no vistas en entrenamiento, donde alcanza un 78,9 % de exito frente al 40,2 % del PID de referencia.

Es relevante ahora porque demuestra, con artefactos reproducibles (ONNX, safetensors, configuracion y test held-out publicados), que una politica PPO ligera puede superar a un controlador clasico en condiciones perturbadas, aunque solo en simulacion: la politica nunca ha volado un dron real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa) de 2 capas de 128 unidades con activacion LeakyReLU 0.2; este archivo contiene el actor (media de la Gaussiana) |
| Parametros totales | 23.140 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es un vector de 46 valores por paso) |
| Tipos de cuantizacion | no disponible (exportado en ONNX, opset 17, float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `policy_b1.onnx`), safetensors (`model.safetensors`) y JSON de configuracion (`config.json`, `io_spec.json`, `parity.json`, `heldout.json`) |

## Arquitectura y entrenamiento

La politica es una MLP de 2 capas de 128 unidades con LeakyReLU de pendiente 0.2 que implementa el actor de un agente PPO. La entrada `obs` tiene forma (batch, 46) y la salida `action` tiene forma (batch, 4), en el rango [-1, 1]. La normalizacion de observaciones (`obs_mean`, `obs_var`) esta incluida dentro del grafo ONNX. La politica emite empuje colectivo y velocidades angulares del cuerpo (CTBR) a 50 Hz; un controlador de tasa y el mezclador del X2 los convierten en empujes de los cuatro rotores a 250 Hz, segun `physics.py` y `x2_gate_env.py`.

El entrenamiento sigue PPO en dos etapas: la etapa A con trayectoria fija y condiciones nominales, y la etapa B con trayectorias y condiciones aleatorias. En total son 100.024.320 pasos de politica a 50 Hz (ambas etapas), con semilla 0. El simulador es MuJoCo 4.1.0 con el modelo Skydio X2 de MuJoCo Menagerie (commit `526cc49`, Apache-2.0). No se mencionan RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Control de vuelo de un cuadricoptero simulado (Skydio X2) mediante acciones CTBR a 50 Hz.
- Navegacion por un circuito de tres puertas con trayectorias aleatorias rotadas.
- Robustez frente a incertidumbre simulada: masa, inercia, empuje, retardo de motores, arrastre de rotores, latencia, viento y ruido de sensores variados por episodio.
- Ejecucion determinista con la media de la Gaussiana (el archivo contiene el actor; `log_std` esta en `model.safetensors`).
- Inferencia en ONNX Runtime (CPUExecutionProvider) sin dependencias de PyTorch en tiempo de ejecucion.
- No tiene capacidades de generacion de texto, vision, tool calling, agentes ni multilingues: no es un modelo de lenguaje.

## Casos de uso

- Control de vuelo en simulacion para investigacion en robotica: la politica se carga en ONNX Runtime junto con `x2_gate_env.py` y `physics.py` para reproducir el test held-out de 256 episodios y comparar con el baseline PID.
- Desarrollo de controladores de carreras de drones: sirve como referencia PPO (78,9 % de exito, 2,15 s de vuelta) frente a controladores clasicos (40,2 % con PID) antes de trasladar ideas a un dron real.
- Estudio de dominio aleatorizado (domain randomization): el modelo permite analizar el efecto de la etapa A y la etapa B en la robustez, con resultados publicados por semilla (A+B: 78,0 %; B desde cero: 85,9 %).
- Banco de pruebas de robustez: el conjunto held-out incluye masa, inercia, empuje, latencia, viento y ruido de sensores, lo que permite evaluar politicas bajo perturbaciones controladas.
- Material docente y aprendizaje: el repositorio `anatolicvs/intelligentmachinevision` y el notebook de Colab permiten ejecutar la evaluacion sin infraestructura local.
- Integracion como componente en un pipeline de simulacion: al ser un grafo ONNX de 23.140 parametros, se puede incrustar en bucles de simulacion en Python o C++ con coste computacional minimo.
- Comparacion con percepcion: combinable con los modelos del mismo autor para la deteccion de puertas (`drone-gate-keypoint-nets`) y el circuito grabado (`x2-gates-epiflow`) en estudios de navegacion.

## Benchmarks y rendimiento

Resultados del test held-out `heldout_v1` (256 trayectorias rotadas aleatorias, 95 % de intervalo de confianza; las filas de brazos son la media de 3 semillas con n = 3 x 256 episodios):

| Politica | Exito | Choque | Puertas pasadas (de 3) | Tiempo de vuelta (s) |
|---|---|---|---|---|
| Esta politica | 78,9 % [73,5; 83,5] | 21,1 % [16,5; 26,5] | 2,66 [2,56; 2,75] | 2,15 [2,12; 2,17] |
| Baseline PID | 40,2 % [34,4; 46,3] | 59,8 % [53,7; 65,6] | 2,00 | 4,91 |
| Solo A, en S_A (3 semillas) | 4,4 % [1,5; 7,4] | 95,6 % | 0,80 | 2,07 |
| Solo A, en S_A + S_B (3 semillas) | 5,2 % [0,6; 9,8] | 94,8 % | 0,77 | 1,97 |
| A y luego B (3 semillas) | 78,0 % [76,0; 80,0] | 22,0 % | 2,67 | 2,18 |
| B desde cero (3 semillas) | 85,9 % [79,2; 92,7] | 14,1 % | 2,83 | 1,79 |
| B desde cero, en S_A (3 semillas) | 81,4 % [74,8; 88,0] | 18,6 % | 2,76 | 1,81 |

Diferencias con bootstrap pareado: "A y luego B" menos "B desde cero" = -7,9 puntos de exito [-11,2; -4,7]; "A y luego B" menos "B desde cero en S_A" = -3,4 puntos de exito [-6,5; -0,1].

En la pista fija rotada sin perturbaciones (`nominal_fixed_v1`, un episodio determinista), esta politica se estrella tras 2 puertas; las politicas de la etapa A terminan esa pista en 1,84 a 1,94 s. No hay benchmarks de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable (23.140 parametros en float32, aproximadamente 90 KB de pesos); cabe en CPU.
- GPU recomendadas: no se requieren; cualquier CPU con ONNX Runtime es suficiente. Se ha publicado un notebook de Colab para la evaluacion.
- Cabe en cualquier GPU de consumo y en CPU; no hay requisitos especificos documentados.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider segun el ejemplo de la model card), PyTorch para cargar `model.safetensors`, y el entorno de simulacion MuJoCo 4.1.0 con el modelo Skydio X2 de MuJoCo Menagerie. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la unica frecuencia documentada es la del bucle de control (50 Hz para la politica, 250 Hz para el controlador de tasa y el mezclador). El archivo `parity.json` reporta la diferencia maxima absoluta de accion entre PyTorch, onnxruntime y NumPy.

## Comparativa con modelos similares

No hay alternativas directamente comparables en la informacion disponible. La model card compara frente a un baseline PID y frente a variantes de entrenamiento del mismo experimento (solo A, A+B, B desde cero), pero no frente a otros modelos publicados de control de cuadricopteros. Se incluye la comparacion frente al baseline PID:

| Politica | Parametros | Exito en held-out | Tiempo de vuelta (s) | Licencia |
|---|---|---|---|---|
| X2 Gate PPO (esta) | 23.140 | 78,9 % | 2,15 | Apache-2.0 |
| Baseline PID | no disponible | 40,2 % | 4,91 | no disponible |

## Limitaciones y advertencias

- Solo simulacion: la model card indica explicitamente que la politica nunca ha volado un dron real.
- El modelo del X2 no incluye caida de bateria, aerodinamica de helices mas alla del arrastre lineal ni sesgo de sensores.
- La observacion contiene las esquinas reales de las puertas con ruido; un dron real necesitaria un stack de percepcion que las estime.
- Las condiciones de entrenamiento cubren los rangos del test; viento por encima de 3 m/s y latencia por encima de 40 ms quedan fuera de rango.
- En la pista fija sin perturbaciones (`nominal_fixed_v1`) la politica se estrella tras 2 puertas, mientras que las politicas de la etapa A la completan en 1,84 a 1,94 s: es mas robusta a perturbaciones que a la trayectoria nominal fija.
- La combinacion A+B rinde peor que B desde cero (-7,9 puntos de exito), por lo que el preentrenamiento en la etapa A no es aconsejable segun estos datos.
- Riesgo de alucinacion y sesgos: no aplica como modelo de lenguaje, pero existe riesgo de fallo de control fuera de la distribucion de entrenamiento (viento, latencia, masas fuera de rango).
- Licencia Apache-2.0: permite uso comercial, modificacion y distribucion con las obligaciones habituales de atribucion y aviso de cambios. El modelo Skydio X2 de MuJoCo Menagerie tambien es Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/x2-gate-ppo
- Kaggle: https://www.kaggle.com/models/aytacozkan/x2-gate-ppo
- Codigo y leccion: https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/drone_mujoco/rl
- Notebook de evaluacion en Colab: https://colab.research.google.com/github/anatolicvs/intelligentmachinevision/blob/main/integrations/drone_mujoco/rl/kaggle/notebooks/x2-gate-ppo-evaluate.ipynb
- Modelo relacionado (circuito grabado): https://huggingface.co/anatolicvs/x2-gates-epiflow
- Modelo relacionado (esquinas de puerta): https://huggingface.co/anatolicvs/drone-gate-keypoint-nets
