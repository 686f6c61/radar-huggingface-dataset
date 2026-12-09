# faizath/ppo-LunarLander-v2-unit8-scratch

## Resumen

`faizath/ppo-LunarLander-v2-unit8-scratch` no es un modelo de lenguaje, sino un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) implementado desde cero en PyTorch. Lo publica el usuario `faizath` como entrega del ejercicio practico de la Unidad 8, Parte I, del curso Deep RL de Hugging Face. El agente resuelve la tarea `LunarLander` de Gymnasium: controlar un modulo de aterrizaje con 8 variables de observacion continuas y 4 acciones discretas (no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho).

La implementacion sigue el estilo CleanRL: arquitectura actor-critico con dos MLP separadas de 64-64 unidades y activacion Tanh, ventaja generalizada (GAE) y objetivo surrogate con recorte. Se entrena en CPU durante 1.500.000 pasos de entorno con 8 entornos vectorizados y lotes de 8192 transiciones. El interes practico es pedagogico: sirve como referencia reproducible de una implementacion PPO correcta y como punto de partida para experimentar con hiperparametros en entornos de control continuo de baja dimension.

Conviene subrayar que el modelo no procesa texto ni imagenes, no tiene tokenizador ni ventana de contexto, y su unico artefacto es un checkpoint `model.pt` con el `state_dict` de las redes. Cualquier uso fuera de la tarea `LunarLander` requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico PPO con dos MLP separadas 64-64 Tanh (implementacion desde cero en PyTorch, estilo CleanRL) |
| Parametros totales | No disponible (redes pequenas; el checkpoint ocupa 0.0 GB segun el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observacion de 8 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en coma flotante estandar) |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch con `state_dict`, `obs_dim=8`, `n_act=4`) |

## Arquitectura y entrenamiento

El agente emplea PPO con actor y critico separados, cada uno una MLP de dos capas ocultas de 64 neuronas y activacion Tanh, inicializadas de forma ortogonal. La recoleccion de experiencia usa 8 entornos en paralelo con 1024 pasos por entorno (lote de 8192), minilotes de 256 y 4 epochs de actualizacion por iteracion. El calculo de ventajas usa GAE con `gamma=0.999` y `gae_lambda=0.98`; el objetivo surrogate se recorta con `clip_coef=0.2`, con coeficiente de entropia `ent_coef=0.01`, coeficiente de la perdida de valor `vf_coef=0.5` y recorte de norma de gradiente `max_grad_norm=0.5`. La tasa de aprendizaje es `3e-4` con decaimiento lineal.

El entrenamiento se ejecuta en CPU durante 1.500.000 timesteps. Un detalle tecnico relevante es el tratamiento de episodios truncados por limite de tiempo: el bootstrap se hace desde la observacion final y la traza de GAE se corta en los finales de episodio, evitando sesgos en la estimacion de ventajas. El autor advierte que `LunarLander-v2` ya no existe en Gymnasium y que el agente se entreno y evaluo sobre `LunarLander-v3` (misma tarea); la etiqueta `LunarLander-v2` se mantiene solo para que el verificador del curso lo reconozca.

## Capacidades

