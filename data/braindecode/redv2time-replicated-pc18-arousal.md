# braindecode/redv2time-replicated-pc18-arousal

## Resumen

REDv2Time (replicated) es un checkpoint supervisado de la arquitectura REDv2Time del ecosistema BrainDecode, entrenado con el framework NeuralBench sobre la tarea de deteccion de arousals del conjunto PhysioNet 2018 Sleep Arousal (Ghassemi2018You). No es un modelo de lenguaje, sino un modelo de senales EEG orientado a la deteccion de eventos de arousal durante el sueño, con 2.917.059 parametros totales y una ventana de analisis de 25,2 s a 200 Hz.

El modelo se entrena desde cero, sin pesos preentrenados, con 8 epocas maximas y parada temprana sobre `val/auprc`. Las metricas publicadas en esta ficha son practicamente nulas (AUPRC, IoU-F1 y loss a 0,0000), por lo que debe interpretarse como un checkpoint de replicacion de protocolo y no como un detector con rendimiento util en produccion.

Su relevancia es metodologica: reproduce de forma estandarizada un experimento de NeuralBench con separacion por sujeto, permitiendo auditar el pipeline de evaluacion de modelos de sueño en lugar de mediciones no comparables de configuraciones dependientes del sujeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | REDv2Time (detector de eventos sobre senal EEG; arquitectura red convolucional de BrainDecode) |
| Parametros totales | 2.917.059 |
| Parametros activos | no disponible |
| Longitud de contexto | ventana de entrada de 25,2 s a 200 Hz (5.040 muestras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senal, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 11,72 MB) |

## Arquitectura y entrenamiento

REDv2Time es una arquitectura de BrainDecode orientada a la deteccion de eventos sobre senales EEG de un solo canal, con una salida de segmentacion (etiquetado por ventana) evaluada mediante AUPRC e IoU-F1. El checkpoint contiene 2.917.059 parametros y se serializa como estado de PyTorch Lightning junto con un `config.yaml` de NeuralBench/`exca`.

