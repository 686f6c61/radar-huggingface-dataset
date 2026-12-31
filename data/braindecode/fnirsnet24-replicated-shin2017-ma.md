# braindecode/fnirsnet24-replicated-shin2017-ma

## Resumen

FNIRSNet24 es una red neuronal convolucional espacio-temporal multi-vista disenada para clasificar senales de espectroscopia funcional de infrarrojo cercano (fNIRS), una tecnica de neuroimagen no invasiva que mide la oxigenacion cortical. Este checkpoint concreto es una replicacion supervisada de FNIRSNet24 entrenada con NeuralBench sobre el conjunto de datos Shin 2017 fNIRS Mental Arithmetic (Shin2017OpenFnirs), una tarea de clasificacion binaria de carga cognitiva durante aritmetica mental.

El modelo lo mantiene el proyecto braindecode, una biblioteca de aprendizaje profundo para senales EEG/MEG/fNIRS orientada a la investigacion en neurociencia e interfaces cerebro-computadora (BCI). El checkpoint fue entrenado desde cero, sin pesos preentrenados, con una arquitectura de parametros muy reducidos (136.062) y una ventana de 10 segundos a 5 Hz.

Su relevancia ahora es metodologica: forma parte de NeuralBench, un marco de evaluacion estandarizado para modelos fundacionales de neurosenales, y sirve como referencia reproducible y de codigo abierto (licencia MIT) para comparar arquitecturas fNIRS bajo un protocolo comun de validacion cruzada entre sujetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN espacio-temporal multi-vista (FNIRSNet24) |
| Parametros totales | 136.062 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 10,0 s a 5,0 Hz (50 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de senales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,56 MB) |

| Parametro adicional | Valor |
|---|---|
| Dataset | Shin 2017 fNIRS Mental Arithmetic (Shin2017OpenFnirs) |
| Tarea | `mental_arithmetic` (clasificacion) |
| Frecuencia de muestreo | 5,0 Hz |
| Ventana / inicio | 10,0 s, inicio en 0,0 s |
| Particion | Cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2) |
| Ficheros del repo | `best.ckpt`, `config.yaml` |
| Tamanio del repo | 0,0 GB (0,56 MB de checkpoint) |

## Arquitectura y entrenamiento

FNIRSNet24 es una red convolucional espacio-temporal multi-vista propuesta en el articulo fNIRSNET (Engineering Applications of Artificial Intelligence, 2024), que fusiona multiples vistas de la senal fNIRS (canales de hemoglobina oxigenada y desoxigenada, optodas) para clasificar eventos a partir de respuestas hemodinamicas lentas. El modelo de este checkpoint tiene unicamente 136.062 parametros, lo que lo situa en la categoria de modelos ligeros disenados para conjuntos de datos pequenos de neuroimagen.

El entrenamiento se realizo desde cero (inicializacion aleatoria, sin pesos preentrenados upstream) con NeuralBench/`exca`, hasta 100 epocas con parada temprana de paciencia 20 sobre `val/bal_acc`. Se subio el checkpoint del seed 35, que fue el mejor de una ejecucion de tres semillas (33, 34, 35) bajo el identificador `wave2a/fnirsnet24_ma`. La evaluacion emplea preprocesado estandarizado y una particion cruzada entre sujetos, por lo que los resultados no son comparables directamente con configuraciones within-subject o subject-dependent del articulo original. El articulo reporta benchmarks en URI Auditory Oddball (9 sujetos, 28 canales, 10 Hz, ventana de 15,0 s), pero los valores numericos no se incluyen en la informacion disponible.

## Capacidades

- Clasificacion binaria de senales fNIRS para la tarea de aritmetica mental (`mental_arithmetic`) del conjunto Shin2017OpenFnirs.
- Procesamiento de ventanas de 10,0 s muestreadas a 5,0 Hz.
- Integracion con el ecosistema braindecode y NeuralBench para entrenamiento, evaluacion y replicacion.
- Capacidad de ser reentrenado con `config.yaml` bajo el protocolo de NeuralBench/`exca`.
- Soporte de evaluacion multi-semilla (se ejecutaron al menos tres seeds: 33, 34, 35).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agentes: es un clasificador de senales.

## Casos de uso

