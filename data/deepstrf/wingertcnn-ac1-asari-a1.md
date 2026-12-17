# deepSTRF/wingertcnn-ac1-asari-a1

## Resumen

WingertCNN (separable 1D-CNN) es un modelo de codificación neuronal profunda (deepSTRF encoding model) entrenado sobre el conjunto de datos CRCNS-AC1 (Asari, A1), que recoge respuestas de potencial de membrana de 39 neuronas de la corteza auditiva primaria (A1) de rata ante sonidos naturales. El modelo predice la respuesta temporal de cada neurona a partir de la señal sonora y es causal: la predicción en el instante t depende únicamente del sonido hasta t.

Lo desarrolla el proyecto deepSTRF y se distribuye como checkpoint preentrenado en Hugging Face con la librería `deepSTRF`. Con 17.561 parámetros (tier S), es un modelo muy ligero orientado a neurociencia computacional y modelado de sistemas sensoriales, no a generación de texto ni a tareas de lenguaje. Su relevancia radica en que, según el benchmark de deepSTRF, es la mejor de las siete arquitecturas evaluadas (estadísticamente empatada con ICNet) para predecir respuestas neuronales en este dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D separable (WingertCNN), con cabeza de salida de doble exponencial paramétrica |
| Parametros totales | 17.561 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada es un espectrograma con bins de respuesta de 10 ms |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de audio/neurociencia, no lingüístico) |
| Licencia | CC BY 4.0 (pesos); los datos CRCNS tienen términos propios |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CNN 1D separable de 17.561 parámetros, tier de tamaño S con anchuras 64/70/70 (los tiers M, L y XL usan 90/100/100, 128/140/140 y 180/200/200 respectivamente). Se basa en la arquitectura original de Wingert, Parida, Norman-Haignere y David (2026, Nature Neuroscience) sobre la subespacio de codificación de circuitos locales en corteza auditiva, adaptada en deepSTRF para usar un único modelo para toda la población del dataset (el original usaba uno por sitio de registro) y con la cabeza de salida de doble exponencial paramétrica (`ParametricDoubleExponential`), que permite signo en datos de potencial de membrana.

El entrenamiento usa pérdida MSE sobre la respuesta promediada por ensayos, optimizador AdamW con learning rate 0.001, weight decay 0.0001 y batch size 1. La parada temprana se basa en la correlación cruda de validación: tras 25 épocas sin mejora se reduce el learning rate (×0.2) y tras otras 25 sin mejora se detiene, conservando los mejores pesos en validación. La entrada es un espectrograma con bins de respuesta de 10 ms; el escalado de entrada usado en entrenamiento (división por una desviación estándar global) está plegado en la primera capa, de modo que el modelo acepta directamente la salida del loader. Requiere deepSTRF ≥ 0.1.2 y se entrenó con la librería de desarrollo de otoño de 2026.

## Capacidades

- Predicción de respuestas neuronales (potencial de membrana) a partir de sonidos naturales, para las 39 neuronas del dataset CRCNS-AC1 (Asari, A1).
- Modelo causal: la predicción en t depende solo del sonido hasta t.
- Salida por neurona con cabeza de doble exponencial paramétrica que admite signo.
- Evaluación con correlación corregida por ruido (cc_norm, Schoppe et al. 2016) y correlación cruda cuando no se puede estimar el techo de ruido.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de codificación sensorial, no un LLM.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Modelado de codificación auditiva en neurociencia: predecir la respuesta de poblaciones neuronales de A1 a estímulos sonoros naturales para estudiar qué características del sonido codifica cada neurona, usando la salida por neurona del modelo sobre el espectrograma de entrada.
- Validación de hipótesis sobre circuitos locales: al ser una CNN separable de bajo número de parámetros, permite comparar su rendimiento frente a arquitecturas más complejas del benchmark deepSTRF para aislar qué parte de la respuesta neuronal explica un modelo convolucional simple.
- Análisis de causalidad temporal: gracias a su naturaleza causal, se puede usar para estudiar cuánta información del pasado del estímulo es necesaria para predecir la respuesta en t, variando la ventana de entrada.
- Evaluación reproducible en benchmarks: el checkpoint incluye `split.json` y `neurons.json` con las puntuaciones por neurona, lo que permite reproducir los resultados de test (33 sonidos de entrenamiento, 5 de validación, 7 de test) y comparar con otras arquitecturas del benchmark.
- Filtrado y selección de estímulos experimentales: predecir respuestas antes de realizar un experimento para elegir sonidos que maximicen la discriminabilidad entre neuronas o condiciones.
- Docencia e investigación en deepSTRF: servir como ejemplo mínimo funcional (17.561 parámetros) de cómo cargar un modelo con `from_pretrained`, usar el loader de CRCNS-AC1 y evaluar con `neural_collate`.

