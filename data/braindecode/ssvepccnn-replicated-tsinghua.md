# braindecode/ssvepccnn-replicated-tsinghua

## Resumen

SSVEPCCNN (replicated-tsinghua) es un checkpoint supervisado de la arquitectura SSVEPCCNN, publicada en el repositorio BrainDecode (PR #1995) y entrenada con el framework NeuralBench sobre el conjunto de datos Tsinghua 40-class SSVEP (Wang2017Benchmark). Lo desarrolla el proyecto braindecode y no es un modelo de lenguaje: es un clasificador de señales EEG para interfaces cerebro-computador (BCI) basadas en potenciales evocados visualmente de estado estacionario (SSVEP), donde la entrada es un espectro complejo de canales occipitales y la salida es una de 40 clases de frecuencia de estimulación.

El modelo se ha entrenado desde cero (sin pesos preentrenados) con una división cross-subject: validación y test del 20 % cada uno, agrupando por sujeto. Con 299 342 parámetros totales, es un modelo muy pequeño orientado a validar la reproducibilidad de la arquitectura dentro del benchmark NeuralBench, no a desplegarse como solución de producción. Su relevancia ahora es metodológica: establece una línea base reproducible (accuracy de test 0,7060 en la semilla subida y 0,6960 ± 0,0088 en la media de 3 semillas) para comparar futuros modelos SSVEP bajo un protocolo común.

La ficha cubre las especificaciones, el protocolo de entrenamiento, las métricas obtenidas y las limitaciones del checkpoint; al tratarse de un modelo de EEG, las secciones de capacidades, casos de uso y hardware se adaptan a ese dominio en lugar de a generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN para clasificación de SSVEP (SSVEPCCNN, BrainDecode PR #1995) con entrada de espectro complejo |
| Parametros totales | 299 342 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de señal de 1,0 s a 250 Hz (inicio en 0,5 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 1,21 MB) + `config.yaml` |

## Arquitectura y entrenamiento

SSVEPCCNN es una red convolucional diseñada para clasificar respuestas SSVEP a partir de la representación espectral compleja de señales EEG. El checkpoint replica la implementación del PR `braindecode/braindecode#1995` y se entrenó con NeuralBench sobre el dataset Tsinghua 40-class SSVEP (Wang2017Benchmark), usando `sfreq=250,0 Hz`, ventana de 1,0 s con inicio en 0,5 s y una división cross-subject (`SklearnSplit` por `subject`, val=0,2, test=0,2). La inicialización fue aleatoria, sin cargar pesos preentrenados de ningún modelo upstream.

La optimización se realizó hasta 80 épocas con parada temprana (paciencia 15) monitorizando `val/bal_acc`. El checkpoint subido corresponde a la semilla 35, la mejor de una ejecución de 3 semillas (33, 34, 35) en `wave2a/ssvepccnn_tsinghua`. El repositorio de pesos ocupa 0,0 GB (el fichero `best.ckpt` pesa 1,21 MB con SHA256 `677a99c0151e1647a306278d5d2467a61876d891b10d2afc824cda0c98f1b18e`). Los commits de referencia son `neuralbench`/`neuraltrain` `a70d83f546228b706e474f8d3342e82c2894f63e` y `braindecode` `7b062b84f0b71730967f36e7dde620da3a297d75`.

## Capacidades

- Clasificación de señales EEG SSVEP en 40 clases de frecuencia de estímulo (dataset Tsinghua 40-class).
- Extracción de características de espectro complejo en canales occipitales dentro de una ventana de 1,0 s a 250 Hz.
- Evaluación reproducible bajo protocolo NeuralBench con división cross-subject.
- Inferencia sobre un único sujeto no visto en entrenamiento (cross-subject), con métricas reportadas de accuracy, balanced accuracy, F1 macro/micro, AUROC y AUPRC.
- Entrenamiento y evaluación reproducibles vía BrainDecode y NeuralBench (configuración `exca` completa incluida en `config.yaml`).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, multilingüismo ni modos de pensamiento.

## Casos de uso

- Línea base reproducible para investigación en SSVEP: sirve como referencia de accuracy (0,7060 en test) frente a la que medir nuevos modelos SSVEP bajo el mismo protocolo NeuralBench.
- Validación de replicaciones de arquitecturas BrainDecode: permite comprobar que el PR #1995 se reproduce con las métricas esperadas (media de 3 semillas 0,6960 ± 0,0088).
- Benchmarking cross-subject en interfaces cerebro-computador: al usar una división agrupada por sujeto, es adecuado para medir la generalización a usuarios nuevos sin recalibración.
- Desarrollo de sistemas de deletreo BCI de 40 caracteres: el clasificador de 40 clases mapea directamente a un paradigma de spelling basado en frecuencias de estímulo SSVEP.
- Auditoría de pipelines de evaluación de EEG: su `config.yaml` y sus métricas permiten comparar implementaciones de preprocesado (ventana de 1,0 s, inicio 0,5 s, 250 Hz) entre laboratorios.
- Estudio de la brecha entre setups dependientes e independientes del usuario: el propio autor advierte que los resultados NeuralBench no son comparables con setups within-subject, lo que lo convierte en un caso de análisis de esa diferencia.

## Benchmarks y rendimiento

Métricas obtenidas en NeuralBench para el checkpoint subido (semilla 35) y la media de 3 semillas (33, 34, 35):

| Métrica | Semilla subida (35) | Media 3 semillas ± std (n=3) |
|---|---:|---:|
| `test/acc` | 0,7060 | 0,6960 ± 0,0088 |
| `test/bal_acc` | 0,7060 | 0,6960 ± 0,0088 |
| `test/f1_score_macro` | 0,7056 | 0,6960 ± 0,0085 |
| `test/f1_score_micro` | 0,7060 | 0,6960 ± 0,0088 |
| `test/auroc` | 0,9724 | 0,9729 ± 0,0008 |
| `test/auprc` | 0,7586 | 0,7528 ± 0,0051 |
| `test/loss` | 1,7036 | 1,7047 ± 0,0034 |
| `val/bal_acc` | 0,4970 | 0,5012 ± 0,0045 |

No se han publicado resultados de benchmarks de lenguaje en la información disponible; el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 299 342 parámetros y un checkpoint de 1,21 MB, el modelo cabe holgadamente en cualquier GPU, CPU o incluso en memoria de un dispositivo integrado.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con soporte PyTorch (por ejemplo A100, H100 o RTX 4090) es más que suficiente, pero el cuello de botella sería el volumen de datos EEG, no el modelo.
- Cabe en consumer GPU: sí, con margen amplio, en cualquier GPU consumer (GTX 1060 o superior) y también en CPU.
- Opciones de despliegue: PyTorch Lightning (cargando `best.ckpt` con el `config.yaml`), BrainDecode y NeuralBench; no se documentan exportaciones a llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han aportado resultados comparativos de otros modelos en la información disponible. El autor menciona que el paper de referencia (J. Neural Eng. 17, 026028, 2020) evalúa la arquitectura sobre dos datasets adicionales: uno propio de 7 clases con electrodos secos (21 sujetos, 3 canales O1/Oz/O2, 1200 Hz, ventana W=1,0 s) y Nakanishi 2015 de 12 clases (10 sujetos, 8 canales, 2048 Hz, W=1,0 s), pero las cifras numéricas de esos benchmarks no aparecen en la model card.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSVEPCCNN replicated-tsinghua | 299 342 | 1,0 s, 250 Hz | test/acc 0,7060 (semilla 35); 0,6960 ± 0,0088 (3 semillas) | MIT | Hugging Face (repositorio 0,0 GB) |
| Alternativas SSVEP comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no comparables con los del paper: NeuralBench evalúa con preprocesado estandarizado y división cross-subject, mientras que el paper参考文献 reporta setups within-subject o definidos por el estudio.
- Rendimiento modesto en validación: `val/bal_acc` de 0,4970 (semilla 35) y 0,5012 ± 0,0045 en la media de 3 semillas, muy por debajo del test; conviene revisar la estabilidad del protocolo de validación antes de usarlo en producción.
- El propio autor advierte que modelos fundacionales entrenados desde cero sin pesos liberados rinden cerca del azar en muchos casos.
- Sesgos conocidos: no disponibles; al ser un modelo EEG entrenado con un único dataset (Tsinghua 40-class, sujetos asiáticos), se desconoce su generalización a otras poblaciones, montajes de electrodos o frecuencias de muestreo distintas de 250 Hz.
- Riesgo de alucinación: no aplica (no es modelo generativo de lenguaje); el riesgo equivalente es sobreconfianza en clasificaciones erróneas de frecuencia de estímulo.
- Restricciones de licencia: MIT, permite uso comercial y modificación; se recomienda conservar el aviso de copyright y citar el paper asociado.
- Caveat de producción: 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo día, sin pipeline asignado; no hay evidencia de uso en producción ni mantenimiento continuado.
- El checkpoint está ligado a una versión concreta de BrainDecode y NeuralBench (`7b062b84…` y `a70d83f5…`); versiones distintas del framework pueden cambiar la interpretación del estado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/ssvepccnn-replicated-tsinghua
- Paper de referencia: https://doi.org/10.1088/1741-2552/ab6a67
- PR de BrainDecode: https://github.com/braindecode/braindecode/pull/1995
- Repositorio BrainDecode: https://github.com/braindecode/braindecode
- Commit BrainDecode: https://github.com/braindecode/braindecode/commit/7b062b84f0b71730967f36e7dde620da3a297d75
- NeuralBench / NeuralTrain: no disponible URL directa en la información proporcionada
- Dataset Tsinghua 40-class SSVEP (Wang2017Benchmark): no disponible URL directa en la información proporcionada
