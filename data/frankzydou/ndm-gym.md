# frankzydou/ndm-gym

## Resumen

NDM Gym weights es un repositorio de pesos entrenados del proyecto NDM Gym (Neural Dynamics Model Gym), un framework de investigacion para control robótico basado en world models. El repositorio lo publica el autor frankzydou en Hugging Face y contiene checkpoints de politicas de control y world models para tareas de motion tracking en el robot humanoide Unitree G1 (29 grados de libertad) sobre el conjunto de clips LAFAN1 (40 clips).

El contenido principal son los resultados del benchmark G1 / LAFAN1 motion tracking, con 19 ejecuciones que cubren dos algoritmos (SuperTrack y SuperMimic) y dos arquitecturas de world model (MLP y RigidFormer). Cada checkpoint incluye la politica (`pi`, 9,1 M de parametros) y el world model asociado (MLP de 8,8 M de parametros o RigidFormer de 0,88 M), junto con los argumentos de entrenamiento y metadatos de la ejecucion.

Es relevante para investigadores en robotica y aprendizaje por refuerzo basado en modelos, ya que publica los pesos exactos detras de los resultados del leaderboard del proyecto y facilita la reproducibilidad y la comparacion con otros metodos de world models en control de humanoides. No es un modelo de lenguaje ni tiene capacidades de generacion de texto: es un conjunto de checkpoints de politicas y modelos dinamicos para simulacion y control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica MLP (TrackingPolicy) + world model MLP o RigidFormer (transformer geometrico) |
| Parametros totales | Politica: 9,1 M; world model MLP: 8,8 M; world model RigidFormer: 0,88 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de control) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | ndm-gym-weights (licencia personalizada, enlazada en LICENSE) |
| Formato de pesos | PyTorch `.pt` (cargables con `torch.load` y `weights_only=True`) |

## Arquitectura y entrenamiento

Cada ejecucion combina una politica de seguimiento de movimiento (`TrackingPolicy`, MLP de 9,1 M de parametros) con un world model que predice la dinamica del entorno. Se evaluan dos world models: un MLP de tres capas de 1.024 unidades (2,3 M de parametros en la configuracion `-accurate`) y RigidFormer, una arquitectura basada en transformer con sesgo geometrico de 0,88 M de parametros. En SuperMimic el world model es semi-implicito (`--wm_structured`).

El entrenamiento se realiza en simulacion sobre el Unitree G1 (29 DoF) con los 40 clips de LAFAN1, durante 3 horas en una unica A100 por ejecucion. Las configuraciones `-accurate` aplican un decaimiento coseno del learning rate a lo largo de las 3 horas y alcanzan entre 63.200 y 67.208 iteraciones, frente a las 10.694-13.688 iteraciones de las configuraciones estandar. Los checkpoints no incluyen estados de optimizador, por lo que no permiten reanudar el entrenamiento.

## Capacidades

- Seguimiento de movimiento (motion tracking) en el humanoide Unitree G1 de 29 grados de libertad sobre los 40 clips de LAFAN1.
- Control de politica entrenada por aprendizaje por refuerzo basado en world models (SuperTrack y SuperMimic).
- Prediccion de dinamica mediante world model (MLP o RigidFormer) para planificacion y evaluacion offline.
- Evaluacion de robustez frente a perturbaciones: empujes en la raiz de 1 m/s y 2 m/s cada 2 s.
- Grabacion de transiciones para benchmarks offline de world models (`ndm_gym.wmbench.collect`).
- Exportacion de videos de evaluacion (`--record` y `tools/compare_videos.py`).
- No soporta generacion de texto, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del leaderboard: cargar los checkpoints `-accurate` y ejecutar `ndm-eval` para verificar las metricas publicadas (retorno normalizado, MPJPE, error de angulo articular) con las semillas 7, 8 y 9.
- Comparacion de world models: evaluar MLP frente a RigidFormer sobre las mismas ventanas de replay grabadas con la politica `supertrack-mlp-recording/seed7.pt`, midiendo el coste computacional frente a Steel.
- Investigacion en control de humanoides: usar las politicas SuperTrack y SuperMimic como linea base para nuevos algoritmos de RL basado en modelos sobre el Unitree G1.
- Estudio de robustez ante perturbaciones: analizar el porcentaje de clips fallidos bajo empujes de 1 y 2 m/s para caracterizar la estabilidad de cada algoritmo.
- Generacion de datos offline para entrenamiento de world models: recolectar transiciones con `python -m ndm_gym.wmbench.collect` a partir de la politica de grabacion.
- Analisis de ablated configurations: comparar configuraciones estandar (12.000-13.700 iteraciones) frente a `-accurate` (63.000-67.000 iteraciones) para estudiar el efecto del presupuesto de entrenamiento.
- Validacion de pipelines de simulacion: integrar los checkpoints en el entorno `ndm-gym` para pruebas de regresion de controladores antes de desplegar en hardware.

