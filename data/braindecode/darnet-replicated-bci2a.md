# braindecode/darnet-replicated-bci2a

## Resumen

DARNet (Replicated on BCI Competition IV-2a) es un checkpoint supervisado de replicacion del modelo DARNet, publicado por el proyecto braindecode dentro de NeuralBench. No es un modelo de lenguaje: es una red neuronal de 26.684 parametros entrenada para clasificacion de senales EEG en una tarea de imagenes motoras (motor imagery) sobre el conjunto BCI Competition IV-2a (Tangermann2012Review). El entrenamiento se ha realizado desde cero, sin cargar pesos preentrenados, con la configuracion estandar de NeuralBench y un split cruzado entre sujetos.

El checkpoint subido corresponde a la semilla 34, el mejor resultado de una ejecucion de tres semillas (33, 34 y 35) en `wave2b/darnet_bci2a`. Su relevancia es metodologica: sirve como referencia reproducible de evaluacion estandarizada de arquitecturas EEG, no como modelo listo para produccion. Los resultados son modestos (exactitud de test de 0,48 frente a una linea base aleatoria de 0,25 en una tarea de cuatro clases) y el propio autor advierte de que las metricas de NeuralBench no son directamente comparables con los resultados within-subject del articulo original.

La ficha se centra en el checkpoint publicado; los datos de arquitectura interna, cuantizacion o despliegue estandar de LLM no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DARNet (Dual Attention Refinement Network), red neuronal para EEG; detalles de capas no disponibles |
| Parametros totales | 26.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 3,0 s a 128 Hz con inicio en 2,5 s |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en `best.ckpt`, 0,12 MB) |
| Idiomas soportados | no aplica (modelo de senales EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) y `config.yaml` |
| Dataset de entrenamiento/evaluacion | BCI Competition IV-2a (Tangermann2012Review), tarea motor_imagery |
| Split | Cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2) |
| Frecuencia de muestreo | 128,0 Hz |
| Semilla publicada | 34 (de las semillas 33, 34, 35) |
| Repositorio | https://huggingface.co/braindecode/darnet-replicated-bci2a |

## Arquitectura y entrenamiento

DARNet corresponde a la arquitectura Dual Attention Refinement Network descrita en el articulo "DARNet: Dual Attention Refinement Network for Auditory Attention Detection" (NeurIPS 2024, DOI 10.52202/079017-0995). En este checkpoint se ha entrenado una instancia de 26.684 parametros para una tarea distinta a la del articulo (motor imagery en lugar de deteccion de atencion auditiva), usando el marco NeuralBench. La informacion disponible no detalla el numero de capas, cabezales de atencion ni el mecanismo concreto de refinamiento atencional.

El entrenamiento se hizo desde cero con inicializacion aleatoria y sin pesos preentrenados, con un maximo de 60 epocas y early stopping con paciencia de 15 sobre `val/bal_acc`. Se utilizo la configuracion completa de NeuralBench/`exca` (commits `a70d83f546228b706e474f8d3342e82c2894f63e` para neuralbench/neuraltrain y `7b062b84f0b71730967f36e7dde620da3a297d75` para braindecode). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, logicas en un modelo de clasificacion de senales.

## Capacidades

- Clasificacion de epocas EEG de imagenes motoras en cuatro clases, segun el protocolo BCI Competition IV-2a.
- Evaluacion reproducible bajo protocolo NeuralBench con split cruzado por sujeto.
- Inferencia sobre ventanas de 3,0 s a 128 Hz.
- Metricas reportadas de exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y perdida.
- No dispone de generacion de texto, codigo, matematicas, vision ni capacidades multilingues.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos en NeuralBench: el checkpoint permite verificar las metricas publicadas (exactitud de test de 0,48, AUROC de 0,7621) y comparar configuraciones de preprocesado EEG bajo el mismo protocolo.
- Linea base para investigacion en BCI: sirve como referencia de una arquitectura de atencion dual entrenada desde cero en motor imagery, util para medir si arquitecturas mas grandes o preentrenadas mejoran los resultados.
- Validacion de pipelines de datos EEG: al fijar frecuencia de muestreo (128 Hz) y ventana (inicio 2,5 s, duracion 3,0 s), se puede usar como prueba de integracion de un pipeline de carga y recorte de epocas.
- Estudio de variabilidad entre semillas: la publicacion de una semilla concreta (34) y la media de tres semillas permite analizar la dispersion de resultados (desviacion tipica de 0,0297 en exactitud).
- Evaluacion de generalizacion entre sujetos: el split cross-subject permite estudiar el rendimiento de modelos EEG sin adaptacion al sujeto, un escenario habitual en dispositivos BCI de bajo coste.
- Docencia y formacion en neurotecnologia: por su tamano reducido (26.684 parametros, 0,12 MB) es adecuado para explicar el flujo completo de entrenamiento y evaluacion de una red EEG en un entorno controlado, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Semilla 34 (publicada) | Media de 3 semillas ± desviacion |
|---|---:|---:|
| `test/acc` | 0,4800 | 0,4468 ± 0,0297 |
| `test/bal_acc` | 0,4800 | 0,4468 ± 0,0297 |
| `test/f1_score_macro` | 0,4651 | 0,4299 ± 0,0337 |
| `test/f1_score_micro` | 0,4800 | 0,4468 ± 0,0297 |
| `test/auroc` | 0,7621 | 0,7548 ± 0,0066 |
| `test/auprc` | 0,5029 | 0,4980 ± 0,0090 |
| `test/loss` | 1,5311 | 1,4201 ± 0,0991 |
| `val/bal_acc` | 0,5868 | 0,5706 ± 0,0145 |

