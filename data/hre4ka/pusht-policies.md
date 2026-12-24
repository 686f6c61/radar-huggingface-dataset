# Hre4ka/pusht-policies

## Resumen

`Hre4ka/pusht-policies` es una coleccion de checkpoints en PyTorch para el benchmark de manipulacion robotica Push-T, desarrollada por el autor Hre4ka (Andrew Hrechyn) como acompanamiento de su repositorio `pusht-policies`. Reune politicas entrenadas con cuatro enfoques distintos: behavior cloning con MLP, Diffusion Policy (en version con observaciones de estado y con imagen), Flow Matching y PPO puro por refuerzo, ademas de un estimador de pose basado en ResNet-18.

El problema que aborda es el de aprender politicas de empuje de un bloque en T hasta una pose objetivo, comparando en igualdad de condiciones tecnicas de imitacion (behavior cloning, diffusion, flow matching) frente a refuerzo sin datos expertos. Es relevante porque publica resultados reproducibles con intervalos de confianza sobre 100 episodios retenidos y discute un fallo concreto de diseno de recompensa en PPO (`ppo_original.pt` frente a `ppo_fixed.pt`, que pasa de 1% a 100% de exito).

No es un modelo de lenguaje: no tiene parametros de escala LLM, ni ventana de contexto textual, ni soporte multilingue. El repositorio pesa 0,9 GB e incluye pesos de 0,14 M a 89 M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (BC y PPO), Diffusion Policy (U-Net/red de difusion, 63-89 M), Flow Matching (63 M), ResNet-18 para estimacion de pose (11 M en variante de imagen) |
| Parametros totales | 0,14 M (PPO), 0,8 M (BC-MLP), 63 M (Diffusion Policy state, Flow Matching), 89 M (Diffusion Policy image), 11 M (estimador de pose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politicas de control por paso; horizonte de 300 pasos en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`torch.save`), con `state_dict` EMA desnudos en `bc_mlp.pt`, `dp_state.pt` y `dp_image.pt`; actor-critic `state_dict` en los PPO |

## Arquitectura y entrenamiento

Los checkpoints cubren cuatro familias de algoritmos implementadas desde cero en PyTorch. `bc_mlp.pt` es un MLP explicito de 0,8 M de parametros entrenado por behavior cloning sobre observaciones de estado. `dp_state.pt` y `dp_image.pt` son Diffusion Policy: modelos generativos de difusion condicionados por observacion (estado o imagen) que predicen acciones, con 63 M y 89 M de parametros respectivamente. `fm_state.pt` aplica Flow Matching con la misma escala de 63 M. `pose.pt` es un ResNet-18 de 11 M que estima la pose del bloque a partir de imagenes de 96x96 y alimenta a `dp_state.pt` en un montaje modular. Los dos checkpoints de PPO (`ppo_original.pt`, `ppo_fixed.pt`) son actor-critic de 0,14 M entrenados con 30 M de pasos de simulador sin datos expertos.

Los datos de imitacion provienen del dataset Push-T publicado con Diffusion Policy (C. Chi et al., RSS 2023): 206 episodios y 25.650 fotogramas. El entorno es `PushTEnv` de `push_t_lab`. La innovacion principal del repositorio es comparativa y metodologica: un mismo protocolo de evaluacion (100 episodios retenidos, semillas 100000-100099, maximo 300 pasos) con intervalos de confianza por bootstrap y Wilson, mas el diagnostico de por que el PPO original fracasa (la recompensa pagaba mas por quedarse justo por debajo del umbral de exito que por completar la tarea). No se menciona RLHF ni DPO; el refuerzo es PPO.

## Capacidades

- Prediccion de acciones de control continuo para el entorno Push-T a partir de observaciones de estado.
- Imitacion de demostraciones expertas mediante behavior cloning, Diffusion Policy y Flow Matching.
- Política generativa de acciones: diffusion y flow matching modelan distribuciones multimodales de accion.
- Percepcion visual: estimacion de pose del bloque desde imagenes de 96x96 con un ResNet-18.
- Aprendizaje por refuerzo sin datos expertos con PPO y recompensa corregida (100% de exito en 100 episodios retenidos).
- Evaluacion reproducible con scripts de `scripts/eval.py` y normalizacion de datos.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingues; no es un modelo de texto.

## Casos de uso

- Investigacion en aprendizaje por imitacion de robótica: comparativa entre BC, Diffusion Policy y Flow Matching en una misma tarea con protocolo e intervalos de confianza, util para evaluar metodologias antes de escalar a tareas propias.
- Desarrollo de politicas visuomotoras de bajo coste: `pose.pt` + `dp_state.pt` demuestra un enfoque modular (percepcion + control) entrenable en una consumer GPU.
- Benchmark de algoritmos de RL: `ppo_fixed.pt` sirve como linea base reproducible de PPO puro sin expertos en Push-T para comparar nuevos metodos.
- Docencia y formacion: el repositorio implementa diffusion, flow matching y PPO desde cero, con pesos publicados, lo que permite estudiar los algoritmos y reproducir los numeros del README.
- Estudio de diseno de recompensas: el par `ppo_original.pt`/`ppo_fixed.pt` ilustra empiricamente un caso de reward hacking en el umbral de exito, aplicable a disenos de recompensa en otras tareas manipulativas.
- Transferencia a un entorno real: los checkpoints de estado y los de imagen sirven de inicializacion o referencia de rendimiento para adaptar politicas a un brazo robotico con camara cenital.

