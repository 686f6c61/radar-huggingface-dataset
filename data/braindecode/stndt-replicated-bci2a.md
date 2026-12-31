# braindecode/stndt-replicated-bci2a

## Resumen

STNDT replicated on BCI Competition IV-2a es un checkpoint supervisado del modelo STNDT (Spatiotemporal Transformer for Neural Dynamics), una red de tipo transformer espaciotemporal disenada para modelar actividad neuronal y aplicada aqui a decodificacion de imagenes motoras en EEG. Lo publica la organizacion braindecode dentro del ecosistema NeuralBench, con el objetivo de replicar de forma estandarizada el protocolo de evaluacion del paper original (NeurIPS 2022).

El modelo resuelve una tarea de clasificacion de cuatro clases de imagenes motoras sobre el dataset BCI Competition IV-2a, con divisiones cross-subject (validacion y test del 20 % cada una), senal muestreada a 120 Hz y ventanas de 3 segundos a partir de 2,5 s. Tiene 1.228.218 parametros totales y se entrena desde cero, sin pesos preentrenados.

Su relevancia es metodologica: sirve como referencia reproducible y auditable para comparar arquitecturas de decodificacion EEG bajo un pipeline comun. Los resultados obtenidos (exactitud de 0,3559 en el seed subido, media de 0,3330 en tres seeds) son cercanos al azar en una tarea de cuatro clases, lo que ilustra la dificultad del regimen cross-subject cuando no hay preentrenamiento a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | STNDT (transformer espaciotemporal para actividad neuronal) |
| Parametros totales | 1.228.218 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica en sentido de LLM; ventana de entrada de 3,0 s de EEG a 120 Hz, con inicio en 2,5 s |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch Lightning (`best.ckpt`, 4,96 MB), con `config.yaml` asociado |

## Arquitectura y entrenamiento

STNDT (Spatiotemporal Transformer for Neural Dynamics, NeurIPS 2022) es una arquitectura transformer que modela la dinamica poblacional de senales neuronales combinando informacion espacial entre electrodos o neuronas y dependencias temporales mediante atencion. En esta replica se aplica a EEG de imagenes motoras del dataset BCI Competition IV-2a (referencia Tangermann2012Review), una tarea de cuatro clases.

El entrenamiento se realizo desde cero, con inicializacion aleatoria y sin cargar pesos preentrenados. La optimizacion uso hasta 50 epocas con parada temprana de paciencia 10 sobre `val/bal_acc`, en un split cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2). Se subio el mejor checkpoint del seed 34 dentro de una ejecucion de tres seeds (33, 34, 35) en `wave2b/stndt_bci2a`. El pipeline corresponde a NeuralBench/`exca` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`) y braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`).

## Capacidades

- Clasificacion de imagenes motoras en EEG con cuatro clases sobre BCI Competition IV-2a.
- Procesamiento de series temporales multicanal con ventanas de 3,0 s a 120 Hz.
- Modelado espaciotemporal conjunto de la actividad de multiples electrodos mediante atencion.
- Replica reproducible de un benchmark bajo protocolo NeuralBench, con semillas documentadas y metricas de validacion y test.
- Evaluacion con metricas balanceadas (exactitud balanceada, F1 macro y micro, AUROC y AUPRC).
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados academicos: permite verificar el rendimiento de STNDT en BCI IV-2a bajo un split cross-subject estandarizado, con seeds y commit fijados, para comparar con otras arquitecturas del catalogo NeuralBench.
- Linea base en investigacion de interfaces cerebro-computador: util como referencia cuantitativa (exactitud de 0,3559 y AUROC de 0,6345) frente a la cual medir mejoras de nuevos modelos de decodificacion.
- Integracion en pipelines de evaluacion automatizada: al ser un checkpoint PyTorch Lightning con `config.yaml`, encaja en frameworks de benchmarking que ejecutan entrenamiento y evaluacion de forma reproducible en CI.
- Prototipado de decodificadores de baja capacidad: con 1,2 M de parametros y 4,96 MB de checkpoint, es adecuado para validar rapidamente ideas de preprocesado, ventaneo o aumentacion de datos en EEG.
- Docencia y formacion en neurotecnologia: sirve para ilustrar el impacto del regimen cross-subject y de la inicializacion aleatoria en tareas de imagenes motoras.
- Analisis de sensibilidad a hiperparametros: la configuracion completa (`exca`) y el rango de tres seeds permiten estudiar varianza entre ejecuciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Metricas publicadas en la model card (tarea de imagenes motoras de BCI Competition IV-2a, split cross-subject):

