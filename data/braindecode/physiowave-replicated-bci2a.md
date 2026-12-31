# braindecode/physiowave-replicated-bci2a

## Resumen

PhysioWave (replicated on BCI Competition IV-2a) es un checkpoint de replicacion supervisada del modelo PhysioWave, una arquitectura wavelet-transformer de multiples escalas para representacion de senales fisiologicas presentada en NeurIPS 38 (2025). El checkpoint ha sido entrenado por el equipo de Braindecode con el framework NeuralBench sobre el conjunto BCI Competition IV-2a (Tangermann2012Review), una tarea de imaginería motora con senales EEG.

El modelo se ha entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados del modelo original) con una division cross-subject (val=0,2, test=0,2), ventanas de 3,0 s a 200 Hz, hasta 60 epocas con early stopping de paciencia 15 sobre `val/bal_acc`. El checkpoint subido corresponde a la semilla 33, la mejor de una ejecucion de tres semillas (33, 34, 35).

Es relevante como referencia reproducible y como punto de partida para evaluar el rendimiento de un modelo fundacional fisiologico reentrenado bajo un protocolo estandarizado. Sus metricas son bajas (exactitud de 0,3585 en test frente a 0,25 de azar en una tarea de 4 clases), lo que el propio autor atribuye a entrenar desde cero sin pesos preentrenados bajo evaluacion cross-subject. El modelo tiene 1.292.850 parametros y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wavelet-transformer multi-escala (PhysioWave) |
| Parametros totales | 1.292.850 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en punto flotante) |
| Idiomas soportados | no disponible (modelo de senales fisiologicas, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 5,22 MB) mas `config.yaml` |

## Arquitectura y entrenamiento

PhysioWave es un modelo wavelet-transformer de multiples escalas disenado para representar senales fisiologicas, como EEG y sEMG, segun el articulo publicado en NeurIPS 38 (2025). Este checkpoint concreto se ha entrenado desde cero, sin cargar los pesos preentrenados del modelo original, sobre BCI Competition IV-2a en la tarea de imaginería motora (`motor_imagery`).

El protocolo de entrenamiento utiliza una division cross-subject de tipo `SklearnSplit` por `subject` con val=0,2 y test=0,2, ventanas con `sfreq=200.0 Hz`, inicio en 2,5 s y duracion de 3,0 s. La optimizacion se realizo hasta 60 epocas con early stopping de paciencia 15 sobre `val/bal_acc`. El repositorio subido corresponde a la semilla 33, elegida como mejor checkpoint de la ejecucion de tres semillas (33, 34, 35) en `wave2a/physiowave_bci2a`. No se reportan detalles sobre RLHF, DPO ni tecnicas especulativas.

## Capacidades

- Clasificacion de senales EEG de imaginería motora en 4 clases a partir de ventanas de 3,0 s a 200 Hz.
- Modelado de representacion de senales fisiologicas con bloques wavelet-transformer multi-escala.
- Evaluacion reproducible bajo el framework NeuralBench con preprocesado estandarizado y separacion por sujeto.
- Inferencia sobre checkpoints PyTorch Lightning con la configuracion `exca` incluida.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: es un modelo especifico de clasificacion de senales.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion reproducible en BCI: usar el checkpoint como baseline publico para comparar metodos de clasificacion de imaginería motora bajo el protocolo cross-subject de NeuralBench, gracias a la configuracion y las semillas documentadas.
- Validacion de pipelines NeuralBench: integrar `best.ckpt` y `config.yaml` como referencia de comportamiento esperado al verificar nuevas versiones del framework o del sistema de split.
- Estudio de modelos entrenados desde cero: analizar el efecto de entrenar un modelo wavelet-transformer de ~1,3 M de parametros sin preentrenamiento sobre datasets EEG pequenos.
- Prototipado de clasificacion EEG offline: ejecutar el checkpoint sobre grabaciones BCI2a preprocesadas (200 Hz, ventanas de 3,0 s desde 2,5 s) para obtener probabilidades de clase en un entorno controlado.
- Benchmark de transferencia cross-subject: documentar como se degrada el rendimiento al cambiar de sujeto, usando las metricas de la card como referencia (acc 0,3498 ± 0,0108 en media de 3 semillas).
- Docencia en senales fisiologicas: emplear el repositorio y su configuracion completa como ejemplo practico de entrenamiento, evaluacion y registro de checkpoints con Braindecode y NeuralBench.

