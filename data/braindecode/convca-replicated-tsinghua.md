# braindecode/convca-replicated-tsinghua

## Resumen

ConvCA (replicated on Tsinghua 40-class SSVEP) es un checkpoint supervisado de investigacion publicado por el proyecto braindecode dentro del ecosistema NeuralBench. Implementa la arquitectura ConvCA (Convolutional Correlation Analysis), una red convolucional disenada originalmente para clasificacion de senales EEG en interfaces cerebro-computadora (BCI) basadas en SSVEP (steady-state visual evoked potentials). El modelo se ha entrenado desde cero sobre el conjunto Tsinghua 40-class SSVEP (Wang2017Benchmark), un benchmark canonico de 40 clases con senales muestreadas a 250 Hz y ventanas de 4 segundos.

El checkpoint tiene un tamano de 10.916 parametros totales y se distribuye como fichero PyTorch Lightning (`best.ckpt`, 2,77 MB). Su relevancia no es de aplicacion directa en produccion, sino de reproducibilidad cientifica: sirve como referencia para comparar implementaciones de ConvCA dentro del protocolo estandarizado de NeuralBench, con splits cross-subject (validacion y test del 20 % cada uno) y preprocesado comun.

Los resultados obtenidos estan cerca del azar para un problema de 40 clases (accuracy de test 0,0435 frente a 0,025 esperado por azar), lo que el propio autor advierte como consecuencia esperable de evaluar en regimen cross-subject un modelo entrenado desde cero sin pesos preentrenados. La ficha se centra en documentar sus especificaciones tecnicas, protocolo de entrenamiento y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvCA (red convolucional con analisis de correlacion para SSVEP) |
| Parametros totales | 10.916 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de senal de 4,0 s a 250 Hz desde `start=0.5 s`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada de senal EEG, no texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`, 2,77 MB) |

## Arquitectura y entrenamiento

ConvCA es una red convolucional especializada en clasificacion SSVEP que combina capas convolucionales para extraccion de caracteristicas temporales y un modulo de correlacion canonica que mide la similitud entre las representaciones aprendidas de la senal y plantillas de referencia por clase. El checkpoint corresponde a la implementacion de la PR `braindecode/braindecode#2015`, entrenada dentro del framework NeuralBench con la configuracion del proyecto `exca` (commits `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`).

El entrenamiento se realizo desde cero (inicializacion aleatoria, sin pesos preentrenados), con hasta 80 epocas y early stopping con paciencia 15 sobre `val/bal_acc`. El split es cross-subject mediante `SklearnSplit` por `subject`, con `val=0.2` y `test=0.2`. La senal se procesa con `sfreq=250.0 Hz`, `start=0.5 s` y `duration=4.0 s` (ventana de 1000 muestras por canal). Se sube el mejor checkpoint de la semilla 33 dentro de una ejecucion de 3 semillas (33, 34 y 35).

## Capacidades

- Clasificacion de senales EEG en tareas SSVEP de 40 clases (codigos de estimulacion visual a distintas frecuencias).
- Extraccion de caracteristicas temporales mediante convoluciones y puntuacion por correlacion con plantillas.
- Evaluacion bajo protocolo estandarizado NeuralBench con metricas de accuracy, balanced accuracy, F1 macro y micro, AUROC, AUPRC y loss.
- Inferencia sobre ventanas de 4 segundos a 250 Hz.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: ninguna documentada fuera de la tarea SSVEP.

## Casos de uso

- Reproduccion cientifica de SSVEP: el checkpoint permite replicar exactamente los resultados publicados en `braindecode/braindecode#2015` bajo el protocolo NeuralBench, sirviendo como linea base para nuevos desarrollos.
- Comparacion de arquitecturas BCI: al estar evaluado con un split y un preprocesado comunes, puede usarse como referencia de ConvCA frente a otros modelos del catalogo NeuralBench (por ejemplo, redes convolucionales clasicas o transformers sobre EEG).
- Validacion de pipelines de preprocesado: dado que el protocolo especifica `sfreq=250.0 Hz`, `start=0.5 s` y `duration=4.0 s`, es util para comprobar que un pipeline nuevo produce entradas compatibles con el modelo antes de reentrenar.
- Estudio de transferencia cross-subject: los resultados (accuracy 0,0435) son un punto de partida empirico para analizar por que la generalizacion entre sujetos falla en SSVEP de 40 clases y que estrategias de adaptacion (fine-tuning por sujeto, normalizacion por sujeto) mejorar el rendimiento.
- Docencia en neurotecnologia: el modelo es pequeno (10.916 parametros) y ligero, lo que permite inspeccionar la arquitectura completa y ejecutar experimentos en CPU sin infraestructura de GPU.
- Auditoria de metodologia de benchmarks: util para equipos que revisan criticamente comparaciones entre resultados cross-subject y subject-dependent, ya que el propio autor documenta la brecha entre ambos regimenes.

