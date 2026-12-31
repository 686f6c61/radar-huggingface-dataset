# braindecode/bimodallstm-replicated-faced

## Resumen

`bimodallstm-replicated-faced` es un checkpoint supervisado de replicación del modelo `BimodalLSTM` (PR `braindecode/braindecode#2033`), entrenado con el framework NeuralBench sobre el conjunto de datos FACED (Chen2023Large) para la tarea de reconocimiento de emociones a partir de señales EEG. Lo publica la organizacion braindecode, referente en decodificacion de senales neurales con aprendizaje profundo, y se enmarca en los esfuerzos de reproducibilidad de arquitecturas de la literatura sobre interfaces cerebro-computador.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una red recurrente bimodal LSTM de muy pequeno tamano (71.017 parametros totales) disenada para clasificar emociones a partir de ventanas de 5 segundos de EEG muestreado a 120 Hz. Su relevancia radica en que forma parte de NeuralBench, un banco de pruebas estandarizado que fija preprocesado y particiones train/val/test, permitiendo comparar de forma controlada arquitecturas propuestas en articulos cientificos frente a modelos fundacionales.

El checkpoint subido corresponde a la semilla 34 (mejor de una ejecucion con semillas 33, 34 y 35). Los resultados en test son practicamente aleatorios (accuracy 0.1252, AUROC 0.5116), algo que la propia model card atribuye a las condiciones estandarizadas de NeuralBench, donde los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bimodal LSTM (red recurrente, segun PR `braindecode/braindecode#2033`) |
| Parametros totales | 71.017 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de 5,0 s a 120 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de clasificacion EEG); idiomas no disponibles |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 0,29 MB) |

Datos adicionales del protocolo: frecuencia de muestreo `sfreq=120.0 Hz`, inicio `start=0.0 s`, duracion de ventana `duration=5.0 s`, split predefinido del estudio en train/val/test.

## Arquitectura y entrenamiento

