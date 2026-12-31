# braindecode/lfads-replicated-bci2a

## Resumen

LFADS (Latent Factor Analysis via Dynamical Systems) aplicado a la decodificacion de senales EEG es un checkpoint supervisado de replicacion publicado por el proyecto Braindecode dentro del marco de evaluacion NeuralBench. El modelo se ha entrenado desde cero sobre el conjunto BCI Competition IV-2a, una tarea de imagenes motoras con cuatro clases, y se distribuye como parte de un esfuerzo de reproducibilidad de arquitecturas de investigacion en interfaces cerebro-computador.

A diferencia de los modelos de lenguaje, no se trata de un transformer generativo: es una red recurrente de inferencia variacional disenada para estimar dinamicas poblacionales de baja dimension a partir de series temporales neuronales. Con 279.460 parametros totales, su huella es minima (1,13 MB el checkpoint), lo que lo hace adecuado para experimentos de bajo coste en EEG.

Su relevancia ahora es metodologica: sirve como linea base reproducible dentro de NeuralBench, con protocolo estandarizado de preprocesado y particion cruzada por sujeto. Los resultados obtenidos son modestos (exactitud de 0,4714 en el seed publicado, frente a 0,25 esperado por azar en cuatro clases), lo que documenta la dificultad del cambio de dominio entre sujetos en imagenes motoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFADS (red recurrente con autoencoder variacional de dinamicas latentes) |
| Parametros totales | 279.460 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de entrada de 3,0 s a 120 Hz (360 muestras) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en coma flotante) |
| Idiomas soportados | no disponible (modelo de senales EEG, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,13 MB) y `config.yaml` |

## Arquitectura y entrenamiento

LFADS modela la actividad neuronal como un sistema dinamico latente: un codificador recurrente procesa la serie temporal de canales EEG y estima los parametros de una distribucion postrera sobre el estado inicial y las entradas de control; un generador recurrente decodifica esa trayectoria latente para reconstruir la actividad observada. El entrenamiento se realiza de forma supervisada sobre la tarea de imagenes motoras, combinando la reconstruccion con la clasificacion de clases.

El checkpoint se ha entrenado desde cero, sin pesos preentrenados, durante un maximo de 40 epocas con parada temprana (paciencia 10) sobre la metrica `val/bal_acc`. Los datos son BCI Competition IV-2a, con preprocesado a `sfreq=120,0 Hz`, ventana iniciada en 2,5 s de duracion 3,0 s, y particion cruzada por sujeto (`SklearnSplit` por `subject`, 20 % validacion y 20 % test). El seed publicado es el 33, mejor checkpoint de una ejecucion con tres semillas (33, 34, 35). Entorno de referencia: commits `a70d83f546228b706e474f8d3342e82c2894f63e` de NeuralBench/neuraltrain y `7b062b84f0b71730967f36e7dde620da3a297d75` de braindecode.

## Capacidades

- Clasificacion de senales EEG de imagenes motoras en cuatro clases dentro de BCI Competition IV-2a.
- Extraccion de dinamicas latentes de baja dimension a partir de series temporales multicanal.
- Reconstruccion de la actividad observada mediante el decodificador generativo del autoencoder.
- Evaluacion estandarizada con NeuralBench en regimen de cambio de sujeto (cross-subject).
- Inferencia ligera en CPU o GPU de gama baja dado el reducido numero de parametros.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.

## Casos de uso

- Linea base reproducible en investigacion BCI: el checkpoint permite comparar nuevas arquitecturas de decodificacion de imagenes motoras bajo el mismo protocolo de NeuralBench y la misma particion por sujeto.
- Prototipado rapido de pipelines de imagenes motoras: con 279.460 parametros y un checkpoint de 1,13 MB, se puede entrenar y evaluar en minutos en una estacion de trabajo para validar el preprocesado EEG antes de escalar a modelos mayores.
- Docencia y formacion en neurotecnologia: sirve para ilustrar el flujo completo de un autoencoder variacional aplicado a senales neuronales, incluyendo la diferencia entre particiones intra-sujeto y cruzadas por sujeto.
- Auditoria de reproducibilidad: al publicarse el seed, los commits exactos y el archivo `config.yaml`, permite reproducir los numeros reportados y verificar la varianza entre semillas (desviacion tipica de 0,0125 en exactitud).
- Investigacion sobre generalizacion entre sujetos: sus resultados cercanos al azar (0,4714 de exactitud frente a 0,25 aleatorio) documentan el problema del cambio de dominio y sirven de punto de partida para estudiar tecnicas de adaptacion de dominio.
- Integracion en entornos de bajo recurso: su tamano permite desplegarlo en dispositivos embebidos o en simulaciones de bucle cerrado donde el consumo de memoria y la latencia son criticos, siempre que la tarea coincida con BCI Competition IV-2a.