El autor no incluye valores numericos de los benchmarks del articulo para KUL (16 sujetos), DTU (18 sujetos) ni MM-AAD (50 sujetos, audio-only); solo indica que el articulo evalua en regimen within-subject con ventanas de 0,1 s, 1,0 s y 2,0 s, y que esos resultados no son comparables con el protocolo cross-subject de NeuralBench. No se han publicado resultados de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 0,12 MB, por lo que cabe en CPU y en cualquier GPU consumer.
- La informacion disponible no especifica GPU recomendadas; por el tamano del modelo, no se requiere hardware de datacenter (A100, H100) para ejecutarlo.
- Cabe en GPU consumer de cualquier generacion y puede ejecutarse en CPU sin problemas.
- Opciones de despliegue: PyTorch Lightning con la configuracion `config.yaml` de NeuralBench; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otras arquitecturas EEG ni con otros checkpoints de NeuralBench, y el articulo referenciado utiliza un protocolo (within-subject) distinto del empleado aqui (cross-subject), por lo que los datos publicados no son directamente comparables. El propio autor indica que las metricas de NeuralBench y las del articulo no son equivalentes.

## Limitaciones y advertencias

- Rendimiento cerca del nivel de azar: con cuatro clases, una exactitud de 0,48 implica una mejora modesta sobre 0,25; no es un modelo adecuado para uso clinico ni para control de dispositivos BCI reales.
- Entrenado desde cero sin pesos preentrenados, lo que limita la calidad de las representaciones aprendidas con solo 26.684 parametros.
- Protocolo cross-subject: no se debe comparar su exactitud con resultados within-subject o subject-dependent del articulo original.
- La tarea evaluada (motor imagery sobre BCI IV-2a) difiere de la tarea original de DARNet (deteccion de atencion auditiva), por lo que no reproduce la arquitectura ni los resultados del articulo.
- No se reportan sesgos etnicos, demograficos ni de sujeto; al tratarse de un modelo de senales, el riesgo de sesgo se relaciona con la variabilidad interindividual del dataset.
- No hay riesgo de alucinacion en sentido de generacion de texto, pero si riesgo de sobreinterpretar sus probabilidades como senales fiables; el AUPRC de 0,5029 indica una precision-recall limitada.
- Licencia MIT en el repositorio del checkpoint; los pesos upstream del repositorio `fchest/DARNet` (S1.pt, S2.pt) no tienen archivo de licencia especificado en la informacion proporcionada, aunque este checkpoint no carga esos pesos.
- Uso en produccion desaconsejado sin una evaluacion previa sobre datos propios y sin ajuste de umbrales o recalibracion.
- La informacion disponible no incluye detalles de la arquitectura interna, por lo que no se puede auditar el diseno de capas ni el mecanismo de atencion a partir de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/darnet-replicated-bci2a
- Repositorio del proyecto braindecode: https://github.com/braindecode/braindecode
- Issue/PR de DARNet en braindecode: https://github.com/braindecode/braindecode/issues/2166
- Repositorio upstream de DARNet (fchest/DARNet): https://github.com/fchest/DARNet
- Pesos preentrenados upstream (referencia, no cargados): https://github.com/fchest/DARNet/tree/main/pre_trained_models
- Articulo: DARNet: Dual Attention Refinement Network for Auditory Attention Detection (NeurIPS 2024), DOI 10.52202/079017-0995
