# braindecode/sleepeegnet-replicated-sleepedf

## Resumen

SleepEEGNet (Replicated on Sleep-EDF, Kemp2000Analysis) es un checkpoint de replicación supervisada del modelo SleepEEGNet, publicado por el proyecto Braindecode dentro del banco de pruebas NeuralBench. Resuelve una tarea de clasificación de fases de sueño (`sleep_stage`) a partir de señales EEG de 30 segundos muestreadas a 100 Hz, y su interés radica en servir como referencia reproducible de un protocolo estandarizado (división cross-subject, preprocesado fijo) más que como modelo listo para producción.

El modelo se entrenó desde cero (inicialización aleatoria, sin pesos preentrenados) con 2.158.095 parámetros, hasta 15 épocas con early stopping sobre `val/bal_acc`. Los resultados obtenidos son muy bajos: exactitud de test de 0,3644, balanced accuracy de 0,2000 y AUROC de 0,5003 en la semilla publicada (34), lo que equivale prácticamente a azar en un problema de cinco clases.

Su relevancia actual es metodológica: documenta de forma transparente cómo un modelo de la literatura clásica (SleepEEGNet, PLOS ONE 2019) rinde cerca del azar cuando se evalúa bajo un protocolo cross-subject estandarizado y sin oversampling SMOTE, a diferencia de los resultados publicados en el artículo original. Es un caso útil para estudiar la brecha entre protocolos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para EEG (SleepEEGNet, enfoque secuencia a secuencia); detalles de capas no disponibles en la informacion proporcionada |
| Parametros totales | 2.158.095 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 30,0 s a 100,0 Hz (3000 muestras) |
| Tipos de cuantizacion | no disponible; checkpoint en precision de entrenamiento (PyTorch Lightning) |
| Idiomas soportados | no disponible (modelo de senal EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 8,65 MB) y `config.yaml` |

## Arquitectura y entrenamiento

SleepEEGNet es una arquitectura de deep learning para clasificación automática de fases de sueño propuesta en PLOS ONE (2019), con un enfoque secuencia a secuencia sobre épocas de 30 segundos de una única derivación EEG. En esta réplica, la entrada se estandariza a `sfreq=100.0 Hz`, `start=0.0 s`, `duration=30.0 s`. El modelo se entrenó desde cero (sin pesos preentrenados) dentro de NeuralBench con el paquete `exca`/`neuraltrain`.

