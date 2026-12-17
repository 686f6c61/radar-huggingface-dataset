# deepSTRF/icnet-wingert

## Resumen

ICNet · Wingert 2026 es un modelo de codificación neuronal (encoding model) preentrenado con la librería deepSTRF, desarrollado por el proyecto deepSTRF y ajustado a los datos del estudio de Wingert et al. (2026) sobre corteza auditiva de hurón (áreas A1 y PEG, 2874 neuronas, secuencias de sonido natural). El modelo predice la respuesta dependiente del tiempo de cada neurona a partir de la forma de onda del estímulo sonoro, y lo hace de forma causal: la predicción en el instante t depende únicamente del sonido hasta t.

Se trata de una red convolucional de 3,7 millones de parámetros (tier XL) basada en la arquitectura ICNet original de Drakopoulos et al. (2025), adaptada en deepSTRF con normalización de capa causal tras cada convolución del encoder y del cuello de botella, y kernels dimensionados para un campo receptivo de 250 ms. Su relevancia radica en que, según el benchmark de deepSTRF, es la mejor de las siete arquitecturas evaluadas, con diferencias estadísticamente significativas frente a todas las demás (test de Wilcoxon bilateral corregido por Holm, alfa 0,05).

No es un modelo de lenguaje: es una herramienta de neurociencia computacional para modelar la codificación auditiva, con una correlación mediana corregida por ruido de 0,582 en sonidos de test no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (red convolucional con encoder SincNet, cuello de botella y capas causales) |
| Parametros totales | 3.703.706 (metadatos del Hub: 3.704.084) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (campo receptivo de 250 ms; bins de respuesta de 10 ms) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ICNet es una red convolucional causal para codificación auditiva. La entrada es la forma de onda a 44.100 Hz y la salida son respuestas neuronales por bins de 10 ms. Respecto a la arquitectura original de Drakopoulos et al. (2025), la versión de deepSTRF introduce tres adaptaciones: entrada de forma de onda a la frecuencia de muestreo propia del dataset, con strides del encoder que reparten los samples por bin de respuesta de la forma más uniforme posible entre las 5 capas del encoder; una normalización de capa causal tras cada convolución del encoder y del cuello de botella (la original no la incluye); y kernels dimensionados para un campo receptivo de 250 ms (la original usa kernels de 64 taps). Las anchuras vienen determinadas por el tier de tamaño del dataset: XL corresponde a los 48 filtros SincNet y 128 canales originales, con el cuello de botella 4 veces más ancho en todos los tiers.

El entrenamiento usa la pérdida nativa de ICNet, verosimilitud negativa de Poisson, con optimizador AdamW (learning rate 0,0004, weight decay 0,0001, batch size 32). El early stopping se basa en la correlación cruda de validación: tras 25 épocas sin mejora el learning rate se reduce una vez (x 0,2) y 25 épocas adicionales sin mejora terminan el entrenamiento, conservando los mejores pesos según validación. El split de datos comprende 4072 sonidos de entrenamiento, 128 de validación y 6 de test, identificados por nombre en `split.json`; solo los sonidos de test están realmente reservados.

## Capacidades

- Predicción causal de respuestas neuronales dependientes del tiempo a partir de sonido natural.
- Codificación de poblaciones neuronales de las áreas A1 (2128 neuronas) y PEG (746 neuronas) del dataset Wingert 2026.
- Salida alineada por neurona con el orden definido en `neurons.json` (`output_index`).
- Evaluación con métrica cc_norm (correlación corregida por ruido, Schoppe et al. 2016) y correlación cruda cuando no se puede estimar el techo de ruido.
- Integración con la librería deepSTRF (>= 0.1.2) mediante `ICNet.from_pretrained`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio generativo ni multilingüismo: es un modelo de codificación, no generativo.

## Casos de uso

- Modelado de la codificación auditiva en corteza: usar el modelo para predecir la respuesta de las 2874 neuronas del dataset a estímulos sonoros nuevos y comparar con registros reales, aprovechando que es la mejor arquitectura del benchmark de deepSTRF.
- Neurociencia computacional comparativa: emplear las predicciones por neurona y por área (A1 frente a PEG) para estudiar diferencias de codificación entre áreas, con métricas cc_norm desglosadas por área.
- Benchmark de arquitecturas de encoding models: servir como referencia preentrenada (tier XL) frente a la que comparar otras arquitecturas en el mismo pipeline de deepSTRF.
- Análisis de selectividad a sonido natural: alimentar secuencias de sonido natural a 44,1 kHz y analizar la respuesta predicha por bin de 10 ms para caracterizar la dinámica temporal de cada neurona.
- Validación de pipelines experimentales: usar el modelo como línea base causal para comprobar que un pipeline de preprocesado (log-compresión, offset, dt) reproduce los scores publicados en `metadata.json`.
- Docencia y reproducción de resultados: el script de inicio rápido permite reproducir los scores de test por neurona con el loader oficial, útil para formación en modelos de codificación neuronal.
- Filtrado de estímulos: predecir respuestas a candidatos de estímulo antes de un experimento para seleccionar sonidos con mayor poder de discriminación entre neuronas.

