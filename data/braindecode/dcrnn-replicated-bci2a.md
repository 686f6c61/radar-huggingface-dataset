# braindecode/dcrnn-replicated-bci2a

## Resumen

DCRNN (Replicated on BCI Competition IV-2a) es un checkpoint de replicación supervisada del modelo DCRNN de Braindecode, entrenado con NeuralBench sobre el conjunto BCI Competition IV-2a (Tangermann2012Review), una tarea de motor imagery con señales EEG. Lo publica el proyecto Braindecode (autor: braindecode) dentro de su iniciativa NeuralBench, cuyo objetivo es establecer comparativas estandarizadas de modelos de decodificación EEG con criterios reproducibles de preprocesado y partición de datos.

No es un modelo de lenguaje: es una red neuronal pequeña (242.756 parámetros) especializada en clasificar registros EEG en tareas de imaginación motora. Su relevancia radica en que ofrece un protocolo reproducible y verificable (checkpoints con SHA256, commits concretos de braindecode y neuraltrain) y unas métricas publicadas explícitamente, incluyendo un rendimiento bajo (accuracy ≈ 0,27) que ilustra la dificultad del escenario cross-subject en BCI.

El modelo se inicializa desde el checkpoint preentrenado permisivo `pretrained_distance_graph_12s.pth.tar` (conversor `dcrnn`, licencia MIT) y se ajusta durante un máximo de 40 épocas con early stopping. El repo ocupa 0,0 GB y contiene `best.ckpt` (0,98 MB), `config.yaml` y metadatos de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCRNN (Distance/Graph-based Recurrent Neural Network, según autores; en la model card se denomina DCRNN) |
| Parametros totales | 242.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de 3,0 s a 200 Hz; inicio 2,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico, EEG) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,98 MB) |

## Arquitectura y entrenamiento

La arquitectura es DCRNN, una red neuronal recurrente con componente de grafo de distancias según la referencia del paper (Self-Supervised Graph Neural Networks for Improved Electroencephalographic Seizure Analysis, ICLR 2022). El checkpoint se ha obtenido mediante ajuste fino del checkpoint preentrenado `pretrained_distance_graph_12s.pth.tar` (conversor `dcrnn`, licencia MIT) sobre la tarea de motor imagery de BCI Competition IV-2a.

