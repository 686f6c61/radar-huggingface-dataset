# braindecode/mc2sleepnet-replicated-sleepedf

## Resumen

MC2SleepNet es un modelo supervisado para clasificación de fases del sueño a partir de señales EEG, implementado en la librería Braindecode y evaluado bajo el protocolo común de NeuralBench. Este checkpoint concreto es una réplica entrenada desde cero (sin pesos preentrenados) sobre el conjunto Sleep-EDF en su variante Kemp2000Analysis, con tarea de clasificación secuencial (`_sleep_stage_seq2seq`) y división cruzada por sujeto.

El modelo resuelve el problema de segmentar y etiquetar automáticamente secuencias de sueño (ventanas de 600 s a 100 Hz) en las cinco fases estándar, sustituyendo la revisión manual de polisomnografías. Frente al paper original de MC2SleepNet (que emplea multi-modal cross-masking con aprendizaje contrastivo y alcanza hasta 88,59 % de accuracy en SHHS), esta réplica reproduce la arquitectura MC2SleepNet con entrenamiento supervisado estándar y entrenamiento rápido (4 épocas máximo), lo que permite disponer de una línea base reproducible e integrable en Braindecode/NeuralBench.

Con 6,1 millones de parámetros y un checkpoint de 24,58 MB, es un modelo compacto orientado a investigación en neurociencia computacional y a pipelines de decodificación EEG, no a despliegue conversacional. Su relevancia radica en que forma parte de la infraestructura de evaluación estandarizada NeuralBench y referencia explícitamente el issue `braindecode/braindecode#2016`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MC2SleepNet (red neuronal convolucional para secuencias EEG; arquitectura concreta no detallada en la información proporcionada) |
| Parametros totales | 6.105.803 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como contexto de lenguaje; entrada de 600 s a 100 Hz (secuencia EEG) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre señales EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`) + `config.yaml` |

## Arquitectura y entrenamiento

MC2SleepNet es una arquitectura de clasificación de sueño diseñada en el paper *MC2SleepNet: Multi-modal Cross-masking with Contrastive Learning for Sleep Stage Classification* (arXiv:2502.17470, 2025). El paper original se centra en multi-modal cross-masking y aprendizaje contrastivo, pero esta réplica concreta se entrena de forma supervisada estándar desde inicialización aleatoria, sin cargar los pesos preentrenados del repositorio upstream (publicados bajo CC-BY-NC-4.0). La implementación reside en `braindecode/braindecode#2016`.

El entrenamiento se realiza con el framework NeuralBench sobre Sleep-EDF (Kemp2000Analysis) con la tarea `_sleep_stage_seq2seq`. El protocolo usa una división cruzada por sujeto (`SklearnSplit` con `val=0.2` y `test=0.2`), ventanas de 600 s con `sfreq=100.0 Hz` y `start=0.0 s`. Se optimiza durante un máximo de 4 épocas con early stopping de paciencia 2 sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 34 de una ejecución de tres semillas (33, 34, 35). La referencia de commits es `braindecode` en `7b062b84f0b71730967f36e7dde620da3a297d75` y `neuralbench`/`neuraltrain` en `a70d83f546228b706e474f8d3342e82c2894f63e`.

## Capacidades

- Clasificación secuencial de fases del sueño sobre ventanas EEG de 600 s a 100 Hz (tarea `_sleep_stage_seq2seq`).
- Predicción por secuencia (seq2seq) de etiquetas de fase del sueño, apta para postprocesado temporal.
- Evaluación reproducible bajo el protocolo NeuralBench con división cruzada por sujeto.
- Inferencia sobre un único sujeto con señales preprocesadas según el pipeline de Braindecode/NeuralBench.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es un modelo numérico de clasificación de señales.
- Entrenamiento rápido (hasta 4 épocas) que permite reproducir la línea base con recursos modestos.

## Casos de uso

- Línea base reproducible en investigación sobre clasificación de sueño: sirve como referencia supervisada frente a variantes contrastivas del paper MC2SleepNet, ya que fija protocolo NeuralBench, semillas y división por sujeto.
- Segmentación automática de polisomnografías en estudios clínicos retrospectivos: el modelo etiqueta ventanas consecutivas de 600 s y reduce el tiempo de revisión manual de registros Sleep-EDF.
- Validación de pipelines de preprocesado EEG: al estar integrado en Braindecode, permite comprobar que cambios en filtrado, referencia o `sfreq` no degradan el rendimiento (accuracy 0,6745, AUROC 0,9050 en test).
- Integración en sistemas de monitorización del sueño en entorno doméstico: el tamaño de 6,1 M de parámetros y el checkpoint de 24,58 MB permiten ejecución en CPU o GPU doméstica para prototipos de wearables EEG.
- Estudio de sesgos por sujeto: la división cruzada por sujeto y la métrica `bal_acc` (0,7229 en test) permiten analizar la variabilidad inter-sujeto y detectar clases problemáticas.
- Benchmarking comparativo de arquitecturas de decodificación EEG: al registrar métricas completas (accuracy, F1 macro/micro, AUROC, AUPRC, loss), facilita comparaciones cuantitativas con otros modelos del catálogo NeuralBench.
- Filtrado preliminar de estudios de sueño en investigación: con AUROC de 0,9050 y AUPRC de 0,7316, puede priorizar registros que requieran revisión experta frente a los de alta confianza.

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench sobre Sleep-EDF (Kemp2000Analysis), checkpoint subido (semilla 34) y media de 3 semillas:

| Metrica | Semilla 34 | Media ± desviación (n=3) |
|---|---:|---:|
| `test/acc` | 0.6745 | 0.6782 ± 0.0051 |
| `test/bal_acc` | 0.7229 | 0.7205 ± 0.0029 |
| `test/f1_score_macro` | 0.6387 | 0.6379 ± 0.0036 |
| `test/f1_score_micro` | 0.6745 | 0.6782 ± 0.0051 |
| `test/auroc` | 0.9050 | 0.9032 ± 0.0016 |
| `test/auprc` | 0.7316 | 0.7299 ± 0.0035 |
| `test/loss` | 1.4063 | 1.4094 ± 0.0048 |
| `val/bal_acc` | 0.7620 | 0.7611 ± 0.0032 |

Resultados del paper original (no directamente comparables por diferencias de protocolo):

| Conjunto | Configuración | Accuracy (%) |
|---|---|---:|
| SHHS-5463 | 50 % masking, canal EEG C4-A1, secuencia 21x30 s | 88.59 |
| SHHS-5791 | 50 % masking, canal EEG C4-A1, secuencia 21x30 s | 88.5 |
| SleepEDF-78 | MC2SleepNet+ (15 % / masking óptimo), Fpz-Cz, secuencia 21x30 s | 84.6 |

Nota del autor: NeuralBench evalúa con preprocesado estandarizado y divisiones seq2seq cruzadas por sujeto en Sleep-EDF, por lo que estos resultados no son comparables con validación cruzada de 10 pliegues ni con configuraciones de un solo canal del paper.

## Requisitos de hardware

- VRAM estimada: muy reducida gracias a 6,1 M de parámetros y checkpoint de 24,58 MB; inferencia viable en CPU (no se ha especificado una cifra exacta de VRAM).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se requiere A100 ni H100 para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo actual (p. ej. RTX 3060 o superiores); no se ha publicado requisito mínimo exacto.
- Opciones de despliegue: PyTorch/PyTorch Lightning (formato nativo `best.ckpt`) y el pipeline de Braindecode/NeuralBench; no se mencionan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLMs, no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Protocolo | Accuracy | Licencia |
|---|---|---|---:|---:|---|
| MC2SleepNet (esta réplica) | Clasificación secuencial de sueño | 6,1 M | NeuralBench, Sleep-EDF, 600 s @ 100 Hz, split por sujeto | 67,45 % (test) | MIT |
| MC2SleepNet (paper, SHHS-5463) | Clasificación secuencial con cross-masking/contrastivo | no disponible | Canal único C4-A1, secuencia 21x30 s | 88,59 % | upstream CC-BY-NC-4.0 |
| MC2SleepNet+ (paper, SleepEDF-78) | Variante con masking óptimo (15 %) | no disponible | Canal Fpz-Cz, secuencia 21x30 s | 84,6 % | upstream CC-BY-NC-4.0 |

No se dispone en la información proporcionada de otros modelos directamente comparables del catálogo NeuralBench ni de arquitecturas alternativas de clasificación de sueño (por ejemplo, SleepTransformer o U-Sleep), por lo que la comparativa cuantitativa con ellos queda no disponible.

## Limitaciones y advertencias

- Es un modelo específico de clasificación de sueño sobre EEG; no debe interpretarse como un modelo de lenguaje ni esperar capacidades de generación, razonamiento o agentes.
- El entrenamiento se limita a 4 épocas con early stopping, lo que puede dejar rendimiento por debajo de las configuraciones del paper (88,59 % frente a 67,45 % en la métrica de test de este protocolo), aunque las condiciones no son directamente comparables.
- Los resultados no son comparables con validación cruzada de 10 pliegues ni con configuraciones de canal único del paper; cualquier comparación requiere respetar el protocolo NeuralBench.
- El modelo se entrenó exclusivamente en Sleep-EDF (Kemp2000Analysis); su generalización a otros conjuntos (SHHS, MASS, hospitales con distinta instrumentación) no está verificada.
- La licencia del checkpoint es MIT, pero los pesos upstream del repositorio MC2SleepNet están bajo CC-BY-NC-4.0; si se reutilizan o derivan esos pesos debe revisarse la restricción de uso comercial.
- Riesgo de sobreajuste al número reducido de épocas y a las semillas concretas: la variabilidad entre semillas es pequeña (std 0,0051 en accuracy), pero el modelo puede comportarse peor en sujetos o dispositivos no representados en Sleep-EDF.
- No se han publicado análisis de sesgos demográficos ni por sexo/edad, ni métricas por fase del sueño; la `bal_acc` de 0,7229 sugiere desequilibrio entre clases que puede ocultar fallos en fases minoritarias.
- El repositorio tiene tamaño de 0,0 GB reportado y 0 descargas en el momento de la consulta; el SHA256 y los commits referenciados son la única garantía de procedencia.
- No hay cuantizaciones publicadas ni formatos portables adicionales al checkpoint PyTorch Lightning, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/mc2sleepnet-replicated-sleepedf
- Paper MC2SleepNet (arXiv:2502.17470): https://arxiv.org/abs/2502.17470
- Pull request / issue de Braindecode: https://github.com/braindecode/braindecode/pull/2016
- Pesos upstream del paper (CC-BY-NC-4.0): https://github.com/younghoonNa/MC2SleepNet/releases/tag/v1.1.1
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Commit de Braindecode referenciado: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de NeuralBench/NeuralTrain referenciado: `a70d83f546228b706e474f8d3342e82c2894f63e`