## Benchmarks y rendimiento

World model MLP, configuraciones seleccionadas (semillas 1-3, media ± desviacion tipica):

| Metrica | SuperTrack | SuperMimic |
|---|---|---|
| Retorno normalizado | 0,832 ± 0,009 | 0,824 ± 0,013 |
| Clips fallidos (de 40) | 0,9 ± 0,8 | 1,2 ± 1,2 |
| MPJPE relativo a la raiz (mm) | 20,0 ± 0,7 | 28,4 ± 0,5 |
| Error de angulo articular (grados) | 2,32 ± 0,06 | 4,89 ± 0,03 |
| Clips fallidos con empujes de 1 m/s cada 2 s | 7,7 ± 2,3 | 1,7 ± 0,6 |
| Clips fallidos con empujes de 2 m/s cada 2 s | 24,7 ± 1,2 | 9,3 ± 1,2 |

World model RigidFormer, configuraciones finales con todas las opciones de velocidad (semillas 7-9):

| Metrica | SuperTrack-RF | SuperMimic-RF |
|---|---|---|
| Retorno normalizado | 0,832 ± 0,003 | 0,804 ± 0,007 |
| Clips fallidos (de 40) | 0,4 ± 0,5 | 0,8 ± 0,4 |
| MPJPE relativo a la raiz (mm) | 21,0 ± 1,3 | 33,1 ± 0,5 |
| Error de angulo articular (grados) | 2,24 ± 0,05 | 6,05 ± 0,62 |
| Clips fallidos con empujes de 1 m/s cada 2 s | 5,3 ± 1,2 | 1,3 ± 0,6 |
| Clips fallidos con empujes de 2 m/s cada 2 s | 24,3 ± 3,1 | 9,0 ± 2,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; los checkpoints individuales ocupan entre 45,6 MB (`-accurate`) y 71,5 MB (`recording`), por lo que caben en cualquier GPU consumer.
- GPU recomendadas: no se especifican requisitos minimos; el entrenamiento se realizo en una A100 por ejecucion durante 3 horas.
- Cabe en GPU consumer: si, dado el tamano de los checkpoints (decenas de MB).
- Opciones de despliegue: el proyecto usa el entorno Python `ndm-gym` con `ndm-eval` y `torch.load`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros modelos de world models o politicas de motion tracking mas alla de la comparacion interna entre SuperTrack y SuperMimic y entre world models MLP y RigidFormer.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision ni multilingues.
- Los checkpoints no incluyen estados de optimizador, por lo que no se puede reanudar el entrenamiento desde ellos.
- Los pesos estan ligados a la simulacion del Unitree G1 (29 DoF) y al conjunto LAFAN1; no se garantiza su transferencia a otros robots o tareas.
- Licencia personalizada `ndm-gym-weights`: es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Los resultados se obtienen con 3 semillas por configuracion; la varianza en algunas metricas (clips fallidos bajo empujes) es elevada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto de investigacion reciente sin validacion externa amplia.
- No se proporcionan datos de sesgo ni de alucinacion porque no aplican a un modelo de control; el riesgo principal es el sobreajuste al simulador.

## Enlaces

- Hugging Face: https://huggingface.co/frankzydou/ndm-gym
- Repositorio GitHub: https://github.com/Frank-ZY-Dou/ndm-gym
- Resultados G1 / LAFAN1: https://github.com/Frank-ZY-Dou/ndm-gym/blob/main/benchmarks/g1_lafan1_tracking/results.md
- Resultados Steel: https://github.com/Frank-ZY-Dou/ndm-gym/blob/main/benchmarks/steel/results.md
- README con resultados: https://github.com/Frank-ZY-Dou/ndm-gym#-results