## Benchmarks y rendimiento

Mediana sobre neuronas de la correlación corregida por ruido cc_norm (correlación cruda donde no se puede estimar el techo de ruido), sobre sonidos de test no vistos. Neuronas puntuadas: todas las que tienen correlación de test finita.

| Neuronas | n | Este checkpoint (seed 0) | Benchmark (media ± sd sobre seeds) |
|---|---|---|---|
| Todas las neuronas | 2874 | 0.582 | 0.582 ± 0.002 (5 seeds) |
| Área A1 | 2128 | 0.609 | 0.609 ± 0.001 (5 seeds) |
| Área PEG | 746 | 0.494 | 0.498 ± 0.004 (5 seeds) |

Los scores de test por neurona están en `neurons.json`. Según la model card, ICNet es la mejor de las siete arquitecturas del benchmark de deepSTRF, significativamente mejor que cada una de las demás (Wilcoxon bilateral por neuronas, corrección de Holm, alfa 0,05).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3,7 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte PyTorch es suficiente (no se especifican modelos concretos como A100, H100 o RTX 4090).
- Cabe en GPU consumer: sí, por el número de parámetros (3,7 M), aunque no se detallan modelos concretos.
- Opciones de despliegue: librería deepSTRF (>= 0.1.2) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos numéricos de las otras seis arquitecturas del benchmark de deepSTRF en la información proporcionada. La model card solo indica que ICNet es la mejor de las siete y que supera significativamente a todas las demás (Wilcoxon bilateral con corrección de Holm, alfa 0,05).

| Modelo | Parámetros | Contexto | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet · Wingert 2026 (este) | 3.703.706 | Campo receptivo 250 ms | 0.582 (todas), 0.609 (A1), 0.494 (PEG) | CC BY 4.0 | Hugging Face (deepSTRF/icnet-wingert) |
| Otras 6 arquitecturas del benchmark deepSTRF | no disponible | no disponible | Inferior a ICNet (significativo) | no disponible | no disponible |

## Limitaciones y advertencias

- Solo los 6 sonidos de test están realmente reservados: evaluar el modelo con sonidos que no sean de test o que no sean completamente nuevos invalida la medición.
- Solapamientos conocidos: 17 sonidos de test de Espejo 2019 están dentro de las secuencias de test `00seq5_hand` / `00seq6_hand`, y un sonido de entrenamiento de Espejo (`cat124`, timbre) está dentro de la secuencia de entrenamiento `seq1198`. Ningún sonido de entrenamiento de NAT4 / Espejo está dentro de una secuencia de test de Wingert.
- El modelo está ajustado a un dataset concreto (Wingert 2026, hurón, A1 y PEG): no generaliza sin reentrenamiento a otras especies, áreas o preparaciones.
- Es un modelo causal por diseño: no captura dependencias no causales del estímulo.
- Riesgo de alucinación no aplica en el sentido habitual (no es generativo), pero las predicciones son estimaciones estadísticas y no sustituyen registros reales.
- Restricciones de licencia: pesos bajo CC BY 4.0, que permite uso comercial con atribución; es obligatorio citar deepSTRF, el paper de la arquitectura original y los papers del dataset.
- Requiere deepSTRF >= 0.1.2; fue entrenado con la librería de desarrollo de otoño de 2026 y validado con 0.1.2, por lo que versiones distintas pueden no reproducir los scores publicados.
- No se publican datos de sesgos, idiomas ni cuantizaciones porque no son aplicables a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-wingert
- Documentación de la API de ICNet: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset Wingert 2026 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_Wingert2026.html
- Dataset Wingert 2026 (Zenodo): https://doi.org/10.5281/zenodo.18331549
- Paper de la arquitectura original (Drakopoulos et al., 2025, Nature Machine Intelligence): https://doi.org/10.1038/s42256-025-01104-9
- Paper del dataset (Wingert et al., 2026, Nature Neuroscience): https://doi.org/10.1038/s41593-026-02216-0