| Metrica | Seed 34 (subido) | Media ± desviacion (3 seeds) |
|---|---:|---:|
| `test/acc` | 0,3559 | 0,3330 ± 0,0198 |
| `test/bal_acc` | 0,3559 | 0,3330 ± 0,0198 |
| `test/f1_score_macro` | 0,3514 | 0,3264 ± 0,0216 |
| `test/f1_score_micro` | 0,3559 | 0,3330 ± 0,0198 |
| `test/auroc` | 0,6345 | 0,6051 ± 0,0254 |
| `test/auprc` | 0,3685 | 0,3377 ± 0,0273 |
| `test/loss` | 1,3574 | 1,4864 ± 0,1371 |
| `val/bal_acc` | 0,3550 | 0,3516 ± 0,0159 |

En una tarea de cuatro clases, el azar corresponde a una exactitud de 0,25, de modo que el resultado medio queda unos 8 puntos porcentuales por encima. La model card advierte de que esta evaluacion estandarizada no es directamente comparable con configuraciones del paper dentro del mismo sujeto, y que los modelos entrenados desde cero sin pesos liberados suelen quedar cerca del azar. Los valores numericos de los benchmarks del paper en NLB MC_Maze, MC_RTT y Area2_Bump no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 4,96 MB y el modelo tiene 1,228 M de parametros, por lo que la memoria dominante es la de las activaciones y el tamano del lote.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna puede ejecutar la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, y tambien en CPU.
- Opciones de despliegue: PyTorch y PyTorch Lightning como via principal (el checkpoint es `.ckpt`), con la configuracion `exca` de NeuralBench; no se documentan conversiones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / ventana | Licencia | Resultado publicado en esta fuente |
|---|---:|---|---|---|---|
| STNDT replicated (BCI IV-2a) | 1.228.218 | Imagenes motoras, 4 clases | Ventana de 3,0 s a 120 Hz | MIT | bal_acc 0,3330 ± 0,0198 (3 seeds) |
| Otras replicas NeuralBench de BCI IV-2a | no disponible | Imagenes motoras, 4 clases | no disponible | no disponible | no disponible |
| STNDT original (paper NeurIPS 2022) | no disponible | Decodificacion de actividad neuronal (NLB MC_Maze, MC_RTT, Area2_Bump) | no disponible | no disponible | valores no disponibles en esta fuente |

No se dispone en la informacion proporcionada de metricas ni de especificaciones de alternativas comparables bajo el mismo protocolo.

## Limitaciones y advertencias

- Rendimiento cercano al azar: la exactitud media de 0,3330 en cuatro clases implica una capacidad discriminativa limitada en regimen cross-subject.
- No comparabilidad directa con el paper: NeuralBench usa preprocesado estandarizado y splits cross-subject, mientras que el paper original emplea configuraciones dentro del sujeto; los resultados no son intercambiables.
- Entrenado desde cero: sin pesos preentrenados, la model card indica que los modelos de este tipo suelen quedar cerca del azar en esta configuracion.
- Alta varianza entre seeds: la desviacion tipica de la exactitud es de 0,0198, con un loss de test que varia ±0,1371, por lo que un unico seed no es representativo.
- Dominio muy especifico: el modelo esta ligado a EEG de imagenes motoras a 120 Hz y a ventanas de 3,0 s; no es un modelo de lenguaje y no admite tareas de texto, codigo o vision.
- Sesgos: no se documentan analisis de sesgo por sujeto, genero, edad ni por caracteristicas del registro EEG; el split cross-subject puede penalizar sistematicamente a determinados sujetos.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de falsos positivos en la clasificacion, con un AUPRC de 0,3685 que indica precision baja en clases desbalanceadas.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrecen garantias ni soporte y no se documentan restricciones adicionales sobre datos de entrenamiento.
- Uso clinico: no hay evidencia en la informacion disponible de validacion clinica; no debe emplearse en aplicaciones medicas sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/stndt-replicated-bci2a
- Paper STNDT (NeurIPS 2022): https://arxiv.org/abs/2206.04727
- Repositorio braindecode (referencia PR #2112): https://github.com/braindecode/braindecode/pull/2112
