# myohub/myosuite-training-benchmarks

## Resumen

MyoSuite training benchmarks es un repositorio de políticas finales y resultados de entrenamiento con aprendizaje por refuerzo (RL) para entornos biomecánicos de MyoSuite, publicado por el usuario `myohub` en Hugging Face. El paquete contiene ejecuciones comparativas de presupuesto igualado entre SAC (Soft Actor-Critic) y PPO (Proximal Policy Optimization) sobre una docena de tareas musculoesqueléticas, con 3 semillas por configuración.

No es un modelo de lenguaje ni una red neuronal generativa con pesos publicados en safetensors o GGUF: se trata de checkpoints de políticas de RL (pickles de Python) empaquetados junto a ficheros de configuración (`config.json`, `agent.yaml`, `env.yaml`), manifiestos y resúmenes de métricas (`summary.json`). El objetivo es respaldar las tablas de benchmark de la carpeta `training/sac` de MyoSuite, no ofrecer baselines ajustados (para eso el autor remite a `myohub/myosuite-3-baselines`).

Su relevancia es acotada y metodológica: sirve a investigadores de RL y biomecánica para reproducir comparaciones SAC frente a PPO en entornos como `myoEllbowPose1D6MRandom-v0`, `myoHandReachRandom-v0` o `myoLegRoughTerrainWalk-v0`, y para inspeccionar curvas de aprendizaje y contratos de entorno. El repositorio pesa 1,0 GB y se creó el 25 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo (SAC y PPO) sobre entornos de simulación biomecánica MyoSuite; red neuronal no especificada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model_final.pt` y `model_<iteration>.pt` (PyTorch) para SAC y PPO en GPU con RSL-RL; `model.zip` para PPO en CPU con Stable-Baselines3 |

## Arquitectura y entrenamiento

El repositorio agrupa ejecuciones con estructura `<method>/<backend>/<environment>/s<seed>/`, donde `<method>` es `ppo` o `sac`, el backend puede ser `cpu` o `mjlab` y la semilla se replica 3 veces por configuración. Las políticas se entrenaron con `myo-sim 0.3.0`; en GPU, SAC aplicó 8 actualizaciones de gradiente por paso de entorno, salvo en `myoElbowPose1D6MRandom-v0` y `myoMimic-v0`, que usaron 2. PPO en CPU empleó Stable-Baselines3 y PPO en GPU empleó RSL-RL. Las ejecuciones son de presupuesto igualado y no ajustadas finamente, por lo que no deben interpretarse como líneas base optimizadas.

Cada directorio incluye la política final sin selección de checkpoint ni de semilla, un `summary.json` con el presupuesto, el tiempo de pared, la evaluación y la curva de aprendizaje, y ficheros de configuración del agente y del entorno. Los datos de entrenamiento no son un corpus de texto: provienen de la interacción con simuladores musculoesqueléticos; la composición del dataset, el número de pasos y cualquier uso de técnicas de ajuste fino supervisado o RLHF no están disponibles. Tras el entrenamiento se eliminaron las rutas locales de los ficheros y los pesos no se modificaron.

## Capacidades

- Políticas de control motor continuo para tareas biomecánicas: alcanzar objetivos con brazo, mano o cuerpo completo, caminar en terreno irregular, imitar movimientos y jugar a tenis de mesa o persecución.
- Dos algoritmos comparables en el mismo entorno: SAC (off-policy, con actualizaciones de gradiente por paso) y PPO (on-policy).
- Dos backends: ejecución en CPU con Stable-Baselines3 y ejecución en GPU/`mjlab` con RSL-RL.
- Replicabilidad: 3 semillas por configuración, `manifest.json`, `agent.yaml` y `env.yaml` para reconstruir el contrato del entorno.
- Registro de métricas: curvas de aprendizaje y evaluación en `summary.json`.
- No ofrece generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, capacidad de agentes multilingües ni modos de pensamiento.

## Casos de uso

- Reproducción de benchmarks de RL: cargar los checkpoints de `model_final.pt` y `model.zip` desde una revisión fijada, ejecutar la evaluación con `myo-sim 0.3.0` y contrastar los retornos publicados (por ejemplo, `myoLegRoughTerrainWalk-v0`: PPO 70,1 ± 14,1 frente a SAC 4933,8 ± 2592,9 en `mjlab`).
- Estudio comparado de algoritmos off-policy y on-policy: los pares SAC/PPO con igual presupuesto permiten analizar la varianza entre semillas y la eficiencia de muestra sin ajuste adicional.
- Calibración de líneas base internas: si un equipo entrena un método nuevo en `myoHandReachRandom-v0`, estos resultados sirven de referencia rápida antes de acudir a los baselines ajustados de `myohub/myosuite-3-baselines`.
- Investigación biomecánica en control motor: las políticas de `myoElbowPose1D6MRandom-v0` o `myoHandPoseRandom-v0` permiten inspeccionar estrategias de activación muscular y trayectorias articulares aprendidas.
- Análisis de curvas de aprendizaje: `summary.json` permite comparar tiempos de pared, presupuesto y evolución de retornos entre backends (`cpu` frente a `mjlab`).
- Docencia y formación en RL: el formato de directorios por método, backend, entorno y semilla es un ejemplo reproducible de cómo estructurar un experimento con múltiples semillas.

## Benchmarks y rendimiento

Los datos de retorno medio ± desviación estándar muestral sobre 3 semillas incluidos en la model card son los siguientes.

| Backend | Entorno | PPO | SAC |
|---|---|---|---|
| cpu | myoChallengeRelocateP1-v0 | -4164,9 ± 243,9 | -303,5 ± 15,1 |
| cpu | myoElbowPose1D6MRandom-v0 | 770,6 ± 1,6 | 777,0 ± 1,3 |
| cpu | myoFullBodyDirectional-v0 | 19,0 ± 1,7 | -31,9 ± 33,8 |
| cpu | myoMimic-v0 | 4,1 ± 0,3 | 5,6 ± 0,5 |
| mjlab | myoArmReachRandom-v0 | -62,5 ± 5,3 | 520,8 ± 83,7 |
| mjlab | myoChallengeChaseTagFBP2-v0 | -85,3 ± 1,0 | -76,5 ± 9,9 |
| mjlab | myoChallengeTableTennisP0-v0 | 196,1 ± 35,1 | 142,9 ± 16,5 |
| mjlab | myoElbowPose1D6MRandom-v0 | 769,0 ± 2,0 | 773,3 ± 1,6 |
| mjlab | myoHandPoseRandom-v0 | -286,5 ± 4,8 | -165,4 ± 6,0 |
| mjlab | myoHandReachRandom-v0 | 201,5 ± 124,6 | 644,4 ± 56,9 |
| mjlab | myoLegRoughTerrainWalk-v0 | 70,1 ± 14,1 | 4933,8 ± 2592,9 |
| mjlab | myoMimic-v0 | 4,8 ± 0,1 | 7,9 ± 0,5 |

Advertencia del autor: los retornos dependen de la longitud del episodio. En `myoChallengeRelocateP1-v0`, SAC obtiene un valor mayor solo porque sus episodios terminan antes (unos 10 pasos frente a 150 de PPO); el retorno por paso no es mejor y ninguno de los dos métodos resuelve la tarea. No se han publicado métricas adicionales (por ejemplo, tasa de éxito o retorno por paso) en la información disponible.

## Requisitos de hardware

- No se publican requisitos de VRAM ni número de parámetros de las políticas, por lo que la VRAM estimada no está disponible.
- Se documentan dos backends: CPU, con PPO sobre Stable-Baselines3, y GPU/`mjlab`, con PPO sobre RSL-RL y SAC con actualizaciones de gradiente por paso. El modelo de GPU recomendada (A100, H100, RTX 4090, etc.) no está disponible.
- No hay datos sobre si las políticas caben en GPU de consumo; el tamaño del repositorio (1,0 GB) incluye pesos, configuraciones y resúmenes de 12 configuraciones de entorno por algoritmo, no el peso de una única red.
- Opciones de despliegue: carga de los ficheros `.pt` con PyTorch o `.zip` con Stable-Baselines3, junto con `myo-sim 0.3.0` y el backend correspondiente (`cpu` o `mjlab`). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de RL.
- Latencia y throughput no disponibles; el `summary.json` de cada ejecución contiene el tiempo de pared de entrenamiento.

## Comparativa con modelos similares

| Aspecto | myosuite-training-benchmarks | myosuite-3-baselines | Políticas RL de terceros |
|---|---|---|---|
| Tipo | Políticas finales de comparación SAC frente a PPO | Baselines ajustados de MyoSuite | no disponible |
| Entornos | 12 configuraciones en `cpu` y `mjlab` | No disponible en la información proporcionada | no disponible |
| Presupuesto | Igualado, sin selección de checkpoint ni semilla | Ajustado (según la model card) | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formato | `.pt` (PyTorch) y `.zip` (SB3) | no disponible | no disponible |

La única alternativa directamente referenciada por el autor es `myohub/myosuite-3-baselines`, orientada a líneas base ajustadas en lugar de comparaciones de presupuesto igualado. No se dispone de datos para comparar con otras colecciones de políticas de RL.

## Limitaciones y advertencias

- Riesgo de seguridad en la carga: los checkpoints son pickles de Python; el autor advierte de cargarlos solo desde una revisión fijada (pinned revision) del repositorio.
- Los resultados no son líneas base ajustadas: son ejecuciones de presupuesto igualado, sin selección de checkpoint ni de semilla, por lo que el retorno de una semilla concreta puede ser inferior al de un baseline tuneado.
- Comparaciones engañosas por longitud de episodio: en `myoChallengeRelocateP1-v0` la ventaja de SAC se explica por episodios de unos 10 pasos frente a 150 de PPO, y ninguno de los dos métodos resuelve la tarea.
- Alta varianza entre semillas en algunos entornos: `myoLegRoughTerrainWalk-v0` con SAC presenta 4933,8 ± 2592,9; `myoHandReachRandom-v0` con PPO, 201,5 ± 124,6.
- Dependencia de versión: las ejecuciones usaron `myo-sim 0.3.0`; cambios de versión del simulador o del entorno pueden invalidar la reproducción.
- Sin idiomas ni capacidades de lenguaje: no es apto para tareas de NLP, generación de texto ni agentes conversacionales.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el autor no añade restricciones adicionales en la información disponible.
- Sin métricas de seguridad, sesgo o robustez fuera de la distribución de los entornos evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/myohub/myosuite-training-benchmarks
- Baselines ajustados referenciados por el autor: `myohub/myosuite-3-baselines` (ruta de Hugging Face citada en la model card; URL completa no disponible)
- MyoSuite y `myo-sim 0.3.0`: referenciados en la model card; enlaces directos no disponibles en la información proporcionada
