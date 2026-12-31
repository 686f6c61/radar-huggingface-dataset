# braindecode/bidann-replicated-faced

## Resumen

BiDANN (replicated on FACED) es un checkpoint de replicación supervisada del modelo BiDANN, una red neuronal profunda para clasificación de emociones a partir de señales EEG, publicada por el grupo braindecode dentro del marco de evaluación NeuralBench. El modelo se entrena desde cero sobre el conjunto de datos FACED (Chen2023Large) y su tarea es clasificar estados emocionales a partir de ventanas de 5 segundos de EEG muestreadas a 200 Hz. Tiene 1.597.097 parámetros totales y se distribuye como checkpoint de PyTorch Lightning.

El interés de este checkpoint es metodológico más que de rendimiento: proporciona una línea base reproducible (semilla 33 de una ejecución de tres semillas) bajo un protocolo estandarizado de preprocesado y partición predefinida, lo que permite comparar variantes arquitectónicas de BiDANN dentro de NeuralBench. Los resultados obtenidos son bajos (exactitud de test de 0,1430 y AUROC de 0,5332), coherentes con un entrenamiento desde cero sin pesos preentrenados y con un régimen de evaluación cruzada entre sujetos.

No se trata de un modelo de propósito general ni de lenguaje: no genera texto, no soporta tool calling y no tiene capacidades multilingües. Su uso está restringido a investigación en decodificación neuronal y a la reproducción de experimentos de clasificación de emociones con EEG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiDANN (red neuronal profunda bi-hemisférica con discrepancia entre hemisferios, según el artículo de referencia) |
| Parametros totales | 1.597.097 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 5,0 s a 200 Hz |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea es clasificación de emociones sobre EEG) |
| Licencia | MIT |
| Formato de pesos | checkpoint de PyTorch Lightning (`best.ckpt`, 6,41 MB); incluye `config.yaml` con la configuración de NeuralBench/exca |

## Arquitectura y entrenamiento

BiDANN es una arquitectura de clasificación de emociones diseñada específicamente para EEG, propuesta en el artículo "A Novel Bi-Hemispheric Discrepancy Model for EEG Emotion Recognition" (IEEE Transactions on Affective Computing). Su rasgo distintivo es el modelado explícito de la discrepancia entre los hemisferios cerebrales, procesando por separado las señales de cada hemisferio y combinando ambas representaciones mediante mecanismos de discrepancia. El checkpoint cuenta con 1.597.097 parámetros totales y se ha entrenado desde cero, sin cargar pesos preentrenados de ningún modelo previo.

El entrenamiento se ha realizado con NeuralBench sobre FACED (Chen2023Large), tarea `emotion`, usando la partición predefinida del estudio original (train/val/test). La señal se muestrea a 200 Hz con ventanas de 5,0 s que comienzan en 0,0 s. La optimización se prolongó hasta 60 épocas con parada temprana de paciencia 15 sobre `val/bal_acc`. La semilla subida es la 33, la mejor de una ejecución de tres semillas (33, 34, 35) en `wave2a/bidann_faced`. Los commits de referencia son `a70d83f546228b706e474f8d3342e82c2894f63e` para neuralbench/neuraltrain y `7b062b84f0b71730967f36e7dde620da3a297d75` para braindecode.

## Capacidades

- Clasificación de emociones a partir de señales EEG en ventanas de 5 segundos a 200 Hz.
- Modelado de discrepancia bi-hemisférica: procesamiento separado de los hemisferios izquierdo y derecho con combinación posterior.
- Entrenamiento supervisado con partición predefinida del estudio FACED.
- Inferencia por lotes mediante PyTorch Lightning.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de NeuralBench: el checkpoint permite verificar los resultados publicados en la ficha (exactitud de 0,1430 y AUROC de 0,5332 en la semilla 33) dentro de la infraestructura neuralbench/neuraltrain, con los commits de referencia indicados para garantizar la reproducibilidad.
- Línea base para comparación arquitectónica: al ser un entrenamiento desde cero con partición fija, sirve como referencia frente a variantes de BiDANN o modelos alternativos de decodificación de emociones sobre FACED.
- Validación de pipelines de preprocesado EEG: permite comprobar que un pipeline de 200 Hz con ventanas de 5,0 s y la partición del estudio produce métricas coherentes con las reportadas.
- Estudio de la contribución del componente bi-hemisférico: al estar implementado en braindecode (`braindecode/braindecode#2161`), se puede modificar o ablacionar el módulo de discrepancia y volver a entrenar con NeuralBench.
- Docencia e investigación en interfaces cerebro-computador: ejemplo funcional y de código abierto (MIT) de un clasificador de emociones con EEG en PyTorch Lightning.
- Análisis de régimen de evaluación: el contraste entre `val/bal_acc` (0,2308) y `test/acc` (0,1430) permite ilustrar las diferencias entre particiones cruzadas entre sujetos y evaluaciones dependientes del sujeto.