`BimodalLSTM` es una red recurrente LSTM bimodal que procesa dos flujos de caracteristicas de forma independiente o conjunta (segun la implementacion del PR #2033 de braindecode) y produce una clasificacion de emocion. Con solo 71.017 parametros totales, se trata de una arquitectura muy compacta pensada para demostrar la viabilidad de la replicacion bajo el protocolo de NeuralBench. La model card no detalla la composicion exacta de las capas ni el numero de unidades ocultas, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizo desde cero (inicializacion aleatoria, sin cargar pesos preentrenados) sobre FACED (Chen2023Large), tarea `emotion`. Se optimizo durante hasta 50 epocas con parada temprana (paciencia 10) monitorizando `val/bal_acc`. El checkpoint publicado corresponde a la semilla 34 de una ejecucion de 3 semillas (33, 34, 35) guardada en `wave2b/bimodallstm_faced`. Las versiones de software exactas son: commit `a70d83f546228b706e474f8d3342e82c2894f63e` de neuralbench/neuraltrain y commit `7b062b84f0b71730967f36e7dde620da3a297d75` de braindecode.

## Capacidades

- Clasificacion binaria o multiclase de emociones a partir de ventanas de EEG de 5 segundos en FACED (`emotion`).
- Procesamiento de senales neuronales muestreadas a 120 Hz dentro del marco NeuralBench.
- Arquitectura bimodal, disenada para combinar dos modalidades o flujos de entrada (segun el modelo original de 2017 en ICONIP sobre reconocimiento multimodal de emociones con EEG y caracteristicas perifericas).
- Entrenable y evaluable con PyTorch Lightning (checkpoint `best.ckpt` + fichero `config.yaml` completo de NeuralBench/`exca`).
- Reproducibilidad: resultados reportados con media y desviacion tipica de 3 semillas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo discriminativo especializado.

## Casos de uso

- Replicacion de investigacion en BCI: el modelo sirve como referencia reproducible de `BimodalLSTM` bajo entorno estandarizado, permitiendo a investigadores validar una implementacion frente al articulo original.
- Evaluacion comparativa de arquitecturas EEG: al estar integrado en NeuralBench, se puede incluir como baseline ligero (71.017 parametros) frente a modelos fundacionales de mayor tamano en la misma tarea FACED.
- Experimentos de sensibilidad a la ventana temporal: con ventanas fijas de 5 s y se distingue: se estudio se puede reejecutar variando `duration` o `sfreq` usando la `config.yaml` incluida, para analizar degradacion o mejora del rendimiento.
- Tests de integracion de `braindecode`: el checkpoint y su configuracion sirven como fixture en pipelines de CI para comprobar que los cambios en `braindecode` (commit referencia) no rompen la carga de checkpoints y la evaluacion en datasets estandar.
- Clasificacion de emociones en escenarios controlados de laboratorio: para prototipos academicos que requieran un clasificador de emociones a partir de EEG en reposo o con estimulos, aunque con las advertencias de rendimiento cercano al azar.
- Analisis de rendimiento cerca del azar: util como caso de estudio metodologico sobre por que los modelos entrenados desde cero bajo particiones cross-subject pueden rendir en niveles de azar, frente a modelos preentrenados.
- Prototipado de extraccion de caracteristicas: el `config.yaml` permite reutilizar el pipeline de carga y preprocesado de FACED a 120 Hz en nuevos experimentos, aunque el rendimiento del checkpoint en si sea muy bajo.

## Benchmarks y rendimiento

| Metric | Semilla 34 (checkpoint subido) | Media ± desviacion (n=3, semillas 33-35) |
|---|---:|---:|
| `test/acc` | 0.1252 | 0.1193 ± 0.0059 |
| `test/bal_acc` | 0.1252 | 0.1193 ± 0.0059 |
| `test/f1_score_macro` | 0.0998 | 0.0937 ± 0.0053 |
| `test/f1_score_micro` | 0.1252 | 0.1193 ± 0.0059 |
| `test/auroc` | 0.5116 | 0.5149 ± 0.0038 |
| `test/auprc` | 0.1211 | 0.1222 ± 0.0022 |
| `test/loss` | 2.2133 | 2.2113 ± 0.0026 |
| `val/bal_acc` | 0.1545 | 0.1556 ± 0.0024 |

Los resultados de comparativa frente a modelos de la literatura en DEAP o SEED que aparecen en el articulo original (Chen et al., ICONIP 2017) no se han transcrito en la tarjeta mas alla de la referencia: las celdas de benchmarks en el paper figuran vacias en la informacion disponible. No se han publicado resultados de benchmarks frente a otros modelos de NeuralBench en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB para los pesos (71.017 parametros, fichero `best.ckpt` de 0,29 MB); cabe holgadamente en cualquier GPU, incluso en memoria de CPU o entornos embebidos.
- GPU recomendadas: cualquiera; por la escala del modelo, la latencia no depende de tener una GPU de gama alta. A100, H100 o RTX 4090 son sobredimensionadas; una GPU integrada o incluso CPU es suficiente.
- Cabe en consumer GPU: si, y tambien en CPU, Raspberry Pi o dispositivos de borde.
- Opciones de despliegue: al ser un checkpoint de PyTorch Lightning y formar parte de braindecode, el despliegue natural es via Python (PyTorch, `braindecode`, `neuralbench`/`exca`). No consta soporte para vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput estimados: no disponibles. Por el tamano, el coste de inferencia por ventana es minimo; los cuellos de botella reales estaran en la carga del EEG y el preprocesado (filtrado, segmentacion, downsample a 120 Hz).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dataset | Rendimiento test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BimodalLSTM (este) | 71.017 | FACED (`emotion`), NeuralBench | acc 0.1252 / AUROC 0.5116 (seed 34) | MIT | Hugging Face, `braindecode/bimodallstm-replicated-faced` |
| Modelo original Chen et al. 2017 (multimodal EEG + perifericos) | no disponible | DEAP (valence/arousal), SEED | no disponible (valores del articulo no transcritos en la tarjeta) | no disponible en la informacion | articulo ICONIP/LNCS 10638, 2017 (https://doi.org/10.1007/978-3-319-70093-9_86) |
| Otros modelos de NeuralBench | no disponible | mismos datasets estandarizados | no disponible | no disponible | no disponible en la informacion |

No hay tabla comparativa adicional concreta en la informacion proporcionada; los modelos equivalentes de la misma categoria son otros checkpoints de NeuralBench, cuyos valores no se han detallado.

## Limitaciones y advertencias

- Rendimiento practicamente aleatorio en test: `test/acc` 0.1252 y `test/auroc` 0.5116, indicativos de un clasificador practicamente inutil para produccion. La model card lo atribuye a que los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar bajo el protocolo cross-subject de NeuralBench.
- Riesgo de sobreinterpretacion: la propia model card advierte de que los resultados no son directamente comparables con evaluaciones within-subject o subject-dependent del articulo original.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al entrenarse sobre un unico dataset (FACED), cabe esperar sesgos de dominio y poblacion, pero no se documentan explicitamente.
- Alucinacion: no aplica (modelo discriminativo, no generativo).
- Limitaciones de contexto o idioma: no aplica lenguaje natural; la ventana de entrada esta fijada a 5 s a 120 Hz en el protocolo de evaluacion.
- Licencia MIT: permite uso comercial y modificacion, siempre que se mantenga la atribucion correcta. No obstante, conviene revisar tambien las condiciones de uso del dataset FACED (Chen2023Large), no documentadas en la tarjeta.
- Caveat de produccion: el checkpoint es de replicacion academica; no debe emplearse en sistemas clinicos o de diagnostico sin validacion adicional.
- Dependencias de versiones concretas: los commits de braindecode (`7b062b84...`) y neuralbench/neuraltrain (`a70d83f5...`) condicionan la reproduccion exacta de los resultados.
- Tamano del repo de 0,0 GB (en la practica 0,29 MB para `best.ckpt`); baja huella pero tambien baja capacidad representacional, dado el reducido numero de parametros.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/bimodallstm-replicated-faced
- PR de braindecode: https://github.com/braindecode/braindecode/pull/2033 (referenciado como `braindecode/braindecode#2033`)
- Repositorio braindecode (commit referencia): https://github.com/braindecode/braindecode/tree/7b062b84f0b71730967f36e7dde620da3a297d75
- Paper original: https://doi.org/10.1007/978-3-319-70093-9_86 (Multimodal emotion recognition using deep neural networks, ICONIP / LNCS 10638, 811-819, 2017)