El entrenamiento se realizo desde inicializacion aleatoria, sin carga de pesos preentrenados, con hasta 8 epocas y parada temprana de paciencia 3 sobre `val/auprc`. El conjunto de datos es PhysioNet 2018 Sleep Arousal (Ghassemi2018You), tarea `sleep_arousal_seg`, con muestreo de 200,0 Hz, inicio 0,0 s y duracion de 25,2 s. La particion es cross-subject mediante `SklearnSplit` por `subject` (validacion 0,2; test 0,2), filtrando el subconjunto con la condicion `subject >= 'Ghassemi2018You/tr03-0005' and subject <= 'Ghassemi2018You/tr03-0216'`. Se publica la semilla 35, identificada como el mejor checkpoint de una ejecucion de 3 semillas (33, 34, 35) en `wave2-arousal-fast5/redv2time_arousal_s1`. No se describe en la informacion disponible ninguna innovacion adicional de entrenamiento (RLHF, DPO, decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Deteccion de eventos de arousal en senales EEG de sueño (task `sleep_arousal_seg`) sobre ventanas de 25,2 s a 200 Hz.
- Clasificacion/segmentacion por ventana con salida evaluable mediante AUPRC e IoU-F1.
- Entrada en un solo canal (single-channel detector, segun la referencia del paper).
- Ejecucion como checkpoint PyTorch Lightning, cargable con los marcos BrainDecode/NeuralBench.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles; el modelo no es de ese tipo.
- Capacidades especiales (modo thinking, audio, vision): no disponibles.

## Casos de uso

- Replicacion de experimentos de NeuralBench: el checkpoint permite reproducir exactamente la particion cross-subject y las condiciones de ventana (25,2 s, 200 Hz) para auditar la comparabilidad de resultados frente a mediciones dependientes del sujeto.
- Linea base negativa en estudios de deteccion de arousals: al obtener metricas cercanas a cero, sirve como referencia para detectar errores de pipeline (normalizacion, alineacion de etiquetas, fuga de sujeto) antes de lanzar entrenamientos largos.
- Integracion en el ecosistema BrainDecode: se carga como objetos Lightning y se evalua con las utilidades de segmentacion del repositorio, sin escribir codigo de inferencia a medida.
- Pruebas de regresion de infraestructura de entrenamiento: su tamano reducido (11,72 MB y 2,9 M de parametros) permite ejecutar pruebas end-to-end de entrenamiento y evaluacion con coste minimo.
- Validacion de configuraciones `exca`/NeuralBench: el `config.yaml` asociado sirve de plantilla para definir particiones cross-subject por `subject` en otras tareas de senal.
- Investigacion sobre generalizacion entre sujetos en sueño: se usa para medir el efecto de eliminar contexto intra-sujeto en el rendimiento de detectores de arousal.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo el protocolo NeuralBench (tarea `sleep_arousal_seg`, PhysioNet 2018 Sleep Arousal):

| Metrica | Semilla subida (35) | Media ± desviacion de 3 semillas |
|---|---:|---:|
| `test/auprc` | -0,0000 | 0,0000 ± 0,0000 (n=3) |
| `test/event_iou_f1` | 0,0000 | 0,0000 ± 0,0000 (n=3) |
| `test/loss` | 0,0000 | 0,0000 ± 0,0000 (n=3) |
| `val/auprc` | -0,0000 | 0,0000 ± 0,0000 (n=3) |

La model card menciona resultados del paper de referencia (Scientific Reports 14, 263 (2024)) en MASS2-SS-E1 (15 y 19 sujetos) y MASS2-SS-E2 (15 sujetos) para el detector single-channel REDv2-Time con criterio IoU >= 0,20, pero los valores numericos no aparecen en la informacion disponible. El propio autor advierte que NeuralBench evalua con preprocesado estandarizado y particiones cross-subject, por lo que estos numeros no son comparables con configuraciones dentro del sujeto, y que los modelos entrenados desde cero sin pesos liberados suelen rendir cerca del azar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; con 2.917.059 parametros en fp32 el peso ocupa unos 11,7 MB, por lo que el consumo dominante sera el de activaciones y batch, no el de los pesos.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Compatibilidad con GPU de consumo: el modelo cabe con holgura en cualquier GPU consumer (GTX/RTX) y previsiblemente en CPU, dado el tamano del checkpoint.
- Opciones de despliegue: PyTorch Lightning como formato nativo; el codigo de BrainDecode/NeuralBench corresponde a los commits `7b062b84...` (braindecode) y `a70d83f5...` (neuralbench/neuraltrain), necesarios para cargar `config.yaml` y `best.ckpt`. Opciones de servidor tipo vLLM, llama.cpp, Ollama o TGI: no son aplicables, el modelo no es de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento publicado aqui | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REDv2Time (este checkpoint, PhysioNet 2018 arousal) | 2.917.059 | 25,2 s a 200 Hz | AUPRC e IoU-F1 ~0,0000 en test | MIT | Hugging Face, `best.ckpt` + `config.yaml` |
| REDv2-Time del paper (detector single-channel, MASS2) | no disponible | ventana con 20 s centro + 2 x 2,6 s contexto (5.040 muestras) | valores no disponibles en la informacion | no disponible | referencia en paper, pesos no disponibles |
| Otros modelos NeuralBench/BrainDecode de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento nulo: las metricas de test y validacion (AUPRC, IoU-F1, loss) son 0,0000, lo que implica que el checkpoint no detecta eventos de arousal de forma util en el protocolo NeuralBench.
- Entrenado desde cero y con solo hasta 8 epocas y paciencia 3; el propio autor advierte de que los modelos sin pesos preentrenados pueden quedar cerca del azar.
- Evaluacion cross-subject estandarizada: no es comparable con resultados intra-sujeto o dependientes del sujeto del paper, que a menudo inflan las cifras.
- Restriccion de dominio: solo EEG de sueño a 200 Hz y ventanas de 25,2 s; no generaliza por diseno a otras senales, modalidades ni frecuencias de muestreo.
- No hay informacion sobre sesgos, composicion demografica del dataset ni sobre alucinacion aplicable fuera de la tarea de segmentacion.
- Licencia MIT permite uso comercial, pero el estado del checkpoint y sus metricas nulas desaconsejan su uso en cualquier flujo clinico o de produccion.
- La reproducibilidad depende de los commits concretos de `braindecode`, `neuralbench` y `neuraltrain` indicados en la model card; versiones distintas pueden cambiar el pipeline de carga y evaluacion.
- El repo informa de un tamano de 0,0 GB en Hugging Face mientras el checkpoint pesa 11,72 MB: conviene verificar la descarga y el SHA256 `6b183ef225ec7d084f9c04c60b6f9134fe198ba648adc6a316b0725288a81463`.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/redv2time-replicated-pc18-arousal
- PR de referencia en BrainDecode: https://github.com/braindecode/braindecode/pull/2013
- Paper de referencia: A robust deep learning detector for sleep spindles and K-complexes: towards population norms (Scientific Reports 14, 263 (2024)): https://doi.org/10.1038/s41598-023-50736-7
- Repositorio BrainDecode (commit `7b062b84f0b71730967f36e7dde620da3a297d75`): https://github.com/braindecode/braindecode
- Commits de NeuralBench/NeuralTrain: `a70d83f546228b706e474f8d3342e82c2894f63e` (repositorio de NeuralBench)