## Benchmarks y rendimiento

Metricas obtenidas en NeuralBench sobre BCI Competition IV-2a (imaginería motora, cross-subject). El reparto de 4 clases implica una referencia de azar de 0,25.

| Metrica | Seed 33 (checkpoint subido) | Media ± std (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,3585 | 0,3498 ± 0,0108 |
| `test/bal_acc` | 0,3585 | 0,3498 ± 0,0108 |
| `test/f1_score_macro` | 0,3536 | 0,3463 ± 0,0067 |
| `test/f1_score_micro` | 0,3585 | 0,3498 ± 0,0108 |
| `test/auroc` | 0,6247 | 0,6306 ± 0,0082 |
| `test/auprc` | 0,3487 | 0,3529 ± 0,0075 |
| `test/loss` | 1,4363 | 1,4004 ± 0,0358 |
| `val/bal_acc` | 0,3516 | 0,3576 ± 0,0105 |

La card menciona benchmarks del articulo en NinaPro DB5 (sEMG, 40 gestos), EPN-612 (sEMG, 6 gestos) y UCI EMG-Gesture (8 canales, 200 Hz), pero no incluye sus cifras numericas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un modelo de 1,292.850 parametros (checkpoint de 5,22 MB); cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: innecesarias para inferencia; cualquier GPU consumer (por ejemplo, GTX 1060, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier modelo disponible en el mercado.
- Opciones de despliegue: inferencia en PyTorch Lightning/Braindecode con `best.ckpt` y `config.yaml`; no se reportan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysioWave replicated BCI2a (este) | 1.292.850 | Clasificacion EEG (imaginería motora, 4 clases) | no disponible | MIT | HF `braindecode/physiowave-replicated-bci2a` |
| PhysioWave original (ForeverBlue) | no disponible en esta informacion | Representacion de senales fisiologicas (EEG, sEMG) | no disponible | MIT | Coleccion HF `ForeverBlue/physiowave-t` |
| Otros replicados NeuralBench | no disponible | Clasificacion EEG | no disponible | no disponible | no disponible |

No se dispone de metricas numericas comparables de otros modelos en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Rendimiento cercano al azar: exactitud de 0,3585 y balanced accuracy de 0,3498 en test frente a 0,25 de referencia de azar para 4 clases; el autor atribuye este comportamiento a entrenar desde cero sin pesos preentrenados.
- Evaluacion cross-subject: los resultados no son directamente comparables con configuraciones within-subject ni subject-dependent de los articulos originales.
- Las metricas del checkpoint subido (seed 33) estan ligeramente por encima de la media, pero dentro de una variabilidad notable (std ~0,01 en exactitud).
- No es un modelo de texto ni multimodal: no admite prompts, no genera lenguaje ni soporta tool calling ni agentes.
- No se reportan sesgos demograficos ni riesgos de alucinacion especificos, pero al ser un modelo de senales fisiologicas no debe usarse en contextos clinicos sin validacion adicional.
- Licencia MIT con atribucion recomendada; el autor del checkpoint y el modelo original deben citarse junto con el articulo NeurIPS 38 (2025).
- El uso en produccion debe considerar la necesidad de preprocesado conforme a la configuracion `exca` incluida y de ventanas de 200 Hz, 3,0 s a partir de 2,5 s.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/physiowave-replicated-bci2a
- Pull request Braindecode: `braindecode/braindecode#1996` (referenciado en la card)
- Coleccion PhysioWave: https://huggingface.co/collections/ForeverBlue/physiowave-t
- DOI NeurIPS 38 (2025): https://doi.org/10.52202/085713-5639
