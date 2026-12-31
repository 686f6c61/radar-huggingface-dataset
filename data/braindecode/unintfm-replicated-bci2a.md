# braindecode/unintfm-replicated-bci2a

## Resumen

UniNTFM (replicated on BCI2a) es un checkpoint supervisado de replicación del modelo Uni-NTFM, un transformer unificado para senales EEG propuesto en el paper "Uni-NTFM: Unified Neural Transformer Foundation Model for EEG" (ICLR 2026, arXiv:2509.24222). Lo publica la organizacion `braindecode` dentro del ecosistema NeuralBench, como parte del PR `braindecode/braindecode#2169`.

El modelo se ha entrenado desde cero (sin pesos preentrenados) sobre el dataset BCI Competition IV-2a (Tangermann2012Review), una tarea de motor imagery con 4 clases, con una division cross-subject (val=0,2, test=0,2). El objetivo de este checkpoint no es ofrecer un modelo de produccion, sino servir como referencia reproducible de la implementacion de UniNTFM dentro de NeuralBench.

Es relevante porque documenta de forma transparente el rendimiento de una arquitectura foundation para EEG cuando se entrena desde cero bajo un protocolo estandarizado cross-subject: los resultados obtenidos (accuracy de test 0,3177 en la semilla subida, 0,3053 ± 0,0126 en media de 3 semillas) se sitúan cerca del azar para 4 clases (0,25), lo que subraya la dependencia de estos modelos respecto a pesos preentrenados a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Uni-NTFM, Unified Neural Transformer Foundation Model); detalles internos no disponibles |
| Parametros totales | 55.500.548 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 3,0 s a 200 Hz (start=2,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precision original) |
| Idiomas soportados | no aplica (modelo de senales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 222,18 MB, SHA256 `4a5468f09f040712e9e21896abe683d3891ace6fcfb7b345899326d89133fc21`); configuracion en `config.yaml` |

## Arquitectura y entrenamiento

Uni-NTFM es un transformer unificado para EEG presentado en ICLR 2026 (arXiv:2509.24222). En esta replicacion se instancia con 55.500.548 parametros y se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados del modelo original). La entrada se procesa con `sfreq=200.0 Hz`, ventana de 3,0 s con inicio en 2,5 s, sobre el dataset BCI Competition IV-2a en tarea de motor imagery.

El protocolo de optimizacion usa hasta 50 epocas con early stopping de paciencia 15 sobre `val/bal_acc`. La division es cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2). El checkpoint subido corresponde a la semilla 35, la mejor de una ejecucion de 3 semillas (33, 34, 35) en `wave2a/unintfm_bci2a`. El codigo se basa en los commits `a70d83f546228b706e474f8d3342e82c2894f63e` de `neuralbench`/`neuraltrain` y `7b062b84f0b71730967f36e7dde620da3a297d75` de `braindecode`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de senales EEG de motor imagery en 4 clases (dataset BCI Competition IV-2a).
- Procesamiento de ventanas de 3,0 s a 200 Hz como unidad de entrada.
- Evaluacion estandarizada dentro de NeuralBench con metricas de accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC y loss.
- Entrenamiento y evaluacion cross-subject, lo que permite medir generalizacion entre sujetos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- No consta soporte multimodal ni de agentes.

## Casos de uso

- Reproduccion de resultados de investigacion: sirve como checkpoint de referencia para verificar la implementacion de UniNTFM en `braindecode/braindecode#2169` bajo el protocolo NeuralBench.
- Linea base en experimentos cross-subject: al estar entrenado desde cero con division por sujeto, permite comparar nuevas arquitecturas EEG bajo condiciones controladas.
- Validacion de pipelines de preprocesado: la configuracion fija (200 Hz, ventana de 3,0 s, inicio 2,5 s) permite comprobar que un pipeline de senal produce entradas compatibles con el modelo.
- Estudio de la brecha entre entrenamiento desde cero y preentrenamiento: los resultados cercanos al azar (bal_acc 0,3053 en media de 3 semillas frente a 0,25 de azar para 4 clases) ilustran por que los modelos foundation para EEG requieren pesos preentrenados.
- Docencia y formacion en BCI: ejemplo reproducible de extremo a extremo para explicar protocolos de evaluacion cross-subject en motor imagery.
- Auditoria de metricas: el repositorio incluye metricas por semilla y desviaciones estandar, util para analizar varianza entre semillas en tareas de EEG de pocos sujetos.

## Benchmarks y rendimiento

