# braindecode/hslt-replicated-eegmmidb

## Resumen

HSLT (Replicated on PhysioNet-MI / EEGMMIDB) es un checkpoint de replicacion supervisada del modelo HSLT (Hierarchical Spatial Information Learning Model), una arquitectura basada en transformers disenada para el analisis de senales EEG. Lo publica la organizacion braindecode dentro del ecosistema NeuralBench y se ha entrenado especificamente sobre el conjunto PhysioNet-MI / EEGMMIDB (Schalk2004Bci2000) para la tarea de imaginería motora (motor_imagery).

El modelo parte de inicializacion aleatoria (entrenado desde cero, sin pesos preentrenados) y cuenta con 398.924 parametros totales, lo que lo situa en la categoria de modelos ligeros para clasificacion de senales EEG. La ventana de analisis utilizada es de 3,0 s con frecuencia de muestreo de 120 Hz y un desplazamiento inicial de 0,5 s.

Su relevancia es metodologica: sirve como referencia reproducible y estandarizada bajo el protocolo de NeuralBench (division cross-subject), util para comparar arquitecturas de EEG en condiciones controladas, aunque sus metricas de rendimiento se sitúan cerca del azar, algo que la propia documentacion del autor advierte como esperable en modelos entrenados desde cero sin pesos preentrenados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con aprendizaje jerarquico de informacion espacial (HSLT), segun el paper de referencia |
| Parametros totales | 398.924 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de entrada: 3,0 s a 120 Hz, con inicio en 0,5 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de senales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (best.ckpt, 1,78 MB); configuracion en config.yaml |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HSLT descrita en el paper "Transformers for EEG-Based Emotion Recognition: A Hierarchical Spatial Information Learning Model" (IEEE Sensors Journal, 2022). Se trata de un transformer que organiza la informacion espacial de los canales EEG de forma jerarquica por regiones cerebrales. En esta replica se entrena para imaginería motora sobre PhysioNet-MI / EEGMMIDB (Schalk2004Bci2000).

El entrenamiento se realiza desde cero con inicializacion aleatoria, sin cargar pesos preentrenados. El protocolo NeuralBench emplea una division cross-subject mediante SklearnSplit por sujeto (val=0,2, test=0,2), con un filtro de subconjunto subject <= 'Schalk2004Bci2000/S020'. La optimizacion permite hasta 50 epocas con early stopping de paciencia 10 sobre la metrica val/bal_acc. La semilla publicada es la 34 (mejor checkpoint de una ejecucion de tres semillas: 33, 34 y 35). El commit de braindecode asociado es 7b062b84f0b71730967f36e7dde620da3a297d75 y el de neuralbench/neuraltrain es a70d83f546228b706e474f8d3342e82c2894f63e.

## Capacidades

- Clasificacion de senales EEG para imaginería motora (motor_imagery) sobre el conjunto EEGMMIDB.
- Extraccion de patrones espaciales jerarquicos de canales EEG mediante atencion transformer.
- Inferencia sobre ventanas de 3,0 s a 120 Hz con desplazamiento inicial de 0,5 s.
- Evaluacion reproducible bajo metricas estandar de NeuralBench (accuracy, balanced accuracy, F1 macro/micro, AUROC, AUPRC, loss).
- Soporte de integracion con el ecosistema braindecode y NeuralBench (formato de checkpoint PyTorch Lightning).
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision ni tool calling: es un modelo discriminativo especifico de EEG.

## Casos de uso

- Investigacion en interfaces cerebro-computadora (BCI): el modelo sirve como linea base reproducible para clasificacion de imaginería motora en tareas de rehabilitacion o control de dispositivos asistivos.
- Comparacion de arquitecturas en benchmarks EEG: gracias al protocolo NeuralBench estandarizado (split cross-subject), permite evaluar HSLT frente a otros modelos bajo condiciones identicas.
- Validacion de pipelines de preprocesamiento: util para comprobar el efecto de parametros como la frecuencia de muestreo (120 Hz), la duracion de la ventana (3,0 s) o el filtrado de sujetos.
- Docencia y formacion en neurotecnologia: modelo ligero (398.924 parametros) que permite ejecutar experimentos completos en CPU y entender el flujo de entrenamiento de un transformer aplicado a EEG.
- Reproduccion de resultados academicos: el checkpoint corresponde a una semilla concreta (34) y documenta el commit exacto de codigo, lo que facilita la replicacion de resultados en papers.
- Desarrollo de prototipos BCI de bajo coste computacional: el reducido tamano del modelo permite desplegarlo en entornos con recursos limitados para pruebas iniciales de clasificacion.

## Benchmarks y rendimiento

Resultados proporcionados por el autor bajo el protocolo NeuralBench (test set):

| Metrica | Semilla 34 (publicada) | Media +/- desviacion (3 semillas) |
|---|---:|---:|
| test/acc | 0,3500 | 0,3417 +/- 0,0100 |
| test/bal_acc | 0,3504 | 0,3420 +/- 0,0096 |
| test/f1_score_macro | 0,3015 | 0,2808 +/- 0,0402 |
| test/f1_score_micro | 0,3500 | 0,3417 +/- 0,0100 |
| test/auroc | 0,6508 | 0,6423 +/- 0,0119 |
| test/auprc | 0,3736 | 0,3644 +/- 0,0108 |
| test/loss | 1,3420 | 1,3663 +/- 0,0211 |
| val/bal_acc | 0,3443 | 0,3324 +/- 0,0108 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint pesa 1,78 MB y el modelo tiene 398.924 parametros, por lo que cabe holgadamente en practicamente cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En caso de usar GPU, cualquier modelo consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: PyTorch Lightning (formato nativo del checkpoint), braindecode y NeuralBench; no se documentan exportaciones a otros formatos (ONNX, GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. El autor menciona que el paper original evalua HSLT en los conjuntos DEAP (32 sujetos, 32 canales, 128 Hz, ventanas de 6,0 s con DE de 5 bandas) y MAHNOB-HCI, pero los valores numericos no aparecen en la documentacion disponible y no son directamente comparables con el protocolo NeuralBench (division cross-subject).

## Limitaciones y advertencias

- Rendimiento cerca del azar: el propio autor advierte que los modelos entrenados desde cero sin pesos preentrenados publicados suelen obtener resultados proximos al azar (accuracy ~0,35, AUROC ~0,65).
- No comparabilidad: los resultados de NeuralBench (preprocesamiento estandarizado y split cross-subject) no son directamente comparables con configuraciones within-subject o subject-dependent del paper original.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica a un modelo discriminativo de EEG; si aplica el riesgo de clasificacion erronea en senales fuera de la distribucion de entrenamiento.
- Limitaciones de contexto: la entrada esta restringida a ventanas de 3,0 s a 120 Hz; no hay soporte documentado para otras duraciones o frecuencias.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el modelo se entrena solo con sujetos hasta Schalk2004Bci2000/S020, lo que limita su generalizacion; no se documentan pruebas fuera de esta distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/hslt-replicated-eegmmidb
- Paper de referencia HSLT: https://doi.org/10.1109/JSEN.2022.3144317
- Issue / PR en braindecode: braindecode/braindecode#2003 (HSLT)
- Repositorio braindecode (commit 7b062b84f0b71730967f36e7dde620da3a297d75): https://github.com/braindecode/braindecode
- Documentacion NeuralBench / neuraltrain (commit a70d83f546228b706e474f8d3342e82c2894f63e): repositorio no enlazado explicitamente en la informacion disponible.
