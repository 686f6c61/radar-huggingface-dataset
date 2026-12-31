# braindecode/eegmamba-replicated-bci2a

## Resumen

EEGMamba (checkpoint replicado sobre BCI Competition IV-2a) es un modelo de aprendizaje profundo para clasificacion de senales EEG en tareas de imaginería motora, desarrollado dentro del ecosistema Braindecode y evaluado con el framework NeuralBench. Se trata de una replicacion supervisada del modelo EEGMamba publicado en la revista Neural Networks (2025), con 10.479.047 parametros totales y entrenado sobre el conjunto BCI Competition IV-2a (Tangermann2012Review) usando un split cross-subject.

El modelo parte de un checkpoint preentrenado permisivo (`pretrained_EEGMamba.pth`) y se ajusta finamente durante hasta 100 epocas con early stopping (paciencia 20) sobre la metrica de validacion `val/bal_acc`. El checkpoint subido corresponde a la semilla 33, seleccionada como mejor de una ejecucion de tres semillas (33, 34, 35).

Su relevancia actual radica en la reproducibilidad y estandarizacion: forma parte de un esfuerzo por ofrecer checkpoints abiertos y protocolos homogeneos para modelos de EEG, lo que permite comparar resultados de forma justa. La tarea abordada (decodificacion de imaginería motora cross-subject) es especialmente exigente por la alta variabilidad entre sujetos, y los resultados obtenidos (accuracy ~0,41) reflejan esa dificultad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados) aplicado a senales EEG; detalles internos no disponibles |
| Parametros totales | 10.479.047 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana de entrada: start 2,5 s, duracion 3,0 s, sfreq 120,0 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico; clasificacion de senales EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 41,95 MB) |

## Arquitectura y entrenamiento

EEGMamba es un modelo basado en Mamba (arquitectura de espacio de estados selectivo) disenado especificamente para procesar senales EEG. El checkpoint replicado contiene 10.479.047 parametros. El entrenamiento se realizo con el framework NeuralBench sobre la tarea de imaginería motora (`motor_imagery`) del conjunto BCI Competition IV-2a, con un split cross-subject (`SklearnSplit` por sujeto, val=0,2, test=0,2). La senal de entrada se procesa a una frecuencia de muestreo de 120,0 Hz con una ventana de 3,0 s que comienza en 2,5 s.

El modelo se inicializo a partir del checkpoint preentrenado permisivo `pretrained_EEGMamba.pth` (cedido bajo licencia MIT, convertido con el conversor `eegmamba`). El ajuste fino se prolongo hasta 100 epocas con early stopping basado en paciencia de 20 sobre `val/bal_acc`. La replicacion usa las versiones de `braindecode` (commit `7b062b84f0b71730967f36e7dde620da3a297d75`) y `neuralbench`/`neuraltrain` (commit `a70d83f546228b706e474f8d3342e82c2894f63e`), garantizando trazabilidad completa.

## Capacidades

- Clasificacion de senales EEG de imaginería motora en cuatro clases, tal como define el conjunto BCI Competition IV-2a.
- Generalizacion cross-subject: el split de evaluacion separa sujetos de entrenamiento y test, de modo que el modelo esta concebido para inferir sobre sujetos no vistos durante el ajuste.
- Extraccion de caracteristicas temporales de senales EEG mediante el mecanismo de estado selectivo de Mamba, adecuado para secuencias largas y muestreo continuo.
- Aplicable a pipelines de investigacion en interfaces cerebro-computador (BCI) gracias a su integracion en `braindecode`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se ha documentado soporte multilingue ni de audio.

## Casos de uso