## Benchmarks y rendimiento

| Metrica | Semilla subida (33) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,0435 | 0,0417 ± 0,0018 |
| `test/bal_acc` | 0,0435 | 0,0417 ± 0,0018 |
| `test/f1_score_macro` | 0,0128 | 0,0146 ± 0,0026 |
| `test/f1_score_micro` | 0,0435 | 0,0417 ± 0,0018 |
| `test/auroc` | 0,6579 | 0,6481 ± 0,0108 |
| `test/auprc` | 0,0519 | 0,0489 ± 0,0035 |
| `test/loss` | 3,5867 | 3,5854 ± 0,0072 |
| `val/bal_acc` | 0,0512 | 0,0480 ± 0,0036 |

La model card no reporta resultados numericos del paper de referencia (IEEE TNSRE 28(12), 2681-2690, 2020) en la informacion disponible; solo indica que los benchmarks del paper corresponden a Tsinghua Benchmark en evaluacion subject-dependent con plantillas EEG empiricas, no directamente comparables con el regimen cross-subject de NeuralBench.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB adicionales al propio checkpoint (2,77 MB); el modelo cabe sobradamente en cualquier GPU o en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (GTX, RTX) o incluso CPU es suficiente.
- Cabe en consumer GPU: si, con margen amplio.
- Opciones de despliegue: PyTorch Lightning (`best.ckpt`) o `braindecode`; no hay exportaciones documentadas a GGUF, ONNX ni otros formatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Resultados publicados | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ConvCA (este checkpoint) | 10.916 | Clasificacion SSVEP 40 clases, cross-subject | test/bal_acc 0,0435 (1 semilla), 0,0417 ± 0,0018 (3 semillas) | MIT | Hugging Face |
| ConvCA original (paper IEEE TNSRE 2020) | no disponible | Clasificacion SSVEP, subject-dependent | Resultados del paper no incluidos en la informacion | no disponible | Paper |
| Otros modelos del catalogo NeuralBench | no disponible en esta busqueda | EEG / BCI | no disponible | no disponible | Hugging Face (`braindecode`) |

## Limitaciones y advertencias

- Rendimiento cercano al azar: con 40 clases, el azar es 0,025 y el modelo obtiene 0,0435 de balanced accuracy en test, es decir, una capacidad predictiva muy limitada en regimen cross-subject.
- Diferencia con el regimen del paper: el propio autor advierte que NeuralBench evalua con preprocesado estandarizado y splits cross-subject que no son directamente comparables con las evaluaciones subject-dependent del paper original.
- Entrenado desde cero: sin pesos preentrenados, por lo que no debe tratarse como modelo base listo para produccion.
- Sensibilidad al protocolo de entrada: requiere senales a 250 Hz y ventanas de 4 s con inicio a 0,5 s; cualquier desviacion invalida las predicciones.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de texto); el riesgo relevante es de sobreconfianza en clasificaciones con accuracy baja.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, pero conviene conservar el aviso de copyright.
- Datos no disponibles: no se documentan sesgos por sujeto, cobertura de idiomas ni requisitos de normalizacion adicionales mas alla del protocolo NeuralBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/convca-replicated-tsinghua
- Issue/PR de ConvCA en braindecode: `braindecode/braindecode#2015`
- Paper: Convolutional Correlation Analysis for Enhancing the Performance of SSVEP-Based Brain-Computer Interface, IEEE Trans. Neural Syst. Rehabil. Eng. 28(12), 2681-2690 (2020): https://doi.org/10.1109/TNSRE.2020.3038718