## Benchmarks y rendimiento

Resultados de NeuralBench sobre FACED (Chen2023Large), tarea `emotion`. Se compara la semilla subida (33) con la media y desviación estándar de tres semillas (33, 34, 35).

| Metrica | Semilla 33 (subida) | Media ± desviacion (n=3) |
|---|---:|---:|
| `test/acc` | 0,1430 | 0,1400 ± 0,0039 |
| `test/bal_acc` | 0,1430 | 0,1400 ± 0,0039 |
| `test/f1_score_macro` | 0,1375 | 0,1361 ± 0,0042 |
| `test/f1_score_micro` | 0,1430 | 0,1400 ± 0,0039 |
| `test/auroc` | 0,5332 | 0,5315 ± 0,0056 |
| `test/auprc` | 0,1305 | 0,1278 ± 0,0025 |
| `test/loss` | 2,6428 | 2,7540 ± 0,1041 |
| `val/bal_acc` | 0,2308 | 0,2249 ± 0,0052 |

Nota de protocolo: NeuralBench evalúa con preprocesado estandarizado y particiones cruzadas entre sujetos (o las predefinidas por el estudio), por lo que estos resultados no son directamente comparables con configuraciones dependientes del sujeto del artículo original. Los valores de los benchmarks del artículo (SEED, 15 sujetos, 3 clases de emoción, tablas 2 y 4) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint completo ocupa 6,41 MB y el modelo tiene 1,59 millones de parámetros.
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria es suficiente; funciona también en CPU para inferencia y para entrenamiento con lotes pequeños.
- Cabe en prácticamente cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090, etc.); el cuello de botella real es el preprocesado de los datos EEG, no el modelo.
- Opciones de despliegue: PyTorch Lightning y el ecosistema braindecode/neuralbench/neuraltrain; no se proporcionan recetas de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. La ficha del autor únicamente referencia el artículo original de BiDANN y sus benchmarks sobre SEED (sin valores) y la ejecución de tres semillas en `wave2a/bidann_faced`.

| Modelo | Parametros | Contexto / ventana | Metrica test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiDANN (este checkpoint) | 1.597.097 | 5,0 s a 200 Hz | acc 0,1430; AUROC 0,5332 (semilla 33) | MIT | Hugging Face |
| BiDANN (media 3 semillas) | 1.597.097 | 5,0 s a 200 Hz | acc 0,1400 ± 0,0039; AUROC 0,5315 ± 0,0056 | MIT | Referenciado en la ficha |
| Otros modelos de NeuralBench sobre FACED | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento cercano al azar: exactitud de 0,1430 en test y AUROC de 0,5332 indican que el modelo apenas distingue clases; no debe usarse en producción sin un reentrenamiento y una validación sustanciales.
- Entrenado desde cero sin pesos preentrenados: la propia ficha advierte de que los modelos entrenados desde cero sin pesos publicados a menudo rinden cerca del azar en NeuralBench.
- Protocolo no comparable con el artículo: NeuralBench usa preprocesado estandarizado y particiones cruzadas entre sujetos, mientras que los resultados del artículo son en gran parte dependientes del sujeto; las cifras no son directamente comparables.
- Sesgos conocidos: no disponibles en la información proporcionada; los sesgos propios de un dataset EEG de número limitado de sujetos son un riesgo a evaluar por el usuario.
- Riesgo de sobreajuste: la diferencia entre `val/bal_acc` (0,2308) y `test/acc` (0,1430) sugiere una generalización pobre fuera de la partición de validación.
- Limitaciones de dominio: el modelo solo procesa señales EEG con el preprocesado y la tasa de muestreo (200 Hz, ventanas de 5,0 s) del protocolo NeuralBench; no admite otras modalidades ni entradas de texto.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está validado para uso clínico ni de diagnóstico.
- Reproducibilidad dependiente de versiones: los resultados solo son reproducibles con los commits concretos de neuralbench/neuraltrain y braindecode indicados en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/bidann-replicated-faced
- Checkpoint: https://huggingface.co/braindecode/bidann-replicated-faced/blob/main/best.ckpt
- Configuración: https://huggingface.co/braindecode/bidann-replicated-faced/blob/main/config.yaml
- Pull request de BiDANN en braindecode: https://github.com/braindecode/braindecode/pull/2161
- Repositorio braindecode (commit 7b062b84f0b71730967f36e7dde620da3a297d75): https://github.com/braindecode/braindecode
- Artículo de referencia: A Novel Bi-Hemispheric Discrepancy Model for EEG Emotion Recognition, IEEE Transactions on Affective Computing, DOI 10.1109/TAFFC.2018.2885474
- Ejecución de semillas referenciada: `wave2a/bidann_faced` (no se proporciona URL directa)
