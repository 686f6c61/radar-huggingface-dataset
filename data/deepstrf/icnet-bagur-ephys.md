# deepSTRF/icnet-bagur-ephys

## Resumen

ICNet · Bagur 2025 (IC + thalamus spikes) es un modelo de codificación neuronal (encoding model) preentrenado con la librería deepSTRF. Lo desarrolla el proyecto deepSTRF y está ajustado al conjunto de datos de Bagur et al. 2025, que registra la actividad de 926 neuronas del colículo inferior (IC) y del tálamo de ratón mediante sondas de silicio. El modelo predice la respuesta dependiente del tiempo de cada neurona a partir de la forma de onda del sonido, y es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Con 2.674.126 parámetros (tier M en deepSTRF) y una ventana de entrada de 128 kHz con bins de respuesta de 5 ms, el modelo resuelve el problema de modelar la codificación auditiva de forma precisa y causal, algo relevante para neurociencia computacional, implantes auditivos y estudios de procesamiento sensorial. Según la model card, es la mejor de las siete arquitecturas del benchmark de deepSTRF, con diferencias estadísticamente significativas frente a todas las demás (test de Wilcoxon de rangos con signo bilateral por neurona, corrección de Holm, alfa 0,05).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (red convolucional tipo deepSTRF con SincNet y capa de cuello de botella) |
| Parametros totales | 2.674.126 (tier M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (campo receptivo de 250 ms en las convoluciones del encoder) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no aplica (modelo de audio/neurociencia, no de texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ICNet, propuesta originalmente por Drakopoulos et al. (2025) en *Nature Machine Intelligence* para modelar la codificación neural del mesencéfalo auditivo. Consta de cinco capas de encoder convolucional y una capa de cuello de botella. Las adaptaciones de deepSTRF respecto al modelo original incluyen: entrada de forma de onda a la frecuencia de muestreo nativa del dataset, strides del encoder que reparten los samples por bin de respuesta de la forma más uniforme posible entre las cinco capas, una layer norm causal tras cada convolución del encoder y del cuello de botella (el original no la tiene), kernels dimensionados para un campo receptivo de 250 ms (frente a los kernels de 64 taps del original) y anchos fijados por el tier de tamaño del dataset (XL equivale a los 48 filtros SincNet y 128 canales del original; el cuello de botella es 4 veces más ancho en todos los tiers).

El entrenamiento usa la pérdida de verosimilitud negativa de Poisson (objetivo nativo de ICNet), optimizador AdamW con learning rate 0,0004, weight decay 0,0001 y batch size 1. El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate una vez (×0,2) y 25 épocas más sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. Los bins de respuesta son de 5 ms y la entrada de forma de onda es a 128.000 Hz. El checkpoint se entrenó con la versión de desarrollo de deepSTRF del otoño de 2026 y se validó con deepSTRF 0.1.2. Los datos de entrenamiento provienen del dataset Bagur 2025 (926 neuronas de IC y tálamo de ratón, sondas de silicio, licencia CC BY 4.0), con 98 sonidos de entrenamiento, 13 de validación y 29 de test.

## Capacidades

- Predicción de respuestas neuronales dependientes del tiempo a partir de la forma de onda del sonido, para cada una de las neuronas del dataset.
- Modelado causal: la predicción en t solo depende del sonido hasta t, lo que permite su uso en escenarios en tiempo real.
- Salida alineada con los bins de respuesta de 5 ms del dataset y con el índice de neurona especificado en `neurons.json`.
- Evaluación por neurona y por área (IC y TH) mediante correlación corregida por ruido (cc_norm) y SNR de Sahani-Linden.
- No es un modelo de lenguaje: no tiene generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión, audio generativo ni modo de pensamiento; su única modalidad de entrada es la forma de onda de audio.

## Casos de uso

- Investigación en neurociencia auditiva: predecir la respuesta de poblaciones neuronales del colículo inferior y del tálamo a estímulos sonoros nuevos para contrastar hipótesis sobre codificación temporal, usando los 29 sonidos de test held-out del split oficial.
- Diseño y evaluación de implantes auditivos o prótesis cocleares: el modelo causal permite simular cómo respondería una población neuronal a una estrategia de estimulación concreta antes de experimentar en animales.
- Análisis de selectividad auditiva: calcular la contribución de cada neurona a la predicción y comparar áreas (IC frente a TH) usando los scores por neurona de `neurons.json`.
- Benchmark de arquitecturas de codificación neural: servir como referencia preentrenada para comparar nuevas arquitecturas con la métrica cc_norm del benchmark de deepSTRF.
- Estudios de aprendizaje sensorial: el dataset de Bagur 2025 aborda el código espacial para información temporal en aprendizaje sensorial; el modelo permite simular respuestas en condiciones de estímulo controladas.
- Filtrado o predicción en tiempo real de actividad neural: al ser causal y ligero (2,67 M de parámetros), puede integrarse en pipelines de adquisición para estimar respuestas esperadas y detectar desviaciones.
- Validación de modelos de procesamiento auditivo: usar la correlación con respuestas reales como métrica objetiva de la fidelidad de un front-end auditivo artificial.

## Benchmarks y rendimiento

Resultados en sonidos de test held-out (mediana sobre neuronas de la correlación corregida por ruido cc_norm; correlación cruda donde no se puede estimar el techo de ruido). Neuronas evaluadas: correlación de test finita y SNR de Sahani-Linden > 0,01 (criterio del benchmark para este dataset).

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 503 | 0,806 | 0,803 ± 0,008 (5 seeds) |
| Área IC | 266 | 0,809 | 0,805 ± 0,007 (5 seeds) |
| Área TH | 237 | 0,803 | 0,802 ± 0,011 (5 seeds) |

Los scores por neurona están en `neurons.json`. Según la model card, ICNet es la mejor de las siete arquitecturas del benchmark de deepSTRF, significativamente mejor que todas las demás.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,67 M de parámetros en fp32 los pesos ocupan aproximadamente 11 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 1 GB de VRAM es suficiente. En la práctica, el cuello de botella es el tamaño del batch de estímulos de audio a 128 kHz, no los pesos.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con `ICNet.from_pretrained`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / campo receptivo | Rendimiento (cc_norm test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet · Bagur 2025 (este) | 2.674.126 | Campo receptivo de 250 ms | 0,806 (503 neuronas) | CC BY 4.0 | Hugging Face (deepSTRF/icnet-bagur-ephys) |
| Otras arquitecturas del benchmark deepSTRF (6 restantes) | no disponible | no disponible | Inferiores a ICNet (significativamente, según la model card) | no disponible | no disponible |
| ICNet original (Drakopoulos et al. 2025) | no disponible | Kernels de 64 taps | no disponible en esta ficha | no disponible | Paper en Nature Machine Intelligence |

No se dispone de datos detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado a un dataset concreto (Bagur 2025, 926 neuronas de IC y tálamo de ratón); no generaliza a otras especies, áreas cerebrales ni condiciones de registro sin reentrenamiento.
- Solo debe evaluarse en los sonidos de test held-out del split oficial o en sonidos que el modelo no haya visto; los 98 sonidos de entrenamiento no son válidos para evaluación.
- La salida es una predicción de tasa de disparo por neurona en bins de 5 ms; no modela correlaciones entre neuronas ni estructura de población.
- Es un modelo causal por diseño, lo que limita su precisión frente a modelos no causales en aplicaciones donde la información futura del estímulo esté disponible.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero las predicciones pueden ser poco fiables en neuronas con baja SNR o fuera de la distribución de estímulos del entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar deepSTRF, el paper de la arquitectura original y el paper del dataset.
- Requiere deepSTRF >= 0.1.2; el checkpoint se entrenó con la versión de desarrollo de otoño de 2026 y se validó con 0.1.2, por lo que versiones distintas pueden no reproducir exactamente los scores.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-bagur-ephys
- Documentación de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset Bagur 2025 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Bagur_2025.html
- Dataset Bagur 2025 (Zenodo): https://doi.org/10.5281/zenodo.13941450
- Paper de la arquitectura original (Drakopoulos et al. 2025, Nature Machine Intelligence): https://doi.org/10.1038/s42256-025-01104-9
- Paper del dataset (Bagur et al. 2025, Science Advances): https://doi.org/10.1126/sciadv.adr6214
