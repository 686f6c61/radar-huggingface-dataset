# braindecode/apnealenet-replicated-ern

## Resumen

ApneaLeNet (Replicated on ERP-CORE ERN) es un checkpoint supervisado de la arquitectura ApneaLeNet, una red convolucional de tipo LeNet-5 modificada originalmente publicada para la deteccion de apnea del sueno a partir de senal ECG de una derivacion. Este checkpoint concreto no reproduce la tarea original de apnea: se ha reentrenado desde cero sobre el dataset de potenciales relacionados con eventos ERP-CORE ERN (Kappenman2021ErpErn), dentro del marco de evaluacion NeuralBench, para la tarea de clasificacion `ern` (error-related negativity) sobre senales EEG.

El modelo lo publica la organizacion `braindecode` y tiene un tamano de repo de 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta. Es relevante porque forma parte de una bateria estandarizada de replicacion cross-subject: el propio autor advierte que los resultados no son comparables con configuraciones subject-dependent del paper original y que los modelos entrenados desde cero sin pesos preentrenados suelen rendir cerca del azar.

La ficha corresponde a un modelo de investigacion muy pequeno (19.330 parametros totales), con licencia MIT, entrenado sobre ventanas EEG de 1,0 s a 120 Hz, y orientado a reproducibilidad experimental mas que a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo LeNet-5 modificada (ApneaLeNet, braindecode/braindecode#2012) |
| Parametros totales | 19.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 1,0 s a 120 Hz (senal EEG, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senal EEG, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 0,08 MB); configuracion en `config.yaml` |

## Arquitectura y entrenamiento

ApneaLeNet es una red convolucional de tipo LeNet-5 modificada. En el paper de referencia se aplicaba a senal ECG de una derivacion con extraccion automatica de caracteristicas; en esta replica se emplea sobre EEG. El modelo tiene 19.330 parametros totales y se ha entrenado desde cero con inicializacion aleatoria, sin cargar pesos preentrenados del upstream.

El entrenamiento se realizo con NeuralBench sobre el dataset ERP-CORE ERN (Kappenman2021ErpErn), tarea `ern`, con split cross-subject (`SklearnSplit` por `subject`, val=0,2 y test=0,2), frecuencia de muestreo `sfreq=120,0 Hz`, `start=0,0 s` y `duration=1,0 s`. La optimizacion fue de hasta 40 epocas con early stopping (paciencia 10) sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 35, seleccionada como mejor checkpoint de una ejecucion con tres semillas (33, 34, 35) en `wave2b/apnealenet_ern`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo coherente con una tarea de clasificacion supervisada.

Versiones registradas: `neuralbench`/`neuraltrain` commit `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` commit `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificacion binaria/multiclase de ventanas EEG de 1,0 s para la tarea ERN (deteccion de potencial relacionado con errores).
- Inferencia supervisada con arquitectura convolucional ligera (19.330 parametros), apta para ejecucion en CPU.
- Replicacion de experimentos bajo protocolo NeuralBench con split cross-subject.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Replicacion academica de resultados: utilizar el checkpoint y el `config.yaml` para reproducir exactamente las metricas reportadas (test/auroc 0,7486, test/bal_acc 0,5920 en la semilla 35) bajo el protocolo NeuralBench.
- Linea base en investigacion de BCI/EEG: servir como referencia de un modelo pequeno entrenado desde cero al comparar con arquitecturas mas grandes o con modelos fundacionales en tareas ERP.
- Validacion de pipelines de preprocesado: dado que el autor insiste en que el protocolo estandarizado condiciona los resultados, el modelo permite verificar que una nueva tuberia (filtrado, remuestreo a 120 Hz, segmentacion en ventanas de 1,0 s) produce metricas consistentes.
- Estudio de generalizacion cross-subject: el split por sujeto (val=0,2, test=0,2) permite medir la degradacion al evaluar sobre participantes no vistos, un escenario critico en neurotecnologia.
- Analisis de sensibilidad a la semilla: al existir tres semillas (33, 34, 35) en `wave2b/apnealenet_ern`, se puede estudiar la varianza de entrenamiento (desviacion tipica de 0,0283 en accuracy y 0,0199 en AUROC) antes de fijar protocolos.
- Docencia y prototipado en entornos con recursos limitados: con 19.330 parametros y un checkpoint de 0,08 MB, el modelo se ejecuta en portatiles o incluso CPU embebida, lo que facilita demostraciones de clasificacion EEG sin GPU.

## Benchmarks y rendimiento

Metricas reportadas por el autor para la tarea ERN bajo NeuralBench:

| Metrica | Semilla subida (35) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3348 | 0,3028 ± 0,0283 |
| `test/bal_acc` | 0,5920 | 0,5794 ± 0,0110 |
| `test/f1_score_macro` | 0,3250 | 0,2972 ± 0,0245 |
| `test/f1_score_micro` | 0,3348 | 0,3028 ± 0,0283 |
| `test/auroc` | 0,7486 | 0,7682 ± 0,0199 |
| `test/auprc` | 0,6221 | 0,6394 ± 0,0157 |
| `test/loss` | 0,7785 | 0,7735 ± 0,0047 |
| `val/bal_acc` | 0,5845 | 0,5869 ± 0,0025 |

La model card menciona ademas resultados del paper original (PhysioNet Apnea-ECG y UCDDB), pero los valores numericos no aparecen en la informacion proporcionada, por lo que no se reproducen aqui. No hay comparativas publicadas frente a modelos similares en esta ficha.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 19.330 parametros y un checkpoint de 0,08 MB cabe en CPU y en cualquier GPU.
- GPU recomendadas: innecesarias; cualquier GPU consumer (o incluso CPU) es suficiente.
- Cabe en consumer GPU: si, en todas; tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: inferencia directa con PyTorch Lightning/`braindecode`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria evaluados bajo el mismo protocolo NeuralBench.

## Limitaciones y advertencias

- Rendimiento cercano al azar en `test/acc` (0,3348 en la semilla 35, frente a 0,3028 ± 0,0283 en media de 3 semillas), pese a una `bal_acc` de 0,5920; los autores advierten que los modelos entrenados desde cero sin pesos preentrenados suelen quedar cerca del azar.
- Los resultados no son comparables con configuraciones within-subject o subject-dependent del paper original; el protocolo NeuralBench usa split cross-subject estandarizado.
- El checkpoint no reproduce la tarea original de deteccion de apnea: es una replica de la arquitectura reentrenada sobre EEG ERN.
- Riesgo de alucinacion no aplica (modelo discriminativo de clasificacion), pero si existe riesgo de sobreinterpretar metricas con alta varianza entre semillas.
- No se documentan sesgos demograficos ni de composicion del dataset en la informacion disponible; el dataset proviene de ERP-CORE ERN (Kappenman2021ErpErn).
- Licencia MIT: permite uso comercial con atribucion, pero el modelo tiene 0 descargas y no se ha validado en produccion.
- Requiere preprocesado exacto (120 Hz, ventana de 1,0 s desde 0,0 s) para reproducir las metricas; cambios en el pipeline invalidan la comparacion.
- No apto para uso clinico ni diagnostico sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/apnealenet-replicated-ern
- Paper de referencia (ApneaLeNet original): https://doi.org/10.7717/peerj.7731
- Pesos upstream originales: https://github.com/JackAndCole/Sleep-apnea-detection-through-a-modified-LeNet-5-convolutional-neural-network/blob/4428b965536528b3bf468b7e15f243c81de84a04/models/model.final.h5.zip
- PR de braindecode: `braindecode/braindecode#2012` (referencia citada en la model card, sin URL directa en la informacion disponible)
- Dataset: ERP-CORE ERN (Kappenman2021ErpErn) (referencia citada en la model card, sin URL directa en la informacion disponible)
