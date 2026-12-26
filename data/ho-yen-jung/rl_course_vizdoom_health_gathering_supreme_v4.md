# HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v4

## Resumen

`HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v4` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, el escenario de disparo en primera persona en el que el agente debe recoger botiquines mientras esquiva ataques. Lo publica el usuario HO-YEN-JUNG como material de un curso de RL, y se distribuye a traves de la libreria Sample-Factory 2.0.

No es un modelo de lenguaje ni un modelo generativo: es una politica neuronal entrenada para una tarea concreta de control visual. Su interes practico es como ejemplo reproducible de entrenamiento APPO con Sample-Factory, util para comparar resultados entre iteraciones del curso (de ahi el sufijo `_v4`) y para practicar carga, evaluacion y reanudacion de experimentos desde Hugging Face Hub.

El paquete pesa 0,2 GB y declara un reward medio de 10,04 +/- 4,76 en el entorno de entrenamiento, un resultado que el propio autor marca como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para RL profundo (algoritmo APPO) con codificador visual para observaciones de ViZDoom; detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (agente de decision por fotograma, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory cargados via `sample_factory.huggingface.load_from_hub`; formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El agente se entrena con APPO, la variante asincrona de PPO implementada en Sample-Factory, sobre el entorno `doom_health_gathering_supreme`. APPO combina inferencia y recoleccion de experiencias en workers asincronos con calculo de politicas en segundo plano, lo que permite escalar el entrenamiento en CPU y GPU. La politica recibe observaciones visuales del motor ViZDoom y emite acciones discretas del juego.

La model card no detalla la arquitectura concreta de la red (canales, capas, tamaño de embedding), el numero de pasos de entorno, la composicion del dataset ni el uso de tecnicas como recompensas conformadas. Tampoco se documenta el proceso de evaluacion. Solo se indica que el modelo se entreno con Sample-Factory 2.0 y se ofrecen comandos para descargarlo, ejecutarlo con el script `enjoy` correspondiente y reanudar el entrenamiento con `--restart_behavior=resume`.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegacion en primera persona y recogida de objetos (botiquines).
- Politica de decision por fotograma a partir de observaciones visuales del entorno.
- Reanudacion del entrenamiento desde el checkpoint mediante los scripts de Sample-Factory.
- Evaluacion reproducible con el script `enjoy` del algoritmo APPO.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidades de agente conversacional, multilingues ni vision general fuera del entorno de juego.

## Casos de uso

- Practica docente de RL: servir como checkpoint de referencia en un curso para que el alumnado cargue un agente APPO ya entrenado y lo evalue con `enjoy` antes de entrenar el suyo.
- Comparacion de iteraciones: al existir varias versiones (`v4`), permite contrastar curvas de reward entre experimentos del mismo entorno y ajustar hiperparametros.
- Reanudacion de entrenamientos largos: el comando con `--restart_behavior=resume` permite continuar el entrenamiento desde el punto en que se detuvo, util en maquinas con tiempo de computo limitado.
- Benchmark interno de Sample-Factory: sirve para validar la instalacion de Sample-Factory 2.0 y del entorno ViZDoom en un cluster o estacion de trabajo.
- Estudio de robustez de politicas visuales: al ser un escenario con recompensa dispersa y aleatoriedad en la aparicion de botiquines, permite analizar varianza del reward (la desviacion declarada es de 4,76 sobre una media de 10,04).
- Base para transferencia o fine-tuning: partir de este checkpoint para probar curricula, cambio de recompensas o entornos ViZDoom relacionados sin empezar desde cero.
- Material de reproduccion en investigacion: citar el checkpoint y los comandos de carga para reproducir resultados de un experimento docente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10,04 +/- 4,76 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. No hay comparacion con otros algoritmos (PPO, DQN, etc.) ni con otros checkpoints del mismo entorno.

## Requisitos de hardware

- El repositorio ocupa 0,2 GB, por lo que el checkpoint cabe sin problemas en cualquier GPU consumer y en CPU.
- La inferencia de una politica APPO sobre ViZDoom es ligera; se ejecuta razonablemente en CPU, aunque el entrenamiento completo con Sample-Factory se beneficia de GPU (RTX 3060 o superior) y de varios nucleos de CPU para los workers.
- VRAM estimada para inferencia: no disponible en la documentacion, pero por el tamaño del paquete es del orden de cientos de MB.
- Opciones de despliegue: Sample-Factory (`sample_factory.huggingface.load_from_hub` y scripts `enjoy`/`train`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Reward declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v4 | APPO | doom_health_gathering_supreme | 10,04 +/- 4,76 | no disponible | Hugging Face Hub |
| Otros checkpoints APPO de ViZDoom en Sample-Factory | APPO | doom_health_gathering_supreme | no disponible | no disponible | no disponible |
| Baselines de ViZDoom en la literatura | PPO, A3C, etc. | doom_health_gathering_supreme | no disponible | no disponible | no disponible |

No se dispone de datos comparativos fiables de alternativas concretas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de reward (10,04 +/- 4,76) esta marcado como no verificado por el autor; no debe tomarse como referencia de rendimiento sin re-evaluarlo.
- La metrica no se acompana de numero de episodios, seeds ni protocolo de evaluacion, por lo que la comparabilidad con otros experimentos es limitada.
- La licencia no esta declarada: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- El modelo es especifico del entorno `doom_health_gathering_supreme` de ViZDoom; no generaliza a otras tareas ni a otros juegos sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, tool calling ni multilingues.
- Requiere la version de Sample-Factory (2.0) y del entorno ViZDoom compatibles con el checkpoint; versiones distintas pueden romper la carga o el script `enjoy`.
- No se documentan sesgos del entorno ni riesgos de alucinacion, pero al ser un agente de juego entrenado con refuerzo, su comportamiento puede ser fragil ante variaciones de configuracion del entorno.
- El nombre `rl_course_...` sugiere uso didactico; no hay evidencia de validacion para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v4
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Integracion con Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