El protocolo de entrenamiento es: ventana temporal de 3,0 s con inicio en 2,5 s, frecuencia de muestreo `sfreq=200.0 Hz`, partición cross-subject (`SklearnSplit` sobre la variable `subject`, val=0,2, test=0,2), hasta 40 épocas con early stopping con paciencia 10 sobre `val/bal_acc`. La semilla publicada es la 34, la mejor de una ejecución de tres semillas (33, 34, 35) en `wave2b-fix2/dcrnn_bci2a`. El checkpoint corresponde a `neuralbench`/`neuraltrain` commit `a70d83f546228b706e474f8d3342e82c2894f63e` y braindecode commit `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificación de señales EEG en tareas de imaginería motora (motor imagery) sobre BCI Competition IV-2a.
- Extracción de representaciones mediante red recurrente con grafo de distancias.
- Inferencia offline sobre ventanas de 3,0 s a 200 Hz.
- Integración con el ecosistema Braindecode (PyTorch Lightning, `exca`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No dispone de soporte multilingüe (modelo no lingüístico).
- No dispone de modo de razonamiento ni capacidades de agente.

## Casos de uso

- Benchmark reproducible en investigación BCI: sirve como referencia pública para evaluar el rendimiento de DCRNN bajo el split cross-subject estándar de NeuralBench, permitiendo comparar resultados con los de la model card.
- Análisis de imaginería motora en neurociencia: clasificación de segmentos EEG de 3 s para tareas de motor imagery en entornos de laboratorio, con el protocolo ya fijado (200 Hz, ventana 2,5-5,5 s).
- Validación de pipelines de preprocesado EEG: al estar estandarizado el preprocesado y el split, el modelo sirve para comparar preprocesados alternativos sin alterar más variables.
- Punto de partida para ajuste fino en datasets propios: el checkpoint (242.756 parámetros, 0,98 MB) es manejable para experimentar con transferencia a otras tareas EEG de imaginación motora.
- Docencia y prototipado: ejemplo educativo compacto de un pipeline completo (preprocesado, ventana, split, entrenamiento, métricas) con trazabilidad de commits y hashes.
- Estudio de rendimiento en escenarios difíciles: la accuracy cross-subject ≈ 0,27 lo hace útil como línea base negativa para demostrar mejoras de modelos más grandes o de aprendizaje autosupervisado.

## Benchmarks y rendimiento

Resultados publicados en la model card (NeuralBench, BCI Competition IV-2a, motor imagery):

| Metrica | Semilla 34 | Media ± std (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,2717 | 0,2633 ± 0,0123 |
| `test/bal_acc` | 0,2717 | 0,2633 ± 0,0123 |
| `test/f1_score_macro` | 0,1604 | 0,1395 ± 0,0332 |
| `test/f1_score_micro` | 0,2717 | 0,2633 ± 0,0123 |
| `test/auroc` | 0,5637 | 0,4977 ± 0,0592 |
| `test/auprc` | 0,3109 | 0,2703 ± 0,0404 |
| `test/loss` | 1,3858 | 1,3862 ± 0,0003 |
| `val/bal_acc` | 0,2786 | 0,2763 ± 0,0081 |

La model card indica además que los benchmarks del paper sobre TUSZ v1.5.2 (Dist-DCRNN sin preentrenamiento SSL, 5 semillas aleatorias) no se muestran con valores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 242.756 parámetros (0,98 MB en `best.ckpt`), por lo que cabe con holgura en cualquier GPU consumer, incluso en CPU y en GPUs de gama baja (por ejemplo RTX 3060, RTX 4090, A100, H100).
- GPU recomendadas: no hay recomendaciones específicas publicadas; cualquier GPU con al menos 1 GB de memoria es suficiente para inferencia.
- Despliegue: PyTorch Lightning / Braindecode (`exca`); no hay indicación de soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo EEG).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos EEG en la información disponible. Como referencia contextual, la propia model card señala que, bajo el protocolo NeuralBench, los modelos fundacionales entrenados desde cero sin pesos publicados suelen rendir cerca del azar; no se dispone de números concretos de otros modelos para tabular.

| Modelo | Parametros | Contexto/ventana | Accuracy BCI2a (cross-subject) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DCRNN replicated (este) | 242.756 | 3,0 s a 200 Hz | 0,2633 ± 0,0123 | MIT | Hugging Face |
| Otros modelos NeuralBench | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: accuracy cross-subject de 0,2717 en la semilla publicada, muy por debajo de lo habitual en literatura con splits within-subject. La model card advierte que NeuralBench usa preprocesado estandarizado y splits cross-subject, por lo que los resultados no son comparables con setups subject-dependent.
- AUROC medio de 0,4977 ± 0,0592 en 3 semillas, indicando discriminación cercana al azar en test.
- No es un modelo lingüístico: las filas de idiomas y cuantización no aplican.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo puede producir clasificaciones erróneas y confiadas; no debe usarse en aplicaciones clínicas sin validación externa.
- Restricciones de licencia: MIT, permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveats de procedencia: los resultados dependen de commits concretos de `braindecode` y `neuraltrain`; para reproducir exactamente las métricas hay que fijar esas versiones.
- Repo pequeño (0,0 GB, 0 descargas, 0 likes) y creado en la misma fecha que se consulta; escasa comunidad y validación externa marginal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/dcrnn-replicated-bci2a
- Checkpoint preentrenado base: https://huggingface.co/braindecode/dcrnn-pretrained
- Paper de referencia (ICLR 2022): https://openreview.net/forum?id=k9bx1EfHI_-
- Issue/PR de Braindecode: https://github.com/braindecode/braindecode/pull/2007
- Repositorio Braindecode: https://github.com/braindecode/braindecode