Resultados publicados por el autor en NeuralBench sobre BCI Competition IV-2a (motor imagery, 4 clases, split cross-subject):

| Metrica | Semilla subida (35) | Media ± std (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3177 | 0,3053 ± 0,0126 |
| `test/bal_acc` | 0,3177 | 0,3053 ± 0,0126 |
| `test/f1_score_macro` | 0,2783 | 0,2362 ± 0,0366 |
| `test/f1_score_micro` | 0,3177 | 0,3053 ± 0,0126 |
| `test/auroc` | 0,5862 | 0,5895 ± 0,0032 |
| `test/auprc` | 0,3267 | 0,3270 ± 0,0029 |
| `test/loss` | 1,3679 | 1,3731 ± 0,0115 |
| `val/bal_acc` | 0,3273 | 0,3270 ± 0,0091 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en este repositorio. La model card cita cifras de TUAB, TUEV y SEED del paper (tablas 1 y 7), pero los valores no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 222,18 MB, por lo que el modelo en precision FP32 requiere aproximadamente menos de 1 GB de VRAM, incluyendo activaciones de una ventana de entrada de 3,0 s a 200 Hz.
- GPU recomendadas: cualquier GPU moderna; no se requieren A100 ni H100. Cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Ejecucion en CPU: viable y adecuada para fine-tuning ligero o inferencia sobre lotes pequenos, dado el tamano de 55,5 M de parametros y las dimensiones modestas de las entradas.
- Opciones de despliegue: PyTorch Lightning o `braindecode` con la configuracion `config.yaml`; no consta conversion a GGUF, ONNX ni soporte en vLLM, llama.cpp, Ollama o TGI (estos formatos no estan orientados a modelos de EEG).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea / dataset | Accuracy / bal_acc | Licencia | Observaciones |
|---|---|---|---|---|---|
| UniNTFM replicado (este) | 55,5 M | BCI2a motor imagery, cross-subject, desde cero | 0,3177 (semilla 35); 0,3053 ± 0,0126 media | MIT | Sin pesos preentrenados; cerca del azar (0,25 para 4 clases) |
| Uni-NTFM original (paper) | no disponible | TUAB, TUEV, SEED | Valores no incluidos en la informacion disponible | no disponible | Preentrenado; cifras del paper citadas pero no transcritas |
| Otras lineas base de `braindecode` para BCI2a | no disponible | BCI2a motor imagery | no disponible | MIT (habitual en braindecode) | No se dispone de resultados concretos en esta busqueda |

No hay numeros publicados en el repositorio que permitan una comparativa cuantitativa con alternativas concretas; la unica referencia cuantitativa son las metricas del propio modelo.

## Limitaciones y advertencias

- Rendimiento cercano al azar: con 4 clases, el azar es 0,25, y la media de 3 semillas es 0,3053 de balanced accuracy; no apto para despliegue en una aplicacion BCI real.
- Entrenado desde cero: sin pesos preentrenados, lo que la propia model card senala como causa habitual de rendimientos cercanos al azar en modelos foundation de EEG sin pesos liberados.
- No comparable con resultados within-subject: NeuralBench usa preprocesado estandarizado y splits cross-subject; las cifras del paper con ajuste completo y divisiones definidas por estudio no son comparables directamente.
- Varianza entre semillas: F1 macro 0,2362 ± 0,0366, con un rango amplio que exige reportar medias de 3 semillas y no solo el mejor checkpoint (semilla 35).
- Uso del checkpoint: el archivo subido corresponde a la mejor semilla de 3, por lo que no es representativo de la media de rendimiento.
- Licencia MIT: permite uso comercial y modificacion con atribucion y sin garantia; conviene citar el paper y el repositorio original.
- Ambito estricto: solo clasificacion de EEG de motor imagery BCI2a; no debe evaluarse como modelo de lenguaje ni como sistema multimodal.
- Sesgos no evaluados: el dataset BCI2a tiene pocos sujetos y la evaluacion cross-subject puede no reflejar variabilidad demografica o de equipamiento.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/unintfm-replicated-bci2a
- Paper: Uni-NTFM: Unified Neural Transformer Foundation Model for EEG (ICLR 2026), DOI 10.48550/arXiv.2509.24222
- Repositorio Braindecode (PR de referencia): `braindecode/braindecode#2169` (https://github.com/braindecode/braindecode)
- Dataset: BCI Competition IV-2a (Tangermann2012Review)
- Proyecto NeuralBench: commit `a70d83f546228b706e474f8d3342e82c2894f63e`