- Investigacion en interfaces cerebro-computador (BCI): sirve como linea base reproducible para experimentos de imaginería motora, al ofrecer un checkpoint publico con protocolo y metricas documentadas.
- Comparacion de arquitecturas de espacio de estados frente a transformers o CNNs en tareas EEG: el modelo permite evaluar el rendimiento de Mamba bajo un protocolo estandarizado.
- Validacion de pipelines de preprocesado de EEG (filtrado, remuestreo a 120 Hz, seleccion de ventanas), ao permitir aislar el efecto del preprocesado sobre las metricas.
- Prototipado de decodificacion cross-subject para herramientas de rehabilitacion o asistencia motora, siempre como fase de investigacion y no como producto clinico.
- Benchmarking de modelos fundacionales en neurociencia computacional: al usar un split cross-subject, evalua la capacidad real de generalizacion del modelo.
- Reproduccion academica de resultados publicados en EEGMamba (Neural Networks 192, 107816, 2025) bajo condiciones equivalentes.
- Uso docente para ensenar experimentos de aprendizaje profundo aplicado a senales biologicas con metricas estandarizadas.

## Benchmarks y rendimiento

Resultados obtenidos en NeuralBench sobre BCI Competition IV-2a (tarea de imaginería motora, split cross-subject):

| Metrica | Semilla 33 (subida) | Media 3 semillas ± desv. tip. |
|---|---:|---:|
| `test/acc` | 0,4158 | 0,4080 ± 0,0100 |
| `test/bal_acc` | 0,4158 | 0,4080 ± 0,0100 |
| `test/f1_score_macro` | 0,4146 | 0,4065 ± 0,0104 |
| `test/f1_score_micro` | 0,4158 | 0,4080 ± 0,0100 |
| `test/auroc` | 0,6756 | 0,6756 ± 0,0045 |
| `test/auprc` | 0,4061 | 0,4059 ± 0,0051 |
| `test/loss` | 1,6691 | 1,6940 ± 0,0541 |
| `val/bal_acc` | 0,4349 | 0,4355 ± 0,0035 |

Los benchmarks del articulo original sobre BNCI2014001, BNCI2014004 y BNCI2015001 se referencian en la model card, pero no se proporcionan los valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 41,95 MB; con 10,48 M de parametros, la inferencia en precision completa requiere muy poca memoria (por debajo de 1 GB incluyendo activaciones, estimacion orientativa).
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna es suficiente por el reducido tamano.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM, incluida una GTX 1060 o superior.
- Opciones de despliegue: el checkpoint esta en formato PyTorch Lightning (`.ckpt`), por lo que el despliegue natural es mediante `braindecode` en Python con PyTorch. No se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card referencia resultados del articulo EEGMamba original en otros conjuntos (BNCI2014001, BNCI2014004, BNCI2015001), pero sin cifras explicitas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Rendimiento bajo: accuracy y balanced accuracy en torno a 0,41 sobre el split cross-subject, lo que indica dificultades considerables en generalizacion entre sujetos.
- No comparable con resultados del articulo original: NeuralBench evalua con preprocesado estandarizado y splits cross-subject, mientras que el articulo usa configuraciones por sujeto (within-subject o subject-dependent). Las metricas no son directamente equiparables.
- Riesgo de sesgo: el conjunto BCI Competition IV-2a tiene un numero reducido de sujetos y una tarea especifica de imaginería motora; los resultados pueden no trasladarse a otras poblaciones o tareas.
- Uso clinico no permitido: no existe validacion clinica documentada; el modelo debe tratarse como herramienta de investigacion.
- Idiomas no aplicables: no es un modelo linguistico, por lo que no se debe usar en tareas de texto.
- Licencia MIT: permite uso comercial y modificaciones con atribucion, pero no exime de la necesidad de validar el modelo antes de usos sensibles.
- Sin datos sobre cuantizacion ni despliegue en entornos de produccion convencionales (servidores de inferencia, ONNX); el flujo depende de `braindecode` y PyTorch Lightning.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/eegmamba-replicated-bci2a
- Checkpoint preentrenado base: https://huggingface.co/braindecode/eegmamba-pretrained
- Articulo: EEGMamba: An EEG foundation model with Mamba (Neural Networks 192, 107816, 2025) — https://doi.org/10.1016/j.neunet.2025.107816
- Repositorio Braindecode: https://github.com/braindecode/braindecode (issue/PR #2014)
