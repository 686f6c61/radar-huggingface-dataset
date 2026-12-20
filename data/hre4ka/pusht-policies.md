# Hre4ka/pusht-policies

## Resumen

`Hre4ka/pusht-policies` es un repositorio de checkpoints en PyTorch para el benchmark de manipulacion robotica **Push-T**, que contiene politicas entrenadas desde cero con tres enfoques distintos: behavior cloning (BC-MLP explicito), Diffusion Policy y PPO. El autor es Hre4ka (Andrew Hrechyn) y el codigo, la metodologia completa y las estadisticas de entrenamiento se publican en el repositorio de GitHub asociado. El objetivo del proyecto es comparar aprendizaje por imitacion y aprendizaje por refuerzo sobre la misma tarea, una de las referencias habituales en la literatura de diffusion policies.

La relevancia actual reside en que expone de forma reproducible un caso practico de Diffusion Policy frente a PPO, incluyendo un fallo de diseno de recompensa documentado (`ppo_original.pt` frente a `ppo_fixed.pt`). No es un modelo de lenguaje ni un modelo multimodal: es un conjunto de pesos de redes neuronales pequenas (entre 0,14 M y 89 M de parametros) para control continuo en simulacion, con licencia MIT y un tamano total de repositorio de 0,6 GB. La informacion disponible no incluye arquitectura de lenguaje, contexto, cuantizacion ni idiomas soportados, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales para control robotico: MLP (BC-MLP), Diffusion Policy (UNet/red de difusion sobre observaciones de estado o imagen) y actor-critico PPO |
| Parametros totales | 0,8 M (`bc_mlp.pt`), 63 M (`dp_state.pt`), 89 M (`dp_image.pt`), 0,14 M (`ppo_original.pt` y `ppo_fixed.pt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`torch.save`): `state_dict` de EMA para los checkpoints de IL y `state_dict` actor-critico para PPO |

## Arquitectura y entrenamiento

El repositorio agrupa cinco checkpoints con arquitecturas y paradigmas de entrenamiento distintos. `bc_mlp.pt` es un MLP de 0,8 M de parametros entrenado con behavior cloning explicito sobre observaciones de estado. `dp_state.pt` (63 M) y `dp_image.pt` (89 M) son Diffusion Policies que generan acciones mediante un proceso de difusion condicionado por el estado o por imagenes, respectivamente. `ppo_original.pt` y `ppo_fixed.pt` son politicas actor-critico de 0,14 M de parametros entrenadas con PPO puro, sin demostraciones, durante 30 M de pasos de simulador.

Los datos de imitacion provienen del dataset Push-T publicado en la release de Diffusion Policy (C. Chi et al., RSS 2023), con 206 episodios y 25.650 frames. El entorno es `PushTEnv` de `push_t_lab`. La innovacion tecnica destacable es la documentacion del fallo de recompensa en `ppo_original.pt`: la recompensa original pagaba mas por mantenerse justo por debajo del umbral de exito que por completar la tarea, y `ppo_fixed.pt` corrige ese diseno. Los checkpoints de IL son `state_dict` de EMA sin configuracion embebida: `scripts/eval.py` carga la configuracion desde `configs/<nombre de fichero>.yaml`, por lo que los nombres de fichero deben conservarse.

## Capacidades

- Control continuo de un manipulador en el entorno simulado Push-T (empujar un objeto en forma de T hacia una zona objetivo).
- Generacion de acciones por imitacion (BC-MLP) y por difusion (Diffusion Policy) a partir de observaciones de estado o de imagen.
- Politicas de refuerzo entrenadas sin demostraciones mediante PPO.
- Evaluacion reproducible mediante el script `scripts/eval.py` del repositorio.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- **Investigacion en aprendizaje por imitacion**: usar `dp_state.pt` como linea base de Diffusion Policy sobre Push-T para comparar variantes de arquitectura o de proceso de difusion con las mismas semillas de evaluacion (100000-100099).
- **Estudio de diseno de recompensas en RL**: emplear el par `ppo_original.pt` / `ppo_fixed.pt` como ejemplo didactico de como una recompensa mal calibrada induce comportamiento de hovering cerca del umbral de exito.
- **Benchmark de politicas de manipulacion**: evaluar nuevos metodos contra los resultados publicados (score medio y tasa de exito con intervalos de confianza bootstrap y Wilson) en el mismo simulador.
- **Prototipado de control basado en imagen**: `dp_image.pt` permite probar politicas condicionadas por observaciones visuales, aunque con 6% de exito en 50 episodios, por lo que es adecuado como punto de partida y no como politica final.
- **Docencia en robotica y aprendizaje automatico**: el repositorio implementa desde cero en PyTorch BC, Diffusion Policy y PPO, lo que lo hace util para cursos practicos de imitation learning y RL.
- **Validacion de pipelines de evaluacion**: los scripts de descarga de datos, normalizacion y evaluacion sirven para verificar infraestructura de simulacion antes de escalar a tareas mayores.

## Benchmarks y rendimiento

Evaluacion sobre 100 episodios retenidos por metodo (semillas 100000-100099, nunca vistas en entrenamiento), maximo 300 pasos de entorno. Score = cobertura maxima / 0,95 recortada a 1; exito = cobertura > 95%.

| Fichero | Metodo | Observacion | Parametros | Score medio [IC 95%] | Exito [IC 95%] |
|---|---|---|---|---|---|
| `bc_mlp.pt` | BC-MLP (explicito) | estado | 0,8 M | 0,430 [0,372, 0,489] | 0% [0, 4] |
| `dp_state.pt` | Diffusion Policy | estado | 63 M | 0,939 [0,898, 0,971] | 34% [26, 44] |
| `dp_image.pt` | Diffusion Policy | imagen | 89 M | 0,733 [0,683, 0,783] | 6% [2, 16] (50 episodios) |
| `ppo_original.pt` | PPO, recompensa original (sin demos) | estado | 0,14 M | 0,886 [0,872, 0,897] | 1% [0, 5] |
| `ppo_fixed.pt` | PPO, recompensa corregida (sin demos) | estado | 0,14 M | 1,000 [1,000, 1,000] | 100% [96, 100] |

Intervalos de confianza de score por bootstrap y de exito por Wilson. Una sola semilla de entrenamiento por metodo; evaluado en el mismo simulador en el que se entreno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (0,14 M a 89 M de parametros) los checkpoints caben con holgura en cualquier GPU consumer, pero el consumo real depende del simulador y del bucle de difusion.
- GPU recomendadas: no se especifican; el cuello de botella previsible es la simulacion, no la red.
- Cabe en GPU consumer: si, por el reducido numero de parametros de todos los checkpoints.
- Opciones de despliegue: carga directa en PyTorch mediante los loaders del repositorio (`pusht_policies.checkpoint.load_checkpoint`, `pusht_policies.rl.ppo.load_policy`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Push-T | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hre4ka/pusht-policies` (`dp_state.pt`) | 63 M | no aplica | Score 0,939; exito 34% | MIT | Hugging Face y GitHub |
| `Hre4ka/pusht-policies` (`ppo_fixed.pt`) | 0,14 M | no aplica | Score 1,000; exito 100% | MIT | Hugging Face y GitHub |
| Diffusion Policy original (C. Chi et al., RSS 2023) | no disponible | no aplica | Referencia del dataset Push-T; resultados no incluidos en la informacion | no disponible | Release del paper |
| `push_t_lab` (`PushTEnv`) | no aplica (entorno) | no aplica | Entorno de evaluacion, no politica | no disponible | GitHub |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras politicas publicadas sobre Push-T.

## Limitaciones y advertencias

- Los ficheros son pickles de PyTorch (`torch.save`): solo deben cargarse con codigo de confianza, como los loaders del repositorio.
- Una sola semilla de entrenamiento por metodo: la variabilidad entre semillas no esta caracterizada.
- Evaluacion realizada en el mismo simulador en el que se entreno; no hay evidencia de transferencia a robot real ni a otros entornos.
- `dp_image.pt` se evaluo con 50 episodios en lugar de 100, por lo que sus intervalos de confianza son mas amplios.
- `ppo_original.pt` se conserva a proposito y no debe usarse como politica de referencia: su recompensa induce hovering por debajo del umbral de exito (1% de exito).
- Los checkpoints de IL son `state_dict` de EMA sin configuracion embebida y requieren los YAML de `configs/` y el dataset para normalizacion; renombrar los ficheros rompe la carga.
- No hay informacion sobre sesgos, alucinacion, idiomas ni uso comercial mas alla de la licencia MIT.
- El proyecto no es un modelo de lenguaje: no debe evaluarse con criterios de contexto, cuantizacion o capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Hre4ka/pusht-policies
- Repositorio GitHub: https://github.com/AndrewHrechyn/pusht-policies
- Explicacion del fallo de PPO original: https://github.com/AndrewHrechyn/pusht-policies#why-the-original-ppo-failed
- Entorno PushTEnv: https://github.com/YaroslavHladun/push_t_lab
- Diffusion Policy (C. Chi et al., RSS 2023): referencia citada en la model card, sin URL explicita en la informacion disponible.
