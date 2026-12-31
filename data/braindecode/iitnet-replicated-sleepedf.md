# braindecode/iitnet-replicated-sleepedf

## Resumen

IITNet (`braindecode/iitnet-replicated-sleepedf`) es un checkpoint supervisado que replica la arquitectura IITNet (Intra- and inter-epoch temporal context network) sobre el conjunto Sleep-EDF (Kemp2000Analysis) dentro del marco de evaluacion NeuralBench del proyecto Braindecode. El modelo aborda la clasificacion automatica de fases del sueno a partir de EEG monocanal bruto, concretamente sobre la tarea `_sleep_stage_last10` con ventanas de 300 s a 120 Hz.

Lo relevante de esta publicacion no es su rendimiento absoluto, sino su funcion como referencia reproducible: se entrena desde cero (sin pesos preentrenados) con una particion cross-subject y se documentan los resultados de tres semillas junto con los commits exactos de `braindecode`, `neuralbench` y `neuraltrain`. El checkpoint subido corresponde a la semilla 35, la mejor de las tres ejecuciones.

El modelo es muy pequeno (814.421 parametros) y sus metricas son bajas: exactitud de test de 0,3774 y balanced accuracy de 0,3688 en la semilla publicada. La propia model card advierte de que los resultados de NeuralBench no son comparables con los del paper original, que emplea protocolos within-subject o subject-dependent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IITNet (red de contexto temporal intra- e inter-epoca sobre EEG monocanal) |
| Parametros totales | 814.421 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 300 s de senal a 120 Hz (10 epocas secuenciales de 30 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de senal EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `best.ckpt` (PyTorch Lightning, 3,39 MB); configuracion en `config.yaml` |

## Arquitectura y entrenamiento

IITNet combina una extraccion de caracteristicas de sub-epoca con una capa recurrente que modela el contexto temporal tanto dentro de cada epoca de 30 s como entre epocas consecutivas. En esta replicacion la entrada es EEG monocanal a `sfreq=120.0 Hz` con `start=0.0 s` y `duration=300.0 s`, es decir, una secuencia de 10 epocas de 30 s por muestra. El checkpoint se inicializa aleatoriamente, sin cargar pesos preentrenados de ningun modelo previo.

El entrenamiento se realizo con NeuralBench sobre Sleep-EDF (Kemp2000Analysis), tarea `_sleep_stage_last10`, usando `SklearnSplit` por sujeto (val=0,2, test=0,2) y el filtro de subconjunto `timeline_index < 20`. Se optimizo durante un maximo de 10 epocas con early stopping de paciencia 4 sobre `val/bal_acc`. La semilla subida es la 35, seleccionada por ser la mejor de la ejecucion de tres semillas (33, 34, 35) en `wave2-hpu-fastback3/iitnet_sleep10_fast`. El codigo corresponde a los commits `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode) y `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain).

## Capacidades

- Clasificacion de fases del sueno a partir de EEG monocanal bruto en ventanas de 300 s (10 epocas de 30 s).
- Modelado de contexto temporal intra-epoca e inter-epoca mediante componentes recurrentes.
- Inferencia supervisada de una unica tarea (`_sleep_stage_last10`) con el preprocesado estandarizado de NeuralBench.
- Ejecucion en CPU o GPU con un coste computacional minimo dado su tamano (menos de un millon de parametros).
- Reproducibilidad de experimentos: el repositorio incluye la configuracion completa (`config.yaml`) y los commits exactos de las dependencias.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de sleep scoring: sirve como punto de partida verificado para replicar la linea base de IITNet en NeuralBench con los mismos splits, preprocesado y semillas.
- Evaluacion comparativa de modelos de EEG: al estar entrenado con el protocolo estandarizado de NeuralBench, permite comparar arquitecturas bajo condiciones identicas de particion cross-subject.
- Validacion de pipelines de datos de sueno: util para comprobar que el cargador de Sleep-EDF, el filtrado por `timeline_index < 20` y el remuestreo a 120 Hz producen tensores correctos antes de entrenar modelos mayores.
- Docencia e investigacion inicial en senales biomedicas: su tamano reducido (814.421 parametros) permite ejecutar ciclos completos de entrenamiento e inferencia en hardware modesto, lo que facilita experimentos de aula o pruebas de concepto.
- Referencia de linea base en estudios de foundation models de EEG: la model card senala que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar, por lo que este checkpoint sirve como suelo de comparacion frente a modelos preentrenados.
- Pruebas de integracion en Braindecode: al fijar los commits de `braindecode` y `neuralbench`, se puede usar como caso de prueba de regresion en el PR `braindecode/braindecode#1988`.
- Analisis de variabilidad entre semillas: las metricas de tres semillas publicadas permiten estudiar la sensibilidad del entrenamiento a la inicializacion en tareas de clasificacion de sueno con pocos datos.