El entrenamiento usa una división cross-subject mediante `SklearnSplit` agrupando por `subject` (validación 0,2; test 0,2) con filtro de subconjunto `timeline_index < 20`, hasta 15 épocas y early stopping con paciencia 5 sobre `val/bal_acc`. Se publica la mejor checkpoint de la semilla 34 de una ejecución de tres semillas (33, 34, 35) en el experimento `wave2-hpu-fastback/sleepeegnet_sleepedf_fast`. No se aplicó SMOTE ni estrategias de balanceo de clases, factor que la propia model card señala como causa probable del rendimiento cercano al azar. Los commits de referencia son `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificación de fases de sueño (`sleep_stage`) sobre ventanas de EEG de 30 s a 100 Hz.
- Procesamiento de señal EEG de una derivación con preprocesado fijo (100 Hz, ventana de 30 s, inicio en 0 s).
- Inferencia en modo checkpoint mediante PyTorch Lightning y la configuración `exca`/NeuralBench.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües: es un clasificador de señal.
- No soporta tool calling, function calling ni uso como agente.
- No se documenta modo thinking ni etiquetas think.
- Reproducibilidad: la model card informa de métricas por semilla y media de tres semillas, lo que permite auditar la variabilidad del entrenamiento.

## Casos de uso

- Auditoría de protocolos de evaluación en neurociencia: el checkpoint sirve como referencia de línea base cross-subject para medir cuánto mejora un modelo nuevo frente a un resultado cercano al azar (balanced accuracy 0,2000).
- Reproducción de experimentos de NeuralBench: permite reejecutar la configuración `config.yaml` con los commits fijados y contrastar los valores de `test/acc`, `test/auroc` y `test/f1_score_macro`.
- Estudio de la brecha entre evaluación within-subject y cross-subject: comparar estos resultados con los del artículo original (Sleep-EDF-13 y Sleep-EDF-18) para cuantificar el efecto del protocolo.
- Docencia y formación en aprendizaje profundo aplicado a señales biomédicas: ejemplo pequeño (2,16 M de parámetros, 8,65 MB) y con licencia MIT para ilustrar sobreajuste, desbalanceo de clases y validación por sujeto.
- Diseño de estrategias de mitigación del desbalanceo: punto de partida para probar oversampling (SMOTE), pérdidas ponderadas o aumento de datos y medir su impacto sobre `test/bal_acc`.
- Integración en pipelines de investigación con Braindecode: el checkpoint se carga con las utilidades de Braindecode/NeuralBench para pruebas de regresión de código y datos.
- Referencia para selección de modelos en despliegue clínico experimental: advierte de que un modelo de la literatura sin replicación cuidadosa no debe considerarse candidato a producción.

## Benchmarks y rendimiento

Resultados publicados en la model card (semilla 34 y media de tres semillas, 33/34/35):

| Metrica | Semilla 34 (publicada) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,3644 | 0,2604 ± 0,1800 |
| `test/bal_acc` | 0,2000 | 0,2000 ± 0,0000 |
| `test/f1_score_macro` | 0,1068 | 0,0779 ± 0,0501 |
| `test/f1_score_micro` | 0,3644 | 0,2604 ± 0,1800 |
| `test/auroc` | 0,5003 | 0,4916 ± 0,0131 |
| `test/auprc` | 0,2001 | 0,1972 ± 0,0050 |
| `test/loss` | 1,6672 | 1,6678 ± 0,0007 |
| `val/bal_acc` | 0,2000 | 0,2000 ± 0,0000 |

La model card indica que el artículo original (PLOS ONE 2019) reporta resultados en Sleep-EDF-13 (Fpz-Cz y Pz-Oz) y Sleep-EDF-18, pero los valores numéricos de esas tablas no están incluidos en la información disponible; por tanto, no se presenta comparación numérica con el paper. Tampoco hay datos de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB; el checkpoint ocupa 8,65 MB y el modelo tiene 2.158.095 parámetros, por lo que la memoria la dominan las activaciones de la ventana de 30 s (3000 muestras a 100 Hz).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3050, RTX 4090, A100 o H100; también es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, y con margen amplio.
- Opciones de despliegue: PyTorch Lightning con la configuración `exca`/NeuralBench; exportación a TorchScript o ONNX como alternativa no documentada en la model card. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepEEGNet replicado (este checkpoint) | 2.158.095 | Ventana de 30 s a 100 Hz | test/bal_acc 0,2000; test/auroc 0,5003 (semilla 34) | MIT | Hugging Face (0 descargas, 0 likes) |
| SleepEEGNet original (PLOS ONE 2019) | no disponible | épocas de 30 s, una derivación (Fpz-Cz o Pz-Oz) | Valores en tablas del paper; cifras no disponibles en la información proporcionada | no disponible | Paper; pesos no disponibles |
| Foundation models de EEG sin pesos liberados (citados en la model card) | no disponible | no aplica | A menudo cerca del azar en NeuralBench | no disponible | no disponible |
| Alternativas de clasificación de sueño en Braindecode | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar: balanced accuracy de 0,2000 constante en las tres semillas y AUROC de 0,5003 en la semilla publicada; el modelo no es utilizable para clasificación real de fases de sueño.
- Gran varianza entre semillas: `test/acc` medio 0,2604 con desviación 0,1800 en tres semillas, lo que indica inestabilidad alta del entrenamiento.
- Se entrenó sin SMOTE ni otras técnicas de balanceo, a diferencia del protocolo del artículo original, lo que impide comparar directamente con los resultados publicados.
- División cross-subject y filtro `timeline_index < 20`: los resultados no son comparables con configuraciones within-subject ni subject-dependent.
- Sesgos conocidos: no documentados en la información disponible; el desbalanceo de clases del dataset Sleep-EDF afecta claramente al comportamiento observado.
- Riesgo de alucinación: no aplica a un clasificador de señal, pero existe riesgo de sobreinterpretar sus salidas como predicciones clínicamente válidas.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no obstante, los pesos derivan de un dataset con condiciones propias que deben respetarse.
- Repositorio con 0 descargas y 0 likes: el artefacto no ha sido validado por la comunidad y conviene tratarlo como material experimental.
- Para producción: no usar. Es un checkpoint de replicación para investigación y auditoría de protocolos.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/sleepeegnet-replicated-sleepedf
- Paper de SleepEEGNet (PLOS ONE 2019): https://doi.org/10.1371/journal.pone.0216456
- Pull request de Braindecode #2133 (SleepEEGNet): https://github.com/braindecode/braindecode/pull/2133
- Repositorio Braindecode: https://github.com/braindecode/braindecode
- Commit de Braindecode referenciado: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de neuralbench/neuraltrain referenciado: `a70d83f546228b706e474f8d3342e82c2894f63e`
