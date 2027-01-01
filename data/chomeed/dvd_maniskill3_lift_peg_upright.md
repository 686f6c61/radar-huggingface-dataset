# chomeed/dvd_maniskill3_lift_peg_upright

## Resumen

`chomeed/dvd_maniskill3_lift_peg_upright` es un paquete de artefactos para la tarea robótica **LiftPegUpright** del entorno ManiSkill3, publicado como material reproducible del articulo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027. No es un modelo de lenguaje, sino un conjunto de pesos y datos para refinar una política de imitacion congelada mediante aprendizaje por refuerzo en linea.

La idea central de DVD es sustituir la funcion Q tradicional por dos componentes: un modelo de dinamica que predice el estado latente siguiente a partir de un chunk de acciones, y un modelo de valor que puntua ese estado latente. Sobre esa base se refinan dos metodos de RL (DICE-RL y DSRL) a partir de una política flow-matching multi-tarea entrenada por imitacion con 1.200 demostraciones.

El repositorio ocupa 13,7 GB e incluye demostraciones, la política base, los modelos de dinamica y valor, adaptadores LoRA de RoboMeter-4B para etiquetado de progreso y las políticas refinadas. Su relevancia es practica: permite reproducir los resultados del articulo y reutilizar el pipeline DVD en otras tareas de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política base flow-matching (DiT multi-tarea, chunks de 8 pasos); modelo de dinamica tipo Transformer sobre features DINOv2-S/14; modelo de valor como ensemble de 3 redes con readout de atencion (4 queries) |
| Parametros totales | no disponible (no se desglosa el numero de parametros por componente) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; horizonte de chunk de 8 pasos, rollouts a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors y `.pt`; informacion LeRobot dataset v3.0; adaptadores LoRA y modelo fusionado para RoboMeter-4B |

## Arquitectura y entrenamiento

La política base (`base_policy/`, 1,00 GB) es un modelo DiT multi-tarea entrenado por imitacion durante 10.000 pasos sobre 1.200 demostraciones (204.782 fotogramas a 20 Hz, dos camaras de 224x224), y propone chunks de acciones de 8 pasos. El modelo de dinamica (`dynamics/`, 0,06 GB) es un predictor Transformer entrenado sobre features de parches congeladas de DINOv2-S/14 de ambas camaras: dado un chunk de acciones, predice features y propiocepcion a 8 pasos vista. El modelo de valor (`value/`, 0,03 GB) es un ensemble de 3 redes con un readout de atencion de 4 queries por camara, inicializado con etiquetas de progreso de RoboMeter o con retornos Monte Carlo.

El refinamiento en linea emplea dos variantes, DICE-RL y DSRL, con el modelo de dinamica `wm_dinov2s14_ph_conv_150k_cont150k` y el modelo de valor `robometer_progress`. Para generar las etiquetas de progreso se ajusta RoboMeter-4B con LoRA durante 1.000 pasos (variante `failure_cut`, que recorta los rollouts fallidos en el punto de fallo irreversible). Un checkpoint DVD incluye tambien el modelo de dinamica y el de valor tal como quedan tras el refinamiento.

## Capacidades

- Generacion de acciones robóticas en chunks de 8 pasos para la tarea LiftPegUpright en ManiSkill3.
- Refinamiento de políticas por imitacion mediante RL en linea (DICE-RL y DSRL) con evaluador DVD.
- Prediccion de estados latentes futuros (features DINOv2-S/14 y propiocepcion) a partir de chunks de acciones.
- Estimacion de valor de estados latentes mediante ensemble con atencion multi-query por camara.
- Etiquetado automatico de progreso de tarea en fotogramas de rollout con RoboMeter-4B ajustado por LoRA.
- Uso de dos camaras RGB de 224x224 y datos propioceptivos.
- No soporta generacion de texto, codigo, matematicas, vision general ni tool calling: es un paquete específico de robótica.

## Casos de uso

- Reproduccion de resultados del articulo: descargar los artefactos con `scripts/fetch_assets.sh --task lift_peg --with refined` y ejecutar los configs de cada metodo para replicar las curvas de exito en LiftPegUpright.
- Evaluacion comparativa de metodos de refinamiento: los checkpoints `dicerl_dvd`, `dicerl_q`, `dsrl_dvd` y `dsrl_q` permiten comparar DVD frente a la línea base Direct-Q con el mismo presupuesto de 600k pasos de entorno.
- Inicializacion de experimentos propios: reutilizar `base_policy/` como política congelada y `dynamics/`/`value/` como punto de partida para refinar en una tarea nueva de manipulacion con el codigo DVD.
- Etiquetado de progreso en rollouts: ajustar RoboMeter-4B con LoRA (patron ya validado, 1.000 pasos) para obtener etiquetas de progreso que inicialicen un modelo de valor en otra tarea.
- Estudio de ablaciones: el modelo de valor `mc_return` frente a `robometer_progress` permite reproducir la ablacion de inicializacion de valor descrita en la model card.
- Analisis de fallos: la variante `failure_cut` de RoboMeter sirve para estudiar como el recorte de rollouts fallidos afecta al aprendizaje de valor en tareas con fallos irreversibles.
- Integracion en pipelines de investigacion en servidor: descarga selectiva por patrones (`allow_patterns`) para cargar solo la política base o solo las políticas refinadas, evitando los 9,44 GB del paquete RoboMeter.

