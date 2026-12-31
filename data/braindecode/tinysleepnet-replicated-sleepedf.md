# braindecode/tinysleepnet-replicated-sleepedf

## Resumen

TinySleepNet (Replicated on Sleep-EDF (Kemp2000Analysis)) es un checkpoint de replicación supervisada del modelo TinySleepNet, publicado por el proyecto braindecode dentro del marco de evaluación NeuralBench. Se trata de una red neuronal convolucional de 1.719.429 parámetros entrenada desde cero para la tarea de clasificación de fases del sueño (`sleep_stage`) sobre el conjunto Sleep-EDF en su variante Kemp2000Analysis, con ventanas de 30 s de electroencefalograma de canal único muestreadas a 120 Hz.

El modelo no es un modelo de lenguaje: es un clasificador de señales biomédicas de tipo EEG, diseñado para asignar a cada época de 30 s una de las fases del sueño. Su interés radica en que sirve como referencia reproducible y pública (licencia MIT, checkpoint de 6,89 MB) para comparar metodologías de entrenamiento y particiones cruzadas entre sujetos dentro de NeuralBench, no como un sistema listo para uso clínico.

La relevancia actual es metodológica: el autor documenta explícitamente que NeuralBench evalúa con preprocesado estandarizado y particiones cross-subject, por lo que los resultados no son directamente comparables con los protocolos within-subject del artículo original. El checkpoint subido corresponde a la semilla 33 de una ejecución de 3 semillas (33, 34, 35).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) de 1 canal, TinySleepNet (implementación `braindecode/braindecode#1992`) |
| Parametros totales | 1.719.429 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de ventanas de 30,0 s a 120 Hz (`sfreq=120.0 Hz`, `start=0.0 s`, `duration=30.0 s`) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | No aplica (modelo sobre señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch Lightning (`best.ckpt`, 6,89 MB) y `config.yaml` |

## Arquitectura y entrenamiento

TinySleepNet es una red convolucional ligera propuesta en el artículo "TinySleepNet: An Efficient Deep Learning Model for Sleep Stage Scoring based on Raw Single-Channel EEG" (IEEE EMBC 2020). En esta replicación se entrenó desde cero con inicialización aleatoria (sin pesos preentrenados), sobre Sleep-EDF (Kemp2000Analysis) para la tarea `sleep_stage`. La entrada son ventanas de 30,0 s de EEG de canal único a 120 Hz.

El protocolo de entrenamiento emplea partición cross-subject (`SklearnSplit` por `subject`, con `val=0.2` y `test=0.2`), optimización de hasta 50 épocas con parada temprana de paciencia 15 monitorizando `val/bal_acc`. El checkpoint subido es el mejor de la semilla 33 dentro de una ejecución de tres semillas (33, 34, 35) en `wave2a/tinysleepnet_sleepedf`. Las dependencias de software están fijadas a los commits `a70d83f546228b706e474f8d3342e82c2894f63e` (neuralbench/neuraltrain) y `7b062b84f0b71730967f36e7dde620da3a297d75` (braindecode).

## Capacidades

- Clasificación de fases del sueño (`sleep_stage`) a partir de EEG de canal único, en segmentos de 30 s.
- Inferencia sobre señales muestreadas a 120 Hz con ventana fija de 30 s.
- Evaluación reproducible con métricas de clasificación desbalanceada: exactitud, exactitud balanceada, F1 macro y micro, AUROC, AUPRC y pérdida.
- Integración con el ecosistema braindecode y NeuralBench (configuración `exca` completa en `config.yaml`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de NeuralBench: el checkpoint y su `config.yaml` permiten verificar resultados de TinySleepNet bajo el protocolo estandarizado (cross-subject, 120 Hz, ventanas de 30 s) sin reentrenar.
- Línea base en comparativas de arquitecturas de scoring de sueño: al ser un modelo de 1,7 M de parámetros con métricas publicadas (exactitud balanceada 0,7630 en test), sirve como referencia mínima frente a modelos más grandes o fundacionales.
- Validación de pipelines de datos: comprobar que el preprocesado de Sleep-EDF (Kemp2000Analysis) produce ventanas de 30 s a 120 Hz y etiquetas coherentes antes de entrenar modelos propios.
- Experimentos de ablación sobre particiones y semillas: el autor documenta la variabilidad entre semillas (desviación estándar de 0,0007 en exactitud balanceada), útil para dimensionar el ruido experimental.
- Investigación sobre sesgo de sujeto en clasificación de sueño: el particionado por sujeto permite estudiar la degradación de rendimiento al generalizar a pacientes no vistos.
- Prototipado académico de bajo coste: con 6,89 MB de checkpoint y entrada monocanal, se puede ejecutar en CPU para pruebas de integración y docencia.
- Auditoría de protocolos: comparar resultados cross-subject de este checkpoint con los reportados en el artículo original para ilustrar la diferencia entre protocolos dependientes e independientes del sujeto.

## Benchmarks y rendimiento

| Metrica | Semilla subida (33) | Media ± desviacion (3 semillas) |
|---|---:|---:|
| `test/acc` | 0,7624 | 0,7614 ± 0,0015 (n=3) |
| `test/bal_acc` | 0,7630 | 0,7625 ± 0,0007 (n=3) |
| `test/f1_score_macro` | 0,7162 | 0,7152 ± 0,0020 (n=3) |
| `test/f1_score_micro` | 0,7624 | 0,7614 ± 0,0015 (n=3) |
| `test/auroc` | 0,9393 | 0,9392 ± 0,0008 (n=3) |
| `test/auprc` | 0,7760 | 0,7767 ± 0,0009 (n=3) |
| `test/loss` | 1,0442 | 1,0410 ± 0,0046 (n=3) |
| `val/bal_acc` | 0,7828 | 0,7843 ± 0,0017 (n=3) |

La model card menciona conjuntos de referencia del artículo original (Sleep-EDF-v1 de 2013 con 20 sujetos y 44.220 épocas, Sleep-EDF de 2018 con 78 sujetos y 199.352 épocas, y MASS-SS1), pero no incluye las cifras numéricas asociadas en la información disponible. Tampoco se publican comparaciones con modelos similares bajo el protocolo NeuralBench.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precisión FP32, dado el tamaño del modelo (6,89 MB de checkpoint, 1,719 M de parámetros) y entradas monocanal de 30 s.
- GPU recomendadas: no se requieren GPU; el modelo cabe holgadamente en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en CPU.
- Ejecución en CPU: viable para lotes pequeños; la carga computacional dominante es la convolución sobre ventanas de 30 s a 120 Hz (3600 muestras por ventana).
- Opciones de despliegue: carga directa del checkpoint PyTorch Lightning con braindecode; no se documentan exportaciones a ONNX, TorchScript, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Metricas publicadas en esta ficha | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TinySleepNet (esta replicacion, seed 33) | CNN 1D sobre EEG | 1.719.429 | Ventana de 30 s a 120 Hz | test/bal_acc 0,7630; AUROC 0,9393 | MIT | Checkpoint en Hugging Face |
| TinySleepNet (articulo original, IEEE EMBC 2020) | CNN 1D sobre EEG | No disponible en la informacion | Epocas de 30 s, Fpz-Cz a 100 Hz, `seq_length=20` en entrenamiento | Cifras no incluidas en la informacion disponible | No disponible | Codigo y publicación; pesos no disponibles en esta ficha |
| Otros modelos de neuralbench/braindecode sobre Sleep-EDF | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer comparativas numéricas con alternativas como SleepEEGNet, SeqSleepNet o DeepSleepNet bajo el mismo protocolo NeuralBench.

## Limitaciones y advertencias

- Los resultados no son comparables con los del artículo original: NeuralBench usa preprocesado estandarizado y particiones cross-subject, mientras que el artículo emplea configuraciones within-subject o dependientes del sujeto.
- El checkpoint corresponde a una única semilla (33) seleccionada como mejor de tres; la variabilidad entre semillas es pequeña pero existente (std de 0,0015 en exactitud y 0,0020 en F1 macro).
- No es un modelo clínico: no se documenta validación regulatoria, ni calibración, ni evaluación en poblaciones con patologías del sueño distintas de las de Sleep-EDF.
- Entrada muy restringida: canal único de EEG, ventana fija de 30 s y frecuencia de muestreo de 120 Hz; cualquier desviación del preprocesado puede degradar el rendimiento.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de clasificaciones erróneas sistemáticas en fases minoritarias, reflejado en el F1 macro (0,7162) inferior a la exactitud balanceada (0,7630).
- Sin datos sobre sesgos por sujeto, edad, sexo o centro de registro más allá del particionado por sujeto.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna; el uso clínico o diagnóstico queda fuera del alcance previsto por el autor.
- Tamaño del repositorio indicado como 0,0 GB, aunque el checkpoint declarado ocupa 6,89 MB; conviene verificar la integridad con el SHA256 `8f306536a71086ce8bb43816d6c78abfb3afb58155fe854e4c5f4f4610f87bd2`.
- Dependencias fijadas a commits concretos de braindecode y neuralbench: la reproducibilidad exige usar exactamente esas versiones.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/tinysleepnet-replicated-sleepedf
- Artículo TinySleepNet (IEEE EMBC 2020): https://doi.org/10.1109/EMBC44109.2020.9176741
- Pull request de braindecode con la implementación: `braindecode/braindecode#1992`
- Repositorio braindecode (commit de referencia `7b062b84f0b71730967f36e7dde620da3a297d75`): no se proporciona URL en la información disponible
- NeuralBench / neuraltrain (commit de referencia `a70d83f546228b706e474f8d3342e82c2894f63e`): no se proporciona URL en la información disponible
