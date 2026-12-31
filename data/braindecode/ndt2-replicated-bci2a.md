# braindecode/ndt2-replicated-bci2a

## Resumen

NDT2 replicated on BCI Competition IV-2a es un checkpoint supervisado del modelo Neural Data Transformer 2 (NDT2), publicado por el proyecto Braindecode dentro del marco de evaluacion NeuralBench. El modelo resuelve una tarea de clasificacion de imagenes motoras (motor imagery) a partir de senales EEG del conjunto de datos BCI Competition IV-2a, un benchmark clasico de interfaces cerebro-computador. Lo relevante de esta publicacion no es su rendimiento, sino que documenta una replicacion reproducible bajo un protocolo estandarizado de NeuralBench (preprocesado fijo, division cross-subject y metricas homogeneas) para servir como referencia metodologica y linea base.

El checkpoint tiene 4.177.100 parametros totales y se entrena desde cero con inicializacion aleatoria, sin cargar pesos preentrenados del modelo base. El repo contiene un unico archivo `best.ckpt` de 16,77 MB en formato PyTorch Lightning junto con su `config.yaml`. La ventana de entrada se define a 50 Hz (bins de 20 ms), con inicio en 2,5 s y duracion de 3,0 s, lo que corresponde a 150 muestras temporales por canal.