## Benchmarks y rendimiento

Resultados reportados por el autor en NeuralBench para BCI Competition IV-2a (cuatro clases, particion cruzada por sujeto):

| Metrica | Seed 33 (publicado) | Media de 3 seeds ± desviacion |
|---|---:|---:|
| `test/acc` | 0,4714 | 0,4621 ± 0,0125 |
| `test/bal_acc` | 0,4714 | 0,4621 ± 0,0125 |
| `test/f1_score_macro` | 0,4644 | 0,4552 ± 0,0114 |
| `test/f1_score_micro` | 0,4714 | 0,4621 ± 0,0125 |
| `test/auroc` | 0,7183 | 0,7191 ± 0,0017 |
| `test/auprc` | 0,4563 | 0,4571 ± 0,0026 |
| `test/loss` | 1,2847 | 1,2969 ± 0,0133 |
| `val/bal_acc` | 0,4748 | 0,4407 ± 0,0383 |

El paper de referencia (Nature Methods, 2022) reporta benchmarks en otros conjuntos: sistema de Lorenz sintetico (29 canales, 50 bins, 1560 ensayos), RNN caotica sintetica (50 canales, 100 bins) y Monkey J Maze (202 neuronas ordenadas, bins de 5 ms a 200 Hz). Las cifras concretas de esos experimentos no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el checkpoint ocupa 1,13 MB y el modelo tiene 279.460 parametros, por lo que el cuello de botella es la memoria de los datos de entrada, no los pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, NVIDIA T4, GTX 1660 o cualquier acelerador con soporte PyTorch.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU multinucleo.
- Opciones de despliegue: carga directa con PyTorch Lightning o braindecode; el marco NeuralBench/neuraltrain proporciona el pipeline de evaluacion. No se documenta exportacion a GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 279.460 parametros y ventanas de 360 muestras a 120 Hz se espera una inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de decodificacion EEG (como EEGNet, ShallowFBCSPNet o DeepConvNet) bajo el mismo protocolo NeuralBench. Los unicos datos de referencia son las metricas del paper original de LFADS sobre conjuntos distintos (Lorenz sintetico, RNN caotica y Monkey J Maze), que no son directamente comparables por diferencia de tarea, senal y particion.

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFADS replicado (este) | 279.460 | 3,0 s a 120 Hz | MIT | Hugging Face, checkpoint PyTorch Lightning |
| Alternativas EEG comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados cercanos al azar: 0,4714 de exactitud frente a 0,25 aleatorio en cuatro clases indica una generalizacion entre sujetos muy limitada; no debe usarse como decodificador en produccion.
- El protocolo NeuralBench usa preprocesado estandarizado y particiones cruzadas por sujeto, por lo que sus cifras no son comparables con configuraciones intra-sujeto o dependientes del sujeto del paper original.
- Entrenado desde cero sin pesos preentrenados: los modelos de base sin pesos publicados a menudo rinden cerca del azar en este marco, segun la propia nota del protocolo.
- Limitado a la tarea y al conjunto BCI Competition IV-2a (imagenes motoras, cuatro clases, 120 Hz); no se documenta soporte para otras tareas BCI, otros montajes de electrodos ni otras frecuencias de muestreo.
- No es un modelo linguistico: no procesa texto, no tiene capacidades multilingues ni de generacion, y no admite tool calling ni uso como agente.
- Riesgo de sobreajuste al sujeto y de sensibilidad al preprocesado: cualquier cambio en filtrado, referencia o segmentado puede degradar las metricas reportadas.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas; no obstante, la idoneidad clinica o medica del modelo no esta avalada por ninguna certificacion.
- Varianza entre semillas apreciable en validacion (`val/bal_acc` de 0,4407 ± 0,0383), lo que aconseja reportar siempre medias de multiples ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/lfads-replicated-bci2a
- Pull request de Braindecode con la implementacion de LFADS: https://github.com/braindecode/braindecode/pull/1972
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Paper de LFADS (Nature Methods, 2022): https://doi.org/10.1038/s41592-022-01675-0
- Dataset BCI Competition IV-2a (Tangermann et al.): no disponible como URL en la informacion proporcionada
