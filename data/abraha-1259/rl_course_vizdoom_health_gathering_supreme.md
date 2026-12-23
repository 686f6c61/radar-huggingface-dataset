# abraha-1259/rl_course_vizdoom_health_gathering_supreme

## Resumen

`abraha-1259/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario `abraha-1259` como artefacto de un curso de RL, utilizando la libreria Sample-Factory 2.0 (desarrollada por Alex Petrenko) para el entrenamiento, la gestion de experimentos y la integracion con Hugging Face Hub.

El modelo no es un modelo de lenguaje: es una politica neuronal que controla al agente en un escenario de ViZDoom cuyo objetivo es recoger objetos de salud mientras esquiva ataques. El repositorio ocupa aproximadamente 0,2 GB e incluye pesos, configuracion de experimento y registros de TensorBoard. Su relevancia es formativa y de reproducibilidad: sirve como referencia practica de como empaquetar y compartir un agente RL entrenado con Sample-Factory, y permite reanudar el entrenamiento o evaluar la politica directamente.

No se dispone de informacion sobre arquitectura de red, numero de parametros, licencia ni idiomas, ya que la model card no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal de RL entrenada con Sample-Factory; algoritmo APPO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de RL, observaciones por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio Sample-Factory de 0,2 GB; se carga con `sample_factory.huggingface.load_from_hub`) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0. APPO desacopla la recogida de experiencias (workers de entorno) del calculo de gradientes (learner), lo que permite escalar el entrenamiento en CPU/GPU de forma eficiente. La politica procesa observaciones visuales del entorno ViZDoom y produce acciones discretas; la red concreta (por ejemplo, CNN para la entrada visual y capas densas para la cabeza de politica y valor) no se detalla en la model card.

No se especifican el numero de pasos de entrenamiento, la composicion del dataset (aqui las experiencias se generan por interaccion con el simulador), ni si se aplicaron tecnicas adicionales como recompensas conformadas o curriculum. La model card indica que el entrenamiento puede reanudarse con `--restart_behavior=resume` y un `--train_for_env_steps` suficientemente alto, lo que sugiere que el artefacto conserva el estado necesario para continuar el entrenamiento.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme`: recogida de objetos de salud y evasion de ataques.
- Politica de acciones discretas entrenada mediante aprendizaje por refuerzo (APPO).
- Evaluacion reproducible con el script `enjoy` de Sample-Factory.
- Reanudacion del entrenamiento con el script `train` y `--restart_behavior=resume`.
- Carga y descarga desde Hugging Face Hub mediante `sample_factory.huggingface.load_from_hub`.
- Registro de metricas de entrenamiento en TensorBoard (tag `tensorboard`).
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues: es un agente RL especifico de un entorno.

## Casos de uso

- Reproduccion de experimentos de un curso de RL: cargar el agente con `load_from_hub` y ejecutar el script `enjoy` para verificar la politica entrenada y comparar resultados con los declarados.
- Evaluacion de algoritmos APPO: usar este artefacto como linea base en `doom_health_gathering_supreme` para medir el efecto de cambios en hiperparametros, arquitectura o recompensas.
- Continuacion de entrenamiento: reanudar con `--restart_behavior=resume` para explorar regimenes de entrenamiento mas largos y analizar la curva de recompensa en TensorBoard.
- Docencia y formacion: ejemplo practico de como empaquetar un agente Sample-Factory en Hugging Face Hub, incluyendo model-index y metadatos.
- Integracion en pipelines de investigacion: servir como componente de un banco de pruebas de agentes RL en entornos ViZDoom junto a otros algoritmos (PPO, IMPALA).
- Analisis de robustez: evaluar la varianza de la recompensa (declarada como 10,55 +/- 5,24) para estudiar la estabilidad de la politica en episodios repetidos.
- Comparacion entre entornos ViZDoom: reutilizar la configuracion de entrenamiento como plantilla para otros escenarios de la suite (por ejemplo, `doom_health_gathering` o `doom_deathmatch`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10,55 +/- 5,24 |

No se han publicado otros resultados de benchmarks en la informacion disponible. La metrica `mean_reward` no esta marcada como verificada (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, por lo que el modelo cabe con holgura en cualquier GPU consumer; se desconoce el desglose entre pesos, checkpoints y registros.
- GPU recomendadas: no se especifican. Para entrenamiento con Sample-Factory se suele usar una GPU dedicada (por ejemplo, RTX 3090/4090 o A100), aunque no hay datos en la model card.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano del repositorio (0,2 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde Hugging Face Hub con `sample_factory.huggingface.load_from_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, otros agentes APPO de Sample-Factory sobre entornos ViZDoom comparten el mismo formato de repositorio y flujo de carga, pero no se aportan cifras para comparar.

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abraha-1259/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no disponible | no aplica | no disponible | Hugging Face Hub |
| Otros agentes Sample-Factory en ViZDoom | APPO | distintos escenarios ViZDoom | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un agente RL en un simulador, su comportamiento esta ligado a la distribucion de episodios del entorno de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; si aplica sobreajuste al entorno y baja generalizacion fuera de `doom_health_gathering_supreme`.
- Limitaciones de contexto o idioma: no aplica; el agente no procesa lenguaje natural.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para produccion: la metrica declarada (10,55 +/- 5,24) no esta verificada y presenta una desviacion estandar alta en relacion con la media, lo que indica variabilidad significativa entre episodios. El artefacto parece orientado a docencia e investigacion, no a despliegue en produccion.
- Dependencia de Sample-Factory 2.0 y de ViZDoom: la ejecucion requiere instalar la libreria y el entorno correspondiente; no es un modelo autonomo.
- El campo `pipeline` es `reinforcement-learning` y la libreria es `sample-factory`; no debe tratarse como un modelo de lenguaje ni usarse con herramientas de inferencia de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abraha-1259/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