La publicacion tiene interes practico como ejemplo de reproducibilidad en IA cientifica: incluye semillas, commits exactos, hash SHA256 del checkpoint y metricas agregadas de tres semillas. Ademas, advierte explicitamente de que los modelos de este tipo entrenados desde cero bajo divisiones cross-subject suelen quedar cerca del azar, lo que ayuda a interpretar correctamente los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NDT2 (Neural Data Transformer 2; transformer para series temporales neuronales) |
| Parametros totales | 4.177.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 3,0 s a 50 Hz, 150 bins; segun protocolo) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (modelo de senales EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`), acompanado de `config.yaml` |

## Arquitectura y entrenamiento

NDT2 es un transformer disenado originalmente para actividad neuronal con picos (spiking activity), presentado en "Neural Data Transformer 2: Multi-context Pretraining for Neural Spiking Activity" (NeurIPS 36, 2023). En esta replicacion el modelo se aplica a senales EEG con una ventana fija de 3,0 s muestreada a 50 Hz (start=2,5 s), manteniendo la familia arquitectonica del paper pero sobre un dominio distinto al de los datos de Utah array del trabajo original.

El entrenamiento es supervisado desde cero, sin pesos preentrenados. La division es cross-subject mediante `SklearnSplit` agrupando por `subject`, con 20 % para validacion y 20 % para test. La optimizacion admite hasta 50 epocas con early stopping de paciencia 10 sobre `val/bal_acc`. El checkpoint publicado corresponde a la semilla 33, seleccionada como la mejor de una ejecucion de tres semillas (33, 34, 35) en el experimento `wave2-cpu-fix/ndt2_bci2a`. Los commits registrados son `a70d83f546228b706e474f8d3342e82c2894f63e` para `neuralbench`/`neuraltrain` y `7b062b84f0b71730967f36e7dde620da3a297d75` para `braindecode`.

## Capacidades

- Clasificacion supervisada de imagenes motoras (motor imagery) a partir de senales EEG multicanal.
- Operacion sobre ventanas temporales de 3,0 s a 50 Hz (150 bins) con inicio en 2,5 s.
- Ingesta de senales EEG como tensor de series temporales, segun el preprocesado estandarizado de NeuralBench.
- Evaluacion bajo protocolo cross-subject, util para medir generalizacion entre sujetos.
- Reproducibilidad documentada: semilla, commits, configuracion y hash SHA256 del checkpoint.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Linea base reproducible para investigacion en BCI: sirve como referencia de rendimiento bajo un protocolo estandarizado (split cross-subject, 50 Hz, ventana de 3,0 s) frente a la cual comparar nuevas arquitecturas o metodos de preentrenamiento en motores de imagenes.
- Validacion de pipelines de preprocesado EEG: al fijar 50 Hz y una ventana concreta, permite detectar errores de escalado, filtrado o segmentacion comparando el `test/bal_acc` obtenido con el publicado (0,3516 en la semilla 33).
- Reproduccion cientifica de resultados: el hash SHA256 y los commits permiten reconstruir exactamente el experimento en entornos de evaluacion de NeuralBench.
- Estudio de generalizacion entre sujetos: el split agrupado por `subject` permite analizar la caida de rendimiento al transferir entre individuos, un problema central en interfaces cerebro-computador.
- Benchmarking de modelos fundacionales en neurofisiologia: se puede contrastar un modelo entrenado desde cero (sin pesos preentrenados) con el modelo base preentrenado `braindecode/ndt2-indy-pretrained` en la misma tarea.
- Docencia y prototipado en neurotecnologia: ejemplo completo de configuracion, entrenamiento y evaluacion con metricas de clasificacion (accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC) en un conjunto de datos publico clasico.

## Benchmarks y rendimiento

Resultados de NeuralBench publicados en la model card para este checkpoint (semilla 33) y la media de tres semillas (33, 34, 35):

| Metrica | Semilla 33 (publicada) | Media ± desv. (n=3) |
|---|---:|---:|
| `test/acc` | 0,3516 | 0,3218 ± 0,0271 |
| `test/bal_acc` | 0,3516 | 0,3218 ± 0,0271 |
| `test/f1_score_macro` | 0,3391 | 0,3010 ± 0,0402 |
| `test/f1_score_micro` | 0,3516 | 0,3218 ± 0,0271 |
| `test/auroc` | 0,6082 | 0,5801 ± 0,0244 |
| `test/auprc` | 0,3339 | 0,3140 ± 0,0173 |
| `test/loss` | 1,4518 | 1,4204 ± 0,0299 |
| `val/bal_acc` | 0,3498 | 0,3296 ± 0,0196 |

Nota del autor: los resultados de NeuralBench no son directamente comparables con configuraciones within-subject o subject-dependent del paper, y los modelos entrenados desde cero sin pesos publicados suelen situarse cerca del azar. En este caso, un `bal_acc` de 0,32 en media de tres semillas sobre una tarea de cuatro clases (azar = 0,25) es coherente con esa advertencia.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en precision completa (4,18 millones de parametros, checkpoint de 16,77 MB); en la practica el cuello de botella es la gestion de datos EEG en batch, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien es viable en GPU de datacentre (A100, H100) para ejecuciones en lote grandes o barridos de hiperparametros.
- Cabe en GPU consumer: si, con holgura, y tambien en CPU para inferencia y entrenamiento a pequena escala.
- Opciones de despliegue: PyTorch y PyTorch Lightning directamente (formato `best.ckpt`); el proyecto se ejecuta mediante `neuralbench`/`neuraltrain` con `braindecode`. No se documentan exports a GGUF, ONNX, vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento de la ejecucion de referencia se realizo en el entorno `wave2-cpu-fix`, lo que indica viabilidad en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NDT2 replicated (BCI IV-2a), este checkpoint | 4.177.100 | Ventana de 3,0 s a 50 Hz | Motor imagery, BCI IV-2a, cross-subject | MIT | Hugging Face, `braindecode/ndt2-replicated-bci2a` |
| NDT2 base preentrenado (`braindecode/ndt2-indy-pretrained`) | no disponible | Spiking activity (monkey Indy, 20 ms bins) | Prediccion de actividad neuronal | no disponible | Hugging Face |
| Otros checkpoints NeuralBench en BCI IV-2a | no disponible | no disponible | Motor imagery, BCI IV-2a | no disponible | no disponible |

La comparacion cuantitativa con alternativas de la misma categoria (mismo tamano y misma tarea) no esta disponible en la informacion proporcionada. La diferencia clave entre este checkpoint y el modelo base preentrenado es el regimen de entrenamiento: aqui se entrena desde cero sin pesos preentrenados, mientras que `ndt2-indy-pretrained` es un modelo base preentrenado en actividad neuronal de mono.

## Limitaciones y advertencias

- Rendimiento bajo: `bal_acc` en test de 0,3516 en la semilla publicada y 0,3218 ± 0,0271 en media de tres semillas, muy cerca del azar para una tarea de cuatro clases (0,25). No debe usarse como sistema BCI funcional.
- El autor advierte de que los resultados de NeuralBench no son comparables con configuraciones within-subject o subject-dependent del paper original; tampoco los benchmarks del paper estan cuantificados en la informacion disponible (las filas de Monkey Indy RTT y Human Motor Cortex aparecen sin valores).
- Entrenado desde cero sin pesos preentrenados: la ausencia de preentrenamiento explica en parte el rendimiento cercano al azar bajo division cross-subject.
- Dominio restringido: solo clasificacion de motor imagery con el preprocesado y la ventana concretos de BCI Competition IV-2a (50 Hz, start=2,5 s, duration=3,0 s). No debe esperarse transferencia a otras modalidades, canales, frecuencias de muestreo o tareas.
- Sin capacidades de lenguaje ni de generacion; no aplica tool calling, agentes ni razonamiento multi-paso.
- Sesgos conocidos: no disponibles en la informacion proporcionada. Cabe senalar que el conjunto BCI IV-2a tiene un numero reducido de sujetos y que la evaluacion cross-subject con pocos sujetos presenta alta varianza, visible en la desviacion tipica de las metricas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion y sin garantias. Verificar la licencia de los datos originales de BCI Competition IV-2a, no indicada en la model card.
- El repo figura con 0,0 GB de tamano reportado y 0 descargas, aunque la model card declara un `best.ckpt` de 16,77 MB; conviene verificar el contenido real del repositorio antes de la descarga.
- No se documentan cuantizaciones ni formatos de exportacion alternativos, lo que limita el despliegue fuera de PyTorch/Lightning.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/ndt2-replicated-bci2a
- Modelo base preentrenado (mirror): https://huggingface.co/braindecode/ndt2-indy-pretrained
- Paper NDT2 (NeurIPS 36, 2023), DOI: https://doi.org/10.1101/2023.09.18.558113
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Pull request de referencia: https://github.com/braindecode/braindecode/pull/1973
- Commit de braindecode: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- Dataset de referencia (BCI Competition IV-2a, Tangermann2012Review): no se proporciona URL directa en la informacion disponible.