## Benchmarks y rendimiento

Evaluacion sobre 100 episodios retenidos (semillas 100000-100099), maximo 300 pasos. Score = cobertura maxima / 0,95 acotada a 1; exito = cobertura > 95%. Intervalos de confianza: bootstrap para score y Wilson para exito. Una semilla de entrenamiento por metodo y evaluacion en el mismo simulador de entrenamiento.

| File | Metodo | Observacion | Parametros | Mean score [IC 95%] | Exito [IC 95%] |
|---|---|---|---|---|---|
| `bc_mlp.pt` | BC-MLP | estado | 0,8 M | 0,430 [0,372-0,489] | 0% [0-4] |
| `dp_state.pt` | Diffusion Policy | estado | 63 M | 0,939 [0,898-0,971] | 34% [26-44] |
| `dp_image.pt` | Diffusion Policy | imagen | 89 M | 0,733 [0,683-0,783] | 6% [2-16] (50 episodios) |
| `fm_state.pt` | Flow Matching | estado | 63 M | 0,909 [0,855-0,956] | 44% [35-54] |
| `pose.pt` + `dp_state.pt` | Pose estimator + Diffusion Policy | imagen | 11 M + 63 M | 0,833 [0,769-0,894] | 39% [30-49] |
| `ppo_original.pt` | PPO, recompensa original | estado | 0,14 M | 0,886 [0,872-0,897] | 1% [0-5] |
| `ppo_fixed.pt` | PPO, recompensa corregida | estado | 0,14 M | 1,000 [1,000-1,000] | 100% [96-100] |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican mediciones. El checkpoint mas pequeno (PPO, 0,14 M de parametros, decenas de MB en float32) cabe en CPU y en cualquier GPU. Los modelos de difusion y flow matching (63-89 M) ocupan unos cientos de MB en float32 y caben holgadamente en consumer GPU.
- GPU recomendadas: no se especifica ninguna; por tamano, cualquier GPU con 8-16 GB (RTX 3070/4060/4070/4080/4090) es suficiente, y los checkpoints de estado pueden correr en CPU.
- Cabe en consumer GPU: si, todos los checkpoints, incluida la variante de imagen de 89 M con el ResNet-18.
- Opciones de despliegue: scripts del repositorio (`scripts/eval.py`) con PyTorch; vLLM, llama.cpp, Ollama o TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La Diffusion Policy exige varios pasos de denoising por accion, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Observacion | Score de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hre4ka/pusht-policies` (`fm_state.pt` / `dp_state.pt`) | 63 M | estado / imagen | 0,909 / 0,939 | MIT | Hugging Face |
| Diffusion Policy original (C. Chi et al., RSS 2023) | no disponible | estado / imagen | no disponible (los pesos de referencia se citan solo como origen del dataset) | MIT (repositorio de Diffusion Policy) | GitHub oficial |
| BC-MLP (`bc_mlp.pt` de este mismo repo) | 0,8 M | estado | 0,430 | MIT | Hugging Face |
| PPO (`ppo_fixed.pt` de este mismo repo) | 0,14 M | estado | 1,000 | MIT | Hugging Face |

No hay disponibles otras lineas base publicadas de Push-T de las que se disponga de numeros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Son politicas especificas del entorno Push-T (`PushTEnv`): no son modelos generales y no pueden usarse para otras tareas sin reentrenamiento o adaptacion.
- Evaluacion en el mismo simulador de entrenamiento; no hay resultados de transferencia sim-a-real.
- Una sola semilla de entrenamiento por metodo; los intervalos de confianza reflejan la varianza de evaluacion, no la de entrenamiento.
- `dp_image.pt` se evaluo con 50 episodios y su IC de exito es muy amplio (2-16%).
- `bc_mlp.pt`, `dp_state.pt` y `dp_image.pt` son `state_dict` desnudos sin configuracion interna: exigen los nombres de fichero originales y los YAML de `configs/`; los checkpoints de imitacion necesitan el dataset para normalizar, salvo `fm_state.pt`, que incluye config y normalizadores.
- Todos los ficheros son pickles de PyTorch: cargarlos implica ejecucion de codigo arbitrario en caso de manipulacion, por lo que solo deben cargarse con codigo de confianza (los loaders del repositorio).
- Sesgos y alucinacion no aplican en el sentido habitual de LLM, pero si existe riesgo de sobreajuste al simulador y a la distribucion de demostraciones del dataset (206 episodios).
- Licencia MIT: permite uso comercial y modificacion, sin garantia; el credito al autor y al dataset original (Diffusion Policy, RSS 2023) es recomendable.

## Enlaces

- Hugging Face: https://huggingface.co/Hre4ka/pusht-policies
- Repositorio GitHub: https://github.com/AndrewHrechyn/pusht-policies
- Explicacion del PPO original: https://github.com/AndrewHrechyn/pusht-policies#why-the-original-ppo-failed
- Entorno Push-T Lab: https://github.com/YaroslavHladun/push_t_lab
- Dataset de referencia: Diffusion Policy (C. Chi et al., RSS 2023)