## Benchmarks y rendimiento

Los unicos datos de exito publicados en la model card corresponden a DSRL retrenado en diciembre de 2026 (no son las ejecuciones del articulo), evaluado en 100 episodios a 550k, 575k y 600k pasos:

| Método | 550k pasos | 575k pasos | 600k pasos |
|---|---|---|---|
| DSRL+DVD | 85% | 82% | 81% |
| DSRL+Direct-Q | 80% | 83% | 83% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplica, al tratarse de una tarea de manipulacion robótica. No hay cifras de exito publicadas para DICE-RL en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita para la inferencia de la política base (1,00 GB de pesos) ni para los modelos de dinamica (0,06 GB) y valor (0,03 GB). El paquete RoboMeter-4B completo ocupa 9,44 GB en disco (adaptador, cabezales personalizados y modelo fusionado), por lo que su carga requiere VRAM en orden de decenas de GB o descarga a CPU.
- GPU recomendadas: no disponible. El refinamiento en linea se ejecuto en dos clusters distintos (las ejecuciones de LiftPegUpright de DICE-RL no estan en el repo), pero no se especifican modelos de GPU.
- Cabe en GPU de consumo: no disponible como afirmacion del autor; los pesos de política, dinamica y valor suman alrededor de 1,1 GB, pero no se detalla el consumo de memoria del entorno ManiSkill3 y de los encoders congelados.
- Opciones de despliegue: scripts propios del repositorio `github.com/chomeed/dvd` y descarga via `huggingface_hub.snapshot_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefactos.
- Latencia y throughput: no disponibles. Se conoce la frecuencia de captura de las demostraciones (20 Hz) y el horizonte de chunk (8 pasos), pero no tiempos de inferencia medidos.
- Dependencias externas no incluidas: encoders congelados DINOv2-S/14 y CLIP ViT-B/16, y el modelo base RoboMeter-4B, que deben obtenerse de sus publicaciones originales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Tarea | Refinamiento en linea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chomeed/dvd_maniskill3_lift_peg_upright | Paquete de política + dinamica + valor + datos | 13,7 GB | LiftPegUpright (ManiSkill3) | Si (DICE-RL, DSRL) | no disponible | Hugging Face |
| Otras tareas de la coleccion DVD (`chomeed/dvd-6acf4093c7708d288bf0c223`) | Mismo pipeline DVD | no disponible | Otras tareas de manipulacion | Si | no disponible | Hugging Face |
| Políticas base tipo flow-matching de ManiSkill3 | Política de imitacion | no disponible | Tareas de manipulacion | No | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica de rendimiento con alternativas concretas; los unicos datos cuantitativos son las tasas de exito de DSRL indicadas en la seccion de benchmarks.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial; hay que consultar el repositorio antes de cualquier despliegue productivo.
- Cobertura limitada: el paquete cubre solo la tarea LiftPegUpright; las demás tareas del articulo estan en otra coleccion.
- Las ejecuciones DSRL incluidas fueron retrenadas en diciembre de 2026 con el commit `ef28148` y no son las que respaldan las cifras del articulo; las ejecuciones de DICE-RL se entrenaron en otro cluster y no estan en el repositorio.
- Rendimiento no monotono observado en DSRL+DVD: 85%, 82% y 81% de exito a 550k, 575k y 600k pasos respectivamente, lo que indica variabilidad entre checkpoints.
- No se incluyen replay buffers, checkpoints intermedios, ni los encoders DINOv2-S/14, CLIP ViT-B/16 y RoboMeter-4B base; sin ellos, los scripts no funcionan.
- Riesgo de fallo o alucinacion de acciones: como política de imitacion refinada por RL en un entorno simulado, no hay garantias de transferencia al mundo real; la model card no reporta evaluacion en hardware fisico.
- Los dos ficheros de las políticas DSRL (`.zip` y `_dvd.pt`) deben usarse juntos; intercambiarlos o separarlos invalida la evaluación.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no aplica ni se indica; los artefactos no incluyen procesamiento de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/dvd_maniskill3_lift_peg_upright
- Codigo: https://github.com/chomeed/dvd
- Coleccion DVD con el resto de tareas: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Articulo referenciado: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027 (enlace no disponible en la informacion proporcionada)
