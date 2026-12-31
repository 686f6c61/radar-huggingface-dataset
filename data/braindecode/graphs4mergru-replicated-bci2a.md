# braindecode/graphs4mergru-replicated-bci2a

## Resumen

GraphS4merGRU (replicated on BCI Competition IV-2a) es un checkpoint supervisado del modelo GraphS4merGRU, implementado en la libreria Braindecode (PR #2010) y entrenado con el framework NeuralBench sobre el conjunto de datos BCI Competition IV-2a de imagineria motora (clasificacion de cuatro clases). Lo desarrolla el proyecto Braindecode y se publica como replicacion reproducible de un ablation del articulo GraphS4mer, en el que se sustituye el bloque Structured State Space (S4) por una GRU manteniendo el modelado grafico de las relaciones entre canales EEG.

El modelo tiene 414.085 parametros totales y trabaja sobre ventanas de 3,0 s a 240 Hz (inicio en 2,5 s), con una division cross-subject (SklearnSplit por sujeto, val=0,2, test=0,2). Se entrena desde cero, sin pesos preentrenados, hasta 20 epocas con early stopping (paciencia 6 sobre `val/bal_acc`). El checkpoint publicado corresponde a la semilla 34 de una ejecucion de tres semillas (33, 34, 35).

Su relevancia es metodologica: sirve como referencia reproducible de un modelo de grafos + recurrente para clasificacion de EEG y como linea base en NeuralBench. Los resultados son modestos (exactitud de test 0,3220 y AUROC 0,6032 en la semilla publicada; media de 0,2740 en tres semillas), lo que refleja la dificultad del protocolo cross-subject y la ausencia de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph neural network sobre canales EEG + GRU (ablation de GraphS4mer sin bloque S4, PR #2010 de Braindecode) |
| Parametros totales | 414.085 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventana de entrada fija de 3,0 s a 240 Hz, inicio en 2,5 s) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | No disponible (modelo de senales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch Lightning (`best.ckpt`, 1,67 MB) y `config.yaml` de NeuralBench/exca |

## Arquitectura y entrenamiento

GraphS4merGRU es una variante del modelo GraphS4mer propuesto en "Modeling Multivariate Biosignals With Graph Neural Networks and Structured State Spaces" (CHIL / PMLR 209:50-71, 2023). En lugar del bloque Structured State Space (S4) para modelar dependencias temporales, esta implementacion (PR #2010 de Braindecode) emplea una GRU, conservando el componente de grafo que aprende relaciones entre los canales del senal. El modelo opera sobre epocas de EEG de 3,0 s muestreadas a 240 Hz y predice la clase de imagineria motora en un esquema de cuatro clases.

El entrenamiento se realizo integramente desde cero (inicializacion aleatoria, sin pesos preentrenados) con el framework NeuralBench sobre BCI Competition IV-2a (Tangermann2012Review), tarea `motor_imagery`. La particion es cross-subject mediante `SklearnSplit` por sujeto con val=0,2 y test=0,2. Se optimizo hasta 20 epocas con early stopping de paciencia 6 monitorizando `val/bal_acc`. El checkpoint publicado es la mejor epoca de la semilla 34 dentro de una ejecucion de tres semillas (33, 34, 35) en `wave2-hpu-fastback5/graphs4mergru_bci2a`. Los commits de referencia son `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain) y `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode). No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Clasificacion de imagineria motora en EEG de cuatro clases sobre ventanas de 3,0 s a 240 Hz.
- Modelado de relaciones entre canales EEG mediante capa de grafo, adaptado a montajes multi-canal.
- Modelado temporal de la senal mediante GRU sobre la representacion grafica.
- Inferencia supervisada en regimen cross-subject (evaluacion sobre sujetos no vistos en entrenamiento).
- Reproducibilidad completa: configuracion `config.yaml`, checkpoint con SHA256 y commits fijados.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es un clasificador de senales, no un modelo de lenguaje.

## Casos de uso

- Linea base reproducible para investigacion en BCI: permite comparar nuevas arquitecturas (por ejemplo, GraphS4mer completo con S4, o modelos preentrenados) bajo el mismo protocolo NeuralBench y la misma particion cross-subject.
- Ablation controlado del bloque temporal: al sustituir S4 por GRU con el resto del pipeline fijo, sirve para cuantificar la contribucion del componente de espacio de estados en tareas de bioseriales.
- Prototipado de pipelines de procesamiento EEG: el checkpoint y la configuracion de preprocessing (ventana de 2,5 s de inicio, 3,0 s de duracion, 240 Hz) sirven como referencia para validar la cadena de carga, filtrado y segmentado en Braindecode.
- Evaluacion de transferencia entre sujetos: util para estudiar el efecto de la variabilidad inter-sujeto en imagineria motora, dado que el split es por sujeto y los resultados reflejan generalizacion, no ajuste por sujeto.
- Docencia y formacion en aprendizaje profundo aplicado a bioseriales: modelo pequeno (414.085 parametros, checkpoint de 1,67 MB) que puede entrenarse y analizarse en CPU o en una sola GPU de consumo.
- Verificacion de infraestructura de entrenamiento: sirve como prueba de humo (smoke test) de NeuralBench y de entornos HPU/GPU, con tiempo de ejecucion bajo y metricas acotadas.

## Benchmarks y rendimiento

Metricas de NeuralBench publicadas en la model card (tarea `motor_imagery`, BCI Competition IV-2a, split cross-subject):

| Metrica | Semilla publicada (34) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3220 | 0,2740 ± 0,0416 |
| `test/bal_acc` | 0,3220 | 0,2740 ± 0,0416 |
| `test/f1_score_macro` | 0,2890 | 0,1630 ± 0,1091 |
| `test/f1_score_micro` | 0,3220 | 0,2740 ± 0,0416 |
| `test/auroc` | 0,6032 | 0,5402 ± 0,0545 |
| `test/auprc` | 0,3370 | 0,2864 ± 0,0438 |
| `test/loss` | 1,3739 | 1,3830 ± 0,0079 |
| `val/bal_acc` | 0,3273 | 0,2758 ± 0,0446 |

Los campos de benchmarks del articulo original (TUSZ, DOD-H, ICBEB) aparecen vacios en la model card. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 1,67 MB y el modelo tiene 414.085 parametros, por lo que el coste dominante es el tamano del lote de ventanas EEG.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia y para entrenamiento con lotes pequenos.
- Cabe en cualquier GPU consumer y en CPU; el entrenamiento completo (20 epocas, 3 semillas) es viable en hardware modesto.
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con Braindecode; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria. Como referencias conceptuales del mismo linaje se pueden citar:

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| GraphS4merGRU (este checkpoint) | 414.085 | Ventana de 3,0 s a 240 Hz | MIT | Checkpoint en Hugging Face |
| GraphS4mer completo (con S4) | No disponible | No disponible | No disponible | Articulo PMLR 209 (2023); implementacion en Braindecode PR #2010 |
| Otros modelos de NeuralBench sobre BCI2a | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento bajo: la exactitud media de test en tres semillas es 0,2740 (0,3220 en la semilla publicada), cerca del azar para cuatro clases (0,25), y la F1 macro media es 0,1630 con desviacion 0,1091.
- Entrenado desde cero y sin pesos preentrenados; la model card advierte que los modelos de fundacion sin pesos liberados a menudo rinden cerca del azar en este protocolo.
- Los resultados no son comparables con configuraciones within-subject o subject-dependent del articulo original, ya que NeuralBench aplica preprocessing estandarizado y splits cross-subject.
- Sensibilidad a la semilla: la variacion entre semillas es alta en F1 macro (desviacion 0,1091), por lo que un unico checkpoint no es representativo.
- Sesgos conocidos: no se documentan sesgos especificos, pero la evaluacion se limita a un unico conjunto (BCI Competition IV-2a) y a un montaje de canales concreto; la generalizacion a otros montajes, frecuencias de muestreo o poblaciones no esta validada.
- Riesgo de sobreajuste al sujeto o al dominio del dataset; no hay validacion externa documentada.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el uso en aplicaciones clinicas o medicas requiere validacion adicional que no se proporciona.
- Caveat de produccion: no es un modelo de lenguaje ni un asistente; no debe esperarse soporte de texto, agentes ni tool calling. El repositorio figura con 0,0 GB y 0 descargas, y el checkpoint debe cargarse con las versiones exactas de Braindecode y NeuralBench indicadas para reproducir las metricas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/graphs4mergru-replicated-bci2a
- Articulo: Modeling Multivariate Biosignals With Graph Neural Networks and Structured State Spaces (CHIL / PMLR 209:50-71, 2023): https://proceedings.mlr.press/v209/tang23a.html
- PR de Braindecode: https://github.com/braindecode/braindecode/pull/2010
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Commit de Braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de NeuralBench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