- Control de politica en la tarea `LunarLander` de Gymnasium: 8 observaciones continuas de entrada, 4 acciones discretas de salida.
- Modo determinista (argmax) y estocastico (muestreo de la distribucion categorica) para la seleccion de accion.
- Entrenamiento PPO completo desde cero: recoleccion vectorizada, GAE, recorte de objetivo, perdida de valor y bonus de entropia.
- Carga sencilla del checkpoint mediante la clase `Agent` del propio repositorio.
- No soporta tool calling, agentes multi-paso, texto, vision ni audio.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como implementacion de referencia de PPO en PyTorch para comparar con variantes de Stable-Baselines3 o CleanRL en el mismo entorno.
- Verificacion de ejercicios del curso Deep RL de Hugging Face: el agente cumple el criterio de la Unidad 8 PI (media menos desviacion estandar mayor o igual que -500) y puede usarse como linea base para corregir entregas.
- Ablacion de hiperparametros: al tener el codigo de entrenamiento y los hiperparametros documentados, permite estudiar el efecto de `clip_coef`, `gae_lambda` o `ent_coef` sobre la recompensa media.
- Estudio del sesgo determinista frente a estocastico: la diferencia entre 221.74 y 133.59 de recompensa media es un caso concreto para analizar politica determinista frente a muestreada.
- Base para transferencia a otros entornos de control de baja dimension (por ejemplo, `CartPole` o `Acrobot`), reentrenando con la misma receta.
- Integracion en pipelines de evaluacion: el checkpoint se carga en CPU sin dependencias de GPU, lo que facilita ejecutarlo en entornos de CI o en cuadernos docentes.
- Reproduccion de resultados: el autor documenta semillas de evaluacion (20000-20099) y 100 episodios, lo que permite replicar la metrica publicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Politica | Recompensa media | Desviacion estandar | Media - desviacion |
|---|---|---|---|
| Determinista (argmax) | 221.74 | 38.42 | 183.32 |
| Estocastica (muestreada) | 133.59 | 31.72 | 101.87 |

Evaluacion sobre 100 episodios con semillas 20000-20099. El criterio del curso exige media menos desviacion estandar mayor o igual que -500; ambas politicas lo superan ampliamente. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el checkpoint y las MLP 64-64 son minusculos; la carga y la evaluacion caben en cualquier CPU moderna sin GPU.
- VRAM estimada: practicamente nula; no requiere GPU dedicada.
- GPU recomendadas: no aplica; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria el entrenamiento, pero no es necesaria.
- Cabe en GPU consumer: si, aunque el entrenamiento documentado se hizo en CPU.
- Opciones de despliegue: carga directa con PyTorch mediante la clase `Agent` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles; al ser una MLP de dos capas, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `faizath/ppo-LunarLander-v2-unit8-scratch` | Agente PPO desde cero | LunarLander | No disponible (MLP 64-64) | No aplica | No disponible | Hugging Face |
| Stable-Baselines3 PPO | Implementacion de referencia PPO | Multiples entornos Gym | Configurable | No aplica | MIT | PyPI/GitHub |
| CleanRL PPO | Implementacion de referencia PPO | Multiples entornos Gym | Configurable | No aplica | MIT | GitHub |
| Agentes del curso Deep RL (otros alumnos) | Agentes PPO/DQN | LunarLander y otros | Variable | No aplica | Variable | Hugging Face |

La comparativa con SB3 y CleanRL es cualitativa: no se dispone de resultados de recompensa media publicados en la informacion proporcionada para esas implementaciones en `LunarLander`, por lo que no se comparan cifras.

## Limitaciones y advertencias

- Especifico de la tarea `LunarLander`: no generaliza a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal; no procesa texto, imagenes ni audio.
- El autor entreno y evaluo sobre `LunarLander-v3` aunque el repositorio este etiquetado como `LunarLander-v2`; esto puede confundir en busquedas y en integraciones que esperen la version antigua.
- Los resultados de benchmark estan marcados como no verificados en la model card; deben tomarse como declaracion del autor.
- La licencia no esta especificada, lo que impide asumir permisos de uso comercial o redistribucion.
- La diferencia entre politica determinista y estocastica (221.74 frente a 133.59) indica que el despliegue debe usar argmax para aprovechar el rendimiento reportado.
- No hay informacion sobre sesgos, robustez ante perturbaciones o comportamiento fuera de distribucion.
- El repositorio es de tamano 0.0 GB y no incluye documentacion sobre versiones de dependencias (Gymnasium, PyTorch), lo que puede complicar la reproduccion a medio plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizath/ppo-LunarLander-v2-unit8-scratch
- Curso Deep RL de Hugging Face (Unidad 8): https://huggingface.co/learn/deep-rl-course/unit8/introduction
- CleanRL (referencia de estilo de implementacion): https://github.com/vwxyzjn/cleanrl
- Stable-Baselines3 (alternativa de referencia): https://github.com/DLR-RM/stable-baselines3
- Gymnasium (entorno LunarLander): https://gymnasium.farama.org/environments/box2d/lunar_lander/
