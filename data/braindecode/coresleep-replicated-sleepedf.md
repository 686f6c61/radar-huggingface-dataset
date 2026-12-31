# braindecode/coresleep-replicated-sleepedf

## Resumen

CoReSleep (Replicated on Sleep-EDF (Kemp2000Analysis)) es un checkpoint supervisado de replicacion del modelo CoReSleep (issue `braindecode/braindecode#1997`), entrenado con el framework NeuralBench sobre el conjunto de datos Sleep-EDF en la variante Kemp2000Analysis para la tarea de clasificacion de estadios de sueno (`_sleep_stage_seq2seq`). Lo publica la organizacion braindecode, mantenedora de la libreria Braindecode para decodificacion de senales neuronales, y su proposito es servir como referencia reproducible de rendimiento bajo un protocolo estandarizado.

El modelo tiene 6.776.069 parametros totales y se entrena desde cero (inicializacion aleatoria, sin pesos preentrenados). Se evalua con una particion cruzada por sujeto (`SklearnSplit` por `subject`, 20 % validacion y 20 % test) con ventanas de 600 s a 100 Hz. Su relevancia radica en que fija una linea base medible y verificable en un ambito, el analisis automatico del sueno con EEG, donde los resultados publicados suelen no ser comparables por diferencias de preprocesado y de particion.