- Investigacion en interfaces cerebro-computadora: el modelo puede usarse como linea base reproducible para clasificar carga cognitiva a partir de fNIRS en protocolos de aritmetica mental, aprovechando su bajo numero de parametros y su integracion con braindecode.
- Evaluacion de arquitecturas bajo NeuralBench: sirve para comparar FNIRSNet24 frente a otros modelos bajo el mismo preprocesado estandarizado y la misma particion cruzada entre sujetos.
- Reproducibilidad de experimentos: el checkpoint y la configuracion permiten verificar resultados de referencia y detectar desviaciones en nuevas implementaciones.
- Prototipado de neuroimaging de bajo coste: con solo 136.062 parametros y un checkpoint de 0,56 MB, puede desplegarse en entornos de investigacion con recursos muy limitados para pruebas preliminares.
- Estudios de transferencia entre sujetos: al haberse entrenado con `SklearnSplit` por `subject` (val=0,2, test=0,2), es adecuado como punto de partida para analizar el rendimiento de modelos pequeños en escenarios cross-subject.
- Validacion de pipelines de preprocesado: puede emplearse para comprobar que un pipeline de fNIRS a 5 Hz con ventanas de 10,0 s produce resultados coherentes con los publicados en NeuralBench.

## Benchmarks y rendimiento

Resultados reportados en la model card (tarea `mental_arithmetic`, Shin2017OpenFnirs, cross-subject):

| Metrica | Seed 35 (subido) | Media ± desv. (3 seeds) |
|---|---:|---:|
| `test/acc` | 0,5278 | 0,5194 ± 0,0100 (n=3) |
| `test/bal_acc` | 0,5278 | 0,5194 ± 0,0100 (n=3) |
| `test/f1_score_macro` | 0,4992 | 0,5013 ± 0,0030 (n=3) |
| `test/f1_score_micro` | 0,5278 | 0,5194 ± 0,0100 (n=3) |
| `test/auroc` | 0,5427 | 0,5225 ± 0,0177 (n=3) |
| `test/auprc` | 0,5377 | 0,5238 ± 0,0156 (n=3) |
| `test/loss` | 0,7689 | 0,8028 ± 0,0366 (n=3) |
| `val/bal_acc` | 0,4944 | 0,5231 ± 0,0307 (n=3) |

No se han publicado en la informacion disponible resultados numericos de los benchmarks del articulo original (URI Auditory Oddball) ni comparaciones con otros modelos bajo NeuralBench.

## Requisitos de hardware

- Inferencia en CPU: el checkpoint pesa 0,56 MB con 136.062 parametros; la inferencia es viable en CPU convencional sin GPU.
- VRAM estimada para inferencia: inferior a 1 GB en practicamente cualquier configuracion; no disponible el dato exacto.
- GPU recomendadas: innecesarias para inferencia; para reentrenamiento bastan GPU de gama media o incluso CPU, dado el tamano del modelo y la ventana de 50 muestras.
- Cabe en GPU consumer: si, en cualquier GPU consumer (e incluso en CPU), aunque no se proporcionan requisitos oficiales.
- Opciones de despliegue: carga directa como checkpoint de PyTorch Lightning a traves de braindecode/NeuralBench; no disponible soporte documentado para vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de senales).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos comparables bajo NeuralBench en la informacion disponible.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| FNIRSNet24 (este checkpoint) | 136.062 | 10,0 s a 5,0 Hz | MIT | Hugging Face |
| Otras arquitecturas NeuralBench | no disponible | no disponible | no disponible | no disponible |
| Modelos del articulo fNIRSNET (auditory oddball) | no disponible | 15,0 s a 10 Hz | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar: la precision balanceada media es 0,5194 ± 0,0100, apenas por encima del 0,50 esperado en una clasificacion binaria. La propia model card advierte que los modelos entrenados desde cero sin pesos publicados suelen quedar cerca del azar.
- No comparabilidad con el articulo: los resultados de NeuralBench usan preprocesado estandarizado y particion cruzada entre sujetos, mientras que el articulo usa protocolos within-subject o subject-dependent; no deben mezclarse cifras.
- Sesgo y generalizacion limitada: entrenado sobre un unico conjunto (Shin2017OpenFnirs), con particion por sujeto y sin datos de otros dominios; su aplicabilidad fuera de esa tarea no esta validada.
- Riesgo de sobreajuste en conjuntos pequenos: 136.062 parametros y un conjunto de investigacion pequeno en neuroimagen implican varianza alta entre semillas (desviacion de 0,0100 en `test/acc`).
- Uso no clinico: no es un dispositivo medico ni se ha validado para diagnostico; no hay evidencia de uso en produccion.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no existe soporte ni garantia del autor.
- Ausencia de cuantizaciones y formatos GGUF/ONNX: solo se ofrece un checkpoint de PyTorch Lightning, lo que condiciona el despliegue a entornos Python con braindecode.
- Idiomas no disponibles: no es un modelo linguistico; cualquier expectativa de procesamiento de lenguaje no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/fnirsnet24-replicated-shin2017-ma
- Articulo fNIRSNET: https://doi.org/10.1016/j.engappai.2024.109256
- Issue/PR de braindecode: `braindecode/braindecode#2004`
- Repositorio braindecode: commit `7b062b84f0b71730967f36e7dde620da3a297d75`
- NeuralBench / neuraltrain: commit `a70d83f546228b706e474f8d3342e82c2894f63e`
