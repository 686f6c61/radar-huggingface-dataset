# hwihwalab/aloha-bimanual-toss-catch-model

## Resumen

`aloha-bimanual-toss-catch-model` es un modelo de politica para control robotico de doble brazo (14 grados de libertad) desarrollado por hwihwalab, orientado a la tarea dinamica de lanzar y atrapar una pelota en entornos simulados. Se distribuye como checkpoint compatible con LeRobot y se entrena mediante aprendizaje por refuerzo (PPO con Stable-Baselines3) sobre un entorno Gymnasium propio (`AlohaTossCatch-v0`) construido con MuJoCo 3.x.

El modelo resuelve el problema de intercepcion balistica bimanual: predecir la trayectoria de un proyectil aereo y coordinar ambos brazos para atraparlo con control complaciente y amortiguamiento activo. Es relevante porque combina manipulacion dinamica de alta velocidad (no solo pick-and-place estatico) con una infraestructura reproducible de simulacion, telemetria a 60 fps y un panel interactivo de evaluacion.

El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia MIT, con documentacion en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control para RL (PPO, Stable-Baselines3) sobre entorno MuJoCo 3.x; red neuronal no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko (documentacion) |
| Licencia | MIT |
| Formato de pesos | Checkpoint LeRobot (compatible con PyTorch); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo es una politica entrenada con PPO (Proximal Policy Optimization) mediante Stable-Baselines3 sobre un entorno Gymnasium denominado `AlohaTossCatch-v0`, simulado en MuJoCo 3.x. El agente controla un robot ALOHA de doble brazo con 14 grados de libertad y debe ejecutar una tarea de lanzamiento e intercepcion balistica: el proyectil sigue una trayectoria parabolica y el robot debe coordinar ambos brazos para atraparlo.

Entre las tecnicas destacadas en la model card figuran el control complaciente con amortiguamiento activo (`compliant-control`, `active-damping`), la randomizacion de dominio (`domain-randomization`) orientada a transferencia sim-to-real, y una infraestructura de telemetria a 60 fps con HUD. No se especifican en la informacion disponible el numero de pasos de entrenamiento, el tamano del dataset ni la composicion exacta de la red neuronal.

## Capacidades

- Control bimanual coordinado de 14 grados de libertad sobre robot ALOHA.
- Intercepcion balistica de proyectiles lanzados en trayectoria parabolica.
- Control complaciente con amortiguamiento activo para reducir picos de par.
- Evaluacion en simulacion MuJoCo 3.x con telemetria a 60 fps.
- Modos de operacion en el cockpit: manual, automatico y "Chaos Rush" con trayectorias aleatorizadas en pitch y yaw.
- Seleccion de tipos de lanzamiento (bullet, lob, hook, beast) y control de yaw de apuntado entre -15 y +15 grados.
- Compatibilidad con LeRobot para integracion en pipelines de robotica.
- Soporte de randomizacion de dominio para sim-to-real.
- No es un modelo de lenguaje: no genera texto ni codigo, ni soporta tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- **Benchmark de manipulacion dinamica bimanual**: usar el entorno `AlohaTossCatch-v0` y el checkpoint como referencia reproducible para comparar algoritmos de RL en tareas de intercepcion balistica, gracias a las metricas declaradas (tasa de captura, tiempo de intercepcion, suavidad de par).
- **Investigacion en control complaciente**: el modelo sirve como punto de partida para estudiar amortiguamiento activo y reduccion de jerk en robots de doble brazo, con un valor de jerk declarado de 0,946.
- **Desarrollo de transferencia sim-to-real**: la randomizacion de dominio incluida permite entrenar y evaluar politicas en simulacion antes de desplegarlas en un ALOHA fisico, reduciendo el coste de experimentacion con hardware.
- **Generacion de datos de telemetria**: el modelo y el cockpit a 60 fps permiten grabar episodios de lanzamiento y captura para construir datasets de robotica (el autor publica un dataset de telemetria asociado).
- **Evaluacion de latencia y throughput en entornos headless**: con un throughput declarado de 12.500 fps en Colab sin interfaz grafica, es adecuado para barridos de hiperparametros y evaluaciones masivas en la nube.
- **Docencia y demos interactivas**: el espacio de Hugging Face Spaces permite probar el modelo en navegador sin instalacion, util para presentar conceptos de RL y robotica fisica en cursos o talleres.
- **Prototipado de politicas de captura en cadena de montaje**: como base para tareas de recogida de objetos en movimiento en lineas de produccion simuladas, ajustando el entorno y reentrenando con PPO.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor | Tipo |
|---|---|---|
| Catch Intercept Rate | 100 | success_rate |
| Time to Intercept | 0,59 s | time_to_success |
| Control Frequency | 50 Hz | frequency |
| Headless Throughput (Colab) | 12.500 fps | throughput_fps |
| Torque Smoothness (Jerk) | 0,946 | jerk_metric |

Tarea: Dynamic Bimanual Ballistic Toss and Catch. Dataset: `aloha-bimanual-toss-catch-telemetry` (simulacion). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el repo ocupa 0,1 GB, por lo que el checkpoint es pequeno y probablemente quepa en GPU consumer, aunque no se confirma en la informacion proporcionada.
- **GPU recomendadas**: no disponible. El autor reporta 12.500 fps en modo headless sobre Google Colab, lo que sugiere que la evaluacion es viable en GPU de gama media en la nube.
- **GPU consumer**: no confirmado, pero el tamano del repositorio (0,1 GB) indica que no requiere hardware de datacenter.
- **Opciones de despliegue**: LeRobot (libreria declarada), PyTorch 2.0+, MuJoCo 3.x, Gymnasium, Stable-Baselines3. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de control).
- **Latencia y throughput**: control a 50 Hz; throughput headless de 12.500 fps en Colab segun el autor.
- **Demo interactiva**: Hugging Face Spaces con cockpit a 60 fps, ejecutable en navegador.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (politicas RL bimanuales para lanzar y atrapar en MuJoCo) con datos publicados que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aloha-bimanual-toss-catch-model | no disponible | no aplica | 100 % captura, 0,59 s intercepcion (autor) | MIT | Hugging Face, GitHub, Spaces |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas de benchmarks estan declaradas por el autor y marcadas como no verificadas (`verified: false`); deben interpretarse con cautela.
- El modelo esta entrenado y evaluado en simulacion (MuJoCo 3.x); el rendimiento en un ALOHA fisico no esta documentado en la informacion disponible.
- No se especifican el tamano de la red, el numero de pasos de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la robustez y la reproducibilidad.
- La tarea es muy especifica (lanzar y atrapar); no es un modelo generalista y no debe esperarse transferencia directa a otras tareas de manipulacion sin reentrenamiento.
- La documentacion esta en ingles y coreano; no hay version en castellano.
- Aunque la licencia MIT permite uso comercial, la ausencia de datos sobre rendimiento sim-to-real supone un riesgo para despliegues en produccion.
- El modelo no es un LLM: no tiene capacidades de lenguaje, razonamiento simbolico ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/aloha-bimanual-toss-catch-model
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hwihwalab/aloha-bimanual-toss-catch
- Dataset de telemetria: https://huggingface.co/datasets/hwihwalab/aloha-bimanual-toss-catch-telemetry
- Repositorio GitHub: https://github.com/Hwihwa-Lab/aloha-bimanual-toss-catch
- MuJoCo: https://mujoco.org
- Gymnasium: https://gymnasium.farama.org
- Stable-Baselines3: https://stable-baselines3.readthedocs.io
- LeRobot: https://github.com/huggingface/lerobot
- PyTorch: https://pytorch.org