El checkpoint subido corresponde a la semilla 33, el mejor de una ejecucion con tres semillas (33, 34 y 35).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de CoReSleep; la referencia es un marco de fusion multimodal para series temporales) |
| Parametros totales | 6.776.069 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de entrada de 600 s a 100 Hz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en `best.ckpt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 27,18 MB, SHA256 `a8a74e9adec3ae011b929e744578351a26ee33793d9793dd26b3fdd055397f06`) |

## Arquitectura y entrenamiento

No se dispone de la descripcion detallada de la arquitectura dentro de la model card. El modelo es el checkpoint de replicacion del marco CoReSleep, presentado en el articulo "CoRe-Sleep: A Multimodal Fusion Framework for Time Series Robust to Imperfect Modalities" (IEEE TNSRE, 2024), orientado a fusion de modalidades en series temporales y robustez ante modalidades incompletas o ruidosas. La tarea concreta es de secuencia a secuencia sobre estadios de sueno (`_sleep_stage_seq2seq`).

El entrenamiento parte de inicializacion aleatoria, sin cargar pesos preentrenados. La optimizacion usa un maximo de 50 epocas con parada temprana (paciencia 10) sobre `val/bal_acc`. Los datos son Sleep-EDF (Kemp2000Analysis), con `sfreq=100.0 Hz`, `start=0.0 s` y `duration=600.0 s`, y una particion cruzada por sujeto con 20 % de validacion y 20 % de test. La ejecucion que produjo el checkpoint subido es `wave2b-fix/coresleep_seq2seq` con semillas 33, 34 y 35.

## Capacidades

- Clasificacion automatica de estadios de sueno en secuencias de EEG con ventanas de 600 s a 100 Hz.
- Modelado de secuencia a secuencia de la tarea `_sleep_stage_seq2seq` (etiquetado por epocas dentro de la ventana).
- Robustez ante modalidades imperfectas segun la propuesta del articulo CoReSleep (aplicable al diseno de la arquitectura, aunque no se detalla el protocolo exacto de esta replicacion).
- Evaluacion reproducible mediante metricas de NeuralBench: exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y perdida.
- No se documenta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Linea base reproducible en investigacion sobre clasificacion de sueno: el checkpoint permite reproducir exactamente las metricas publicadas (exactitud de test 0,7014; exactitud balanceada 0,7267) con el protocolo NeuralBench y la particion cruzada por sujeto ya fijada.
- Comparacion de nuevos modelos de decodificacion EEG: al existir una referencia con tres semillas y desviacion estandar (por ejemplo, exactitud balanceada de 0,7237 ± 0,0042), cualquier arquitectura nueva en Sleep-EDF puede contrastarse contra esta linea base antes de escalar a conjuntos mayores.
- Validacion de pipelines de preprocesado EEG: el modelo usa ventanas de 600 s a 100 Hz y un split por sujeto, de modo que cambios en filtrado, remuestreo o segmentacion pueden medirse directamente por su efecto en las metricas de test.
- Punto de partida para fine-tuning supervisado: al ser un checkpoint de 6,7 millones de parametros, es ligero y puede ajustarse en GPU de consumo para adaptarse a nuevas cohortes o a variantes del registro de senal.
- Verificacion de infraestructura de entrenamiento: el repositorio incluye `config.yaml` con la configuracion completa de NeuralBench/`exca` y las versiones de los commits de `neuralbench`/`neuraltrain` y `braindecode`, lo que permite auditar la reproducibilidad de un experimento interno o de un articulo.
- Estudio de robustez ante senales ruidosas: el marco CoReSleep esta disenado para modalidades imperfectas; este checkpoint sirve como punto de referencia para experimentos de estres donde se degrada la calidad de la senal de entrada.

## Benchmarks y rendimiento

Metricas obtenidas en NeuralBench para la tarea Sleep-EDF (Kemp2000Analysis), comparando la semilla subida (33) con la media de tres semillas:

| Metrica | Semilla 33 (subida) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,7014 | 0,6957 ± 0,0071 |
| `test/bal_acc` | 0,7267 | 0,7237 ± 0,0042 |
| `test/f1_score_macro` | 0,6525 | 0,6416 ± 0,0104 |
| `test/f1_score_micro` | 0,7014 | 0,6957 ± 0,0071 |
| `test/auroc` | 0,9163 | 0,9134 ± 0,0034 |
| `test/auprc` | 0,7337 | 0,7345 ± 0,0064 |
| `test/loss` | 2,6063 | 2,6107 ± 0,0589 |
| `val/bal_acc` | 0,7708 | 0,7702 ± 0,0010 |

La model card menciona cifras del articulo para SHHS-1 (5.791 sujetos, EEG C4-A1 y EOG L-R a 100 Hz, ventana de 21 epocas, 630 s), pero no se indica el valor numerico en la informacion disponible. Se advierte explicitamente de que las metricas de NeuralBench no son comparables con evaluaciones dentro del mismo sujeto o dependientes del sujeto del articulo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6.776.069 parametros y un checkpoint de 27,18 MB, el requisito es muy bajo y cabe con holgura en cualquier GPU de consumo (inferencia en precision completa en torno a cientos de MB, dependiendo del tamano de lote y de la ventana de 600 s).
- GPU recomendadas: no se indica ninguna; por tamano, cualquier GPU moderna es suficiente y no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo.
- Opciones de despliegue: el artefacto es un checkpoint de PyTorch Lightning cargado con Braindecode y NeuralBench; no se documentan exportaciones a GGUF, ONNX ni soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables con la misma tarea, tamano y protocolo de evaluacion.

| Modelo | Parametros | Contexto / ventana | Rendimiento de test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoReSleep replicado (este) | 6.776.069 | ventana de 600 s a 100 Hz | acc 0,7014; bal_acc 0,7267; AUROC 0,9163 | MIT | Hugging Face (braindecode) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos del marco CoReSleep y de este checkpoint concreto: no disponibles en la model card.
- Riesgo de alucinacion: no aplica en el sentido habitual al no ser un modelo generativo de texto, pero si existe riesgo de mal clasificacion de estadios de sueno, especialmente en clases minoritarias (el F1 macro, 0,6525, es notablemente inferior a la exactitud, 0,7014).
- Limitaciones de contexto e idioma: el modelo opera sobre ventanas fijas de 600 s a 100 Hz; no se documentan otros dominios, modalidades ni idiomas.
- Restricciones de licencia: MIT, lo que permite uso comercial y modificacion con atribucion y aviso de licencia; no se indican restricciones adicionales.
- Caveat de comparabilidad: los resultados de NeuralBench usan preprocesado estandarizado y una particion cruzada por sujeto, por lo que no son directamente comparables con configuraciones del articulo dependientes del sujeto o dentro del mismo sujeto.
- El registro tiene 0 descargas y 0 likes y el tamano del repo es 0,0 GB, datos coherentes con la reciente creacion del repositorio y con un uso previsto de investigacion.
- El modelo se entrena desde cero sin pesos preentrenados; la propia model card advierte de que los modelos base entrenados asi y sin pesos publicados suelen rendir cerca del azar, por lo que debe considerarse una linea base y no un sistema clinico.
- No debe emplearse en diagnostico clinico del sueno sin validacion adicional en la poblacion objetivo y sin control regulatorio correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/coresleep-replicated-sleepedf
- Issue de Braindecode: https://github.com/braindecode/braindecode/issues/1997
- Articulo CoRe-Sleep (IEEE TNSRE, 2024): https://doi.org/10.1109/TNSRE.2024.3354388
- Repositorio Braindecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`): https://github.com/braindecode/braindecode
