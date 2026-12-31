# braindecode/strnn-replicated-eegmmidb

## Resumen

STRNN es un modelo de red neuronal recurrente espaciotemporal para el analisis de senales EEG, implementado en la libreria Braindecode y replicado en el banco de pruebas NeuralBench. El checkpoint publicado corresponde a un entrenamiento supervisado desde cero sobre el conjunto de datos PhysioNet-MI / EEGMMIDB (Schalk2004Bci2000), orientado a la tarea de imaginería motora con clasificacion multiclase. Lo desarrolla la comunidad Braindecode a partir del articulo original de Zhang et al. (IEEE Transactions on Cybernetics, 2019) sobre reconocimiento de emociones con EEG.

El modelo es extremadamente pequeno: 22.507 parametros totales, lo que lo convierte en un caso de estudio de replicacion mas que en un modelo de proposito general. Su relevancia actual radica en que forma parte de NeuralBench, un marco estandarizado de evaluacion de modelos EEG que permite comparar arquitecturas bajo un protocolo comun de preprocesado y division cross-subject. Los resultados obtenidos en este checkpoint estan cerca del azar (accuracy de 0,2694 y AUROC de 0,5307), lo que refleja las dificultades de entrenar modelos desde cero sin pesos preentrenados en tareas de imaginería motora con division por sujeto.

No es un modelo de lenguaje ni un transformer: se trata de una red recurrente especializada en clasificacion de series temporales EEG, sin capacidades de generacion de texto, codigo ni multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente espaciotemporal (STRNN) |
| Parametros totales | 22.507 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 4,5 s a 200 Hz (900 muestras) tras inicio a 0,5 s |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | No aplica (modelo de senales EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 0,17 MB) acompanado de `config.yaml` |

## Arquitectura y entrenamiento

La arquitectura STRNN (Spatial-Temporal Recurrent Neural Network) combina extraccion de caracteristicas espaciales sobre los canales EEG con modelado temporal recurrente. El entrenamiento se realizo desde cero con inicializacion aleatoria, sin cargar pesos preentrenados de ningun modelo previo. La optimizacion se llevo a cabo durante un maximo de 50 epocas con early stopping de paciencia 10 sobre la metrica `val/bal_acc`.

El protocolo de NeuralBench emplea una division cross-subject (`SklearnSplit` por `subject`, con val=0,2 y test=0,2) y un filtro de subconjunto `subject <= 'Schalk2004Bci2000/S020'`. La senal se muestrea a 200 Hz con una ventana que comienza en 0,5 s y dura 4,5 s. El checkpoint publicado corresponde a la semilla 34, seleccionada como mejor resultado de una ejecucion de tres semillas (33, 34 y 35) en el experimento `wave2b-fix5/strnn_eegmmidb`. Las dependencias de codigo son los commits `a70d83f546228b706e474f8d3342e82c2894f63e` de neuralbench/neuraltrain y `7b062b84f0b71730967f36e7dde620da3a297d75` de braindecode.

## Capacidades

- Clasificacion de senales EEG de imaginería motora en un esquema multiclase bajo division cross-subject.
- Extraccion conjunta de patrones espaciales (canales) y temporales (secuencias) mediante capas recurrentes.
- Inferencia sobre ventanas de 4,5 s muestreadas a 200 Hz.
- Integracion con el ecosistema Braindecode y NeuralBench para evaluacion estandarizada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Replicacion y auditoria de resultados cientificos: permite reproducir el resultado de STRNN sobre EEGMMIDB bajo el protocolo NeuralBench con la semilla 34 y comparar frente a las semillas 33 y 35.
- Linea base en experimentos de imaginería motora: sirve como referencia de bajo coste computacional (22.507 parametros) para medir si arquitecturas mas grandes o modelos fundacionales mejoran realmente el rendimiento en division cross-subject.
- Validacion de pipelines de preprocesado EEG: al ser un modelo tan ligero, se puede ejecutar en segundos para comprobar que el pipeline de filtrado, ventaneado y division por sujeto produce resultados coherentes antes de lanzar entrenamientos mayores.
- Docencia y formacion en neurotecnologia: su tamano reducido y su checkpoint de 0,17 MB permiten inspeccionar la arquitectura completa y reproducir el entrenamiento en un portatil.
- Pruebas de integracion en Braindecode: util para verificar que cambios en la libreria (API de datasets, splits o metricas) no rompen un flujo de entrenamiento supervisado estandar.
- Estudio de la brecha cross-subject: al obtener metricas cercanas al azar (accuracy 0,2694, AUROC 0,5307), el modelo sirve para ilustrar y cuantificar la dificultad de generalizar entre sujetos en EEG sin preentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card para la semilla 34 y la media de tres semillas:

| Metrica | Semilla 34 (publicada) | Media +/- desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,2694 | 0,2630 +/- 0,0070 |
| `test/bal_acc` | 0,2697 | 0,2616 +/- 0,0084 |
| `test/f1_score_macro` | 0,2536 | 0,1965 +/- 0,0699 |
| `test/f1_score_micro` | 0,2694 | 0,2630 +/- 0,0070 |
| `test/auroc` | 0,5307 | 0,5166 +/- 0,0156 |
| `test/auprc` | 0,2900 | 0,2772 +/- 0,0145 |
| `test/loss` | 1,3973 | 1,5769 +/- 0,2666 |
| `val/bal_acc` | 0,3061 | 0,2832 +/- 0,0212 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La model card advierte de que los resultados de NeuralBench no son directamente comparables con los del articulo original, que emplea configuraciones within-subject o dependientes del sujeto y caracteristicas DE de 5 bandas sobre el conjunto SEED (62 canales, 9 ventanas temporales de 1 s a 200 Hz).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB; el checkpoint pesa 0,17 MB y el modelo tiene 22.507 parametros.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU A100, H100 o RTX 4090 solo aportaria ventaja en el entrenamiento por lotes, no en la inferencia.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o incluso en Raspberry Pi.
- Opciones de despliegue: el checkpoint es de PyTorch Lightning y se carga con Braindecode; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros modelos bajo el mismo protocolo NeuralBench, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Rendimiento cercano al azar: accuracy de 0,2694 y AUROC de 0,5307 en test, lo que indica que el modelo no generaliza bien entre sujetos.
- Entrenado desde cero: sin pesos preentrenados, lo que limita su utilidad practica frente a modelos fundacionales de EEG.
- Division cross-subject: sesgos y deriva de senal entre sujetos afectan negativamente al rendimiento; los resultados no son comparables con los del articulo original (within-subject sobre SEED).
- Subconjunto reducido: el filtro `subject <= 'Schalk2004Bci2000/S020'` limita los datos de entrenamiento y evaluacion a un subconjunto de sujetos.
- Riesgo de sobreajuste a la semilla: la variabilidad entre semillas es apreciable (desviacion de 0,0699 en F1 macro).
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no tiene garantias de rendimiento en produccion.
- No es un modelo de lenguaje: no debe emplearse para tareas de generacion de texto, codigo o razonamiento.
- No apto para uso clinico sin validacion adicional: las metricas publicadas no respaldan aplicaciones medicas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/strnn-replicated-eegmmidb
- Pull request de Braindecode: https://github.com/braindecode/braindecode/pull/2000
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Articulo original STRNN (IEEE Transactions on Cybernetics, 2019): https://doi.org/10.1109/TCYB.2017.2788081
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Commit de braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