## Benchmarks y rendimiento

Metricas obtenidas en NeuralBench para la tarea `_sleep_stage_last10` sobre Sleep-EDF (Kemp2000Analysis):

| Metrica | Semilla subida (35) | Media ± desviacion de 3 semillas |
|---|---:|---:|
| `test/acc` | 0,3774 | 0,3622 ± 0,2055 (n=3) |
| `test/bal_acc` | 0,3688 | 0,3556 ± 0,0127 (n=3) |
| `test/f1_score_macro` | 0,2470 | 0,2315 ± 0,0336 (n=3) |
| `test/f1_score_micro` | 0,3774 | 0,3622 ± 0,2055 (n=3) |
| `test/auroc` | 0,6278 | 0,6612 ± 0,0767 (n=3) |
| `test/auprc` | 0,3170 | 0,3393 ± 0,0364 (n=3) |
| `test/loss` | 2,1155 | 2,1388 ± 0,1186 (n=3) |
| `val/bal_acc` | 0,3112 | 0,3269 ± 0,0199 (n=3) |

La model card referencia tres conjuntos de resultados del paper original (Sleep-EDF-20, MASS-SS3 y SHHS-1), pero no incluye las cifras concretas en la informacion disponible, por lo que no se reproducen aqui. Tampoco se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 3,39 MB y el modelo tiene 814.421 parametros, por lo que incluso el estado de activaciones de una ventana de 300 s a 120 Hz cabe holgadamente en memoria de CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el cuello de botella sera la carga de datos, no el calculo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, y tambien en CPU.
- Opciones de despliegue: PyTorch / PyTorch Lightning (formato nativo del checkpoint), Braindecode para el preprocesado de EEG y NeuralBench para la evaluacion estandarizada. No se han publicado conversiones a ONNX, TorchScript ni formatos de llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna, el propio autor indica que los modelos entrenados desde cero en NeuralBench sin pesos publicados suelen rendir cerca del azar, y que sus resultados no son directamente comparables con los del paper de IITNet, que emplea configuraciones within-subject o subject-dependent.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IITNet (replicacion NeuralBench, este modelo) | 814.421 | 300 s a 120 Hz | MIT | Hugging Face (`braindecode/iitnet-replicated-sleepedf`) |
| IITNet original (paper, BSPC 2020) | no disponible | 300 s (L=10 epocas de 30 s) en Sleep-EDF-20 | no disponible | no disponible |
| Alternativas NeuralBench | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: la exactitud de test es 0,3774 y la balanced accuracy 0,3688; el modelo no es apto para uso clinico ni para decisiones diagnosticas.
- Alta varianza entre semillas: la desviacion estandar de `test/acc` es 0,2055 sobre tres semillas, lo que indica una sensibilidad marcada a la inicializacion.
- Protocolo no comparable con el paper: NeuralBench usa preprocesado estandarizado y particiones cross-subject, mientras que el paper original reporta configuraciones within-subject; las cifras no son directamente equiparables.
- Entrenado desde cero: no se cargan pesos preentrenados, lo que limita la calidad de las representaciones aprendidas con solo 10 epocas de entrenamiento.
- Tarea unica: el modelo solo clasifica la tarea `_sleep_stage_last10`; no generaliza a otras tareas de EEG sin reentrenamiento.
- Dependencia de versiones: los resultados estan ligados a los commits concretos de `braindecode` y `neuralbench`, por lo que cambios en esas librerias pueden alterar la reproducibilidad.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no exime de la responsabilidad sobre el uso de un modelo con metricas tan bajas en un ambito sensible como el sueno.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar sesgo derivado de la composicion de sujetos de Sleep-EDF y del filtro `timeline_index < 20`.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones erroneas con alta confianza en fases poco representadas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/iitnet-replicated-sleepedf
- Paper IITNet: https://doi.org/10.1016/j.bspc.2020.102037
- PR de Braindecode: `braindecode/braindecode#1988` (sin URL completa en la informacion proporcionada)
- Repositorio Braindecode: no disponible en la informacion proporcionada
- Repositorio NeuralBench: no disponible en la informacion proporcionada