## Benchmarks y rendimiento

Resultados en sonidos de test no vistos (mediana sobre neuronas de cc_norm; correlación cruda donde no se puede estimar el techo de ruido). Neuronas puntuadas: todas las que tienen correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 38 | 0.347 | 0.349 ± 0.035 (5 seeds) |

Las puntuaciones por neurona están en `neurons.json`. En el benchmark de deepSTRF es la mejor de las siete arquitecturas (estadísticamente empatada con ICNet, test de Wilcoxon signed-rank bilateral entre neuronas, corrección de Holm, alpha 0.05).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (modelo de 17.561 parámetros; el cuello de botella es el tamaño de los espectrogramas de entrada, no los pesos).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, 4090, etc.) y en CPU.
- Opciones de despliegue: librería `deepSTRF` (≥ 0.1.2) con PyTorch; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WingertCNN (este checkpoint) | 17.561 | no aplica (espectrograma, bins 10 ms) | 0.347 (seed 0) | CC BY 4.0 (pesos) | Hugging Face, deepSTRF |
| ICNet | no disponible | no aplica | empatado estadísticamente con WingertCNN | no disponible | benchmark deepSTRF |
| Otras arquitecturas del benchmark deepSTRF (5 restantes) | no disponible | no aplica | inferiores (Wilcoxon Holm, alpha 0.05) | no disponible | benchmark deepSTRF |

No se dispone de datos detallados de parámetros, contexto ni licencia de las arquitecturas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico del dataset CRCNS-AC1 (Asari, A1, rata, 39 neuronas): no generaliza a otras especies, áreas corticales ni modalidades sin reentrenamiento.
- Solo los sonidos de test están reservados: debe evaluarse únicamente en los 7 sonidos de test o en sonidos nunca vistos; el resto (33 de entrenamiento y 5 de validación) no son una evaluación válida.
- Los datos CRCNS no se redistribuyen con el modelo y tienen términos propios (uso científico, sin redistribución, citar contribuyentes y CRCNS.org y los artículos originales).
- La licencia CC BY 4.0 de los pesos permite uso comercial, pero el uso de los datos subyacentes está restringido por los términos de CRCNS.
- El rendimiento es moderado (cc_norm mediana 0.347): no debe interpretarse como una reconstrucción fiable de la respuesta neuronal individual en todos los casos.
- Requiere deepSTRF ≥ 0.1.2 y la versión de desarrollo de otoño de 2026 para reproducir exactamente las puntuaciones del benchmark.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/wingertcnn-ac1-asari-a1
- Documentación de la API de WingertCNN: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.audio_zoo.WingertCNN
- Página del dataset CRCNS-AC1 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AC1.html
- Dataset CRCNS-AC1: http://dx.doi.org/10.6080/K0KW5CXR
- Términos de CRCNS: https://crcns.org/terms
- Artículo de la arquitectura original: https://doi.org/10.1038/s41593-026-02216-0
- Artículo del dataset (Asari y Zador, 2009): https://doi.org/10.1152/jn.00577.2009
