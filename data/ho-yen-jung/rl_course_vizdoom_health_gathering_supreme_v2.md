# HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v2

## Resumen

`HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v2` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de primera persona en el que el agente debe recoger botellas de salud mientras evita la muerte. Lo publica el usuario HO-YEN-JUNG dentro de un curso de RL y se distribuye a traves del ecosistema Sample-Factory 2.0, la libreria mantenida por Alex Petrenko para entrenamiento distribuido de agentes.

No es un modelo de lenguaje: no genera texto, no tiene parametros en el sentido de un LLM ni una ventana de contexto. Su relevancia es practica y docente: sirve como ejemplo reproducible de un checkpoint APPO completo (politica y critico) que se puede descargar, ejecutar con el script `enjoy` de Sample-Factory y reanudar para continuar el entrenamiento. El repositorio ocupa 0,2 GB y declara un rendimiento medio de recompensa de 9,95 +/- 5,05 en el entorno, sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y critico para RL profundo (APPO sobre observaciones visuales de ViZDoom); detalles exactos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint de Sample-Factory, no pensado para cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory, cargable con `sample_factory.huggingface.load_from_hub`; formato de fichero concreto no disponible |

## Arquitectura y entrenamiento

El modelo es un agente APPO entrenado con Sample-Factory 2.0 sobre el escenario `doom_health_gathering_supreme`. APPO combina PPO con workers asincronos que recolectan experiencias en paralelo y un buffer de politicas desfasadas (lagged policies), lo que permite entrenamiento distribuido con mayor throughput que PPO sincrono. La politica consume observaciones visuales del entorno ViZDoom; la model card no detalla el backbone (tipicamente una CNN con capas recurrentes en la configuracion de Sample-Factory), ni el numero de capas, ni los hiperparametros como tasa de aprendizaje, tamano de lote o numero de workers.

No se dispone de informacion sobre el dataset de entrenamiento (en RL, la experiencia la genera el propio entorno), el numero total de pasos de entorno consumidos, ni si se aplico alguna fase de ajuste posterior. La model card indica como continuar el entrenamiento con `--restart_behavior=resume --train_for_env_steps=10000000000`.

## Capacidades

- Control de politica en el entorno `doom_health_gathering_supreme` de ViZDoom: el agente decide acciones a partir de observaciones (frame o conjunto de variables segun configuracion), orientadas a recoger botellas de salud y maximizar la recompensa.
- Aprendizaje por refuerzo visual: procesa observaciones de pantalla del juego, no texto.
- Reanudacion de entrenamiento: el checkpoint puede cargarse y seguir entrenando con Sample-Factory.
- Ejecucion de evaluacion mediante el script `enjoy` correspondiente al entorno.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, generacion de texto, codigo, matematicas, vision general fuera de ViZDoom, ni capacidades multilingues.
- No dispone de modo thinking ni de salidas de audio o texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el checkpoint permite a estudiantes ejecutar un agente APPO ya entrenado en ViZDoom sin tener que entrenar desde cero, y comparar su comportamiento con el de sus propios modelos.
- Reproduccion de experimentos academicos: al fijar los pesos y el entorno, se puede validar la recompensa declarada (9,95 +/- 5,05) y comprobar la sensibilidad a factores aleatorios del entorno.
- Base para ajuste fino (continuing training): sirve como punto de partida para experimentos de refinamiento, por ejemplo cambiando recompensas, anadiendo puncion de salud o aumentando la dificultad del escenario.
- Investigacion en robustez y generalization: permite estudiar como generaliza un agente entrenado en `doom_health_gathering_supreme` a variantes del escenario o a otras configuraciones de ViZDoom.
- Referencia para comparacion de algoritmos: util como checkpoint APPO de referencia frente a otros algoritmos (PPO, DQN) en el mismo entorno.
- Evaluacion de infraestructura de entrenamiento distribuido: adecuado para probar pipelines de Sample-Factory en cluster con reanudacion, push al Hub y carga remota.
- Demo interactiva de agentes de RL en entorno de juego: puede integrarse en notebooks o scripts que carguen el checkpoint y rendericen la partida para fines divulgativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno / dataset | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9,95 +/- 5,05 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparacion cuantitativa con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 0,2 GB, lo que sugiere un checkpoint pequeno (politica y critico); en inferencia es probable que quepa en GPU consumer, aunque no se proporciona cifra de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del checkpoint y la naturaleza de ViZDoom, no se requiere GPU de datacenter.
- Cabe en GPU consumer: no hay datos oficiales; el tamano del repositorio es compatible con una GPU de gama media, pero se trata de una inferencia no confirmada por el autor.
- Opciones de despliegue: Sample-Factory (`sample_factory.huggingface.load_from_hub` y scripts `enjoy`/`train`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a agentes RL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia estructural, este checkpoint es comparable a otros agentes APPO publicados en el ecosistema Sample-Factory para ViZDoom, pero no hay tabla comparativa oficial.

| Modelo | Algoritmo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v2 | APPO | doom_health_gathering_supreme | no disponible | no disponible | Hugging Face |
| Otros agentes ViZDoom de Sample-Factory | APPO / PPO | distintos | no disponible | no disponible | no disponible |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y robustez: al tratarse de un agente entrenado en un unico escenario de ViZDoom, su politica esta especializada en ese entorno y no se espera que transfera fuera de `doom_health_gathering_supreme` sin reentrenamiento.
- Alucinacion: no aplica en el sentido habitual de LLM; el riesgo analogo es que la politica aprenda atajos del entorno y obtenga recompensas altas sin el comportamiento deseado.
- Verificacion: la metrica `mean_reward` declarada en el model-index figura con `verified: false`, por lo que no esta validada por un tercero. La desviacion estandar (+/- 5,05) es alta respecto a la media (9,95), lo que indica variabilidad considerable entre episodios.
- Idioma: no aplica (no hay procesamiento de lenguaje).
- Licencia: no disponible; no se puede asumir uso comercial sin consultar al autor.
- Caveat de produccion: es un checkpoint docente de bajo impacto (0 descargas, 0 likes); no hay evidencia de validacion exhaustiva, y la reanudacion exacta del entrenamiento puede requerir ajustar `--train_for_env_steps` como indica la model card.
- El entorno ViZDoom requiere la instalacion correcta de dependencias (VizDoom, Sample-Factory, GPU/CUDA segun configuracion); no se detallan versiones en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme_v2
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
